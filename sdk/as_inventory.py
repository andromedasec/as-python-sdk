# Copyright 2025 Andromeda Security, Inc.
#
import argparse
import os
import logging
from typing import Callable, Dict, Generator, Iterable, List, Optional
import functools
import hashlib
import json
import csv
import threading
import time
import traceback
import warnings
from collections import namedtuple, OrderedDict
import requests
from gql import Client, gql
from graphql import build_client_schema, coerce_input_value, get_introspection_query
from gql.dsl import (DSLQuery, dsl_gql, DSLSchema, DSLInlineFragment, DSLMetaField,
                     DSLVariableDefinitions)
from gql.transport.requests import RequestsHTTPTransport
from api.graphql import graphql_query_snippets as gql_snippets
from gql.transport.exceptions import TransportQueryError
from sdk.api_utils import APIUtils
from sdk.gql_partial import execute_allow_partial, has_field, is_not_found

try:
    # graphql-core 3.3 reports invalid input through validate_input_value; 3.2 reports it
    # through coerce_input_value's on_error.
    from graphql.utilities import validate_input_value
except ImportError:
    validate_input_value = None

logger = logging.getLogger(__name__)
logging.getLogger("urllib3").setLevel(logging.WARNING)

DEFAULT_PAGE_SIZE = 100
# Nested connections (a user's providers, a provider's resolved assignments) are fetched
# in a single page rather than paged independently — see _warn_on_nested_page_cap.
NESTED_PAGE_SIZE = 100
# Campaigns per part of an identity's UAR activity. One page: the tool reports the
# server total beside it. Must match tools_common.tool_limits.UAR_MAX_PAGE_SIZE.
UAR_IDENTITY_CAMPAIGNS_PAGE_SIZE = 25
TOOL_APPLICATION_OWNERS_PAGE_SIZE = 10
# Per-agent nested lists in fetch_agent_detail. One page each; the row carries the
# server total beside it so a caller can say "first 25 of 140".
AGENT_DETAIL_NESTED_PAGE_SIZE = 25
# Owners listed per agent in fetch_agents_page.
AGENT_LIST_OWNERS_PAGE_SIZE = 3

# Scalar Agent fields an agent list row carries. Fields a USER may not read come back
# null (the read runs with execute_allow_partial) and the caller drops them.
AGENT_LIST_FIELDS = (
    "id", "name", "type", "status", "riskLevel", "blastRisk", "blastRiskLevel",
    "governanceState", "onboardingState", "isRegistered", "shadowAgentType",
    "agentActive", "lastActivityAt", "numUsers", "numApplications", "numMcpServers",
    "numLocalMcpServers", "usesSharedIdentity", "isPublishedExternal",
    "isPublishedInternal", "endUserAuthType", "outboundIdentity", "invocationType",
    "supportsAgentToAgent",
)
# Newer Agent fields, selected only when the server's schema has them.
AGENT_OPTIONAL_FIELDS = ("region", "scopeName")

# The schema cache is keyed per credential, so a long-lived process serving many
# principals (the ai-agent pod) would otherwise retain one full introspected schema per
# distinct token for the life of the process. See _get_cached_schema.
MAX_SCHEMA_CACHE_ENTRIES = int(os.getenv("AS_MAX_SCHEMA_CACHE_ENTRIES", "32"))

class AndromedaProvider(dict):
    def __init__(self):
        super().__init__()
        self['activeBindings'] = {
            'configured': [],
            'resolved': []
        }
        self['humans'] = {}
        self['nhis'] = {}
        self['groups'] = {}
        self['roles'] = {}
        self['accounts'] = {}
        self['assignableGroups'] = {}
        self['assignableUsers'] = {}
        self['assignablePolicies'] = {}
        self['applicationAssignments'] = []
        self['eligibilities'] = {}


class AndromedaInventory(dict):
    """
    AndromedaInventory is a class that fetches the inventory from the Andromeda API.
    It is a subclass of dict and can be used as a dictionary.
    """
    # Schema per GraphQL endpoint+credential, shared by every instance, LRU-bounded to
    # MAX_SCHEMA_CACHE_ENTRIES — see _get_cached_schema.
    _schema_cache: OrderedDict = OrderedDict()
    _schema_cache_lock = threading.Lock()

    def __init__(self, gql_client: Client, api_session: requests.Session, output_dir: str = ".",
                 pacer_duration_s: int = 2, default_page_size: int = DEFAULT_PAGE_SIZE, as_endpoint: str= "http://localhost:8080",
                 gql_endpoint: str = "http://localhost:8088/graphql",
                 credential_key: str = None):
        super().__init__()
        self.gql_client = gql_client
        self.api_session = api_session
        # check and create the output directory
        self.pacer_duration_s = pacer_duration_s
        self['provider_map'] = {}
        self.default_page_size = default_page_size
        self.as_endpoint = as_endpoint
        # Opaque, stable identity for the credentials behind api_session — see
        # _schema_cache_key. Callers that build a fresh session per request pass this so
        # the schema cache can still tell one principal from another.
        self.credential_key = credential_key
        if not self.gql_client:
            self.gql_client = self.get_gql_client(api_session, gql_endpoint)
        self.tenant_id = self.get_tenant_id(api_session, as_endpoint)
        self.output_dir = f"{output_dir}/{self.tenant_id}"
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    @property
    def provider_map(self):
        return self['provider_map']

    def get_tenant_id(self, api_session: requests.Session, as_endpoint: str):
        """
        Get the tenant ID from the API session
        """
        # The tenant is a property of the session's credentials, so a re-used session
        # never needs to ask twice — this runs on every construction otherwise.
        cached = getattr(api_session, "_as_tenant_id_cache", {}).get(as_endpoint)
        if cached:
            return cached
        tenant_id = self._fetch_tenant_id(api_session, as_endpoint)
        if not hasattr(api_session, "_as_tenant_id_cache"):
            api_session._as_tenant_id_cache = {}
        api_session._as_tenant_id_cache[as_endpoint] = tenant_id
        return tenant_id

    def _fetch_tenant_id(self, api_session: requests.Session, as_endpoint: str):
        try:
            # get the tenant_id and name from the identity-details
            response = api_session.get(f"{as_endpoint}/identity-details")
            response.raise_for_status()
            tenant_id = response.json()["tenantId"]
            return tenant_id
        except Exception:
            # this can happen if the user is not part of the discovered identities
            response = api_session.get(f"{as_endpoint}/tenantsettings")
            response.raise_for_status()
            tenant_id = response.json()["tenantId"]
            return tenant_id

    def get_gql_client(self, api_session: requests.Session, graphql_url: str):
        """ Create GraphQL client and schema from the API session """
        logger.debug("Creating GraphQL client %s", graphql_url)
        # 240s was four times longer than an interactive caller survives: apiserver gives
        # the AI agent 120s and the load balancer in front of it cuts the browser at 60s,
        # so a single slow page could outlast the whole request several times over and
        # still be waiting. GQL_TIMEOUT_SECONDS lets a bulk job raise it again.
        timeout_s = int(os.getenv("GQL_TIMEOUT_SECONDS", "45"))
        transport = RequestsHTTPTransport(url=graphql_url,
                                    headers=api_session.headers,
                                    cookies=api_session.cookies,
                                    timeout=timeout_s)
        client = Client(transport=transport)
        client.schema = self._get_cached_schema(
            client, graphql_url, api_session,
            credential_key=getattr(self, "credential_key", None),
        )
        return client

    @staticmethod
    def _schema_cache_key(graphql_url: str, api_session: requests.Session,
                          credential_key: str = None) -> tuple:
        """Endpoint plus a digest of the caller's credentials.

        Keying on the endpoint alone would share one introspection result between
        principals. Introspection is authenticated, so a schema is only safe to reuse
        for the identity that fetched it — the digest keeps the cache per credential
        without holding the credential itself.

        `credential_key` (from the constructor) takes precedence when given, because a
        session is not always a stable stand-in for its credentials: an access-token
        login mints a new session cookie every time, so two sessions for the same
        principal would hash differently and never hit the cache.
        """
        material = credential_key if credential_key else "|".join([
            api_session.headers.get("Authorization", "") or "",
            api_session.headers.get("Cookie", "") or "",
            ";".join(sorted(f"{c.name}={c.value}" for c in api_session.cookies)),
        ])
        return graphql_url, hashlib.sha256(material.encode()).hexdigest()

    @classmethod
    def _get_cached_schema(cls, client: Client, graphql_url: str, api_session: requests.Session,
                          credential_key: str = None):
        """Introspected schema for `graphql_url`, fetched once per endpoint+credential.

        Introspection is a large query and the schema is the shape of the API, not
        tenant data. Fetching it on every AndromedaInventory construction put a full
        extra round trip in front of every query, which dominates short-lived callers
        like the agent's tools.

        Bounded LRU rather than an unbounded dict: the key includes a digest of the
        caller's credentials, so a service handling many principals adds a new entry per
        token and never drops one. Schemas are large, so that grows without limit in a
        process that never restarts.
        """
        key = cls._schema_cache_key(graphql_url, api_session, credential_key)
        with cls._schema_cache_lock:
            cached = cls._schema_cache.get(key)
            if cached is not None:
                cls._schema_cache.move_to_end(key)
        if cached is not None:
            return cached
        introspection_result = client.execute(gql(get_introspection_query()))
        schema = build_client_schema(introspection_result, assume_valid=True)
        with cls._schema_cache_lock:
            cls._schema_cache[key] = schema
            cls._schema_cache.move_to_end(key)
            while len(cls._schema_cache) > MAX_SCHEMA_CACHE_ENTRIES:
                evicted, _ = cls._schema_cache.popitem(last=False)
                logger.debug("evicting cached schema for %s (cache bound %d reached)",
                             evicted[0], MAX_SCHEMA_CACHE_ENTRIES)
        return schema

    @classmethod
    def clear_schema_cache(cls) -> None:
        """Drop cached schemas — for tests, and after a server-side schema change."""
        with cls._schema_cache_lock:
            cls._schema_cache.clear()

    def as_gql_generic_itr(self, base_fn: functools.partial, *args, **kwargs) -> Generator[dict, None, None]:
        """"
        expects the base function to be a partial function with the following signature:
        base_fn(batch_size: int, skip: int, *args, **kwargs) -> Generator[dict, None, None]

        Usage:
        1. Create a function that can take batch_size and skip as arguments and return a generator.
        2. Create a partial function with the function and any additional arguments.
            def get_provider_privilege_users(provider_id: str, as_test_run_id: str, privilege_user_suffix: str,
                gql_client: Client, page_size: int = 100, skip: int = 0):
        3. Use the as_gql_generic_itr to iterate over the generator.
            partial_fn_itr = functools.partial(
                get_provider_privilege_users, e2e_provider['id'], as_test_run_id, privilege_user_suffix, gql_client)
            as_identities = []
            for identity in self.as_gql_generic_itr(partial_fn_itr):
                as_identities.append(identity)
        """
        page_size = kwargs.get('page_size', 100)
        max_items = kwargs.get('max_count', 10000)
        # Row to begin at, for callers paging on someone's behalf rather than draining.
        # Applied server-side through the existing pageArgs; skipping client-side would
        # re-fetch every earlier page. Note max_items is counted from here, so it caps
        # rows returned by this call rather than the absolute offset reached.
        start_skip = kwargs.get('start_skip', 0)
        rate_limit = kwargs.get('rate_limit', 1)
        # Paging controls are consumed here, never forwarded: base_fn takes only
        # (page_size, skip) plus whatever the partial already bound.
        for pop_arg in ['page_size', 'skip', 'start_skip', 'max_count', 'rate_limit']:
            kwargs.pop(pop_arg, None)
        total: int | None = None
        fetched = 0
        for skip in range(start_skip, start_skip + max_items, page_size):
            try:
                #logger.debug("Fetching items: page_size %s skip %s", page_size, skip)
                items = base_fn(page_size, skip, *args, **kwargs)
            except AssertionError:
                raise
            except Exception as e:
                # NB: says "Skipping" but re-raises — the message predates the raise.
                logger.error("base_fn %s failed to get the items: page_size %s skip %s with error %s",
                            base_fn.func.__func__, page_size, skip, e)
                logger.error(traceback.format_exc())
                raise
            # A base_fn may return (items, total_count) — the total comes from the query's
            # own pageInfo.count, which several queries already select and then discard.
            # Knowing the total lets us stop exactly, instead of always spending one extra
            # round trip (plus its pacing sleep) to discover the end by getting a short
            # page. Plain lists stay supported: 63 call sites use this.
            if isinstance(items, tuple) and len(items) == 2:
                items, total = items
            if not items:
                # No total available, so the end is discovered by an empty page.
                break
            for item in items:
                yield item
            fetched += len(items)
            if len(items) < page_size:
                # Fewer items returned than the page_size indicates this is the last batch
                break
            # fetched counts from start_skip while total is an absolute row count, so
            # the offset actually reached is start_skip + fetched. Comparing bare fetched
            # against total is always the smaller number and so fires LATE, never early:
            # rows stay correct (the short-page check still ends the loop) but a caller
            # that started past row 0 spends the extra round trip this check exists to
            # save. Cost, not corruption — which is why it needs a test to stay fixed.
            if total is not None and start_skip + fetched >= total:
                break
            if rate_limit:
                time.sleep(rate_limit)


    def as_provider_accounts_base_fn(
            self, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:

        logger.debug("Fetching accounts for provider %s filters %s page_size %s skip %s",
                    provider_id, filters, page_size, skip)

        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.accounts(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AccountsConnection.edges.select(
                        ds.AccountEdge.node.select(
                            *gql_snippets.list_trivial_fields_Account(ds),
                            ds.Account.tags,
                            ds.Account.identities.select(
                                ds.AccountIdentitiesConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                            ds.Account.serviceIdentities.select(
                                ds.AccountServiceIdentitiesConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                            ds.Account.accountIdentitiesSummary.select(
                                *gql_snippets.list_trivial_fields_AccountIdentitiesSummary(ds),
                                ds.AccountIdentitiesSummary.groupedBySignificance.select(
                                    *gql_snippets.list_trivial_fields_AccountIdentitiesGroupedBySignificance(ds),
                                ),
                                ds.AccountIdentitiesSummary.groupedByBlastRiskLevel.select(
                                    *gql_snippets.list_trivial_fields_AccountIdentitiesGroupedByBlastRiskLevel(ds),
                                ),
                                ds.AccountIdentitiesSummary.groupedByState.select(
                                    ds.IdentityGroupedByState.state,
                                    ds.IdentityGroupedByState.count,
                                ),
                                ds.AccountIdentitiesSummary.groupedByRiskCategory.select(
                                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds),
                                    ds.IdentityGroupedByRiskCategorySummary.categories.select(
                                        *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategory(ds),
                                        ds.IdentityGroupedByRiskCategory.factors.select(
                                            *gql_snippets.list_trivial_fields_IdentityGroupedByRiskFactor(ds),
                                        )
                                    )
                                ),
                            ),
                            ds.Account.accountServiceIdentitiesSummary.select(
                                ds.AccountServiceIdentitiesSummary.groupedBySignificance.select(
                                    *gql_snippets.list_trivial_fields_AccountServiceIdentitiesGroupedBySignificance(ds),
                                ),
                                ds.AccountServiceIdentitiesSummary.groupedByBlastRiskLevel.select(
                                    *gql_snippets.list_trivial_fields_AccountIdentitiesGroupedByBlastRiskLevel(ds),
                                ),
                                ds.AccountServiceIdentitiesSummary.groupedByRiskCategory.select(
                                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds),
                                    ds.IdentityGroupedByRiskCategorySummary.categories.select(
                                        *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategory(ds),
                                        ds.IdentityGroupedByRiskCategory.factors.select(
                                            *gql_snippets.list_trivial_fields_IdentityGroupedByRiskFactor(ds),
                                        )
                                    )
                                )
                            )
                        )
                    ),
                    ds.AccountsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        accountNodes = response["data"]['Provider']['accounts']['edges']
        accounts = [node['node'] for node in accountNodes]
        logger.debug("num accounts returned %s", len(accounts))
        return accounts

    def provider_accounts_itr(self, provider_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_accounts_base_fn, provider_id, filters)
        for account in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield account

    def resolve_accounts(self, account_id: str = "", account_name: str = "") -> Generator[Dict[str, str], None, None]:
        """Every (account_id, provider_id) pair matching an exact account_id and/or a
        case-insensitive account_name substring — AND'd together when both are given.
        Yields incrementally: when account_id is given, scanning stops at the first match
        (it identifies a single account, tenant-wide), so a caller that only needs one
        result never pays for enumerating every remaining provider.

        Andromeda has no tenant-wide account lookup: an account can only be fetched
        scoped to its provider (provider_accounts_itr). A caller that needs to resolve an
        account by id or name without already knowing its provider — e.g. to reach an
        account-scoped connection such as as_account_non_human_identities_itr — has to
        enumerate every provider's accounts first. This is that enumeration, shared so
        every such caller does it the same, correct way instead of re-deriving it.

        account_id matches EITHER Andromeda's internal Account.id OR the cloud provider's
        own native account identifier (Account.providerAccountId — an AWS account number,
        an Azure subscription id, etc). A user is far more likely to know and mention the
        native id than Andromeda's internal one, so accepting only the latter would silently
        return nothing for the common case of someone quoting an account number they can
        actually see in their own cloud console.

        account_name is a substring match and can legitimately hit accounts in more than
        one provider; every matching pair is yielded (a caller unioning across all of them,
        as get_non_human_identities_list does, is the honest answer to genuine ambiguity —
        silently picking one would just be a new instance of the arbitrary-slice bug this
        exists to avoid). Yields nothing if neither filter is given, rather than every
        account in the tenant.
        """
        account_name_lower = account_name.strip().lower() if account_name else ""
        if not account_id and not account_name_lower:
            return
        for provider in self.as_provider_itr():
            for account in self.provider_accounts_itr(provider.get("id")):
                if account_id and account_id not in (account.get("id"), account.get("providerAccountId")):
                    continue
                if account_name_lower and account_name_lower not in (account.get("name") or "").lower():
                    continue
                yield {"account_id": account.get("id"), "provider_id": account.get("providerId")}
                if account_id:
                    return

    def provider_resource_groups_base_fn(self, provider_id: str, account_id: str, filters: dict,
                                        page_size: int, skip: int) -> Generator[list, None, None]:
        """
        Fetch the resource groups for a given account
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Account(
                id=account_id,
                providerId=provider_id
            ).select(
                ds.Account.resourceGroups(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters
                ).select(
                    ds.ResourceGroupConnection.edges.select(
                        ds.ResourceGroupEdge.node.select(
                            ds.ResourceGroup.id(),
                            ds.ResourceGroup.name(),
                            ds.ResourceGroup.externalId(),
                        )
                    ),
                    ds.ResourceGroupConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        rg_nodes = response["data"]['Account']['resourceGroups']['edges']
        rgs = [node['node'] for node in rg_nodes]
        logger.debug("num resource groups returned %s", len(rgs))
        return rgs

    def provider_resource_groups_itr(self, provider_id: str, account_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        """
        Fetch the resource groups for a given account
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_resource_groups_base_fn, provider_id, account_id, filters)
        for resource_group in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield resource_group

    def _fetch_accounts(self, provider_id: str, provider_data: dict) -> dict:
        for account in self.provider_accounts_itr(provider_id):
            provider_data["accounts"][account["id"]] = account
        logger.debug("provider %s accounts  %d", provider_id, len(self.provider_map[provider_id]["accounts"]))

    def as_provider_accounts_policies_data_base_fn(
            self, provider_id: str, account_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching policies for provider %s account %s filters %s page_size %s skip %s",
                    provider_id, account_id, filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Account(
                id=account_id,
                providerId=provider_id
            ).select(
                ds.Account.id(),
                ds.Account.name(),
                ds.Account.policiesData(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters
                    ).select(
                        ds.AccountPoliciesDataConnection.edges.select(
                            ds.AccountPolicyDataEdge.node.select(
                                ds.AccountPolicyData.policyId(),
                                ds.AccountPolicyData.policyName(),
                                ds.AccountPolicyData.policyType(),
                                ds.AccountPolicyData.blastRisk(),
                                ds.AccountPolicyData.blastRiskLevel(),
                                ds.AccountPolicyData.policyLastUsedAt(),
                                ds.AccountPolicyData.opsInsights.select(
                                    *gql_snippets.list_trivial_fields_PolicyOpsInsightData(ds),
                                ),
                                ds.AccountPolicyData.policyDetails.select(
                                    ds.AccountPolicyDetailsConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    )
                                ),
                                ds.AccountPolicyData.permissionsSummary.select(
                                    *gql_snippets.list_trivial_fields_PermissionsSummary(ds),
                                    ds.PermissionsSummary.permissionsAccessLevelSummary.select(
                                        *gql_snippets.list_trivial_fields_PermissionsAccessLevelSummary(ds),
                                    ),
                                ),
                                ds.AccountPolicyData.activities(
                                    pageArgs={"pageSize": 10,
                                              "sort": "-timestamp"},
                                ).select(
                                    ds.ActivitiesConnection.edges.select(
                                        ds.ActivityEdge.node.select(
                                            *gql_snippets.list_trivial_fields_Activity(ds),
                                        ),
                                    ),
                                    ds.ActivitiesConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                ),
                            )
                        ),
                        ds.AccountPoliciesDataConnection.pageInfo.select(
                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                        )
                    )
                )
            )
        )
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        policyNodes = response["data"]['Account']['policiesData']['edges']
        policies = [node['node'] for node in policyNodes]
        logger.debug("num policies returned %s", len(policies))
        return policies

    def provider_account_policies_itr(self, provider_id: str, account_id: str,
                                filters=None, page_size: int = None,
                                skip: int = 0) -> Generator[dict, None, None]:
        """:param skip: row to start at, applied server-side."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_accounts_policies_data_base_fn, provider_id, account_id, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_provider_policies_data_base_fn(
            self, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching policies for provider %s filters %s page_size %s skip %s",
                    provider_id, filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.policies(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters
                    ).select(
                        ds.PoliciesConnection.edges.select(
                            ds.PolicyEdge.node.select(
                                ds.Policy.id(),
                                ds.Policy.name(),
                                ds.Policy.policyType(),
                                ds.Policy.accountName(),
                                ds.Policy.accountId(),
                                ds.Policy.externalId(),
                                ds.Policy.policyOpsInsights.select(
                                    *gql_snippets.list_trivial_fields_PolicyOpsInsightData(ds),
                                ),
                            )
                        ),
                        ds.PoliciesConnection.pageInfo.select(
                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                        )
                    )
                )
            )
        )
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        policyNodes = response["data"]['Provider']['policies']['edges']
        policies = [node['node'] for node in policyNodes]
        logger.debug("num policies returned %s", len(policies))
        return policies

    def provider_policies_itr(self, provider_id: str, filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_policies_data_base_fn, provider_id, filters)
        for as_policy in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield as_policy

    def as_provider_configured_assignments_base_fn(
            self, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        """
        Args:
            provider_id (str): provider uuid
            filters (dict): GQL filters ProviderConfiguredAssignmentFilters
            page_size (int): page_size
            skip (int): skip

        Yields:
            Generator[list, None, None]: list of the configured assignments
        """
        ds = DSLSchema(self.gql_client.schema)
        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)
        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)
        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)
        scope_population_fragment = DSLInlineFragment()
        scope_population_fragment.on(ds.PopulationScopeData)
        principal_identity_origin_fragment = DSLInlineFragment()
        principal_identity_origin_fragment.on(ds.IdentityOriginData)
        principal_service_identity_fragment = DSLInlineFragment()
        principal_service_identity_fragment.on(ds.ServiceIdentity)
        principal_group_fragment = DSLInlineFragment()
        principal_group_fragment.on(ds.Group)
        principal_role_fragment = DSLInlineFragment()
        principal_role_fragment.on(ds.AccountPolicyData)

        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.type(),
                ds.Provider.configuredAssignments(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters
                    ).select(
                    ds.ProviderConfiguredAssignmentConnection.edges.select(
                        ds.ProviderConfiguredAssignmentEdge.node.select(
                            #*gql_snippets.list_trivial_fields_AccountPolicyUserResolvedAssignment(ds),
                            ds.ProviderConfiguredAssignment.principalName(),
                            ds.ProviderConfiguredAssignment.principalId(),
                            ds.ProviderConfiguredAssignment.principalType(),
                            ds.ProviderConfiguredAssignment.roleName(),
                            ds.ProviderConfiguredAssignment.roleId(),
                            ds.ProviderConfiguredAssignment.roleType(),
                            ds.ProviderConfiguredAssignment.roleData.select(
                                ds.AccountPolicyData.policyId(),
                                ds.AccountPolicyData.policyName(),
                                ds.AccountPolicyData.policyType(),
                                #ds.AccountPolicyData.policyLastUsedAt(),
                            ),
                            ds.ProviderConfiguredAssignment.scope.select(
                                scope_rg_fragment.select(
                                    ds.ResourceGroupScopeData.name(),
                                    ds.ResourceGroupScopeData.id(),
                                    ds.ResourceGroupScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                ),
                                scope_account_fragment.select(
                                    ds.AccountScopeData.name(),
                                    ds.AccountScopeData.id(),
                                    ds.AccountScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                ),
                                scope_folder_fragment.select(
                                    ds.FolderScopeData.name(),
                                    ds.FolderScopeData.id(),
                                    ds.FolderScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                ),
                                scope_population_fragment.select(
                                    ds.PopulationScopeData.name(),
                                    ds.PopulationScopeData.id(),
                                    ds.PopulationScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                )
                            ),
                            ds.ProviderConfiguredAssignment.principal.select(
                                principal_identity_origin_fragment.select(
                                    ds.IdentityOriginData.originUserId(),
                                    ds.IdentityOriginData.originUserName(),
                                    ds.IdentityOriginData.originUserUsername(),
                                    ds.IdentityOriginData.identity.select(
                                        *gql_snippets.list_trivial_fields_Identity(ds),
                                        DSLMetaField("__typename")
                                    ),
                                    DSLMetaField("__typename")
                                ),
                                principal_service_identity_fragment.select(
                                    *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                                    DSLMetaField("__typename")
                                ),
                                principal_group_fragment.select(
                                    *gql_snippets.list_trivial_fields_Group(ds),
                                    DSLMetaField("__typename")
                                ),
                            ),
                            ds.ProviderConfiguredAssignment.opsInsights.select(
                                *gql_snippets.list_trivial_fields_ConfiguredAssignmentOpsInsightData(ds),
                            ),
                        )
                    ),
                    ds.ProviderConfiguredAssignmentConnection.pageInfo.select(
                       *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        assignments = response["data"]['Provider']['configuredAssignments']['edges']
        #page_info = response["data"]['Provider']['userResolvedAssignments']['pageInfo']
        logger.debug("assignments %s batch_size %s skip %s filters=%s", len(assignments), page_size, skip, filters)
        assignments = [binding['node'] for binding in assignments]
        return assignments

    def as_provider_configured_assignments_itr(self, provider_id: str,
            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_configured_assignments_base_fn, provider_id, filters)
        for assignment in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield assignment

    def as_provider_user_resolved_assignments_base_fn(
            self, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)
        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)
        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)
        scope_population_fragment = DSLInlineFragment()
        scope_population_fragment.on(ds.PopulationScopeData)
        principal_identity_origin_fragment = DSLInlineFragment()
        principal_identity_origin_fragment.on(ds.IdentityOriginData)
        principal_service_identity_fragment = DSLInlineFragment()
        principal_service_identity_fragment.on(ds.ServiceIdentity)
        principal_group_fragment = DSLInlineFragment()
        principal_group_fragment.on(ds.Group)
        principal_role_fragment = DSLInlineFragment()
        principal_role_fragment.on(ds.AccountPolicyData)

        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.type(),
                ds.Provider.userResolvedAssignments(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters
                    ).select(
                    ds.AccountPolicyUserResolvedAssignmentsConnection.edges.select(
                        ds.AccountPolicyUserResolvedAssignmentEdge.node.select(
                            #*gql_snippets.list_trivial_fields_AccountPolicyUserResolvedAssignment(ds),
                            ds.AccountPolicyUserResolvedAssignment.providerName(),
                            ds.AccountPolicyUserResolvedAssignment.accountName(),
                            ds.AccountPolicyUserResolvedAssignment.roleName(),
                            #ds.AccountPolicyUserResolvedAssignment.policyBindingLastUsedAt(),
                            ds.AccountPolicyUserResolvedAssignment.principalUsername(),
                            ds.AccountPolicyUserResolvedAssignment.roleData.select(
                                ds.AccountPolicyData.policyId(),
                                ds.AccountPolicyData.policyName(),
                                ds.AccountPolicyData.policyType(),
                                #ds.AccountPolicyData.policyLastUsedAt(),
                            ),
                            ds.AccountPolicyUserResolvedAssignment.scope.select(
                                scope_rg_fragment.select(
                                    ds.ResourceGroupScopeData.name(),
                                    ds.ResourceGroupScopeData.id(),
                                    ds.ResourceGroupScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                ),
                                scope_account_fragment.select(
                                    ds.AccountScopeData.name(),
                                    ds.AccountScopeData.id(),
                                    ds.AccountScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                ),
                                scope_folder_fragment.select(
                                    ds.FolderScopeData.name(),
                                    ds.FolderScopeData.id(),
                                    ds.FolderScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                ),
                                scope_population_fragment.select(
                                    ds.PopulationScopeData.name(),
                                    ds.PopulationScopeData.id(),
                                    ds.PopulationScopeData.isInherited(),
                                    DSLMetaField("__typename")
                                )
                            ),
                            ds.AccountPolicyUserResolvedAssignment.principal.select(
                                principal_identity_origin_fragment.select(
                                    ds.IdentityOriginData.originUserId(),
                                    ds.IdentityOriginData.originUserName(),
                                    ds.IdentityOriginData.originUserUsername(),
                                    ds.IdentityOriginData.identity.select(
                                        *gql_snippets.list_trivial_fields_Identity(ds),
                                        DSLMetaField("__typename")
                                    ),
                                    DSLMetaField("__typename")
                                ),
                                principal_service_identity_fragment.select(
                                    *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                                    DSLMetaField("__typename")
                                )
                            ),
                            ds.AccountPolicyUserResolvedAssignment.userScopeRoleData.select(
                                ds.UserScopeRoleData.roleId(),
                                ds.UserScopeRoleData.roleName(),
                                ds.UserScopeRoleData.roleType(),
                                #*gql_snippets.list_trivial_fields_UserScopeRoleData(ds),
                            ),
                            ds.AccountPolicyUserResolvedAssignment.opsInsights.select(
                                *gql_snippets.list_trivial_fields_PolicyBindingOpsInsightsData(ds),
                            ),
                            ds.AccountPolicyUserResolvedAssignment.configuredAssignments.select(
                                ds.ProviderAssignmentDataConnection.edges.select(
                                    ds.ProviderAssignmentDataEdge.node.select(
                                        ds.ProviderAssignmentData.assignmentType(),
                                        ds.ProviderAssignmentData.accessRequestId(),
                                        ds.ProviderAssignmentData.isAndromedaManaged(),
                                        ds.ProviderAssignmentData.isDirectBinding(),
                                        #*gql_snippets.list_trivial_fields_ProviderAssignmentData(ds),
                                        ds.ProviderAssignmentData.principal.select(
                                            principal_identity_origin_fragment.select(
                                                ds.IdentityOriginData.originUserId(),
                                                ds.IdentityOriginData.originUserName(),
                                                ds.IdentityOriginData.originUserUsername(),
                                                ds.IdentityOriginData.identity.select(
                                                    *gql_snippets.list_trivial_fields_Identity(ds),
                                                    DSLMetaField("__typename")
                                                ),
                                                DSLMetaField("__typename")
                                            ),
                                            principal_service_identity_fragment.select(
                                                ds.ServiceIdentity.username(),
                                                ds.ServiceIdentity.id(),
                                                ds.ServiceIdentity.serviceIdentityType(),
                                                DSLMetaField("__typename")
                                            ),
                                            principal_group_fragment.select(
                                                ds.Group.name(),
                                                ds.Group.id(),
                                                DSLMetaField("__typename")
                                            ),
                                            principal_role_fragment.select(
                                                ds.AccountPolicyData.policyId(),
                                                ds.AccountPolicyData.policyName(),
                                                ds.AccountPolicyData.policyType(),
                                                DSLMetaField("__typename")
                                            ),
                                        ),
                                        ds.ProviderAssignmentData.scope.select(
                                            scope_rg_fragment.select(
                                                ds.ResourceGroupScopeData.name(),
                                                ds.ResourceGroupScopeData.id(),
                                                ds.ResourceGroupScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_account_fragment.select(
                                                ds.AccountScopeData.name(),
                                                ds.AccountScopeData.id(),
                                                ds.AccountScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_folder_fragment.select(
                                                ds.FolderScopeData.name(),
                                                ds.FolderScopeData.id(),
                                                ds.FolderScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_population_fragment.select(
                                                ds.PopulationScopeData.name(),
                                                ds.PopulationScopeData.id(),
                                                ds.PopulationScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            )
                                        ),
                                    ),
                                ),
                                ds.ProviderAssignmentDataConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                        )
                    ),
                    ds.AccountPolicyUserResolvedAssignmentsConnection.pageInfo.select(
                       *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        assignments = response["data"]['Provider']['userResolvedAssignments']['edges']
        #page_info = response["data"]['Provider']['userResolvedAssignments']['pageInfo']
        logger.debug("assignments %s batch_size %s skip %s filters=%s", len(assignments), page_size, skip, filters)
        assignments = [binding['node'] for binding in assignments]
        return assignments

    def as_provider_user_resolved_assignments_itr(self, provider_id: str,
            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_user_resolved_assignments_base_fn, provider_id, filters)
        for assignment in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield assignment

    def provider_humans_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.identities(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.ProviderIdentitiesConnection.edges.select(
                        ds.ProviderIdentityEdge.node.select(
                            *gql_snippets.list_trivial_fields_Identity(ds),
                            ds.Identity.origins(
                                pageArgs={"pageSize": 100},
                            ).select(
                                ds.IdentityOriginDataConnection.edges.select(
                                    ds.IdentityOriginDataEdge.node.select(
                                        *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                        ds.IdentityOriginData.identity.select(
                                            *gql_snippets.list_trivial_fields_Identity(ds),
                                        )
                                    ),
                                ),
                            ),
                            ds.Identity.orgInfo.select(
                                *gql_snippets.list_trivial_fields_HrIdentityInfo(ds),
                            ),
                            ds.Identity.opsInsights.select(
                                *gql_snippets.list_trivial_fields_IdentityOpsInsightData(ds),
                            ),
                            ds.Identity.riskFactorsData.select(
                                *gql_snippets.list_trivial_fields_RiskFactorData(ds),
                            ),
                        ),
                        ds.ProviderIdentityEdge.identityProviderData.select(
                            *gql_snippets.list_trivial_fields_IdentityProviderData(ds),
                            # ds.IdentityProviderData.eligiblePolicies.select(
                            #     ds.IdentityPolicyEligibilityDataConnection.edges.select(
                            #         ds.IdentityPolicyEligibilityDataEdge.node.select(
                            #             *gql_snippets.list_trivial_fields_IdentityPolicyEligibilityData(ds),
                            #             ds.IdentityPolicyEligibilityData.eligibleUsers(
                            #                 pageArgs={"pageSize": 100},
                            #             ).select(
                            #                 ds.EligibleUserIncarnationsConnection.edges.select(
                            #                     ds.EligibleUserIncarnationEdge.node.select(
                            #                         *gql_snippets.list_trivial_fields_EligibleUserIncarnation(ds),
                            #                     ),
                            #                 ),
                            #                 ds.EligibleUserIncarnationsConnection.pageInfo.select(
                            #                     *gql_snippets.list_trivial_fields_PageInfo(ds),
                            #                 ),
                            #             ),
                            #         )
                            #     ),
                            # ),
                        ),
                    ),
                    ds.ProviderIdentitiesConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identityNodes = response["data"]['Provider']['identities']['edges']
        humans = []
        for item in identityNodes:
            human = item['node']
            human['identityProviderData'] = item['identityProviderData']
            humans.append(human)
        for human in humans:
            human['origins'] = [origin['node'] for origin in human['origins']['edges']]
        logger.debug("num identities returned %s", len(identityNodes))
        return humans

    def provider_humans_itr(self, provider_id: str, provider_data: dict,
                            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_humans_base_fn, provider_id, provider_data, filters)
        for human in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield human

    def provider_identities_page_count(
        self, provider_id: str, filters=None
    ) -> int:
        """
        Total count of identities on a provider (Provider.identities.pageInfo.count).

        Matches the UI ProviderIdentitiesList total when using the same filters;
        uses a minimal page fetch (pageSize 1) since only pageInfo.count is needed.
        """
        ds = DSLSchema(self.gql_client.schema)
        identities_args: dict = {"pageArgs": {"pageSize": 1, "skip": 0}}
        if filters is not None:
            identities_args["filters"] = filters
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.identities(
                    **identities_args
                ).select(
                    ds.ProviderIdentitiesConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        return int(response["data"]["Provider"]["identities"]["pageInfo"]["count"])

    def as_humans_base_fn(self, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identities(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.IdentitiesConnection.edges.select(
                    ds.IdentityEdge.node.select(
                        *gql_snippets.list_trivial_fields_Identity(ds),
                        ds.Identity.origins(
                            pageArgs={"pageSize": 100},
                        ).select(
                            ds.IdentityOriginDataConnection.edges.select(
                                ds.IdentityOriginDataEdge.node.select(
                                    *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                    ds.IdentityOriginData.awsIamData.select(
                                        ds.IdentityAwsIamData.arn(),
                                        ds.IdentityAwsIamData.id(),
                                        ds.IdentityAwsIamData.path(),
                                        ds.IdentityAwsIamData.username(),
                                    )
                                ),
                            ),
                        ),
                        ds.Identity.orgInfo.select(
                            *gql_snippets.list_trivial_fields_HrIdentityInfo(ds),
                        ),
                        ds.Identity.opsInsights.select(
                            *gql_snippets.list_trivial_fields_IdentityOpsInsightData(ds),
                        ),
                        ds.Identity.riskFactorsData.select(
                            *gql_snippets.list_trivial_fields_RiskFactorData(ds),
                        ),
                    ),
                ),
                ds.IdentitiesConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))

        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identity_nodes = response["data"]['Identities']['edges']
        humans = []
        for item in identity_nodes:
            human = item['node']
            humans.append(human)
        # for human in humans:
        #     human['origins'] = [origin['node'] for origin in human['origins']['edges']]
        logger.debug("num identities returned %s", len(identity_nodes))
        return humans

    def as_humans_itr(self, filters=None, page_size: int = None, skip: int = 0,
                      max_count: int = None, *args, **kwargs) -> Generator[dict, None, None]:
        """
        Get all humans from the inventory
        :param filters: filters to apply to the query
        :param page_size: page size to use for the query
        :param max_count: override as_gql_generic_itr's default 10,000-row cap for a
            caller that needs to drain (or detect truncation past) a larger set —
            e.g. a tenant-wide set diff. Omit to keep the default.
        :param args: additional arguments to pass to the query
        :param kwargs: additional keyword arguments to pass to the query
        :return: generator of human dictionaries
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_humans_base_fn, filters)
        itr_kwargs = {"page_size": page_size, "start_skip": skip}
        if max_count is not None:
            itr_kwargs["max_count"] = max_count
        yield from self.as_gql_generic_itr(partial_fn_itr, **itr_kwargs)

    def as_humans_user_role_base_fn(self, filters: dict,
                                    page_size: int = 100, skip: int = 0) -> list:
        """Fetch one page of human identities using only USER-role-accessible fields."""
        from gql.dsl import DSLQuery, dsl_gql, DSLSchema
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identities(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.IdentitiesConnection.edges.select(
                    ds.IdentityEdge.node.select(
                        *gql_snippets.list_trivial_user_fields_Identity(ds),
                        ds.Identity.origins(
                            pageArgs={"pageSize": 100},

                        ).select(
                            ds.IdentityOriginDataConnection.edges.select(
                                ds.IdentityOriginDataEdge.node.select(
                                    *gql_snippets.list_trivial_user_fields_IdentityOriginData(ds),
                                ),
                            ),
                        ),
                        ds.Identity.orgInfo.select(
                            *gql_snippets.list_trivial_user_fields_HrIdentityInfo(ds),
                        ),
                        ds.Identity.opsInsights.select(
                            *gql_snippets.list_trivial_user_fields_IdentityOpsInsightData(ds),
                        ),
                        ds.Identity.riskFactorsData.select(
                            *gql_snippets.list_trivial_user_fields_RiskFactorData(ds),
                        ),
                    ),
                ),
                ds.IdentitiesConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identity_nodes = response["data"]['Identities']['edges']
        humans = [item['node'] for item in identity_nodes]
        logger.debug("as_humans_user_role_base_fn: num identities returned %s", len(humans))
        return humans

    def as_humans_user_role_itr(self, filters=None, page_size: int = None, skip: int = 0) -> Generator[dict, None, None]:
        """Iterate human identities using USER-role-accessible fields only."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(self.as_humans_user_role_base_fn, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_non_humans_identities_base_fn(
            self, filters: dict, page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        """
        Get all non humans from the inventory
        :param filters: filters to apply to the query
        :param page_size: page size to use for the query
        :param args: additional arguments to pass to the query
        :param kwargs: additional keyword arguments to pass to the query
        :return: generator of non human dictionaries
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.ServiceIdentities(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.ServiceIdentitiesConnection.edges.select(
                    ds.ServiceIdentityEdge.node.select(
                        *gql_snippets.list_trivial_fields_ServiceIdentity(ds),

                        ds.ServiceIdentity.opsInsights.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentityOpsInsightData(ds),
                        ),
                        ds.ServiceIdentity.riskFactorsData.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentityRiskFactorData(ds),
                        ),
                        ds.ServiceIdentity.knownDevices.select(
                            ds.KnownDevicesConnection.edges.select(
                                ds.KnownDeviceEdge.node.select(
                                    *gql_snippets.list_trivial_fields_KnownDevice(ds),
                                ),
                            ),
                        ),
                        ds.ServiceIdentity.lastActivity.select(
                            *gql_snippets.list_trivial_fields_Activity(ds),
                        ),
                    ),
                ),
                ds.ServiceIdentitiesConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))

        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identity_nodes = response["data"]['ServiceIdentities']['edges']
        non_humans = []
        for item in identity_nodes:
            non_human = item['node']
            non_humans.append(non_human)
        logger.debug("num identities returned %s", len(identity_nodes))
        return non_humans

    def as_non_humans_identities_itr(self, filters=None, page_size: int = None, skip: int = 0, *args, **kwargs) -> Generator[dict, None, None]:
        """
        Get all non humans from the inventory
        :param filters: filters to apply to the query
        :param page_size: page size to use for the query
        :param args: additional arguments to pass to the query
        :param kwargs: additional keyword arguments to pass to the query
        :return: generator of human dictionaries
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_non_humans_identities_base_fn, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_humans_identity_set_page(
            self, filters: dict | None, page_size: int = 100, skip: int = 0) -> tuple[list, int]:
        """
        One page of the human identities matching `filters`, with only the fields that name
        them (id, name, email, username), for reading a whole set cheaply.
        :param filters: IdentityFilters
        :param page_size: identities per page
        :param skip: identities to skip
        :return: (identity nodes, how many identities match `filters`)
        :raises ValueError: when `filters` is not a valid IdentityFilters
        """
        self._check_filters("IdentityFilters", filters)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identities(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters or {},
            ).select(
                ds.IdentitiesConnection.edges.select(
                    ds.IdentityEdge.node.select(
                        ds.Identity.id, 
                        ds.Identity.name, 
                        ds.Identity.email, 
                        ds.Identity.username,
                    ),
                ),
                ds.IdentitiesConnection.pageInfo.select(ds.PageInfo.count),
            )
        ))
        return self._identities_page(query, "Identities")

    def as_non_humans_identity_set_page(
            self, filters: dict | None, page_size: int = 100, skip: int = 0) -> tuple[list, int]:
        """
        One page of the non-human identities matching `filters`, with only the fields that
        name them (id, username, serviceIdentityType), for reading a whole set cheaply.
        :param filters: ServiceIdentityFilters
        :param page_size: identities per page
        :param skip: identities to skip
        :return: (identity nodes, how many identities match `filters`)
        :raises ValueError: when `filters` is not a valid ServiceIdentityFilters
        """
        self._check_filters("ServiceIdentityFilters", filters)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.ServiceIdentities(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters or {},
            ).select(
                ds.ServiceIdentitiesConnection.edges.select(
                    ds.ServiceIdentityEdge.node.select(
                        ds.ServiceIdentity.id, 
                        ds.ServiceIdentity.username,
                        ds.ServiceIdentity.serviceIdentityType,
                    ),
                ),
                ds.ServiceIdentitiesConnection.pageInfo.select(ds.PageInfo.count),
            )
        ))
        return self._identities_page(query, "ServiceIdentities")

    def as_identity_cohort_group_breakdown(
            self, identity_ids: list[str], page_size: int = 100, skip: int = 0,
            group_filters: dict | None = None, with_member_ids: bool = False,
            with_identities_with_none: bool = False, membership: str = "RESOLVED") -> dict:
        """
        One page of the groups a set of identities (humans, NHIs or both) are members of,
        each with how many of the set are members and how many are not, from cohortAnalysis.
        The server counts the whole set at once, so the cost does not grow with the number
        of groups the way reading each identity's membershipGroups does.
        :param identity_ids: the set's identity IDs
        :param page_size: groups per page, highest member count first
        :param skip: groups to skip
        :param group_filters: GroupsFilters narrowing the groups, e.g. {"id": {"equals": g}}
        :param with_member_ids: also return the IDs of each group's members and non-members,
            in the order of identity_ids
        :param with_identities_with_none: also count the identities that are in no group
        :param membership: RESOLVED (members of a group nested under it count too) or DIRECT
        :return: {"found": identities of the tenant among identity_ids, "notFoundIds",
            "identitiesWithNone" (None unless asked), "groups": [{"node", "members",
            "nonMembers"}], "total": groups matching across all pages}
        :raises ValueError: when `group_filters` is not a valid GroupsFilters
        """
        self._check_filters("GroupsFilters", group_filters)
        ds = DSLSchema(self.gql_client.schema)
        identity_set = [ds.IdentityCohortIdentitySet.count]
        if with_member_ids:
            identity_set.append(ds.IdentityCohortIdentitySet.identityIds)
        groups = [ds.IdentityCohortGroups.breakdown(
            filters=group_filters or {},
            pageArgs={"pageSize": page_size, "skip": skip},
        ).select(
            ds.IdentityCohortGroupBreakdownConnection.edges.select(
                ds.IdentityCohortGroupBreakdownEdge.node.select(
                    ds.Group.id, 
                    ds.Group.name, 
                    ds.Group.groupType,
                    ds.Group.provider.select(
                        ds.Provider.id, 
                        ds.Provider.name,
                        ds.Provider.type,
                    ),
                ),
                ds.IdentityCohortGroupBreakdownEdge.members.select(*identity_set),
                ds.IdentityCohortGroupBreakdownEdge.nonMembers.select(*identity_set),
            ),
            ds.IdentityCohortGroupBreakdownConnection.pageInfo.select(ds.PageInfo.count),
        )]
        if with_identities_with_none:
            groups.append(ds.IdentityCohortGroups.identitiesWithNone)

        # The IDs go in a variable, not inlined into the query text: a set can be thousands long.
        variables = DSLVariableDefinitions()
        operation = DSLQuery(
            ds.Query.CohortAnalysis.select(
                ds.CohortAnalysis.identities(cohort=variables.cohort).select(
                    ds.IdentityCohort.resolved.select(
                        ds.IdentityCohortResolution.found,
                        ds.IdentityCohortResolution.notFoundIds,
                    ),
                    ds.IdentityCohort.groups(membership=membership).select(*groups),
                )
            )
        )
        operation.variable_definitions = variables
        response = self.gql_client.execute(
            dsl_gql(operation), variable_values={"cohort": {"identityIds": list(identity_ids)}},
            get_execution_result=True).formatted
        if response.get("errors"):
            raise RuntimeError(f"CohortAnalysis query failed: {response['errors']}")

        cohort = ((response.get("data") or {}).get("CohortAnalysis") or {}).get("identities") or {}
        resolved = cohort.get("resolved") or {}
        connection = (cohort.get("groups") or {}).get("breakdown") or {}
        return {
            "found": int(resolved.get("found") or 0),
            "notFoundIds": resolved.get("notFoundIds") or [],
            "identitiesWithNone": (cohort.get("groups") or {}).get("identitiesWithNone"),
            "groups": [edge for edge in connection.get("edges") or [] if edge.get("node")],
            "total": int((connection.get("pageInfo") or {}).get("count") or 0),
        }

    def _check_filters(self, input_type_name: str, filters: dict | None) -> None:
        """Raise ValueError when `filters` has a field or value the schema's input type does
        not define, or a field with no condition. The DSL drops unknown fields without a
        word, which would silently widen the query to more identities than were asked for."""
        problems: list[str] = []

        def add_problem(path, error):
            problems.append(f"{'.'.join(str(key) for key in path) or 'filters'}: {error.message}")

        input_type = self.gql_client.schema.type_map[input_type_name]
        if validate_input_value is not None:
            validate_input_value(filters or {}, input_type,
                                 lambda error, path: add_problem(path, error))
        else:
            coerce_input_value(filters or {}, input_type,
                               lambda path, _value, error: add_problem(path, error))
        problems.extend(f"{path}: has no condition" for path in self._empty_conditions(filters or {}))
        if problems:
            raise ValueError(f"invalid {input_type_name}: " + "; ".join(problems))

    @staticmethod
    def _empty_conditions(filters: dict, prefix: str = "") -> list[str]:
        """Paths of the nested filter objects that are empty, and so filter nothing."""
        empty = []
        for key, value in filters.items():
            path = f"{prefix}{key}"
            if isinstance(value, dict):
                empty.extend([path] if not value else
                             AndromedaInventory._empty_conditions(value, f"{path}."))
        return empty

    def _identities_page(self, query, root: str) -> tuple[list, int]:
        """Run an identity list query and return its nodes and total. Raises on GraphQL
        errors so a failed page is never read as an empty one."""
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        if response.get("errors"):
            raise RuntimeError(f"{root} query failed: {response['errors']}")

        connection = (response.get("data") or {}).get(root) or {}
        nodes = [edge["node"] for edge in connection.get("edges") or [] if edge.get("node")]
        return nodes, int((connection.get("pageInfo") or {}).get("count") or 0)

    def as_account_non_human_identities_base_fn(
            self, account_id: str, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        """Non-human identities with an actual presence in ONE account, via the
        account-scoped Account.serviceIdentities connection.

        Unlike as_non_humans_identities_base_fn (tenant-wide, filterable only by each
        NHI's single `originAccountId`/`originAccountName`), this is the only correct way
        to answer "which NHIs are in account X" for an NHI whose origin account differs
        from an account it also holds bindings in — originAccountName-based filtering,
        client-side or server-side, silently drops those regardless of how exhaustively
        the tenant-wide list is scanned, because the field it matches against never says
        account X for them.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Account(id=account_id, providerId=provider_id).select(
                ds.Account.serviceIdentities(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters,
                ).select(
                    ds.AccountServiceIdentitiesConnection.edges.select(
                        ds.AccountServiceIdentityEdge.node.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                        ),
                        ds.AccountServiceIdentityEdge.serviceIdentityAccountData.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentityAccountData(ds),
                            ds.ServiceIdentityAccountData.opsInsights.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentityOpsInsightData(ds),
                            ),
                            ds.ServiceIdentityAccountData.riskFactorsData.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentityRiskFactorData(ds),
                            ),
                        ),
                    ),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        account = response["data"].get("Account") or {}
        edges = ((account.get("serviceIdentities") or {}).get("edges")) or []
        non_humans = []
        for edge in edges:
            non_human = dict(edge["node"])
            acct_data = edge.get("serviceIdentityAccountData") or {}
            non_human["opsInsights"] = acct_data.get("opsInsights")
            non_human["riskFactorsData"] = acct_data.get("riskFactorsData")
            non_human["activityCount"] = acct_data.get("activityCount")
            non_human["lastActivityAt"] = acct_data.get("lastActivityAt")
            non_humans.append(non_human)
        logger.debug("account %s provider %s: %d NHIs returned", account_id, provider_id, len(non_humans))
        return non_humans

    def as_account_non_human_identities_itr(
            self, account_id: str, provider_id: str, filters: dict = None,
            page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_account_non_human_identities_base_fn, account_id, provider_id, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size)



    def provider_groups_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.groups(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.ProviderGroupsConnection.edges.select(
                        ds.ProviderGroupDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_Group(ds),
                            ds.Group.members.select(
                                *gql_snippets.list_trivial_fields_GroupMembers(ds),
                                ds.GroupMembers.humanUsers(
                                    pageArgs={"pageSize": 100},
                                ).select(
                                    ds.GroupHumanMembersDataConnection.edges.select(
                                        ds.GroupHumanMembersDataEdge.node.select(
                                            *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                        ),
                                    ),
                                    ds.GroupHumanMembersDataConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                ),
                                ds.GroupMembers.serviceIdentities.select(
                                    ds.GroupNonHumanMembersDataConnection.edges.select(
                                        ds.GroupNonHumanMembersDataEdge.node.select(
                                            *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                                        ),
                                    ),
                                    ds.GroupNonHumanMembersDataConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                ),
                                ds.GroupMembers.groups.select(
                                    ds.GroupsConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                ),
                            ),
                        ),
                        ds.ProviderGroupDataEdge.providerGroupsData.select(
                            *gql_snippets.list_trivial_fields_ProviderGroupsData(ds),
                            ds.ProviderGroupsData.members.select(
                                *gql_snippets.list_trivial_fields_ProviderGroupMembers(ds),
                                ds.GroupMembers.humanUsers.select(
                                    ds.GroupHumanMembersDataConnection.edges.select(
                                        ds.GroupHumanMembersDataEdge.node.select(
                                            *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                        ),
                                    ),
                                    # ds.IdentityOriginDataConnection.pageInfo.select(
                                    #     *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    # ),
                                ),
                                ds.GroupMembers.serviceIdentities.select(
                                    ds.GroupNonHumanMembersDataConnection.edges.select(
                                        ds.GroupNonHumanMembersDataEdge.node.select(
                                            *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                                        ),
                                    ),
                                    ds.GroupNonHumanMembersDataConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                ),
                            ),
                        ),
                    ),
                    ds.ProviderGroupsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))

        try:
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            nodes = response["data"]['Provider']['groups']['edges']
            items = [node['node'] for node in nodes]
            logger.debug("provider %s num groups returned %s", provider_id, len(nodes))
            return items
        except TransportQueryError as e:
            logger.error("GraphQL transport error getting groups for provider %s: %s", provider_id, e)
            return []
        except KeyError as e:
            logger.error("KeyError getting groups for provider %s: %s", provider_id, e)
            return []
        except Exception as e:
            logger.error("Unexpected error getting groups for provider %s: %s", provider_id, e)
            return []

    def as_provider_groups_itr(self, provider_id: str, provider_data: dict,
                            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching groups for provider %s filters %s", provider_id, filters)
        partial_fn_itr = functools.partial(
            self.provider_groups_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item


    def as_groups_base_fn(self, filters: dict,
            page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Groups(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.GroupsConnection.edges.select(
                    ds.GroupDataEdge.node.select(
                        *gql_snippets.list_trivial_fields_Group(ds),
                        ds.Group.members.select(
                            *gql_snippets.list_trivial_fields_GroupMembers(ds),
                            ds.GroupMembers.humanUsers(
                                pageArgs={"pageSize": 100},
                            ).select(
                                ds.GroupHumanMembersDataConnection.edges.select(
                                    ds.GroupHumanMembersDataEdge.node.select(
                                        *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                    ),
                                ),
                                ds.GroupHumanMembersDataConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                            ds.GroupMembers.serviceIdentities.select(
                                ds.GroupNonHumanMembersDataConnection.edges.select(
                                    ds.GroupNonHumanMembersDataEdge.node.select(
                                        *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                                    ),
                                ),
                                ds.GroupNonHumanMembersDataConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                            ds.GroupMembers.groups.select(
                                ds.GroupsConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                        ),
                    ),
                ),
                ds.GroupsConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]['Groups']['edges']
        items = [node['node'] for node in nodes]
        logger.debug("num groups returned %s", len(nodes))
        return items

    def as_groups_itr(self, filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching groups for filters %s", filters)
        partial_fn_itr = functools.partial(
            self.as_groups_base_fn, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def get_provider_group_human_users_base_fn(self, provider_id: str, group_name: str, filters: dict,
                                               page_size: int, skip: int) -> tuple[list[dict], int | None]:
        """One page of a group's human members and the total matching `filters`, as the
        (items, total) pair as_gql_generic_itr accepts."""
        logger.debug("Getting human members of group %s", group_name)

        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.groups(
                    filters={"name": {"equals": group_name}}
                    ).select(
                    ds.ProviderGroupsConnection.edges.select(
                        ds.ProviderGroupDataEdge.providerGroupsData.select(
                            *gql_snippets.list_trivial_fields_ProviderGroupsData(ds),
                            ds.ProviderGroupsData.members.select(
                                *gql_snippets.list_trivial_fields_ProviderGroupMembers(ds),
                                ds.GroupMembers.humanUsers(
                                    pageArgs={"pageSize": page_size, "skip": skip},
                                    filters=filters
                                ).select(
                                    ds.GroupHumanMembersDataConnection.edges.select(
                                        ds.GroupHumanMembersDataEdge.node.select(
                                            *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                            # The Andromeda identity this origin resolves to, so a
                                            # caller can join group membership straight to identity
                                            # id (e.g. to diff against a rule's live matches)
                                            # without a second lookup by originUserId/username.
                                            ds.IdentityOriginData.identity.select(
                                                ds.Identity.id(),
                                            ),
                                        ),
                                    ),
                                    ds.GroupHumanMembersDataConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                ),
                            ),
                        ),
                    ),
                    ds.ProviderGroupsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        group_data = next(iter(response["data"]['Provider']['groups']['edges']), None)
        if group_data is None:
            # No group with this exact name in this provider — yield nothing rather
            # than raising, so a caller sees "no members" resolve the same way a
            # genuinely empty group does and can tell them apart via a name lookup.
            logger.debug("group %s not found in provider %s", group_name, provider_id)
            return [], 0
        human_users = group_data['providerGroupsData']['members']['humanUsers']
        human_members_nodes = human_users['edges']
        human_members = []
        for h in human_members_nodes:
            node = h['node']
            # Flatten the nested identity object to a plain id — None when the origin
            # has not (yet) resolved to an Andromeda identity, e.g. a stale/orphaned
            # incarnation; callers that join on identity_id must handle that case
            # rather than assume every member resolves.
            node['identity_id'] = (node.pop('identity', None) or {}).get('id')
            human_members.append(node)
        logger.debug("group %s members: %s page_size %s skip %s",
                     group_name, len(human_members), page_size, skip)
        # The query selects pageInfo.count, the members matching `filters` across all
        # pages; None when the server leaves it out.
        total = (human_users.get('pageInfo') or {}).get('count')
        return human_members, total

    def as_provider_group_humans_itr(self, provider_id: str, group_name: str, filters: dict = None,
                                     skip: int = 0, max_count: int = None) -> Generator[dict, None, None]:
        """skip: server-side offset into the group's membership (applied via the
        query's own pageArgs.skip, same as as_humans_itr) — for a caller paging on
        someone's behalf rather than draining, so resuming at a later page does not
        re-walk every earlier one.
        max_count: override as_gql_generic_itr's default 10,000-row cap — see
        as_humans_itr. Omit to keep the default."""
        partial_fn_itr = functools.partial(
            self.get_provider_group_human_users_base_fn, provider_id, group_name, filters)
        itr_kwargs = {"start_skip": skip}
        if max_count is not None:
            itr_kwargs["max_count"] = max_count
        for identity_origin_data in self.as_gql_generic_itr(partial_fn_itr, **itr_kwargs):
            yield identity_origin_data

    def provider_group_humans_count(self, provider_id: str, group_name: str,
                                    filters: dict = None) -> int | None:
        """How many human members the group has, counting only those matching `filters`.
        A one-row page, since only pageInfo.count is needed. 0 when no group has that
        exact name; None when the server returns no count."""
        _, total = self.get_provider_group_human_users_base_fn(
            provider_id, group_name, filters, 1, 0)
        return total

    def provider_assignable_users_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.assignableUsers(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AssignableUserDataConnection.edges.select(
                        ds.AssignableUserDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_AssignableUserData(ds),
                            ds.AssignableUserData.userDetails.select(
                                *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                            ),
                        ),
                    ),
                    ds.AssignableUserDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        try:
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            nodes = response["data"]['Provider']['assignableUsers']['edges']
            items = [node['node'] for node in nodes]
            logger.debug("provider %s num assignable users returned %s",
                        response["data"]['Provider']['name'], len(nodes))
            return items
        except TransportQueryError as e:
            logger.error("GraphQL transport error getting assignable users for provider %s: %s", provider_id, e)
            return []
        except KeyError as e:
            logger.error("KeyError getting assignable users for provider %s: %s", provider_id, e)
            return []
        except Exception as e:
            logger.error("Unexpected error getting assignable users for provider %s: %s", provider_id, e)
            return []

    def provider_assignable_users_with_identity_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.assignableUsers(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AssignableUserDataConnection.edges.select(
                        ds.AssignableUserDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_AssignableUserData(ds),
                            ds.AssignableUserData.userDetails.select(
                                *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                ds.IdentityOriginData.identity.select(
                                    *gql_snippets.list_trivial_fields_Identity(ds),
                                ),
                            ),
                        ),
                    ),
                    ds.AssignableUserDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]['Provider']['assignableUsers']['edges']
        items = [node['node'] for node in nodes]
        logger.debug("provider %s num assignable users returned %s",
                     response["data"]['Provider']['name'], len(nodes))
        return items
    def provider_assignable_users_itr(self, provider_id: str, provider_data: dict,
                                        filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_assignable_users_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def provider_assignable_users_with_identity_itr(self, provider_id: str, provider_data: dict,
                                        filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_assignable_users_with_identity_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def provider_assignable_policies_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.assignablePolicies(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AccountPoliciesDataConnection.edges.select(
                        ds.AccountPolicyDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_AccountPolicyData(ds),
                        ),
                    ),
                    ds.AccountPoliciesDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        try:
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            nodes = response["data"]['Provider']['assignablePolicies']['edges']
            items = [node['node'] for node in nodes]
            logger.debug("provider %s num assignable policies returned %s",
                        response["data"]['Provider']['name'], len(nodes))
            return items
        except (TransportQueryError, KeyError, Exception) as e:
            logger.error("Error in getting assignable policies for provider %s: %s", provider_id, e)
            return []

    def provider_assignable_policies_itr(self, provider_id: str, provider_data: dict,
                                        filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_assignable_policies_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def provider_assignable_groups_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.assignableGroups(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AssignableGroupsConnection.edges.select(
                        ds.AssignableGroupDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_AssignableGroup(ds),
                            ds.AssignableGroup.groupDetails.select(
                                *gql_snippets.list_trivial_fields_Group(ds),
                                ds.Group.members.select(
                                    *gql_snippets.list_trivial_fields_GroupMembers(ds),
                                    ds.GroupMembers.humanUsers.select(
                                        ds.GroupHumanMembersDataConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        )
                                    ),
                                    ds.GroupMembers.serviceIdentities.select(
                                        ds.GroupNonHumanMembersDataConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        )
                                    ),
                                    ds.GroupMembers.groups.select(
                                        ds.GroupsConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        )
                                    )
                                ),
                            ),
                        ),
                    ),
                    ds.AssignableGroupsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        try:
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            nodes = response["data"]['Provider']['assignableGroups']['edges']
            items = [node['node'] for node in nodes]
            logger.debug("provider %s num assignable groups returned %s",
                        response["data"]['Provider']['name'],len(nodes))
            return items
        except TransportQueryError as e:
            logger.error("GraphQL transport error getting assignable groups for provider %s: %s", provider_id, e)
            return []
        except KeyError as e:
            logger.error("KeyError getting assignable groups for provider %s: %s", provider_id, e)
            return []
        except Exception as e:
            logger.error("Unexpected error getting assignable groups for provider %s: %s", provider_id, e)
            return []

    def provider_assignable_groups_with_members_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.assignableGroups(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AssignableGroupsConnection.edges.select(
                        ds.AssignableGroupDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_AssignableGroup(ds),
                            ds.AssignableGroup.groupDetails.select(
                                *gql_snippets.list_trivial_fields_Group(ds),
                                ds.Group.members.select(
                                    *gql_snippets.list_trivial_fields_GroupMembers(ds),
                                    ds.GroupMembers.humanUsers.select(
                                        ds.GroupHumanMembersDataConnection.edges.select(
                                            ds.GroupHumanMembersDataEdge.node.select(
                                                *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                                ds.IdentityOriginData.identity.select(
                                                    *gql_snippets.list_trivial_fields_Identity(ds),
                                                ),
                                            ),
                                        ),
                                        ds.GroupHumanMembersDataConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        )
                                    ),
                                    ds.GroupMembers.serviceIdentities.select(
                                        ds.GroupNonHumanMembersDataConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        )
                                    ),
                                    ds.GroupMembers.groups.select(
                                        ds.GroupsConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        )
                                    )
                                ),
                            ),
                        ),
                    ),
                    ds.AssignableGroupsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]['Provider']['assignableGroups']['edges']
        items = [node['node'] for node in nodes]
        logger.debug("provider %s num assignable groups returned %s",
                     response["data"]['Provider']['name'],len(nodes))
        return items
    def provider_assignable_groups_itr(self, provider_id: str, provider_data: dict,
                                        filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_assignable_groups_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def provider_assignable_groups_with_members_itr(self, provider_id: str, provider_data: dict,
                                        filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_assignable_groups_with_members_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def account_humans_base_fn(self, provider_id: str, account_id: str, account_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Account(
                providerId=provider_id,
                id=account_id
            ).select(
                ds.Account.identities(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AccountIdentitiesConnection.edges.select(
                        ds.AccountIdentityEdge.node.select(
                            *gql_snippets.list_trivial_fields_Identity(ds),
                        ),
                        ds.AccountIdentityEdge.identityAccountData.select(
                            *gql_snippets.list_trivial_fields_IdentityAccountData(ds),

                            ds.IdentityAccountData.opsInsights.select(
                                *gql_snippets.list_trivial_fields_IdentityOpsInsightData(ds),
                            ),
                            ds.IdentityAccountData.riskFactorsData.select(
                                *gql_snippets.list_trivial_fields_RiskFactorData(ds),
                            ),
                        ),
                    ),
                    ds.AccountIdentitiesConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        try:
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            identityNodes = response["data"]['Account']['identities']['edges']
            humans = [node['node'] for node in identityNodes]
            logger.debug("num identities returned %s", len(identityNodes))
            return humans
        except TransportQueryError as e:
            logger.error("GraphQL transport error getting account humans for provider %s account %s: %s", provider_id, account_id, e)
            return []
        except KeyError as e:
            logger.error("KeyError getting account humans for provider %s account %s: %s", provider_id, account_id, e)
            return []
        except Exception as e:
            logger.error("Unexpected error getting account humans for provider %s account %s: %s", provider_id, account_id, e)
            return []

    def account_humans_itr(self, provider_id: str, account_id: str, account_data: dict,
                            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.account_humans_base_fn, provider_id, account_id, account_data, filters)
        try:
            for human in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
                yield human
        except Exception as e:
            logger.error("Error fetching account humans for provider %s account %s with error %s",
                         provider_id, account_data['name'], e)

    def account_nhis_base_fn(self, provider_id: str, account_id: str, account_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Account(
                providerId=provider_id,
                id=account_id
            ).select(
                ds.Account.serviceIdentities(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AccountServiceIdentitiesConnection.edges.select(
                        ds.AccountServiceIdentityEdge.node.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                        ),
                        ds.AccountServiceIdentityEdge.serviceIdentityAccountData.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentityAccountData(ds),

                            ds.ServiceIdentityAccountData.opsInsights.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentityOpsInsightData(ds),
                            ),
                            ds.ServiceIdentityAccountData.riskFactorsData.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentityRiskFactorData(ds),
                            ),
                        ),
                    ),
                    ds.AccountServiceIdentitiesConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        try:
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            identityNodes = response["data"]['Account']['serviceIdentities']['edges']
            nhis = [node['node'] for node in identityNodes]
            logger.debug("num identities returned %s", len(identityNodes))
            return nhis
        except TransportQueryError as e:
            logger.error("GraphQL transport error getting account nhis for provider %s account %s: %s", provider_id, account_id, e)
            return []
        except KeyError as e:
            logger.error("KeyError getting account nhis for provider %s account %s: %s", provider_id, account_id, e)
            return []
        except Exception as e:
            logger.error("Unexpected error getting account nhis for provider %s account %s: %s", provider_id, account_id, e)
            return []

    def account_nhis_itr(self, provider_id: str, account_id: str, account_data: dict,
                            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.account_nhis_base_fn, provider_id, account_id, account_data, filters)
        try:
            for nhi in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
                yield nhi
        except Exception as e:
            logger.error("Error fetching account humans for provider %s account %s with error %s",
                         provider_id, account_data['name'], e)

    def provider_nhis_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        azure_metadata_fragment = DSLInlineFragment()
        azure_metadata_fragment.on(ds.AzureServiceIdentity)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.serviceIdentities(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.ProviderServiceIdentitiesConnection.edges.select(
                        ds.ProviderServiceIdentityEdge.node.select(
                            *gql_snippets.list_trivial_fields_ServiceIdentity(ds),
                            ds.ServiceIdentity.opsInsights.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentityOpsInsightData(ds),
                            ),
                            ds.ServiceIdentity.riskFactorsData.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentityRiskFactorData(ds),
                            ),
                            ds.ServiceIdentity.metadata.select(
                                azure_metadata_fragment.select(
                                    ds.AzureServiceIdentity.subType,
                                    DSLMetaField("__typename")
                                ),
                            ),
                            ds.ServiceIdentity.accessData.select(
                                ds.AccessData.accessKeyData.select(
                                    ds.AccessKeyDataConnection.edges.select(
                                        ds.AccessKeysDataEdge.node.select(
                                            *gql_snippets.list_trivial_fields_AccessKeyData(ds),
                                        )
                                    ),
                                    ds.AccessKeyDataConnection.pageInfo.select(
                                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                                    ),
                                )
                            )
                        ),
                    ),
                    ds.ProviderServiceIdentitiesConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identityNodes = response["data"]['Provider']['serviceIdentities']['edges']
        nhis = [node['node'] for node in identityNodes]
        logger.debug("num identities returned %s", len(identityNodes))
        return nhis

    def provider_nhis_itr(
            self, provider_id: str, provider_data: dict, filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size

        partial_fn_itr = functools.partial(
            self.provider_nhis_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item


    def provider_application_assignments_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
            page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        principal_identity_fragment = DSLInlineFragment()
        principal_identity_fragment.on(ds.IdentityOriginData)
        principal_nhi_fragment = DSLInlineFragment()
        principal_nhi_fragment.on(ds.ServiceIdentity)
        principal_group_fragment = DSLInlineFragment()
        principal_group_fragment.on(ds.Group)

        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.id(),
                ds.Provider.name(),
                ds.Provider.applicationAssignments(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.ProviderAssignmentsConnection.edges.select(
                        ds.ProviderAssignmentsEdge.node.select(
                            *gql_snippets.list_trivial_fields_ProviderAssignmentsData(ds),
                            ds.ProviderAssignmentsData.assignmentData.select(
                                *gql_snippets.list_trivial_fields_ProviderAssignmentData(ds),
                            ),
                            ds.ProviderAssignmentsData.policy.select(
                                *gql_snippets.list_trivial_fields_Policy(ds),
                            ),
                            ds.ProviderAssignmentsData.principal.select(
                                principal_identity_fragment.select(
                                    *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                                ),
                                principal_group_fragment.select(
                                    *gql_snippets.list_trivial_fields_Group(ds),
                                ),
                                principal_nhi_fragment.select(
                                    ds.ServiceIdentity.id(),
                                    ds.ServiceIdentity.username(),
                                    ds.ServiceIdentity.serviceIdentityType(),
                                    ds.ServiceIdentity.originAccountName(),
                                ),
                            ),
                        ),
                    ),
                    ds.ProviderAssignmentsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        assignments = response["data"]['Provider']['applicationAssignments']['edges']
        assignments = [node['node'] for node in assignments]
        logger.debug("num assignments returned %s", len(assignments))
        return assignments

    def provider_application_assignments_itr(
            self, provider_id: str, provider_data: dict, filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_application_assignments_base_fn, provider_id, provider_data, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def provider_eligibilities_base_fn(self, provider_id: str, provider_data: dict, filters: dict,
                                page_size: int = 100, skip: int = 0) ->Generator[list, None, None]:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id
            ).select(
                ds.Provider.eligibilityMappings(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.PolicyEligibilityMappingsConnection.edges.select(
                        ds.PolicyEligibilityMappingEdge.node.select(
                            *gql_snippets.list_trivial_fields_PolicyEligibilityMapping(ds),
                            ds.PolicyEligibilityMapping.provisioningGroupConfiguration.select(
                                *gql_snippets.list_trivial_fields_ProvisioningGroupConfiguration(ds),
                            ),
                        ),
                    ),
                    ds.PolicyEligibilityMappingsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        eligibilityNodes = response["data"]['Provider']['eligibilityMappings']['edges']
        eligibilities = [node['node'] for node in eligibilityNodes]
        logger.debug("num eligibilities returned %s", len(eligibilities))
        return eligibilities

    def provider_eligibilities_itr(self, provider_id: str, provider_data: dict,
                            filters=None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.provider_eligibilities_base_fn, provider_id, provider_data, filters)
        for eligibility in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield eligibility

    def download_inventory(self, provider_id: str = "", use_cached: bool = False) -> str:
        inventory_dir = f"{self.output_dir}"
        if not os.path.exists(inventory_dir):
            os.makedirs(inventory_dir)
        self.inventory_data_file = f"{inventory_dir}/andromeda-inventory.json"
        if not use_cached or not os.path.exists(self.inventory_data_file):
            logger.info("Fetching inventory file %s for provider %s as use_cache %s file_exists %s",
                        self.inventory_data_file, provider_id, use_cached, os.path.exists(self.inventory_data_file))
            self._fetch_ai_inventory(provider_id)
        with open(self.inventory_data_file, "w") as f:
            json.dump(self.provider_map, f, indent=2)
        return self.inventory_data_file


    def as_cloud_provider_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching providers filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Providers(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip}
            ).select(
                ds.ProvidersConnection.edges.select(
                    ds.ProviderEdge.node.select(
                        *gql_snippets.list_trivial_fields_Provider(ds),
                        ds.Provider.providerIdentitiesSummary.select(
                            ds.ProviderIdentitiesSummary.groupedByState.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByState(ds),
                            ),
                            ds.ProviderIdentitiesSummary.groupedByRiskLevel.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByRiskLevel(ds),
                            ),
                            ds.ProviderIdentitiesSummary.groupedByRiskCategory.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds),
                                ds.IdentityGroupedByRiskCategorySummary.categories.select(
                                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategory(ds),
                                    ds.IdentityGroupedByRiskCategory.factors.select(
                                        *gql_snippets.list_trivial_fields_IdentityGroupedByRiskFactor(ds),
                                    )
                                ),
                            ),
                            ds.ProviderIdentitiesSummary.groupedBySignificance.select(
                                *gql_snippets.list_trivial_fields_ProviderIdentitiesGroupedBySignificance(ds),
                            ),
                            ds.ProviderIdentitiesSummary.accessKeysSummary.select(
                                ds.AccessKeysSummary.rotationPastDueCount(),
                                ds.AccessKeysSummary.accessKeysCount(),
                                ds.AccessKeysSummary.accessKeyInactive_365DaysPlus(),
                                ds.AccessKeysSummary.accessKeyInactive_180_365Days(),
                                ds.AccessKeysSummary.accessKeyInactive_90_180Days(),
                                ds.AccessKeysSummary.accessKeyInactive_30_90Days(),
                            ),
                            ds.ProviderIdentitiesSummary.groupedByHrType.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByHrType(ds),
                            ),
                        ),
                        ds.Provider.providerServiceIdentitiesSummary.select(
                            ds.ProviderServiceIdentitiesSummary.groupedByRiskLevel.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByRiskLevel(ds),
                            ),
                            ds.ProviderServiceIdentitiesSummary.groupedByRiskCategory.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds),
                                ds.IdentityGroupedByRiskCategorySummary.categories.select(
                                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategory(ds),
                                    ds.IdentityGroupedByRiskCategory.factors.select(
                                        *gql_snippets.list_trivial_fields_IdentityGroupedByRiskFactor(ds),
                                    )
                                ),
                            ),
                            ds.ProviderServiceIdentitiesSummary.groupedBySignificance.select(
                                *gql_snippets.list_trivial_fields_ProviderServiceIdentitiesGroupedBySignificance(ds),
                            ),
                            ds.ProviderServiceIdentitiesSummary.accessKeysSummary.select(
                                ds.AccessKeysSummary.rotationPastDueCount(),
                                ds.AccessKeysSummary.accessKeysCount(),
                                ds.AccessKeysSummary.accessKeyInactive_365DaysPlus(),
                                ds.AccessKeysSummary.accessKeyInactive_180_365Days(),
                                ds.AccessKeysSummary.accessKeyInactive_90_180Days(),
                                ds.AccessKeysSummary.accessKeyInactive_30_90Days(),
                            ),
                            ds.ProviderServiceIdentitiesSummary.groupedByType.select(
                                *gql_snippets.list_trivial_fields_ServiceIdentitiesGroupedByType(ds),
                            ),
                        ),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]
        #logger.info("response data %s", data)
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        providerNodes = response["data"]['Providers']['edges']
        providers = [node['node'] for node in providerNodes]
        logger.debug("num providers returned %s", len(providers))
        return providers

    def cloud_provider_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        updated_filters = filters if filters else {}
        updated_filters['category'] = {'in': ['CLOUD']}
        partial_fn_itr = functools.partial(
            self.as_cloud_provider_base_fn, updated_filters)
        for provider in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield provider

    def provider_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_cloud_provider_base_fn, filters)
        for provider in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield provider

    def as_app_provider_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching providers filters %s page_size %s skip %s",
                    filters, page_size, skip)
        updated_filters = {
            "category": {"equals": "APPLICATION"},
            #"type": {"equals": "PROVIDER_TYPE_IDP_APPLICATION"},
        }
        if filters:
            updated_filters.update(filters)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Providers(
                filters=updated_filters,
                pageArgs={"pageSize": page_size, "skip": skip}
            ).select(
                ds.ProvidersConnection.edges.select(
                    ds.ProviderEdge.node.select(
                        *gql_snippets.list_trivial_fields_Provider(ds),  # Existing provider fields
                        ds.Provider.idpApplicationData.select(
                            *gql_snippets.list_trivial_fields_IdpApplicationData(ds),
                            # ds.IdpApplicationData.idpProvider.select(
                            #     *gql_snippets.list_trivial_fields_Provider(ds),
                            # ),
                            ds.IdpApplicationData.appOktaData.select(
                                *gql_snippets.list_trivial_fields_AppOktaData(ds),
                                ds.AppOktaData.logo.select(
                                    *gql_snippets.list_trivial_fields_LogoData(ds),
                                )
                            ),
                        ),
                        ds.Provider.providerIdentitiesSummary.select(
                            ds.ProviderIdentitiesSummary.groupedByState.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByState(ds),
                            ),
                        ),
                        ds.Provider.providerMembersMetadata.select(
                            *gql_snippets.list_trivial_fields_ProviderMembersMetadata(ds),
                        ),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]
        #logger.debug("response data %s", data)
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        providerNodes = response["data"]['Providers']['edges']
        providers = [node['node'] for node in providerNodes]
        logger.debug("num providers returned %s", len(providers))
        return providers

    def as_provider_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching providers filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Providers(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip}
            ).select(
                ds.ProvidersConnection.edges.select(
                    ds.ProviderEdge.node.select(
                        *gql_snippets.list_trivial_fields_Provider(ds),  # Existing provider fields
                        ds.Provider.providerIdentitiesSummary.select(
                            ds.ProviderIdentitiesSummary.groupedByState.select(
                                *gql_snippets.list_trivial_fields_IdentityGroupedByState(ds),
                            ),
                        ),
                        ds.Provider.providerMembersMetadata.select(
                            *gql_snippets.list_trivial_fields_ProviderMembersMetadata(ds),
                        ),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]
        #logger.debug("response data %s", data)
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        provider_nodes = response["data"]['Providers']['edges']
        providers = [node['node'] for node in provider_nodes]
        logger.debug("num providers returned %s", len(providers))
        return providers

    def as_provider_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_base_fn, filters)
        for provider in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield provider

    def as_provider_features(self, provider_id: str) -> dict:
        """
        Get the features for a provider
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id,
            ).select(
                ds.Provider.features.select(
                    *gql_snippets.list_trivial_fields_ProviderFeatures(ds),
                    ds.ProviderFeatures.supportedScopeTypes.select(
                        *gql_snippets.list_trivial_fields_ScopeFeatures(ds),
                    ),
                    ds.ProviderFeatures.objMapping.select(
                        *gql_snippets.list_trivial_fields_ProviderObjMapping(ds),
                    ),
                    ds.ProviderFeatures.accessManagementCapabilities.select(
                        *gql_snippets.list_trivial_fields_AccessManagementCapabilities(ds),
                        ds.AccessManagementCapabilities.supportedProvisioningPolicies.select(
                            *gql_snippets.list_trivial_fields_AccessRequestProvisioningPolicySupportData(ds),
                            ds.AccessRequestProvisioningPolicySupportData.groupProvisioningPolicy.select(
                                *gql_snippets.list_trivial_fields_AccessRequestGroupProvisioningPolicyData(ds),
                            ),
                        )
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        return response["data"]['Provider']['features']

    def app_provider_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_app_provider_base_fn, filters)
        for provider in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield provider

    def as_provider_access_requests_base_fn(self, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching access requests provider %s page_size %s skip %s",
                    provider_id, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Provider(
                id=provider_id,
            ).select(
                ds.Provider.name(),
                ds.Provider.id(),
                ds.Provider.accessRequests(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.IdentityAccessRequestDataConnection.edges.select(
                        ds.IdentityAccessRequestDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_IdentityAccessRequestData(ds),
                            ds.IdentityAccessRequestData.requester.select(
                                *gql_snippets.list_trivial_fields_IdentityAccessRequestRequesterData(ds),
                            ),
                            ds.IdentityAccessRequestData.requestScope.select(
                                *gql_snippets.list_trivial_fields_AccessRequestScope(ds),
                            ),
                            ds.IdentityAccessRequestData.requesterUser.select(
                                *gql_snippets.list_trivial_fields_IdentityAccessRequestRequesterUserData(ds),
                            ),
                            ds.IdentityAccessRequestData.createdBy.select(
                                *gql_snippets.list_trivial_fields_IdentityAccessRequestRequesterData(ds),
                            ),
                            ds.IdentityAccessRequestData.status.select(
                                *gql_snippets.list_trivial_fields_JitPolicyTransactionStatus(ds),
                            ),
                            ds.IdentityAccessRequestData.requestAnalysis.select(
                                *gql_snippets.list_trivial_fields_JitPolicyRequestAnalysis(ds),
                                ds.JitPolicyRequestAnalysis.checks.select(
                                    *gql_snippets.list_trivial_fields_JitPolicyRequestAnalysisCheck(ds),
                                ),
                            ),
                            ds.IdentityAccessRequestData.sessionAnalysis.select(
                                *gql_snippets.list_trivial_fields_JitSessionAnalysis(ds),
                            ),
                            ds.IdentityAccessRequestData.provisioningDetails.select(
                                *gql_snippets.list_trivial_fields_AccessRequestProvisioningDetails(ds),
                                ds.AccessRequestProvisioningDetails.provisioningGroup.select(
                                    *gql_snippets.list_trivial_fields_AccessRequestProvisioningGroup(ds),
                                ),
                                ds.AccessRequestProvisioningDetails.provisioningConditions.select(
                                    *gql_snippets.list_trivial_fields_PolicyProvisioningConditionsData(ds),
                                    ds.PolicyProvisioningConditionsData.azureConditions.select(
                                        *gql_snippets.list_trivial_fields_AzureConditions(ds),
                                    ),
                                ),
                            ),
                            ds.IdentityAccessRequestData.reviews.select(
                                *gql_snippets.list_trivial_fields_IdentityAccessRequestReviewData(ds),
                            ),
                            ds.IdentityAccessRequestData.accessGroupData.select(
                                ds.Group.id(),
                                ds.Group.name(),
                                ds.Group.type(),
                            ),
                            ds.IdentityAccessRequestData.accessRequestBundleData.select(
                                *gql_snippets.list_trivial_fields_AccessRequestBundleData(ds),
                            ),
                        ),
                    ),
                    ds.IdentityAccessRequestDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        requestNodes = response["data"]['Provider']['accessRequests']['edges']
        requests = [node['node'] for node in requestNodes]
        return requests

    def as_provider_access_requests_itr(self, provider_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_access_requests_base_fn, provider_id, filters)
        for request in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield request

    def as_campaigns_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching campaign filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Campaigns(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip},
            ).select(
                ds.CampaignsConnection.edges.select(
                    ds.CampaignEdge.node.select(
                        *gql_snippets.list_trivial_fields_Campaign(ds),  # Existing provider fields
                        ds.Campaign.campaignTemplate.select(
                            *gql_snippets.list_trivial_fields_CampaignTemplate(ds),
                        ),
                        ds.Campaign.status.select(
                            *gql_snippets.list_trivial_fields_CampaignTransactionStatus(ds),
                        ),
                        ds.Campaign.summary.select(
                            *gql_snippets.list_trivial_fields_CampaignSummary(ds),
                            ds.CampaignSummary.groupedReviewsByAiRecommendation.select(
                                *gql_snippets.list_trivial_fields_AccessReviewsGroupedByAiRecommendation(ds),
                            ),
                            ds.CampaignSummary.groupedReviewByStatus.select(
                                *gql_snippets.list_trivial_fields_AccessReviewsGroupedByStatus(ds),
                            ),
                            ds.CampaignSummary.groupedReviewByStatusNRecommendation.select(
                                *gql_snippets.list_trivial_fields_AccessReviewsGroupedByStatusAndAiRecommendation(ds),
                            ),
                            ds.CampaignSummary.groupedReviewsByScope.select(
                                *gql_snippets.list_trivial_fields_AccessReviewsGroupedByScope(ds),
                            ),
                            ds.CampaignSummary.groupedReviewsByRevocationStatus.select(
                                *gql_snippets.list_trivial_fields_AccessReviewsGroupedByRevocationStatus(ds),
                            )
                        )
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]['Campaigns']['edges']
        campaigns = [node['node'] for node in nodes]
        logger.debug("num campaigns returned %s", len(campaigns))
        return campaigns

    def as_campaigns_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_campaigns_base_fn, filters)
        for campaign in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield campaign

    def as_campaign_templates_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching campaign filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.CampaignTemplates(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip},
            ).select(
                ds.CampaignTemplatesConnection.edges.select(
                    ds.CampaignTemplateEdge.node.select(
                        *gql_snippets.list_trivial_fields_CampaignTemplate(ds),
                        ds.CampaignTemplate.owners(
                            pageArgs={"pageSize": 100},
                        ).select(
                            # add edges for the owers connection using IdentitiesConnection
                            ds.IdentitiesConnection.edges.select(
                                ds.IdentityEdge.node.select(
                                    *gql_snippets.list_trivial_fields_Identity(ds),
                                )
                            )
                        )  # Existing provider fields
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]['CampaignTemplates']['edges']
        campaignsTemplates = [node['node'] for node in nodes]
        logger.debug("num campaigns templates returned %s", len(campaignsTemplates))
        return campaignsTemplates

    def as_campaign_templates_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_campaign_templates_base_fn, filters)
        for campaign in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield campaign


    def as_campaign_reviewers_base_fn(
            self, campaign_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching campaign reviewers with filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Campaign(
                id=campaign_id
            ).select(
                *gql_snippets.list_trivial_fields_Campaign(ds),  # Existing provider fields
                ds.Campaign.status.select(
                    *gql_snippets.list_trivial_fields_CampaignTransactionStatus(ds),
                ),
                ds.Campaign.reviewers(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.CampaignReviewersConnection.edges.select(
                        ds.CampaignReviewerEdge.node.select(
                            *gql_snippets.list_trivial_fields_Identity(ds),
                        ),
                        ds.CampaignReviewerEdge.reviewerCampaignData.select(
                            *gql_snippets.list_trivial_fields_AccessReviewerCampaignData(ds),
                            ds.AccessReviewerCampaignData.status.select(
                                *gql_snippets.list_trivial_fields_CampaignSnapshotReviewReviewerStatus(ds),
                            ),
                            ds.AccessReviewerCampaignData.assignedReviewer.select(
                                *gql_snippets.list_trivial_fields_Identity(ds),
                            ),
                            # ds.AccessReviewerCampaignData.originalReviewer.select(
                            #     *gql_snippets.list_trivial_fields_Identity(ds),
                            # ),
                            ds.AccessReviewerCampaignData.reviewerSummary.select(
                                *gql_snippets.list_trivial_fields_AccessReviewerCampaignSummary(ds),
                                ds.AccessReviewerCampaignSummary.reviewsGroupedByStatus.select(
                                    *gql_snippets.list_trivial_fields_AccessReviewsGroupedByStatus(ds),
                                ),
                                ds.AccessReviewerCampaignSummary.reviewsGroupedByStatusNRecommendation.select(
                                    *gql_snippets.list_trivial_fields_AccessReviewsGroupedByStatusAndAiRecommendation(ds),
                                ),
                            ),
                            ds.AccessReviewerCampaignData.levelledReviewerDetails.select(
                                *gql_snippets.list_trivial_fields_CampaignSnapshotLevelledReviewerDetails(ds),
                                ds.CampaignSnapshotLevelledReviewerDetails.levelledReviewers.select(
                                    *gql_snippets.list_trivial_fields_CampaignSnapshotLevelledReviewer(ds),
                                    ds.CampaignSnapshotLevelledReviewer.signoffDetails.select(
                                        *gql_snippets.list_trivial_fields_CampaignSnapshotReviewReviewerStatus(ds),
                                    ),
                                ),
                            ),
                        ),
                    ),
                    ds.CampaignReviewersConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )

            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]
        reviewers = nodes['Campaign']['reviewers']['edges']
        logger.debug("num reviewers returned %s", len(reviewers))
        return reviewers

    def as_campaign_reviewers_itr(self, campaign_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_campaign_reviewers_base_fn, campaign_id, filters)
        for reviewer in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield reviewer

    def as_campaign_access_reviews_base_fn(
            self, campaign_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching campaign reviewers with filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)
        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)
        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)
        scope_population_fragment = DSLInlineFragment()
        scope_population_fragment.on(ds.PopulationScopeData)
        scope_group_fragment = DSLInlineFragment()
        scope_group_fragment.on(ds.GroupScopeData)
        query = dsl_gql(DSLQuery(
            ds.Query.Campaign(
                id=campaign_id
            ).select(
                *gql_snippets.list_trivial_fields_Campaign(ds),  # Existing provider fields
                ds.Campaign.status.select(
                    *gql_snippets.list_trivial_fields_CampaignTransactionStatus(ds),
                ),
                ds.Campaign.accessReviews(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters).select(
                    ds.AccessReviewsConnection.edges.select(
                        ds.AccessReviewEdge.node.select(
                            *gql_snippets.list_trivial_fields_AccessReview(ds),
                            ds.AccessReview.accessAnalysis.select(
                                *gql_snippets.list_trivial_fields_AccessReviewAiAnalysis(ds),
                            ),
                            ds.AccessReview.accessData.select(
                                *gql_snippets.list_trivial_fields_AccessAssignmentData(ds),
                                ds.AccessAssignmentData.scope.select(
                                    scope_rg_fragment.select(
                                        ds.ResourceGroupScopeData.name(),
                                        ds.ResourceGroupScopeData.id(),
                                        ds.ResourceGroupScopeData.isInherited(),
                                        DSLMetaField("__typename")
                                    ),
                                    scope_account_fragment.select(
                                        ds.AccountScopeData.name(),
                                        ds.AccountScopeData.id(),
                                        ds.AccountScopeData.isInherited(),
                                        DSLMetaField("__typename")
                                    ),
                                    scope_folder_fragment.select(
                                        ds.FolderScopeData.name(),
                                        ds.FolderScopeData.id(),
                                        ds.FolderScopeData.isInherited(),
                                        DSLMetaField("__typename")
                                    ),
                                    scope_population_fragment.select(
                                        ds.PopulationScopeData.name(),
                                        ds.PopulationScopeData.id(),
                                        ds.PopulationScopeData.isInherited(),
                                        DSLMetaField("__typename")
                                    ),
                                    # USER_GROUP_ASSIGNMENT reviews are scoped to the group
                                    scope_group_fragment.select(
                                        ds.GroupScopeData.name(),
                                        ds.GroupScopeData.id(),
                                        ds.GroupScopeData.isInherited(),
                                        DSLMetaField("__typename")
                                    )
                                ),
                                ds.AccessAssignmentData.account.select(
                                    *gql_snippets.list_trivial_fields_Account(ds),
                                    ds.Account.tags,
                                ),
                                ds.AccessAssignmentData.provider.select(
                                    *gql_snippets.list_trivial_fields_Provider(ds),
                                ),
                            ),
                            ds.AccessReview.reviewStatus.select(
                                *gql_snippets.list_trivial_fields_AccessReviewReviewStatus(ds),
                            ),
                            ds.AccessReview.revocationStatus.select(
                                *gql_snippets.list_trivial_fields_RevocationStatus(ds),
                            ),
                            ds.AccessReview.levelledReviewerDetails.select(
                                *gql_snippets.list_trivial_fields_AccessReviewLevelledReviewerDetails(ds),
                                ds.AccessReviewLevelledReviewerDetails.levelledReviewers.select(
                                    *gql_snippets.list_trivial_fields_AccessReviewLevelledReviewerDetail(ds),
                                    ds.AccessReviewLevelledReviewerDetail.reviewStatus.select(
                                        *gql_snippets.list_trivial_fields_AccessReviewReviewStatus(ds),
                                    ),
                                ),
                            ),
                            ds.AccessReview.reviewTrail.select(
                                *gql_snippets.list_trivial_fields_CampaignSnapshotReviewAction(ds),
                            ),
                            # ds.AccessReview.originalReviewer.select(
                            #     *gql_snippets.list_trivial_fields_Identity(ds),
                            # ),
                            # ds.AccessReview.assignedReviewer.select(
                            #     *gql_snippets.list_trivial_fields_Identity(ds),
                            # ),
                        ),
                    ),
                    ds.AccessReviewsConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )

            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]
        reviews = nodes['Campaign']['accessReviews']['edges']
        reviews = [node['node'] for node in reviews]
        logger.debug("campaign id %s num reviews returned %s", campaign_id, len(reviews))
        return reviews

    def as_campaign_access_reviews_itr(self, campaign_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_campaign_access_reviews_base_fn, campaign_id, filters)
        for review in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield review

    def as_access_reviewer_reviews_base_fn(
            self, identity_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching campaign reviewers with filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.accessReviewsData.select(
                    *gql_snippets.list_trivial_fields_AccessReviewerData(ds),
                    ds.AccessReviewerData.accessReviews(
                        pageArgs={"pageSize": page_size, "skip": skip},
                        filters=filters).select(
                    ).select(
                        ds.AccessReviewsConnection.edges.select(
                            ds.AccessReviewEdge.node.select(
                                *gql_snippets.list_trivial_fields_AccessReview(ds),
                                ds.AccessReview.accessAnalysis.select(
                                    *gql_snippets.list_trivial_fields_AccessReviewAiAnalysis(ds),
                                ),
                                ds.AccessReview.accessData.select(
                                    *gql_snippets.list_trivial_fields_AccessAssignmentData(ds),
                                    ds.AccessAssignmentData.assetData.select(
                                        ds.UarAssetData.assetId(),
                                        ds.UarAssetData.assetName(),
                                        ds.UarAssetData.assetType(),
                                        ds.UarAssetData.hasOwner(),
                                        ds.UarAssetData.noOwner(),
                                        ds.UarAssetData.suggestedOwner(),
                                        ds.UarAssetData.inventoryDiscovered(),
                                        ds.UarAssetData.andromedaConfigured(),
                                    ),
                                ),
                                ds.AccessReview.reviewStatus.select(
                                    *gql_snippets.list_trivial_fields_AccessReviewReviewStatus(ds),
                                ),
                                ds.AccessReview.revocationStatus.select(
                                    *gql_snippets.list_trivial_fields_RevocationStatus(ds),
                                ),
                            ),
                        ),
                        ds.AccessReviewsConnection.pageInfo.select(
                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                        )
                    ),

                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        reviews = response['data']['Identity']['accessReviewsData']['accessReviews']['edges']
        reviews = [node['node'] for node in reviews]
        logger.debug("num reviewers returned %s", len(reviews))
        return reviews

    def as_access_reviewer_reviews_itr(self, identity_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_access_reviewer_reviews_base_fn, identity_id, filters)
        for review in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield review

    def as_scoped_reviewer_campaign_access_reviews_base_fn(
            self, campaign_id: str, reviewer_details_id: str, scope_type: str,
            provider_id_filter: dict, search: str,
            page_size: int, skip: int) -> Generator[list, None, None]:
        """
        Fetch access reviews grouped by scope for a reviewer in a campaign.

        Args:
            campaign_id: The campaign ID
            reviewer_details_id: The reviewer campaign data ID (AccessReviewerCampaignData.id)
            scope_type: The scope type to group by (ACCOUNT, RESOURCE_GROUP, FOLDER, etc.)
            provider_id_filter: Optional filter for provider ID
            search: Optional search string for scope name
            page_size: Number of items per page
            skip: Number of items to skip

        Returns:
            List of scoped access review groups
        """
        logger.debug("Fetching scoped access reviews for campaign %s reviewer %s scope_type %s page_size %s skip %s",
                    campaign_id, reviewer_details_id, scope_type, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)

        # Create scope union fragments
        scope_resource_fragment = DSLInlineFragment()
        scope_resource_fragment.on(ds.ResourceScopeData)
        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)
        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)
        scope_group_fragment = DSLInlineFragment()
        scope_group_fragment.on(ds.GroupScopeData)
        scope_provider_fragment = DSLInlineFragment()
        scope_provider_fragment.on(ds.ProviderScopeData)
        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)
        scope_population_fragment = DSLInlineFragment()
        scope_population_fragment.on(ds.PopulationScopeData)

        # Build filters for the grouped reviews
        grouped_filters = {}
        if search:
            grouped_filters['scopeName'] = {'icontains': search}
        if provider_id_filter:
            grouped_filters['providerId'] = provider_id_filter

        # Filter for the specific reviewer
        reviewer_filter = {"id": {"equals": reviewer_details_id}}

        query = dsl_gql(DSLQuery(
            ds.Query.Campaign(
                id=campaign_id
            ).select(
                ds.Campaign.reviewers(
                    pageArgs={"pageSize": 1},
                    filters=reviewer_filter
                ).select(
                    ds.CampaignReviewersConnection.edges.select(
                        ds.CampaignReviewerEdge.reviewerCampaignData.select(
                            *gql_snippets.list_trivial_fields_AccessReviewerCampaignData(ds),
                            ds.AccessReviewerCampaignData.assignedReviewer.select(
                                *gql_snippets.list_trivial_fields_Identity(ds),
                            ),
                            ds.AccessReviewerCampaignData.accessReviewsGrouped(
                                groupByScopeType=scope_type,
                                pageArgs={"pageSize": page_size, "skip": skip},
                                filters=grouped_filters if grouped_filters else None
                            ).select(
                                ds.AccessReviewsGroupedConnection.edges.select(
                                    ds.AccessReviewsGroupedEdge.node.select(
                                        *gql_snippets.list_trivial_fields_AccessReviewsGroupedNode(ds),
                                        ds.AccessReviewsGroupedNode.provider.select(
                                            *gql_snippets.list_trivial_fields_Provider(ds),
                                        ),
                                        ds.AccessReviewsGroupedNode.parentScope.select(
                                            scope_resource_fragment.select(
                                                ds.ResourceScopeData.id(),
                                                ds.ResourceScopeData.name(),
                                                ds.ResourceScopeData.type(),
                                                ds.ResourceScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_account_fragment.select(
                                                ds.AccountScopeData.id(),
                                                ds.AccountScopeData.name(),
                                                ds.AccountScopeData.type(),
                                                ds.AccountScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_folder_fragment.select(
                                                ds.FolderScopeData.id(),
                                                ds.FolderScopeData.name(),
                                                ds.FolderScopeData.type(),
                                                ds.FolderScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_group_fragment.select(
                                                ds.GroupScopeData.id(),
                                                ds.GroupScopeData.name(),
                                                ds.GroupScopeData.type(),
                                                ds.GroupScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_provider_fragment.select(
                                                ds.ProviderScopeData.id(),
                                                ds.ProviderScopeData.name(),
                                                ds.ProviderScopeData.type(),
                                                ds.ProviderScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_rg_fragment.select(
                                                ds.ResourceGroupScopeData.id(),
                                                ds.ResourceGroupScopeData.name(),
                                                ds.ResourceGroupScopeData.type(),
                                                ds.ResourceGroupScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                            scope_population_fragment.select(
                                                ds.PopulationScopeData.id(),
                                                ds.PopulationScopeData.name(),
                                                ds.PopulationScopeData.type(),
                                                ds.PopulationScopeData.isInherited(),
                                                DSLMetaField("__typename")
                                            ),
                                        ),
                                        ds.AccessReviewsGroupedNode.accessReviews.select(
                                            ds.AccessReviewsConnection.pageInfo.select(
                                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                                            ),
                                        ),
                                    ),
                                ),
                                ds.AccessReviewsGroupedConnection.pageInfo.select(
                                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                                ),
                            ),
                        ),
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        reviewers = response['data']['Campaign']['reviewers']['edges']
        if not reviewers:
            return []

        reviewer_campaign_data = reviewers[0]['reviewerCampaignData']
        scoped_reviews = reviewer_campaign_data['accessReviewsGrouped']['edges']
        scoped_reviews = [edge['node'] for edge in scoped_reviews]
        logger.debug("num scoped reviews returned %s", len(scoped_reviews))
        return scoped_reviews

    def as_scoped_reviewer_campaign_access_reviews_itr(
            self, campaign_id: str, reviewer_details_id: str, scope_type: str = "ACCOUNT",
            provider_id_filter: dict = None, search: str = None, page_size: int = None) -> Generator[dict, None, None]:
        """
        Iterate over access reviews grouped by scope for a reviewer in a campaign.

        Args:
            campaign_id: The campaign ID
            reviewer_details_id: The reviewer campaign data ID (AccessReviewerCampaignData.id)
            scope_type: The scope type to group by (ACCOUNT, RESOURCE_GROUP, FOLDER, etc.)
            provider_id_filter: Optional filter for provider ID (e.g., {"equals": "provider-id"})
            search: Optional search string for scope name
            page_size: Number of items per page

        Yields:
            dict: Scoped access review data including provider, scope, and review summary
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_scoped_reviewer_campaign_access_reviews_base_fn, campaign_id, reviewer_details_id,
            scope_type, provider_id_filter, search)
        for scoped_review in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield scoped_review

    def as_provider_access_keys_fn(
            self, provider_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching access keys filters %s page_size %s skip %s",
                    filters, page_size, skip)

        if provider_id:
            filters = filters if filters else {}
            filters['providerId'] = {'equals': provider_id}

        ds = DSLSchema(self.gql_client.schema)
        human_user_fragment = DSLInlineFragment()
        human_user_fragment.on(ds.IdentityOriginData)
        service_identity_fragment = DSLInlineFragment()
        service_identity_fragment.on(ds.ServiceIdentity)
        query = dsl_gql(DSLQuery(
            ds.Query.AccessKeys(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.ProviderAccessKeysConnection.edges.select(
                    ds.ProviderAccessKeyEdge.node.select(
                        *gql_snippets.list_trivial_fields_ProviderAccessKeyData(ds),  # Existing provider fields
                        ds.ProviderAccessKeyData.keyOpsInsight.select(
                            *gql_snippets.list_trivial_fields_KeyOpsInsightData(ds),
                        ),
                        ds.ProviderAccessKeyData.keyRiskData.select(
                            *gql_snippets.list_trivial_fields_KeyRiskData(ds),
                        ),
                        ds.ProviderAccessKeyData.user.select(
                            human_user_fragment.select(
                            *gql_snippets.list_trivial_fields_IdentityOriginData(ds),
                            ds.IdentityOriginData.identity.select(
                                    *gql_snippets.list_trivial_fields_Identity(ds),
                                ),
                            ),
                            service_identity_fragment.select(
                                ds.ServiceIdentity.username(),
                                ds.ServiceIdentity.id(),
                                ds.ServiceIdentity.serviceIdentityType(),
                                ds.ServiceIdentity.state().alias("serviceIdentityState"),
                                ds.ServiceIdentity.opsInsights.select(
                                    *gql_snippets.list_trivial_fields_ServiceIdentityOpsInsightData(ds),
                                ),
                                ds.ServiceIdentity.riskFactorsData.select(
                                    *gql_snippets.list_trivial_fields_ServiceIdentityRiskFactorData(ds),
                                ),
                            ),
                            DSLMetaField("__typename")
                        ),
                        ds.ProviderAccessKeyData.activities.select(
                            *gql_snippets.list_trivial_fields_ActivitiesConnection(ds),
                            ds.ActivitiesConnection.edges.select(
                                ds.ActivityEdge.node.select(
                                    *gql_snippets.list_trivial_fields_Activity(ds),
                                ),
                            ),
                            ds.ActivitiesConnection.pageInfo.select(
                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                            ),
                        ),
                    ),
                ),
                ds.ProviderAccessKeysConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        keys = [node['node'] for node in response["data"]['AccessKeys']['edges']]
        logger.debug("provider %s, num keys returned %s", provider_id, len(keys))
        return keys

    def as_access_keys_itr(
            self, provider_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_provider_access_keys_fn, provider_id, filters)
        for key in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield key

    def as_identity_active_assignments_base_fn(
            self, identity_id: str, provider_id: str, account_id: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        logger.debug("Fetching identity active assignments filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)
        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)
        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)
        scope_population_fragment = DSLInlineFragment()
        scope_population_fragment.on(ds.PopulationScopeData)

        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.id(),
                ds.Identity.name(),
                ds.Identity.providersData(
                    # IdentityProviderFilters exposes `id`, not `providerId` — same
                    # silently-ignored-key defect as in the User-scoped queries.
                    filters={'id': {'equals': provider_id}}
                ).select(
                    ds.IdentityProvidersDataConnection.edges.select(
                        ds.IdentityProviderDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_IdentityProviderData(ds),
                            ds.IdentityProviderData.accountsData(
                                filters={'id': {'equals': account_id}}
                            ).select(
                                ds.IdentityAccountsDataConnection.edges.select(
                                    ds.IdentityAccountDataEdge.node.select(
                                        *gql_snippets.list_trivial_fields_IdentityAccountData(ds),
                                        ds.IdentityAccountData.policiesData(
                                            pageArgs={"pageSize": page_size, "skip": skip},
                                            filters=filters
                                        ).select(
                                            ds.IdentityPoliciesDataConnection.edges.select(
                                                ds.IdentityPolicyDataEdge.node.select(
                                                    *gql_snippets.list_trivial_fields_IdentityPolicyData(ds),
                                                    ds.IdentityPolicyData.scope.select(
                                                        scope_rg_fragment.select(
                                                            ds.ResourceGroupScopeData.name(),
                                                            ds.ResourceGroupScopeData.id(),
                                                            ds.ResourceGroupScopeData.isInherited(),
                                                            DSLMetaField("__typename")
                                                        ),
                                                        scope_account_fragment.select(
                                                            ds.AccountScopeData.name(),
                                                            ds.AccountScopeData.id(),
                                                            ds.AccountScopeData.isInherited(),
                                                            DSLMetaField("__typename")
                                                        ),
                                                        scope_folder_fragment.select(
                                                            ds.FolderScopeData.name(),
                                                            ds.FolderScopeData.id(),
                                                            ds.FolderScopeData.isInherited(),
                                                            DSLMetaField("__typename")
                                                        ),
                                                        scope_population_fragment.select(
                                                            ds.PopulationScopeData.name(),
                                                            ds.PopulationScopeData.id(),
                                                            ds.PopulationScopeData.isInherited(),
                                                            DSLMetaField("__typename")
                                                        )
                                                    ),
                                                ),
                                            ),
                                            ds.IdentityPoliciesDataConnection.pageInfo.select(
                                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                                            ),
                                        ),
                                    ),
                                ),
                            )
                        ),
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        try:
            assignments = response["data"]['Identity']['providersData']['edges'][0]['node']['accountsData']['edges'][0]['node']['policiesData']['edges']
        except IndexError:
            # If there are no assignments, return an empty list
            assignments = []
        assignments = [node['node'] for node in assignments]
        logger.debug("num assignments returned provider %s account %s %s", provider_id, account_id, len(assignments))
        return assignments

    def as_identity_active_assignments_itr(
            self, identity_id: str, provider_id: str, account_id: str, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identity_active_assignments_base_fn, identity_id, provider_id, account_id, filters)
        for assignment in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield assignment

    # The union whose members carry a grant's scope, and the fields worth selecting from
    # each. Members are read from the live introspected schema rather than listed here —
    # see _scope_union_member_names.
    _SCOPE_UNION_NAME = "ScopeUnion"
    _SCOPE_FIELDS = ("id", "name", "type", "isInherited")

    # Fallback for when the union is absent from the schema (an older server, or a
    # hand-built client schema in tests). Kept in sync with the server's union by hand;
    # the schema-derived path above is what normally runs.
    _SCOPE_UNION_TYPES = (
        "AccountScopeData", "AgentConnectionScopeData", "FolderScopeData",
        "GroupScopeData", "IdpApplicationScopeData", "PopulationScopeData",
        "ProviderScopeData", "ResourceGroupScopeData", "ResourceScopeData",
    )

    def _scope_union_member_names(self) -> tuple:
        """Member type names of ScopeUnion, taken from the introspected schema.

        Hardcoding the list is how this drifted: it held six names copied from the UI's
        generated schema while the server's union had nine, so an assignment scoped to a
        Population, AgentConnection or IdpApplication matched no inline fragment and came
        back with no scope fields at all — indistinguishable from an unscoped grant. The
        client already holds the introspection result, so the server is the source of
        truth and a member added later is picked up with no code change.
        """
        try:
            union = self.gql_client.schema.type_map.get(self._SCOPE_UNION_NAME)
            names = tuple(member.name for member in union.types)
        except (AttributeError, TypeError):
            names = ()
        if not names:
            logger.debug("%s not found in the schema; falling back to the static member list",
                         self._SCOPE_UNION_NAME)
            return self._SCOPE_UNION_TYPES
        return names

    def _scope_selection(self, ds: DSLSchema) -> list:
        """Inline fragments selecting id/name/type for every ScopeUnion member.

        Scope is what distinguishes two assignments that are otherwise identical: the
        same role, granted by the same policy, can be held on a single resource and on
        the whole resource group above it. Without it those rows are indistinguishable,
        and collapsing them loses the broader — riskier — grant.

        Only the fields a member actually declares are selected, so a future union member
        that omits one of them cannot turn this into an invalid query.
        """
        schema_types = getattr(self.gql_client.schema, "type_map", {}) or {}
        fragments = []
        for type_name in self._scope_union_member_names():
            try:
                scope_type = getattr(ds, type_name)
            except AttributeError:
                logger.debug("scope type %s is not in the DSL schema; skipping", type_name)
                continue
            declared = getattr(schema_types.get(type_name), "fields", None)
            fields = [getattr(scope_type, f) for f in self._SCOPE_FIELDS
                      if declared is None or f in declared]
            if not fields:
                continue
            fragment = DSLInlineFragment()
            fragment.on(scope_type)
            fragment.select(*fields)
            fragments.append(fragment)
        return fragments

    @staticmethod
    def _flatten_user_provider_assignments(user_edges: list) -> list:
        """Flatten Users -> userProviderData -> userResolvedAssignments into a flat list.

        Every level is iterated. A person's access lives on their per-provider accounts,
        so a Users query can legitimately match several incarnations, and one incarnation
        can carry several providers. Reading edges[0] at either level silently drops the
        rest, which reads downstream as "no such access" rather than as a truncation.

        Each assignment is tagged with the provider it came from — id, name and type
        (setdefault, so a value already on the assignment wins).
        """
        assignments = []
        for user_edge in user_edges or []:
            provider_data = (user_edge.get('node') or {}).get('userProviderData') or {}
            for provider_edge in provider_data.get('edges') or []:
                provider = provider_edge.get('node') or {}
                resolved = ((provider_edge.get('userProviderData') or {})
                            .get('userResolvedAssignments') or {})
                for assignment_edge in resolved.get('edges') or []:
                    assignment = assignment_edge.get('node')
                    if not assignment:
                        continue
                    if provider.get('id'):
                        assignment.setdefault('providerId', provider['id'])
                    if provider.get('name'):
                        assignment.setdefault('providerName', provider['name'])
                    if provider.get('type'):
                        assignment.setdefault('providerType', provider['type'])
                    scope = assignment.pop('scope', None) or {}
                    # Flattened rather than nested: consumers render these as columns,
                    # and a nested object costs tokens in the agent's tool responses.
                    if scope.get('name'):
                        assignment['scopeName'] = scope['name']
                    if scope.get('type'):
                        assignment['scopeType'] = scope['type']
                    if scope.get('isInherited') is not None:
                        assignment['scopeIsInherited'] = scope['isInherited']
                    assignments.append(assignment)
        return assignments

    def as_user_provider_resolved_assignments_base_fn(
            self, user_id: str, provider_id: str, assignment_filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        """
        Fetch the resolved assignments for a user in a provider
        """
        logger.debug("Fetching identity active assignments filters %s page_size %s skip %s",
                    assignment_filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        user_filters = {}
        if user_id:
            user_filters['id'] = {'equals': user_id}

        query = dsl_gql(DSLQuery(
            ds.Query.Users(
                filters=user_filters
            ).select(
                ds.UserConnection.edges.select(
                    ds.UserEdge.node.select(
                        *self._trivial(ds, gql_snippets.list_trivial_fields_User),
                        ds.User.userData.select(
                            *self._trivial(ds, gql_snippets.list_trivial_fields_IdentityOriginData),
                        ),
                        ds.User.userProviderData(
                            # UserProviderDataFilters exposes `id`, not `providerId`.
                            # The server ignores an unknown filter key rather than
                            # rejecting it, so the old key silently filtered nothing and
                            # this returned assignments from whatever providers the user
                            # had — a wrong-provider answer that looked like a right one.
                            pageArgs={"pageSize": NESTED_PAGE_SIZE},
                            filters={'id': {'equals': provider_id}}
                        ).select(
                            ds.UserProviderDataConnection.edges.select(
                                ds.UserProviderDataEdge.node.select(
                                    *self._trivial(ds, gql_snippets.list_trivial_fields_Provider),
                                ),
                                ds.UserProviderDataEdge.userProviderData.select(
                                    *self._trivial(ds, gql_snippets.list_trivial_fields_UserProviderData),
                                    ds.UserProviderData.userResolvedAssignments(
                                        pageArgs={"pageSize": page_size, "skip": skip},
                                        filters=assignment_filters
                                    ).select(
                                        ds.AccountPolicyUserResolvedAssignmentsConnection.edges.select(
                                            ds.AccountPolicyUserResolvedAssignmentEdge.node.select(
                                                *self._trivial(ds, gql_snippets.list_trivial_fields_AccountPolicyUserResolvedAssignment),
                                                ds.AccountPolicyUserResolvedAssignment.scope.select(
                                                    *self._scope_selection(ds),
                                                ),
                                            ),
                                        ),
                                    )
                                )
                            ),
                            ds.UserProviderDataConnection.pageInfo.select(
                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                            ),
                        )
                    ),
                ),
                ds.UserConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        user_edges = ((response.get("data") or {}).get('Users') or {}).get('edges') or []
        assignments = self._flatten_user_provider_assignments(user_edges)
        logger.debug("num assignments returned user %s provider %s num %s",
                     user_id, provider_id, len(assignments))
        return assignments

    def as_user_provider_resolved_assignments_itr(
            self, user_id: str, provider_id: str, assignment_filters: dict = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """
        Iterate over the resolved assignments for a user in a provider
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_user_provider_resolved_assignments_base_fn,
            user_id, provider_id, assignment_filters)
        for assignment in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield assignment

    def as_identity_resolved_assignments_base_fn(
            self, identity_id: str, assignment_filters: dict,
            page_size: int, skip: int) -> list:
        """
        Fetch one page of the User edges for an identity, with every provider and every
        resolved assignment under each of them. Returns the raw User edges so the caller
        pages on the Users dimension (one edge per incarnation); the nested provider and
        assignment connections are fetched whole.
        """
        logger.debug("Fetching identity resolved assignments identity %s filters %s page_size %s skip %s",
                     identity_id, assignment_filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Users(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters={'identityId': {'equals': identity_id}},
            ).select(
                ds.UserConnection.edges.select(
                    ds.UserEdge.node.select(
                        *self._trivial(ds, gql_snippets.list_trivial_fields_User),
                        ds.User.userData.select(
                            *self._trivial(ds, gql_snippets.list_trivial_fields_IdentityOriginData),
                        ),
                        ds.User.userProviderData(
                            pageArgs={"pageSize": NESTED_PAGE_SIZE},
                        ).select(
                            ds.UserProviderDataConnection.edges.select(
                                ds.UserProviderDataEdge.node.select(
                                    *self._trivial(ds, gql_snippets.list_trivial_fields_Provider),
                                ),
                                ds.UserProviderDataEdge.userProviderData.select(
                                    *self._trivial(ds, gql_snippets.list_trivial_fields_UserProviderData),
                                    ds.UserProviderData.userResolvedAssignments(
                                        pageArgs={"pageSize": NESTED_PAGE_SIZE},
                                        filters=assignment_filters,
                                    ).select(
                                        ds.AccountPolicyUserResolvedAssignmentsConnection.edges.select(
                                            ds.AccountPolicyUserResolvedAssignmentEdge.node.select(
                                                *self._trivial(ds, gql_snippets.list_trivial_fields_AccountPolicyUserResolvedAssignment),
                                                ds.AccountPolicyUserResolvedAssignment.scope.select(
                                                    *self._scope_selection(ds),
                                                ),
                                            ),
                                        ),
                                    )
                                )
                            ),
                            ds.UserProviderDataConnection.pageInfo.select(
                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                            ),
                        )
                    ),
                ),
                ds.UserConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        user_edges = ((response.get("data") or {}).get('Users') or {}).get('edges') or []
        self._warn_on_nested_page_cap(identity_id, user_edges)
        return user_edges

    @staticmethod
    def _warn_on_nested_page_cap(identity_id: str, user_edges: list) -> None:
        """The nested connections are fetched in one page — say so if one filled up,
        so a truncated answer is never mistaken for a complete one."""
        for user_edge in user_edges or []:
            provider_edges = (((user_edge.get('node') or {}).get('userProviderData') or {})
                              .get('edges') or [])
            if len(provider_edges) >= NESTED_PAGE_SIZE:
                logger.warning("identity %s has >= %d providers on one incarnation —"
                               " provider list may be truncated", identity_id, NESTED_PAGE_SIZE)
            for provider_edge in provider_edges:
                resolved = ((provider_edge.get('userProviderData') or {})
                            .get('userResolvedAssignments') or {})
                if len(resolved.get('edges') or []) >= NESTED_PAGE_SIZE:
                    logger.warning("identity %s has >= %d assignments in provider %s —"
                                   " assignment list may be truncated", identity_id,
                                   NESTED_PAGE_SIZE, (provider_edge.get('node') or {}).get('name'))

    def as_identity_resolved_assignments_itr(
            self, identity_id: str, assignment_filters: dict = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """
        Iterate over every resolved assignment an identity has, across every provider
        account ("incarnation") bound to it — one query instead of one per provider.
        Each assignment carries providerId/providerName.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identity_resolved_assignments_base_fn, identity_id, assignment_filters)
        for user_edge in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            for assignment in self._flatten_user_provider_assignments([user_edge]):
                yield assignment

    def _assignment_count_provider_edges(self, ds, assignment_filters: dict | None,
                                         page_size: int, skip: int):
        """Users(filters) -> one page of userProviderData, each with only the assignment
        count. Shared by the identity-wide page and the per-user follow-up pages."""
        return ds.User.userProviderData(
            pageArgs={"pageSize": page_size, "skip": skip},
        ).select(
            ds.UserProviderDataConnection.edges.select(
                ds.UserProviderDataEdge.node.select(
                    ds.Provider.id, ds.Provider.name, ds.Provider.type,
                ),
                ds.UserProviderDataEdge.userProviderData.select(
                    ds.UserProviderData.userResolvedAssignments(
                        pageArgs={"pageSize": 1},
                        filters=assignment_filters,
                    ).select(
                        ds.AccountPolicyUserResolvedAssignmentsConnection.pageInfo.select(
                            ds.PageInfo.count,
                        ),
                    ),
                ),
            ),
            ds.UserProviderDataConnection.pageInfo.select(ds.PageInfo.count),
        )

    def identity_assignment_totals_base_fn(self, identity_id: str, assignment_filters: dict | None,
                                         page_size: int, skip: int) -> tuple:
        """One page of an identity's Users with their first NESTED_PAGE_SIZE providers'
        assignment counts. Returns (user edges, total Users)."""
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Users(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters={'identityId': {'equals': identity_id}},
            ).select(
                ds.UserConnection.edges.select(
                    ds.UserEdge.node.select(
                        ds.User.id,
                        self._assignment_count_provider_edges(
                            ds, assignment_filters, NESTED_PAGE_SIZE, 0),
                    ),
                ),
                ds.UserConnection.pageInfo.select(ds.PageInfo.count),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        users = (response.get("data") or {}).get("Users") or {}
        return users.get("edges") or [], (users.get("pageInfo") or {}).get("count")

    def user_provider_assignment_counts_base_fn(self, user_id: str, assignment_filters: dict | None,
                                        skip: int) -> list:
        """A user's provider edges from `skip` on — only for the rare user with more than
        NESTED_PAGE_SIZE providers, whose rows the assignment query cannot return."""
        ds = DSLSchema(self.gql_client.schema)
        edges: list = []
        while True:
            query = dsl_gql(DSLQuery(
                ds.Query.Users(filters={'id': {'equals': user_id}}).select(
                    ds.UserConnection.edges.select(
                        ds.UserEdge.node.select(
                            self._assignment_count_provider_edges(
                                ds, assignment_filters, NESTED_PAGE_SIZE, skip),
                        ),
                    ),
                )
            ))
            response = self.gql_client.execute(query, get_execution_result=True).formatted
            user_edges = ((response.get("data") or {}).get("Users") or {}).get("edges") or []
            page = [edge for user_edge in user_edges
                    for edge in (((user_edge.get("node") or {}).get("userProviderData") or {})
                                 .get("edges") or [])]
            edges.extend(page)
            if len(page) < NESTED_PAGE_SIZE:
                return edges
            skip += len(page)

    def fetch_identity_assignment_totals(self, identity_id: str,
                                         assignment_filters: dict | None = None) -> list:
        """Per-provider count of an identity's resolved assignments.

        Reads the same path as as_identity_resolved_assignments_base_fn (Users ->
        userProviderData -> userResolvedAssignments) with the same filters, so the totals
        describe the same rows. Every User page is read, as the row query does. A provider
        reached through several incarnations is summed. `truncated` is true when the row
        query cannot return all of that provider's rows: one incarnation holds more than
        NESTED_PAGE_SIZE assignments in it, or the provider sits past the first
        NESTED_PAGE_SIZE providers of an incarnation (the row query reads only those).
        """
        totals: dict = {}

        def add(provider_edge: dict, beyond_row_cap: bool) -> None:
            provider = provider_edge.get("node") or {}
            count = ((((provider_edge.get("userProviderData") or {})
                       .get("userResolvedAssignments") or {})
                      .get("pageInfo") or {}).get("count") or 0)
            entry = totals.setdefault(provider.get("id"), {
                "providerId": provider.get("id"),
                "providerName": provider.get("name"),
                "providerType": provider.get("type"),
                "total": 0,
                "truncated": False,
            })
            entry["total"] += count
            entry["truncated"] = (entry["truncated"] or beyond_row_cap
                                  or count > NESTED_PAGE_SIZE)

        # Direct calls to the public *_base_fn methods, not as_gql_generic_itr(partial): the
        # tool's RBAC attribution reads queries from public methods and the self.X_base_fn
        # calls in them, and a function passed by name would hide its query.
        user_edges: list = []
        skip = 0
        while True:
            page, total_users = self.identity_assignment_totals_base_fn(
                identity_id, assignment_filters, NESTED_PAGE_SIZE, skip)
            user_edges.extend(page)
            skip += len(page)
            if (len(page) < NESTED_PAGE_SIZE
                    or (total_users is not None and skip >= total_users)):
                break
        for user_edge in user_edges:
            node = user_edge.get("node") or {}
            connection = node.get("userProviderData") or {}
            provider_edges = connection.get("edges") or []
            for provider_edge in provider_edges:
                add(provider_edge, beyond_row_cap=False)
            provider_count = (connection.get("pageInfo") or {}).get("count") or 0
            if provider_count > len(provider_edges) and node.get("id"):
                for provider_edge in self.user_provider_assignment_counts_base_fn(
                        node["id"], assignment_filters, len(provider_edges)):
                    add(provider_edge, beyond_row_cap=True)
        return list(totals.values())

    def identity_indirect_counts_base_fn(self, identity_id: str, exclude_provider_types,
                                 page_size: int, skip: int) -> tuple:
        """One page of Identity.providersData with each provider's not-direct assignment
        count. Returns (edges, total providers)."""
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(id=identity_id).select(
                ds.Identity.providersData(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters={"type": {"notIn": list(exclude_provider_types)}},
                ).select(
                    ds.IdentityProvidersDataConnection.edges.select(
                        ds.IdentityProviderDataEdge.node.select(
                            ds.IdentityProviderData.providerId,
                            ds.IdentityProviderData.userResolvedAssignments(
                                pageArgs={"pageSize": 1},
                                filters={"significance": {"in": ["INDIRECT_ASSIGNMENT"]}},
                            ).select(
                                ds.AccountPolicyUserResolvedAssignmentsConnection.pageInfo.select(
                                    ds.PageInfo.count,
                                ),
                            ),
                        ),
                    ),
                    ds.IdentityProvidersDataConnection.pageInfo.select(ds.PageInfo.count),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        connection = (((response.get("data") or {}).get("Identity") or {})
                      .get("providersData") or {})
        return connection.get("edges") or [], (connection.get("pageInfo") or {}).get("count")

    def fetch_identity_indirect_assignment_counts(self, identity_id: str,
                                                  exclude_provider_types) -> dict:
        """Per-provider count of an identity's assignments held through a group (not direct).

        Uses significance INDIRECT_ASSIGNMENT, which only the Tachyon-backed providers
        populate. The unified providers (Entra, Okta, ...) are excluded in the request
        itself — on them the filter targets a column their query does not return.
        Every providersData page is read. Returns {providerId: count}.
        """
        counts: dict = {}
        skip = 0
        while True:
            # Direct call, see fetch_identity_assignment_totals.
            edges, total_providers = self.identity_indirect_counts_base_fn(
                identity_id, exclude_provider_types, NESTED_PAGE_SIZE, skip)
            for edge in edges:
                node = edge.get("node") or {}
                if node.get("providerId"):
                    counts[node["providerId"]] = (((node.get("userResolvedAssignments") or {})
                                                   .get("pageInfo") or {}).get("count") or 0)
            skip += len(edges)
            if (len(edges) < NESTED_PAGE_SIZE
                    or (total_providers is not None and skip >= total_providers)):
                return counts

    def fetch_identity_reviewer_campaigns(self, identity_id: str,
                                          page_size: int = UAR_IDENTITY_CAMPAIGNS_PAGE_SIZE) -> dict | None:
        """The campaigns an identity reviews, every reviewer status, with the identity's
        own reviewer status and review counts by decision. One page, no pagination.

        Returns the `Identity` object (None when no identity has that id). Raises on a
        GraphQL error, so a failed read is never mistaken for "no such identity".
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(id=identity_id).select(
                ds.Identity.accessReviewsData.select(
                    ds.AccessReviewerData.reviewerCampaigns(pageArgs={"pageSize": page_size}).select(
                        ds.AccessReviewerCampaignsConnection.pageInfo.select(ds.PageInfo.count),
                        ds.AccessReviewerCampaignsConnection.edges.select(
                            ds.AccessReviewerCampaignEdge.node.select(
                                ds.Campaign.id, ds.Campaign.name, ds.Campaign.targetCompletionTime,
                                ds.Campaign.status.select(ds.CampaignTransactionStatus.status),
                            ),
                            ds.AccessReviewerCampaignEdge.reviewerCampaignData.select(
                                ds.AccessReviewerCampaignData.status.select(
                                    ds.CampaignSnapshotReviewReviewerStatus.reviewerStatus,
                                ),
                                ds.AccessReviewerCampaignData.reviewerSummary.select(
                                    ds.AccessReviewerCampaignSummary.reviewsGroupedByStatus.select(
                                        ds.AccessReviewsGroupedByStatus.reviewStatus,
                                        ds.AccessReviewsGroupedByStatus.count,
                                    ),
                                ),
                            ),
                        ),
                    ),
                ),
            )
        ))
        return (self.gql_client.execute(query) or {}).get("Identity")

    def fetch_identity_owned_campaigns(self, identity_id: str,
                                       page_size: int = UAR_IDENTITY_CAMPAIGNS_PAGE_SIZE) -> dict | None:
        """The campaigns an identity owns. One page, no pagination.

        Returns the `Identity` object (None when no identity has that id). Raises on a
        GraphQL error, as fetch_identity_reviewer_campaigns does.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(id=identity_id).select(
                ds.Identity.campaignOwnersData.select(
                    ds.CampaignOwnersData.campaigns(pageArgs={"pageSize": page_size}).select(
                        ds.CampaignsConnection.pageInfo.select(ds.PageInfo.count),
                        ds.CampaignsConnection.edges.select(
                            ds.CampaignEdge.node.select(
                                ds.Campaign.id, ds.Campaign.name, ds.Campaign.targetCompletionTime,
                                ds.Campaign.status.select(ds.CampaignTransactionStatus.status),
                            ),
                        ),
                    ),
                ),
            )
        ))
        return (self.gql_client.execute(query) or {}).get("Identity")

    def as_user_providers_with_assignments_base_fn(
            self, user_id: str, username: str, filters: dict,
            page_size: int, skip: int) -> Generator[list, None, None]:
        """
        Fetch the resolved assignments for a user in a provider
        """
        logger.debug("Fetching identity active assignments filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        user_filters = {}
        assert user_id or username, "user_id or username is required"
        if user_id:
            user_filters['id'] = {'equals': user_id}
        if username:
            user_filters['username'] = {'equals': username}

        query = dsl_gql(DSLQuery(
            ds.Query.Users(
                filters=user_filters
            ).select(
                ds.UserConnection.edges.select(
                    ds.UserEdge.node.select(
                        *self._trivial(ds, gql_snippets.list_trivial_fields_User),
                        ds.User.userData.select(
                            *self._trivial(ds, gql_snippets.list_trivial_fields_IdentityOriginData),
                        ),
                        ds.User.userProviderData(
                            pageArgs={"pageSize": page_size, "skip": skip},
                            filters=filters,
                        ).select(
                            ds.UserProviderDataConnection.edges.select(
                                ds.UserProviderDataEdge.node.select(
                                    *self._trivial(ds, gql_snippets.list_trivial_fields_Provider)
                                ),
                                # Having an account in a provider is not the same as
                                # holding an assignment there. Without this count the
                                # caller gets every provider the person has an account
                                # in, and then burns a query per provider discovering
                                # that most of them are empty.
                                ds.UserProviderDataEdge.userProviderData.select(
                                    ds.UserProviderData.userResolvedAssignments(
                                        pageArgs={"pageSize": 1},
                                    ).select(
                                        ds.AccountPolicyUserResolvedAssignmentsConnection.pageInfo.select(
                                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                                        ),
                                    ),
                                ),
                            ),
                            ds.UserProviderDataConnection.pageInfo.select(
                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                            ),
                        )
                    ),
                ),
                ds.UserConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        user_edges = ((response.get("data") or {}).get('Users') or {}).get('edges') or []
        rows = self._providers_with_assignment_counts(user_edges)
        logger.debug("num provider rows fetched for user %s: %s", user_id, len(rows))
        return rows

    @staticmethod
    def _providers_with_assignment_counts(user_edges: list) -> list:
        """(provider, assignment_count) for every provider row in a Users response.

        Deliberately unfiltered and undeduped: as_gql_generic_itr decides it has reached
        the last page when a base_fn returns fewer rows than page_size, so dropping rows
        here makes a full page look like a short one and truncates the iteration. Having
        an account in a provider is not the same as holding an assignment there, so the
        count travels alongside each provider and as_user_providers_with_assignments_itr
        applies the filter while yielding.
        """
        rows = []
        for user_edge in user_edges or []:
            provider_data = (user_edge.get('node') or {}).get('userProviderData') or {}
            for provider_edge in provider_data.get('edges') or []:
                provider = provider_edge.get('node')
                if not provider:
                    continue
                resolved = ((provider_edge.get('userProviderData') or {})
                            .get('userResolvedAssignments') or {})
                count = (resolved.get('pageInfo') or {}).get('count') or 0
                rows.append((provider, count))
        return rows

    def as_users_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> list:
        """
        Fetch users matching the given filters.
        """
        logger.debug("Fetching Users filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        users = []
        query = dsl_gql(DSLQuery(
            ds.Query.Users(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.UserConnection.edges.select(
                    ds.UserEdge.node.select(
                        *self._trivial(ds, gql_snippets.list_trivial_fields_User),
                        ds.User.userData.select(
                            *self._trivial(ds, gql_snippets.list_trivial_fields_IdentityOriginData),
                            ds.IdentityOriginData.identity.select(
                                *self._trivial(ds, gql_snippets.list_trivial_fields_Identity),
                            ),
                        ),
                        ds.User.attributes.select(
                            ds.UserAttributesConnection.edges.select(
                                ds.UserAttributeEdge.node.select(
                                    *gql_snippets.list_trivial_fields_UserAttributeEntry(ds),
                                )
                            )
                        ),
                    )
                ),
                ds.UserConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                ),
            )
        ))
        response= self.gql_client.execute(query, get_execution_result=True).formatted
        try:
            users = response["data"]['Users']['edges']
        except IndexError:
            # If there are no assignments, return an empty list
            pass
        users = [node['node'] for node in users]
        return users

    def as_users_itr(
            self, filters: dict = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """
        Iterate over the resolved assignments for a user in a provider
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_users_base_fn, filters)
        for user in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield user

    def as_user_providers_with_assignments_itr(
            self, user_id: str, username: str = "", filters: dict = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """
        Iterate over the providers where a user actually holds a resolved assignment.

        The count filter and the dedup both live here rather than in the base function:
        the base function has to return one row per fetched provider for pagination to
        terminate correctly, and a provider can appear under more than one of the user's
        incarnations, so `seen` has to span pages instead of resetting on each one.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_user_providers_with_assignments_base_fn,
            user_id, username, filters)
        seen = set()
        for provider, assignment_count in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            if not assignment_count:
                continue
            key = provider.get('id') or str(provider)
            if key in seen:
                continue
            seen.add(key)
            yield provider

    def _fetch_account_policies(self, provider_id: str, account_id: str, account_data: dict) -> dict:
        if 'policies' not in account_data:
            account_data['policies'] = {}
        policy_map = account_data['policies']
        logger.debug("Fetching account policies for provider %s account %s", provider_id, account_id)
        try:
            for policy in self.provider_account_policies_itr(provider_id, account_id):
                policy_map[policy['policyId']] = policy
        except Exception as e:
            logger.error("Error fetching account policies for provider %s account %s with error %s",
                         provider_id, account_id, e)
        return policy_map

    def _fetch_provider_policies(self, provider_id: str, provider_data: dict) -> dict:
        if 'policies' not in provider_data:
            provider_data['policies'] = {}
        policy_map = provider_data['policies']
        for policy in self.provider_policies_itr(provider_id):
            policy_map[policy['id']] = policy
        logger.debug("provider: %s policies: %d", provider_id, len(policy_map))
        return policy_map

    def fetch_humans_summary(self) -> dict:
        """
        Summary of all the identities in the tenant
        """

        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.IdentitiesSummary(
            ).select(
                ds.IdentitiesSummary.groupedByRiskLevel.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskLevel(ds),
                ),
                ds.IdentitiesSummary.groupedByRiskCategory.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds),
                    ds.IdentityGroupedByRiskCategorySummary.categories.select(
                        *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategory(ds),
                        ds.IdentityGroupedByRiskCategory.factors.select(
                            *gql_snippets.list_trivial_fields_IdentityGroupedByRiskFactor(ds),
                        )
                    ),
                ),
                ds.IdentitiesSummary.groupedBySignificance.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedBySignificance(ds),
                ),
                ds.IdentitiesSummary.accessKeysSummary.select(
                    ds.AccessKeysSummary.rotationPastDueCount(),
                    ds.AccessKeysSummary.accessKeysCount(),
                    ds.AccessKeysSummary.accessKeyInactive_365DaysPlus(),
                    ds.AccessKeysSummary.accessKeyInactive_180_365Days(),
                    ds.AccessKeysSummary.accessKeyInactive_90_180Days(),
                    ds.AccessKeysSummary.accessKeyInactive_30_90Days(),
                ),
                ds.IdentitiesSummary.groupedByState.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedByState(ds),
                ),
                ds.IdentitiesSummary.groupedByHrType.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedByHrType(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["IdentitiesSummary"]
        logger.debug("Humans Summary %s", data)
        return data

    def fetch_nhis_summary(self) -> dict:
        """
        Summary of all the nhis in the tenant
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.ServiceIdentitiesSummary(
            ).select(
                ds.ServiceIdentitiesSummary.groupedByRiskLevel.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskLevel(ds),
                ),
                ds.ServiceIdentitiesSummary.groupedByRiskCategory.select(
                    *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategorySummary(ds),
                    ds.IdentityGroupedByRiskCategorySummary.categories.select(
                        *gql_snippets.list_trivial_fields_IdentityGroupedByRiskCategory(ds),
                        ds.IdentityGroupedByRiskCategory.factors.select(
                            *gql_snippets.list_trivial_fields_IdentityGroupedByRiskFactor(ds),
                        )
                    ),
                ),
                ds.ServiceIdentitiesSummary.groupedBySignificance.select(
                    *gql_snippets.list_trivial_fields_ServiceIdentityGroupedBySignificance(ds),
                ),
                ds.ServiceIdentitiesSummary.accessKeysSummary.select(
                    ds.AccessKeysSummary.rotationPastDueCount(),
                    ds.AccessKeysSummary.accessKeysCount(),
                    ds.AccessKeysSummary.accessKeyInactive_365DaysPlus(),
                    ds.AccessKeysSummary.accessKeyInactive_180_365Days(),
                    ds.AccessKeysSummary.accessKeyInactive_90_180Days(),
                    ds.AccessKeysSummary.accessKeyInactive_30_90Days(),
                ),
                ds.ServiceIdentitiesSummary.groupedByType.select(
                    *gql_snippets.list_trivial_fields_ServiceIdentitiesGroupedByType(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["ServiceIdentitiesSummary"]
        logger.debug("service identities summary response data %s", data)
        return data

    def fetch_providers_summary(self) -> dict:
        """
        Summary of all the providers in the tenant
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.ProvidersSummary(
            ).select(
                ds.ProvidersSummary.groupedByTier.select(
                    *gql_snippets.list_trivial_fields_ProvidersGroupedByTier(ds),
                ),
                ds.ProvidersSummary.providersByConfiguredUsers.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByConfiguredIdentities.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByConfiguredServiceIdentities.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByActiveUsers.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByActiveIdentities.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByActiveServiceIdentities.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByLogins.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByInactiveUsers.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByInactiveIdentities.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
                ds.ProvidersSummary.providersByInactiveServiceIdentities.select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                    ds.Distribution.bucketOptions.select(
                        *gql_snippets.list_trivial_fields_BucketOptions(ds),
                        ds.BucketOptions.exponentialBuckets.select(
                            *gql_snippets.list_trivial_fields_Exponential(ds),
                        )
                    )
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["ProvidersSummary"]
        logger.debug("response data %s", data)
        return data

    def fetch_groups_summary(self) -> dict:
        """
        Summary of all the groups in the tenant
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.GroupsSummary(
            ).select(
                *gql_snippets.list_trivial_fields_GroupSummary(ds),
                ds.GroupSummary.syncSummary.select(
                    *gql_snippets.list_trivial_fields_GroupSyncSummary(ds),
                ),
                ds.GroupSummary.nestingSummary.select(
                    *gql_snippets.list_trivial_fields_GroupNestingSummary(ds),
                    ds.GroupNestingSummary.membershipSummary.select(
                        *gql_snippets.list_trivial_fields_GroupMembershipSummary(ds),
                        ds.GroupMembershipSummary.memberTypes.select(
                            *gql_snippets.list_trivial_fields_GroupMembershipType(ds),
                        ),
                    ),
                ),
                ds.GroupSummary.ownershipSummary.select(
                    *gql_snippets.list_trivial_fields_GroupOwnershipSummary(ds),
                ),
                ds.GroupSummary.significanceSummary.select(
                    *gql_snippets.list_trivial_fields_GroupsGroupedBySignificance(ds),
                ),
                ds.GroupSummary.groupedByType.select(
                    *gql_snippets.list_trivial_fields_GroupsGroupedByType(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["GroupsSummary"]
        logger.debug("Groups Summary %s", data)
        return data

    def as_identity_eligibility_details_base_fn(self, identity_id: str, filters: Optional[dict]=None, page_size: Optional[int]=None, skip: Optional[int]=None, summary: bool=False,
                                                include_access_request_profile: bool=False) -> Generator[dict, None, None]:
        """Base function to iterate through identity eligibility.

        summary=True selects a slim projection: the identity, plus each eligibility's
        name/type/scope/account. The full projection resolves ELEVEN inline fragments per
        row (six scope types, five eligibility-data types), each a polymorphic lookup in
        the graph — which is why the expensive server-side operation shows up in apiserver
        logs as "counting identity eligibility details rows". Broad questions ("what am I
        eligible for?") only need the slim shape; the full one is for drilling into a
        specific eligibility.

        include_access_request_profile=True also selects each row's effective access request
        profile's ITSM requirement (accessRequestProfile.itsmSettings.validItsmTicketCheckEnabled).
        It is off by default because the server resolves an effective profile per row. It
        applies to the full projection only, and only selects fields the caller's schema has.
        The field is nullable and a row whose profile cannot be resolved (a bundle row, which
        has no provider) comes back with accessRequestProfile null rather than failing the page.

        Returns (items, total_count); total_count comes from the query's own pageInfo.
        """
        filters = filters if filters else {}
        page_size = page_size if page_size else self.default_page_size
        skip = skip if skip else 0
        assert self.gql_client.schema is not None, "GQL client schema is not set"
        ds = DSLSchema(self.gql_client.schema)

        role_eligibility_fragment = DSLInlineFragment()
        role_eligibility_fragment.on(ds.IdentityProviderEligibilityPolicyData)
        resource_set_eligibility_fragment = DSLInlineFragment()
        resource_set_eligibility_fragment.on(ds.ResourceSetEligibilityData)
        resource_eligibility_fragment = DSLInlineFragment()
        resource_eligibility_fragment.on(ds.IdentityResourceEligibilityData)
        group_eligibility_fragment = DSLInlineFragment()
        group_eligibility_fragment.on(ds.Group)
        bundle_eligibility_fragment = DSLInlineFragment()
        bundle_eligibility_fragment.on(ds.AccessBundleData)

        # ScopeUnion inline fragments for eligibilityScope field
        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)
        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)
        scope_provider_fragment = DSLInlineFragment()
        scope_provider_fragment.on(ds.ProviderScopeData)
        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)
        scope_resource_fragment = DSLInlineFragment()
        scope_resource_fragment.on(ds.ResourceScopeData)
        scope_agent_fragment = DSLInlineFragment()
        scope_agent_fragment.on(ds.AgentConnectionScopeData)

        # The summary projection keeps only what identifies an eligibility — its name and
        # risk — and drops the rest. Group alone goes from 11 fields to 2. The scope
        # fragments are already minimal (id/name/type), so they are unchanged.
        if summary:
            role_fields = (
                ds.IdentityProviderEligibilityPolicyData.policyId,
                ds.IdentityProviderEligibilityPolicyData.policyName,
                ds.IdentityProviderEligibilityPolicyData.blastRiskLevel,
            )
            resource_set_fields = (ds.ResourceSetEligibilityData.name,)
            group_fields = (ds.Group.id, ds.Group.name)
            bundle_fields = (ds.AccessBundleData.id, ds.AccessBundleData.name)
        else:
            role_fields = gql_snippets.list_trivial_user_fields_IdentityProviderEligibilityPolicyData(ds)
            resource_set_fields = gql_snippets.list_trivial_user_fields_ResourceSetEligibilityData(ds)
            group_fields = gql_snippets.list_trivial_user_fields_Group(ds)
            bundle_fields = gql_snippets.list_trivial_user_fields_AccessBundleData(ds)

        # eligibleUser is the caller's own origin identity — never needed to answer "what
        # am I eligible for?", and it costs an extra IdentityOriginData resolution per row.
        node_extra = () if summary else (
            ds.IdentityProviderEligibilityData.eligibleUser.select(
                ds.IdentityOriginData.originUserId(),
                ds.IdentityOriginData.originUserName(),
                ds.IdentityOriginData.originUserUsername(),
            ),
        )
        profile_selection = () if summary or not include_access_request_profile else self._select(
            ds, "IdentityProviderEligibilityData",
            [("accessRequestProfile", None, "PolicyAccessRequestProfile",
              [("itsmSettings", None, "AccessRequestItsmSettings", ["validItsmTicketCheckEnabled"])])])

        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.id(),
                ds.Identity.name(),
                ds.Identity.username(),
                ds.Identity.email(),
                ds.Identity.state(),
                ds.Identity.type(),
                ds.Identity.eligibilityDetails(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters,
                ).select(
                    ds.IdentityProviderEligibilityDataConnection.edges.select(
                        ds.IdentityProviderEligibilityDataEdge.node.select(
                            *gql_snippets.list_trivial_user_fields_IdentityProviderEligibilityData(ds),
                            *node_extra,
                            *profile_selection,
                            ds.IdentityProviderEligibilityData.accountData.select(
                                *gql_snippets.list_trivial_user_fields_IdentityProviderEligibilityAccountData(ds)
                            ),
                            ds.IdentityProviderEligibilityData.eligibilityScope.select(
                                scope_account_fragment.select(
                                    ds.AccountScopeData.id(), ds.AccountScopeData.name(),
                                    ds.AccountScopeData.type(), DSLMetaField("__typename"),
                                ),
                                scope_rg_fragment.select(
                                    ds.ResourceGroupScopeData.id(), ds.ResourceGroupScopeData.name(),
                                    ds.ResourceGroupScopeData.type(), DSLMetaField("__typename"),
                                ),
                                scope_provider_fragment.select(
                                    ds.ProviderScopeData.id(), ds.ProviderScopeData.name(),
                                    ds.ProviderScopeData.type(), DSLMetaField("__typename"),
                                ),
                                scope_folder_fragment.select(
                                    ds.FolderScopeData.id(), ds.FolderScopeData.name(),
                                    ds.FolderScopeData.type(), DSLMetaField("__typename"),
                                ),
                                scope_resource_fragment.select(
                                    ds.ResourceScopeData.id(), ds.ResourceScopeData.name(),
                                    ds.ResourceScopeData.type(), DSLMetaField("__typename"),
                                ),
                                scope_agent_fragment.select(
                                    ds.AgentConnectionScopeData.id(), ds.AgentConnectionScopeData.name(),
                                    ds.AgentConnectionScopeData.type(), DSLMetaField("__typename"),
                                ),
                            ),
                            ds.IdentityProviderEligibilityData.eligibilityData.select(
                                role_eligibility_fragment.select(
                                    *role_fields,
                                    DSLMetaField("__typename"),
                                ),
                                resource_set_eligibility_fragment.select(
                                    *resource_set_fields,
                                    DSLMetaField("__typename"),
                                ),
                                group_eligibility_fragment.select(
                                    *group_fields,
                                    DSLMetaField("__typename"),
                                ),
                                bundle_eligibility_fragment.select(
                                    *bundle_fields,
                                    DSLMetaField("__typename"),
                                ),
                                resource_eligibility_fragment.select(
                                    DSLMetaField("__typename"),
                                ),
                            )
                        )
                    ),
                    ds.IdentityProviderEligibilityDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_user_fields_PageInfo(ds)
                    )
                )
            )
        ))
        if profile_selection:
            # A row whose profile does not resolve nulls that one field and must not fail the page.
            data, _ = execute_allow_partial(self.gql_client, query)
        else:
            data = self.gql_client.execute(query, get_execution_result=True).formatted["data"]
        details = data["Identity"]["eligibilityDetails"]
        eligibility = [node["node"] for node in details["edges"]]
        # pageInfo.count was already selected by this query and then thrown away, so the
        # iterator had to discover the end by fetching one page past it. Returning it lets
        # the iterator stop exactly, and lets callers say "showing 25 of 340".
        total = (details.get("pageInfo") or {}).get("count")
        logger.debug("eligibility page: %s of %s (skip=%s summary=%s)",
                     len(eligibility), total, skip, summary)
        return eligibility, total

    def as_identity_eligibility_details_bounded(self, identity_id: str, filters: Optional[dict]=None,
                                                page_size: Optional[int]=None, summary: bool=False,
                                                max_total: int=500,
                                                include_access_request_profile: bool=False) -> tuple:
        """Fetch eligibilities, refusing to enumerate a result set bigger than max_total.

        Returns (items, total, too_large).

        The first page carries pageInfo.count, so discovering "this query is too broad"
        costs exactly ONE round trip rather than paging to the end to find out. When it is
        too large the caller gets that first page and the true total, and should ask for a
        narrower query instead of enumerating: a question needing 500+ rows is nearly
        always a question that should have been filtered.
        """
        page_size = page_size if page_size else self.default_page_size
        items, total = self.as_identity_eligibility_details_base_fn(
            identity_id, filters, page_size=page_size, skip=0, summary=summary,
            include_access_request_profile=include_access_request_profile)
        if total is not None and total > max_total:
            logger.info("eligibility result too large: total=%s max_total=%s — not enumerating",
                        total, max_total)
            return items, total, True
        out = list(items)
        # total is authoritative, so page to it directly rather than probing for the end.
        if total:
            for skip in range(page_size, total, page_size):
                page, _ = self.as_identity_eligibility_details_base_fn(
                    identity_id, filters, page_size=page_size, skip=skip, summary=summary,
                    include_access_request_profile=include_access_request_profile)
                if not page:
                    break
                out.extend(page)
        return out, total, False

    def as_identity_eligibility_details_itr(self, identity_id: str, filters: Optional[dict]=None, page_size: Optional[int]=None, skip: Optional[int]=None, summary: bool=False, max_count: Optional[int]=None) -> Generator[dict, None, None]:
        """Iterate through identity eligibility.

        max_count bounds the total fetched. Interactive callers should set it: the default
        of 10000 is a batch-job bound, and every row past what the caller will actually use
        costs a graph query it then discards.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identity_eligibility_details_base_fn,
            identity_id, filters, summary=summary)
        itr_kwargs = {"page_size": page_size}
        if max_count is not None:
            itr_kwargs["max_count"] = max_count
        for eligibility in self.as_gql_generic_itr(partial_fn_itr, **itr_kwargs):
            yield eligibility

    def as_identity_eligible_providers_base_fn(self, identity_id: str, filters: Optional[dict]=None, page_size: Optional[int]=None, skip: Optional[int]=None) -> Generator[dict, None, None]:
        """Base function to iterate through identity eligible providers."""
        filters = filters if filters else {}
        page_size = page_size if page_size else self.default_page_size
        skip = skip if skip else 0
        assert self.gql_client.schema is not None, "GQL client schema is not set"
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.id(),
                ds.Identity.name(),
                ds.Identity.email(),
                ds.Identity.state(),
                ds.Identity.type(),
                ds.Identity.eligibleProviders(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters,
                ).select(
                    ds.IdentityEligibleProvidersConnection.edges.select(
                        ds.IdentityEligibleProvidersEdge.node.select(
                            *gql_snippets.list_trivial_user_fields_Provider(ds),
                        )
                    ),
                    ds.IdentityEligibleProvidersConnection.pageInfo.select(
                        *gql_snippets.list_trivial_user_fields_PageInfo(ds)
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        providerNodes = response["data"]["Identity"]["eligibleProviders"]["edges"]
        providers = [node["node"] for node in providerNodes]
        logger.debug("num providers returned %s", len(providers))
        return providers


    def as_identity_eligible_providers_itr(
            self, identity_id: str, page_size: Optional[int] = None,
            filters: Optional[dict] = None) -> Generator[dict, None, None]:
        """Iterate through identity eligible providers."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identity_eligible_providers_base_fn,
            identity_id, filters)
        for provider in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield provider

    def as_identity_eligible_resources_base_fn(self, identity_id: str, filters: Optional[dict]=None, page_size: Optional[int]=None, skip: Optional[int]=None) -> Generator[dict, None, None]:
        """Base function to iterate through the resources an identity is eligible to request JIT access to.

        Uses the dedicated Identity.eligibleResources resolver (resource-JIT discovery), not the legacy
        eligibilityDetails(RESOURCE_ACCESS) path. filters is an IdentityEligibleResourcesFilters map, e.g.
        {"scopeId": {"equals": accId}, "serviceType": {"equals": "S3"}, "eligibleResourceName": {"contains": "prod"}}.
        """
        page_size = page_size if page_size else self.default_page_size
        skip = skip if skip else 0
        ds = DSLSchema(self.gql_client.schema)
        eligible_resources = ds.Identity.eligibleResources(pageArgs={"pageSize": page_size, "skip": skip}, filters=filters) \
            if filters else ds.Identity.eligibleResources(pageArgs={"pageSize": page_size, "skip": skip})
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(id=identity_id).select(
                ds.Identity.id(),
                eligible_resources.select(
                    ds.IdentityEligibleResourcesConnection.edges.select(
                        ds.IdentityEligibleResourcesEdge.node.select(
                            ds.IdentityEligibleResourceNode.serviceType(),
                            ds.IdentityEligibleResourceNode.allResources(),
                            ds.IdentityEligibleResourceNode.resourceId(),
                            ds.IdentityEligibleResourceNode.scopeId(),
                            ds.IdentityEligibleResourceNode.eligibleResource.select(
                                ds.ResourceInstance.id(),
                                ds.ResourceInstance.name(),
                            ),
                        )
                    ),
                    ds.IdentityEligibleResourcesConnection.pageInfo.select(
                        *gql_snippets.list_trivial_user_fields_PageInfo(ds)
                    ),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]["Identity"]["eligibleResources"]["edges"]
        resources = [node["node"] for node in nodes]
        logger.debug("num eligible resources returned %s", len(resources))
        return resources

    def as_identity_eligible_resources_itr(self, identity_id: str, filters: Optional[dict]=None,
                                           page_size: Optional[int]=None,
                                           skip: int = 0) -> Generator[dict, None, None]:
        """Iterate through the resources an identity is eligible to request JIT access to.

        :param skip: row to start at, applied server-side.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(self.as_identity_eligible_resources_base_fn, identity_id, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_identity_eligible_resource_roles_base_fn(self, identity_id: str, filters: Optional[dict]=None, page_size: Optional[int]=None, skip: Optional[int]=None) -> Generator[dict, None, None]:
        """Base function to iterate through the eligible roles for a chosen resource.

        filters narrows Identity.eligibleResources to the selected resource (scopeId + serviceType +
        eligibleResourceId/allResourcesFilter); roles come from each node's eligibleResourceRoles.
        """
        page_size = page_size if page_size else self.default_page_size
        skip = skip if skip else 0
        ds = DSLSchema(self.gql_client.schema)
        eligible_resources = ds.Identity.eligibleResources(filters=filters) if filters else ds.Identity.eligibleResources()
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(id=identity_id).select(
                ds.Identity.id(),
                eligible_resources.select(
                    ds.IdentityEligibleResourcesConnection.edges.select(
                        ds.IdentityEligibleResourcesEdge.node.select(
                            ds.IdentityEligibleResourceNode.serviceType(),
                            ds.IdentityEligibleResourceNode.resourceId(),
                            ds.IdentityEligibleResourceNode.eligibleResourceRoles(
                                pageArgs={"pageSize": page_size, "skip": skip},
                            ).select(
                                ds.EligibleResourceRolesConnection.edges.select(
                                    ds.EligibleResourceRolesEdge.node.select(
                                        ds.IdentityProviderEligibilityPolicyData.policyId(),
                                        ds.IdentityProviderEligibilityPolicyData.policyName(),
                                        ds.IdentityProviderEligibilityPolicyData.policyType(),
                                    )
                                ),
                            ),
                        )
                    ),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]["Identity"]["eligibleResources"]["edges"]
        roles = []
        for node in nodes:
            for role_edge in node["node"].get("eligibleResourceRoles", {}).get("edges", []):
                roles.append(role_edge["node"])
        logger.debug("num eligible resource roles returned %s", len(roles))
        return roles

    def as_identity_eligible_resource_roles_itr(self, identity_id: str, filters: Optional[dict]=None, page_size: Optional[int]=None) -> Generator[dict, None, None]:
        """Iterate through the eligible roles for a chosen resource."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(self.as_identity_eligible_resource_roles_base_fn, identity_id, filters)
        for role in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield role

    def as_identity_access_requests_base_fn(self, identity_id: str, filters: dict,
            page_size: int, skip: int, sort: Optional[str] = None) -> Generator[list, None, None]:
        logger.debug("Fetching access requests identity %s page_size %s skip %s",
                    identity_id, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.id(),
                ds.Identity.name(),
                ds.Identity.email(),
                ds.Identity.username(),
                ds.Identity.requests(
                    pageArgs=self._page_args(page_size, skip, sort),
                    filters=filters).select(
                    ds.IdentityAccessRequestDataConnection.edges.select(
                        ds.IdentityAccessRequestDataEdge.node.select(
                            *gql_snippets.list_trivial_user_fields_IdentityAccessRequestData(ds),
                            ds.IdentityAccessRequestData.requestScope.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestScope(ds),
                            ),
                            ds.IdentityAccessRequestData.providerDetailsData.select(
                                *gql_snippets.list_trivial_user_fields_ProviderDetailsData(ds),
                            ),
                            ds.IdentityAccessRequestData.requester.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterData(ds),
                            ),
                            ds.IdentityAccessRequestData.createdBy.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterData(ds),
                            ),
                            ds.IdentityAccessRequestData.requesterUser.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterUserData(ds),
                            ),
                            ds.IdentityAccessRequestData.status.select(
                                *gql_snippets.list_trivial_user_fields_JitPolicyTransactionStatus(ds),
                            ),
                            ds.IdentityAccessRequestData.sessionAnalysis.select(
                                *gql_snippets.list_trivial_user_fields_JitSessionAnalysis(ds),
                            ),
                            ds.IdentityAccessRequestData.provisioningDetails.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestProvisioningDetails(ds),
                                ds.AccessRequestProvisioningDetails.provisioningGroup.select(
                                    *gql_snippets.list_trivial_user_fields_AccessRequestProvisioningGroup(ds),
                                ),
                            ),
                            ds.IdentityAccessRequestData.itsmData.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestItsmData(ds),
                            ),
                            ds.IdentityAccessRequestData.reviews.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestReviewData(ds),
                            ),
                            ds.IdentityAccessRequestData.requestAnalysis.select(
                                *gql_snippets.list_trivial_user_fields_JitPolicyRequestAnalysis(ds),
                                ds.JitPolicyRequestAnalysis.checks.select(
                                    *gql_snippets.list_trivial_user_fields_JitPolicyRequestAnalysisCheck(ds),
                                ),
                            ),
                            ds.IdentityAccessRequestData.accessGroupData.select(
                                ds.Group.id(),
                                ds.Group.name(),
                                ds.Group.type(),
                            ),
                            ds.IdentityAccessRequestData.accessRequestBundleData.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestBundleData(ds),
                            ),
                        ),
                    ),
                    ds.IdentityAccessRequestDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_user_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]['Identity']['requests']['edges']
        requests = [node['node'] for node in nodes]
        logger.debug("num requests returned %s", len(requests))
        return requests

    def as_tenant_data(self) -> dict:
        """Get the tenant data."""
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.TenantData.select(
                *gql_snippets.list_trivial_fields_TenantData(ds),
                ds.TenantData.configured_domains(),
                ds.TenantData.discovered_domains(),
                ds.TenantData.status(),
                ds.TenantData.settings().select(
                    *gql_snippets.list_trivial_fields_TenantSettings(ds),
                    ds.TenantSettings.primary_identity_providers.select(
                        ds.PrimaryIdentityProvidersConnection.edges.select(
                            ds.PrimaryIdentityProviderEdge.node.select(
                                *gql_snippets.list_trivial_fields_Provider(ds),
                            ),
                        ),
                        ds.PrimaryIdentityProvidersConnection.pageInfo.select(
                            *gql_snippets.list_trivial_fields_PageInfo(ds),
                        ),
                    ),
                ),
                ds.TenantData.features().select(
                    *gql_snippets.list_trivial_fields_TenantFeatureData(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        return response["data"]['TenantData']

    @staticmethod
    def _page_args(page_size: int, skip: int, sort: Optional[str]) -> dict:
        page_args = {"pageSize": page_size, "skip": skip}
        if sort:
            page_args["sort"] = sort
        return page_args

    def as_identity_access_requests_itr(self, identity_id: str, filters: Optional[dict]=None,
                                        page_size: Optional[int]=None, skip: int = 0,
                                        max_count: Optional[int] = None,
                                        sort: Optional[str] = None) -> Generator[dict, None, None]:
        """Iterate through an identity's access requests.

        :param skip: row to start at, applied server-side.
        :param max_count: override as_gql_generic_itr's default 10,000-row cap.
        :param sort: server-side order, e.g. "-createdAt" for newest first. The server
            default is most recently updated first.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identity_access_requests_base_fn, identity_id, filters, sort=sort)
        itr_kwargs = {"page_size": page_size, "start_skip": skip}
        if max_count is not None:
            itr_kwargs["max_count"] = max_count
        yield from self.as_gql_generic_itr(partial_fn_itr, **itr_kwargs)

    def as_identity_review_requests_base_fn(
            self, identity_id: str, filters: dict,
            page_size: int, skip: int) -> list:
        """Fetch one page of review assignments for a reviewer identity."""
        logger.debug("Fetching review requests for reviewer %s page_size %s skip %s",
                    identity_id, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.id(),
                ds.Identity.name(),
                ds.Identity.email(),
                ds.Identity.reviewRequestData(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters,
                ).select(
                    ds.IdentityReviewRequestDataConnection.edges.select(
                        ds.IdentityReviewRequestDataEdge.node.select(
                            *gql_snippets.list_trivial_user_fields_IdentityReviewRequestData(ds),
                            ds.IdentityReviewRequestData.request.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestData(ds),
                                ds.IdentityAccessRequestData.requestScope.select(
                                    *gql_snippets.list_trivial_user_fields_AccessRequestScope(ds),
                                ),
                                ds.IdentityAccessRequestData.providerDetailsData.select(
                                    *gql_snippets.list_trivial_user_fields_ProviderDetailsData(ds),
                                ),
                                ds.IdentityAccessRequestData.requester.select(
                                    *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterData(ds),
                                ),
                                ds.IdentityAccessRequestData.requesterUser.select(
                                    *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterUserData(ds),
                                ),
                                ds.IdentityAccessRequestData.status.select(
                                    *gql_snippets.list_trivial_user_fields_JitPolicyTransactionStatus(ds),
                                ),
                                ds.IdentityAccessRequestData.reviews.select(
                                    *gql_snippets.list_trivial_user_fields_IdentityAccessRequestReviewData(ds),
                                ),
                                ds.IdentityAccessRequestData.requestAnalysis.select(
                                    *gql_snippets.list_trivial_user_fields_JitPolicyRequestAnalysis(ds),
                                    ds.JitPolicyRequestAnalysis.checks.select(
                                        *gql_snippets.list_trivial_user_fields_JitPolicyRequestAnalysisCheck(ds),
                                    ),
                                ),
                            ),
                        ),
                    ),
                    ds.IdentityReviewRequestDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_user_fields_PageInfo(ds),
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]["Identity"]["reviewRequestData"]["edges"]
        results = [node["node"] for node in nodes]
        logger.debug("num review requests returned %s", len(results))
        return results

    def as_identity_review_requests_itr(self, identity_id: str, filters: Optional[dict]=None,
                                        page_size: Optional[int]=None,
                                        skip: int = 0) -> Generator[dict, None, None]:
        """Iterate through review assignments for a reviewer identity.

        :param skip: row to start at, applied server-side.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identity_review_requests_base_fn, identity_id, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_access_management_requests_base_fn(
            self, filters: dict,
            page_size: int, skip: int) -> list:
        """Fetch one page of access requests via AccessManagement (tenant-wide, admin query)."""
        logger.debug("Fetching AccessManagement.accessRequests page_size %s skip %s", page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.AccessManagement.select(
                ds.AccessManagement.accessRequests(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters,
                ).select(
                    ds.IdentityAccessRequestDataConnection.edges.select(
                        ds.IdentityAccessRequestDataEdge.node.select(
                            *gql_snippets.list_trivial_user_fields_IdentityAccessRequestData(ds),
                            ds.IdentityAccessRequestData.requestScope.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestScope(ds),
                            ),
                            ds.IdentityAccessRequestData.providerDetailsData.select(
                                *gql_snippets.list_trivial_user_fields_ProviderDetailsData(ds),
                            ),
                            ds.IdentityAccessRequestData.requester.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterData(ds),
                            ),
                            ds.IdentityAccessRequestData.requesterUser.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestRequesterUserData(ds),
                            ),
                            ds.IdentityAccessRequestData.status.select(
                                *gql_snippets.list_trivial_user_fields_JitPolicyTransactionStatus(ds),
                            ),
                            ds.IdentityAccessRequestData.reviews.select(
                                *gql_snippets.list_trivial_user_fields_IdentityAccessRequestReviewData(ds),
                            ),
                            ds.IdentityAccessRequestData.requestAnalysis.select(
                                *gql_snippets.list_trivial_user_fields_JitPolicyRequestAnalysis(ds),
                                ds.JitPolicyRequestAnalysis.checks.select(
                                    *gql_snippets.list_trivial_user_fields_JitPolicyRequestAnalysisCheck(ds),
                                ),
                            ),
                            ds.IdentityAccessRequestData.sessionAnalysis.select(
                                *gql_snippets.list_trivial_user_fields_JitSessionAnalysis(ds),
                            ),
                            ds.IdentityAccessRequestData.provisioningDetails.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestProvisioningDetails(ds),
                                ds.AccessRequestProvisioningDetails.provisioningGroup.select(
                                    *gql_snippets.list_trivial_user_fields_AccessRequestProvisioningGroup(ds),
                                ),
                            ),
                            ds.IdentityAccessRequestData.accessGroupData.select(
                                ds.Group.id(),
                                ds.Group.name(),
                                ds.Group.type(),
                            ),
                            ds.IdentityAccessRequestData.accessRequestBundleData.select(
                                *gql_snippets.list_trivial_user_fields_AccessRequestBundleData(ds),
                            ),
                        ),
                    ),
                    ds.IdentityAccessRequestDataConnection.pageInfo.select(
                        *gql_snippets.list_trivial_user_fields_PageInfo(ds),
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        nodes = response["data"]["AccessManagement"]["accessRequests"]["edges"]
        results = [node["node"] for node in nodes]
        logger.debug("AccessManagement.accessRequests returned %s", len(results))
        return results

    def as_access_management_requests_itr(self, filters: Optional[dict]=None,
                                          page_size: Optional[int]=None, skip: int = 0,
                                          max_count: Optional[int] = None) -> Generator[dict, None, None]:
        """Iterate over all tenant access requests (admin query, no identity scope required).

        :param skip: row to start at, applied server-side.
        :param max_count: override as_gql_generic_itr's default 10,000-row cap.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_access_management_requests_base_fn, filters or {})
        itr_kwargs = {"page_size": page_size, "start_skip": skip}
        if max_count is not None:
            itr_kwargs["max_count"] = max_count
        yield from self.as_gql_generic_itr(partial_fn_itr, **itr_kwargs)

    def as_favorites_base_fn(self, filters: Optional[dict], page_size: int, skip: int) -> list:
        """Fetch one page of favorite access request templates."""
        from gql.dsl import DSLQuery, dsl_gql, DSLSchema
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Favorites.select(
                ds.Favorites.favoriteAccessRequestTemplates(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters or {}
                ).select(
                    ds.FavoriteAccessRequestTemplateConnection.edges.select(
                        ds.FavoriteAccessRequestTemplateEdge.node.select(
                            *gql_snippets.list_trivial_user_fields_FavoriteAccessRequestTemplate(ds),
                            ds.FavoriteAccessRequestTemplate.roleAccessData.select(
                                ds.RoleAccessData.roleIds
                            ),
                            ds.FavoriteAccessRequestTemplate.groupAccessData.select(
                                ds.GroupAccessData.groupIds
                            ),
                            ds.FavoriteAccessRequestTemplate.resourceSetAccessData.select(
                                ds.AccessRequestResourceSetData.name
                            ),
                        )
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        edges = response["data"]["Favorites"]["favoriteAccessRequestTemplates"]["edges"]
        favs = [edge["node"] for edge in edges]
        logger.debug("num favorites returned %s", len(favs))
        return favs

    def as_favorites_itr(self, page_size: Optional[int] = None, filters: Optional[dict] = None) -> Generator[dict, None, None]:
        """Iterate through favorite access request templates, optionally filtered."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(self.as_favorites_base_fn, filters)
        for fav in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield fav

    def as_access_request_detail(self, request_id: str) -> Optional[dict]:
        """Fetch full details for a single access request by requestId."""
        logger.debug("Fetching access request detail requestId %s", request_id)
        results = self.as_access_management_requests_base_fn(
            filters={"requestId": {"equals": request_id}},
            page_size=1, skip=0,
        )
        return results[0] if results else None

    def get_enum_value_descriptions(self, enum_name: str) -> dict:
        """Return {value_name: description} for a GQL enum type in the current schema.

        Returns an empty dict if the enum is not found or has no descriptions.
        Descriptions are populated only after make gen.gql has been run with the
        enum-value description codegen fix in graphql_generator_base.py.
        """
        from graphql import GraphQLEnumType
        enum_type = self.gql_client.schema.type_map.get(enum_name)
        if not isinstance(enum_type, GraphQLEnumType):
            return {}
        return {
            name: (val.description or "").strip()
            for name, val in enum_type.values.items()
        }

    def _fetch_application_assignments(self, provider_id: str, provider_data: dict) -> dict:
        for assignment in self.provider_application_assignments_itr(provider_id, provider_data):
            provider_data['applicationAssignments'].append(assignment)
        logger.debug("provider: %s assignments %s", provider_id, len(provider_data['applicationAssignments']))
        return provider_data.get('applicationAssignments', [])

    def _fetch_assignable_users(self, provider_id: str, provider_data: dict) -> dict:
        for user in self.provider_assignable_users_itr(provider_id, provider_data):
            provider_data['assignableUsers'][user['userDetails']['originUserUsername']] = user
        logger.debug("provider: %s", provider_id)
        return provider_data.get('assignableUsers', {})

    def _fetch_assignable_groups(self, provider_id: str, provider_data: dict) -> dict:
        for group in self.provider_assignable_groups_itr(provider_id, provider_data):
            provider_data['assignableGroups'][group['groupDetails']['id']] = group
        logger.debug("provider: %s", provider_id)
        return provider_data.get('assignableGroups', {})

    def _fetch_assignable_policies(self, provider_id: str, provider_data: dict) -> dict:
        for policy in self.provider_assignable_policies_itr(provider_id, provider_data):
            provider_data['assignablePolicies'][policy['policyId']] = policy
        logger.debug("provider: %s", provider_id)
        return provider_data.get('assignablePolicies', {})

    def _fetch_provider_eligibilities(self, provider_id: str, provider_data: dict) -> dict:
        for eligibility in self.provider_eligibilities_itr(provider_id, provider_data):
            account_id = eligibility.get('accountId', '')
            principal_id = eligibility.get('principalId', '')
            policy_id = eligibility.get('policyId', '')
            e_tuple = "|".join((provider_id, account_id, principal_id, policy_id))
            provider_data['eligibilities'][e_tuple] = eligibility
        logger.debug("provider: %s", provider_id)
        return provider_data.get('eligibilities', {})

    def _fetch_idp_application_details(self, provider_id: str, provider_data: dict) -> None:
        if provider_id not in self.provider_map:
            self.provider_map[provider_id] = AndromedaProvider()
        self.provider_map[provider_id].update(provider_data)
        provider_data = self.provider_map[provider_id]
        self._fetch_humans(provider_id, provider_data)
        self._fetch_nhis(provider_id, provider_data)
        self._fetch_groups(provider_id, provider_data)
        self._fetch_provider_policies(provider_id, provider_data)
        self._fetch_assignable_users(provider_id, provider_data)
        self._fetch_assignable_groups(provider_id, provider_data)
        self._fetch_assignable_policies(provider_id, provider_data)
        self._fetch_application_assignments(provider_id, provider_data)
        self._fetch_provider_eligibilities(provider_id, provider_data)

        logger.info("provider %s:%s humans:%s nhis%s",
                    provider_data['name'], provider_id, len(provider_data['humans']), len(provider_data['nhis']))
        return None

    def _fetch_cloud_provider_details(self, provider_id: str, provider_data: dict) -> None:
        if provider_id not in self.provider_map:
            self.provider_map[provider_id] = AndromedaProvider()
        self.provider_map[provider_id].update(provider_data)
        provider_data = self.provider_map[provider_id]
        self._fetch_accounts(provider_id, provider_data)
        self._fetch_humans(provider_id, provider_data)
        self._fetch_nhis(provider_id, provider_data)
        self._fetch_groups(provider_id, provider_data)
        self._fetch_provider_policies(provider_id, provider_data)
        self._fetch_ai_provider_active_bindings(provider_id, provider_data, False)
        self._fetch_ai_provider_active_bindings(provider_id, provider_data, True)
        self._fetch_assignable_users(provider_id, provider_data)
        self._fetch_assignable_groups(provider_id, provider_data)
        self._fetch_assignable_policies(provider_id, provider_data)
        self._fetch_provider_eligibilities(provider_id, provider_data)

        for account_id, account_data in provider_data['accounts'].items():
            self._fetch_account_policies(provider_id, account_id, account_data)
            self._fetch_account_humans(provider_id, account_id, account_data)
            self._fetch_account_nhis(provider_id, account_id, account_data)

        logger.info("provider %s:%s humans:%s nhis%s accounts %s active bindings%s",
                    provider_data['name'], provider_id, len(provider_data['humans']), len(provider_data['nhis']),
                    len(provider_data['accounts']),
                    len(provider_data['activeBindings']))
        return

    def _fetch_ai_inventory(self, provider_id: str = '') -> dict:
        providers_summary = self.fetch_providers_summary()
        self['providers_summary'] = providers_summary
        filters = {}
        if provider_id:
            filters['id'] = {'equals': provider_id}
        for provider_data in self.cloud_provider_itr(filters=filters):
            self._fetch_cloud_provider_details(provider_data["id"], provider_data)

        filters = {}
        if provider_id:
            filters['id'] = {'equals': provider_id}
        for provider_data in self.app_provider_itr(filters=filters):
            self._fetch_idp_application_details(provider_data["id"], provider_data)
        return self.provider_map

    def _fetch_ai_provider_active_bindings(self, provider_name: str, provider_data: dict, resolved_view: bool = False) -> dict:
        if 'activeBindings' not in provider_data:
            provider_data['activeBindings'] = {
                'configured': [],
                'resolved': []
            }
        view_type = 'resolved' if resolved_view else 'configured'
        if resolved_view:
            for binding in self.as_provider_user_resolved_assignments_itr(provider_data["id"]):
                provider_data['activeBindings'][view_type].append(binding)
        else:
            for binding in self.as_provider_configured_assignments_itr(provider_data["id"]):
                provider_data['activeBindings'][view_type].append(binding)

        logger.info("num active bindings view_type %s: %s", view_type, len(provider_data['activeBindings'][view_type]))
        return provider_data['activeBindings']

    def _fetch_humans(self, provider_id: str, provider_data: dict) -> dict:
        for human in self.provider_humans_itr(provider_id, provider_data):
            self.provider_map[provider_id]["humans"][human["username"]] = human
        logger.info("humans %d", len(self.provider_map[provider_id]["humans"]))

    def _fetch_groups(self, provider_id: str, provider_data: dict) -> dict:
        for group in self.as_provider_groups_itr(provider_id, provider_data):
            self.provider_map[provider_id]["groups"][group["name"]] = group
        logger.info("groups %d", len(self.provider_map[provider_id]["groups"]))

    def _fetch_account_humans(self, provider_id: str, account_id: str, account_data: dict) -> dict:
        acc_inventory_data = self.provider_map[provider_id]["accounts"][account_id]
        if 'humans' not in acc_inventory_data:
            acc_inventory_data['humans'] = {}
        for human in self.account_humans_itr(provider_id, account_id, account_data):
            acc_inventory_data[human["username"]] = human
        logger.info("humans %d", len(acc_inventory_data.get("humans", {})))

    def _fetch_account_nhis(self, provider_id: str, account_id: str, account_data: dict) -> dict:
        acc_inventory_data = self.provider_map[provider_id]["accounts"][account_id]
        if 'nhis' not in acc_inventory_data:
            acc_inventory_data['nhis'] = {}
        for nhi in self.account_nhis_itr(provider_id, account_id, account_data):
            acc_inventory_data[nhi["username"]] = nhi
        logger.info("nhis %d", len(acc_inventory_data.get("nhis", {})))

    def _fetch_nhis(self, provider_id: str, provider_data: dict) -> dict:
        for nhi in self.provider_nhis_itr(provider_id, provider_data):
            self.provider_map[provider_id]["nhis"][nhi["username"]] = nhi
        logger.info("nhis %d", len(self.provider_map[provider_id]["nhis"]))

    def as_identities_base_fn(self, filters: dict, page_size: int, skip: int) -> Generator[list, None, None]:
        """Fetch identities with username, id, and name."""
        logger.debug("Fetching identities with filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identities(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.IdentitiesConnection.edges.select(
                    ds.IdentityEdge.node.select(
                        ds.Identity.id(),
                        ds.Identity.name(),
                        ds.Identity.username(),
                        ds.Identity.email(),
                        ds.Identity.state(),
                        ds.Identity.type()
                    )
                ),
                ds.IdentitiesConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds)
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identityNodes = response["data"]["Identities"]["edges"]
        identities = [node["node"] for node in identityNodes]
        logger.debug("num identities returned %s", len(identities))
        return identities

    def identities_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        """Iterate through identities."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_identities_base_fn, filters)
        for identity in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield identity




    def as_events_base_fn(self, filters: dict, page_size: int, skip: int) -> Generator[list, None, None]:
        """Fetch events with username, id, and name."""
        logger.debug("Fetching events with filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.AndromedaEvents(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.AndromedaEventsConnection.edges.select(
                    ds.AndromedaEventsEdge.node.select(
                        *gql_snippets.list_trivial_fields_AndromedaEventsNode(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        if response.get("errors"):
            logger.error("errors in the response %s", response["errors"])
        eventNodes = response["data"]["AndromedaEvents"]["edges"]
        events = []
        for node in eventNodes:
            try:
                event = node["node"]
                events.append(event)
            except KeyError as e:
                logger.error("error unpacking event %s\n %s", e, event)
                continue
            except Exception as e:
                logger.error("error unpacking event %s\n %s", e, event)
                raise e
        logger.debug("num events returned %s", len(events))
        return events

    def as_events_itr(self, filters: dict = None, page_size: int = None) -> Generator[dict, None, None]:
        """Iterate through events."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_events_base_fn, filters)
        for event in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield event

    def as_recommendations_base_fn(self, filters: dict, page_size: int, skip: int) -> Generator[list, None, None]:
        """Fetch events with username, id, and name."""
        logger.debug("Fetching events with filters %s page_size %s skip %s",
                    filters, page_size, skip)
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Recommendations(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip},
            ).select(
                ds.RecommendationConnection.edges.select(
                    ds.RecommendationEdge.node.select(
                        *gql_snippets.list_trivial_fields_RecommendationNode(ds),
                        ds.RecommendationNode.origin.select(
                            *gql_snippets.list_trivial_fields_RecommendationOrigin(ds),
                        ) # Existing provider fields
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        if response.get("errors"):
            logger.error("errors in the response %s", response["errors"])
        recommendationNodes = response["data"]["Recommendations"]["edges"]
        recommendations = [r['node'] for r in recommendationNodes]
        logger.debug("num events returned %s", len(recommendations))
        return recommendations

    def as_recommendations_itr(self, filters: dict = None, page_size: int = None,
                               skip: int = 0) -> Generator[dict, None, None]:
        """Iterate through recommendations.

        :param skip: row to start at, applied server-side.
        """
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(
            self.as_recommendations_base_fn, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def identity_id_from_user_id(self, api_session: requests.Session, api_utils: APIUtils,
        access_request_user_id: str) -> str:
        """
        fetch the users using the id and extract identity id from the user details.
        """
        user = next(self.as_users_itr(filters={'id': {'equals': access_request_user_id}}))
        return user['identityId']

    def as_tenant_departments_base_fn(self, filters: dict,
            page_size: int, skip: int) -> list:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.TenantData.select(
                ds.TenantData.departments(
                    filters=filters,
                    pageArgs={"pageSize": page_size, "skip": skip}
                ).select(
                    # No pageInfo: selecting it makes the resolver run a count over every
                    # identity of the tenant on each page, and nothing here reads it.
                    ds.DepartmentDataConnection.edges.select(
                        ds.DepartmentDataEdge.node.select(
                            *gql_snippets.list_trivial_fields_DepartmentData(ds),
                        ),
                    ),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        edges = response["data"]["TenantData"]["departments"]["edges"]
        items = [node["node"] for node in edges]
        logger.debug("num departments returned %s: items %s", len(items), items)
        return items

    def as_tenant_departments_itr(self, filters=None, page_size: int = None,
            skip: int = 0) -> Generator[dict, None, None]:
        """:param skip: row to start at among the matching departments, applied server-side."""
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching departments for filters %s", filters)
        partial_fn_itr = functools.partial(self.as_tenant_departments_base_fn, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_user_attribute_values_base_fn(self, key: str, value_filters: dict,
            page_size: int, skip: int) -> list:
        ds = DSLSchema(self.gql_client.schema)
        # The key and its values must name the same identity type, or an NHI key is not found.
        key_filters = {"key": {"equals": key}}
        if "identityType" in value_filters:
            key_filters["identityType"] = value_filters["identityType"]
        query = dsl_gql(DSLQuery(
            ds.Query.UserAttributes(
                filters=key_filters
            ).select(
                ds.UserAttributeKeysConnection.edges.select(
                    ds.UserAttributeKeyEdge.node.select(
                        ds.UserAttributeKeyEntry.key,
                        ds.UserAttributeKeyEntry.values(
                            pageArgs={"pageSize": page_size, "skip": skip},
                            filters=value_filters,
                        ).select(
                            ds.UserAttributeKeyValuesConnection.edges.select(
                                ds.UserAttributeKeyValueEdge.node.select(
                                    *gql_snippets.list_trivial_fields_UserAttributeKeyValueEntry(ds),
                                ),
                            ),
                            ds.UserAttributeKeyValuesConnection.pageInfo.select(
                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                            ),
                        ),
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        attr_edges = response["data"]["UserAttributes"]["edges"]
        if not attr_edges:
            return []
        value_edges = attr_edges[0]["node"]["values"]["edges"]
        items = [edge["node"] for edge in value_edges]
        logger.debug("key=%s num values returned %s", key, len(items))
        return items

    def as_user_attribute_value_counts_base_fn(self, key: str, value_filters: dict,
            page_size: int, skip: int) -> tuple[list, int]:
        """One page of ``{"value", "identityCount"}`` for an attribute key, most identities
        first, and the number of distinct values (pageInfo.count, computed by the same SQL)."""
        ds = DSLSchema(self.gql_client.schema)
        key_filters = {"key": {"equals": key}}
        if "identityType" in value_filters:
            key_filters["identityType"] = value_filters["identityType"]
        query = dsl_gql(DSLQuery(
            ds.Query.UserAttributes(
                filters=key_filters
            ).select(
                ds.UserAttributeKeysConnection.edges.select(
                    ds.UserAttributeKeyEdge.node.select(
                        ds.UserAttributeKeyEntry.key,
                        ds.UserAttributeKeyEntry.valueCounts(
                            pageArgs={"pageSize": page_size, "skip": skip},
                            filters=value_filters,
                        ).select(
                            ds.UserAttributeValueCountsConnection.edges.select(
                                ds.UserAttributeValueCountEdge.node.select(
                                    ds.UserAttributeValueCount.value,
                                    ds.UserAttributeValueCount.identityCount,
                                ),
                            ),
                            ds.UserAttributeValueCountsConnection.pageInfo.select(
                                ds.PageInfo.count,
                            ),
                        ),
                    ),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        attr_edges = response["data"]["UserAttributes"]["edges"]
        if not attr_edges:
            return [], 0
        counts = attr_edges[0]["node"]["valueCounts"]
        items = [edge["node"] for edge in counts["edges"]]
        total = (counts.get("pageInfo") or {}).get("count") or 0
        logger.debug("key=%s value counts returned %s of %s", key, len(items), total)
        return items, total

    def as_user_attribute_value_counts_itr(self, key: str, value_filters: dict | None = None,
            page_size: int = None, skip: int = 0,
            identity_type: str | None = None) -> Generator[dict, None, None]:
        """Every value of an attribute key with its identity count, most identities first.
        :param skip: row to start at, applied server-side.
        :param identity_type: HUMAN or SERVICE; unset means HUMAN."""
        page_size = page_size if page_size else self.default_page_size
        effective_filters = dict(value_filters or {})
        if identity_type:
            effective_filters["identityType"] = {"equals": identity_type}
        partial_fn_itr = functools.partial(
            self.as_user_attribute_value_counts_base_fn, key, effective_filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_user_attribute_values_itr(self, key: str, value_filters: dict | None = None,
            page_size: int = None, skip: int = 0,
            identity_type: str | None = None) -> Generator[dict, None, None]:
        """:param skip: row to start at among the key's values, applied server-side.
        :param identity_type: HUMAN or SERVICE; unset means HUMAN."""
        page_size = page_size if page_size else self.default_page_size
        effective_filters = {}
        if value_filters:
            effective_filters.update(value_filters)
        if identity_type:
            effective_filters["identityType"] = {"equals": identity_type}
        logger.debug("Fetching user attribute values key=%s value_filters=%s", key, effective_filters)
        partial_fn_itr = functools.partial(self.as_user_attribute_values_base_fn, key, effective_filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_user_attributes_base_fn(self, filters: dict | None,
            page_size: int, skip: int) -> list:
        ds = DSLSchema(self.gql_client.schema)
        # Query.UserAttributes accepts filters.value but its resolver ignores it —
        # a value search there returns every key unnarrowed. The nested values
        # connection *does* honour it, so push the value predicate down there.
        # Keys with no matching value come back with values: [] and are dropped in
        # as_user_attributes_itr, NOT here: as_gql_generic_itr ends pagination on
        # len(items) < page_size, so this function must return one item per key.
        value_filter = {"value": filters["value"]} if filters and "value" in filters else None
        # The values of an NHI key are NHI values; without the type they read as human ones.
        if filters and "identityType" in filters:
            value_filter = {**(value_filter or {}), "identityType": filters["identityType"]}
        values_args = {"pageArgs": {"pageSize": 10}}
        if value_filter:
            values_args["filters"] = value_filter
        query = dsl_gql(DSLQuery(
            ds.Query.UserAttributes(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip}
            ).select(
                ds.UserAttributeKeysConnection.edges.select(
                    ds.UserAttributeKeyEdge.node.select(
                        ds.UserAttributeKeyEntry.key,
                        ds.UserAttributeKeyEntry.values(
                            **values_args,
                        ).select(
                            ds.UserAttributeKeyValuesConnection.edges.select(
                                ds.UserAttributeKeyValueEdge.node.select(
                                    ds.UserAttributeKeyValueEntry.value
                                ),
                            ),
                            ds.UserAttributeKeyValuesConnection.pageInfo.select(
                                *gql_snippets.list_trivial_fields_PageInfo(ds),
                            ),
                        ),
                    ),
                ),
                ds.UserAttributeKeysConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        attr_edges = response["data"]["UserAttributes"]["edges"]
        items = [
            {
                "key": edge["node"]["key"],
                "values": [v["node"]["value"] for v in edge["node"]["values"]["edges"]],
            }
            for edge in attr_edges
        ]
        logger.debug("filters=%s num user attributes returned %s", filters, len(items))
        return items

    def as_user_attributes_itr(self, filters: dict | None = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """Iterate user attribute keys and their values.

        With filters={"value": {...}} only keys having at least one matching value
        are yielded, and each yielded item's "values" holds just the matches. The
        drop happens here rather than in the base fn so paging stays correct.
        """
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching user attributes filters=%s", filters)
        value_filtered = bool(filters and "value" in filters)
        partial_fn_itr = functools.partial(self.as_user_attributes_base_fn, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            if value_filtered and not item["values"]:
                continue
            yield item

    def as_scopes_base_fn(self, filters: dict | None,
            page_size: int, skip: int) -> list:
        ds = DSLSchema(self.gql_client.schema)

        scope_folder_fragment = DSLInlineFragment()
        scope_folder_fragment.on(ds.FolderScopeData)

        scope_account_fragment = DSLInlineFragment()
        scope_account_fragment.on(ds.AccountScopeData)

        scope_rg_fragment = DSLInlineFragment()
        scope_rg_fragment.on(ds.ResourceGroupScopeData)

        scope_resource_fragment = DSLInlineFragment()
        scope_resource_fragment.on(ds.ResourceScopeData)

        scope_agent_fragment = DSLInlineFragment()
        scope_agent_fragment.on(ds.AgentConnectionScopeData)

        query = dsl_gql(DSLQuery(
            ds.Query.Scopes(
                filters=filters,
                pageArgs={"pageSize": page_size, "skip": skip}
            ).select(
                ds.ScopeConnection.edges.select(
                    ds.ScopeEdge.node.select(
                        DSLMetaField("__typename"),
                        scope_folder_fragment.select(
                            *gql_snippets.list_trivial_fields_FolderScopeData(ds),
                            DSLMetaField("__typename"),
                        ),
                        scope_account_fragment.select(
                            *gql_snippets.list_trivial_fields_AccountScopeData(ds),
                            DSLMetaField("__typename"),
                        ),
                        scope_rg_fragment.select(
                            *gql_snippets.list_trivial_fields_ResourceGroupScopeData(ds),
                            DSLMetaField("__typename"),
                        ),
                        scope_resource_fragment.select(
                            *gql_snippets.list_trivial_fields_ResourceScopeData(ds),
                            DSLMetaField("__typename"),
                        ),
                        scope_agent_fragment.select(
                            *gql_snippets.list_trivial_fields_AgentConnectionScopeData(ds),
                            DSLMetaField("__typename"),
                        ),
                    ),
                ),
                ds.ScopeConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        scope_edges = response["data"]["Scopes"]["edges"]
        items = [edge["node"] for edge in scope_edges]
        logger.debug("filters=%s num scopes returned %s", filters, len(items))
        return items

    def as_scopes_itr(self, filters: dict | None = None,
            page_size: int = None, skip: int = 0) -> Generator[dict, None, None]:
        """:param skip: row to start at, applied server-side."""
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching scopes filters=%s", filters)
        partial_fn_itr = functools.partial(self.as_scopes_base_fn, filters)
        yield from self.as_gql_generic_itr(partial_fn_itr, page_size=page_size, start_skip=skip)

    def as_agents_base_fn(self, filters: dict | None,
            page_size: int = 100, skip: int = 0) -> list:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Agents(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.AgentsConnection.edges.select(
                    ds.AgentEdge.node.select(
                        *gql_snippets.list_trivial_fields_Agent(ds),
                    ),
                ),
                ds.AgentsConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        agent_edges = response["data"]["Agents"]["edges"]
        agents = [edge["node"] for edge in agent_edges]
        logger.debug("filters=%s num agents returned %s", filters, len(agents))
        return agents

    def as_agents_itr(self, filters: dict | None = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """Get all AI agents from the inventory."""
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching agents filters=%s", filters)
        partial_fn_itr = functools.partial(self.as_agents_base_fn, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def fetch_tool_applications_page(self, filters: dict | None,
                                     page_size: int, skip: int) -> tuple:
        """One page of agent tool applications, flattened for an LLM, plus pageInfo.count.

        Owners are capped at TOOL_APPLICATION_OWNERS_PAGE_SIZE with their full count in
        `owners_count`. agentAccessSummary is flattened into the row.
        """
        ds = DSLSchema(self.gql_client.schema)
        summary = ds.ToolApplicationAgentAccessSummary
        query = dsl_gql(DSLQuery(
            ds.Query.ToolApplications(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters,
            ).select(
                ds.ToolApplicationsConnection.edges.select(
                    ds.ToolApplicationEdge.node.select(
                        ds.ToolApplication.id,
                        ds.ToolApplication.name,
                        ds.ToolApplication.toolType,
                        ds.ToolApplication.provenance,
                        ds.ToolApplication.origin,
                        ds.ToolApplication.discoverySources,
                        ds.ToolApplication.criticality,
                        ds.ToolApplication.computedCriticality,
                        ds.ToolApplication.applicationUnused,
                        ds.ToolApplication.applicationLastUsedAt,
                        ds.ToolApplication.agentAccessSummary.select(
                            summary.numAgents, summary.numActiveAgents,
                            summary.numSharedCredentials, summary.numRoles,
                            summary.maxBlastRisk, summary.maxRiskLevel,
                        ),
                        ds.ToolApplication.owners(
                            pageArgs={"pageSize": TOOL_APPLICATION_OWNERS_PAGE_SIZE},
                        ).select(
                            ds.OwnersConnection.edges.select(
                                ds.OwnersEdge.node.select(
                                    ds.Owners.identity.select(
                                        ds.Identity.id, ds.Identity.name, ds.Identity.email,
                                    ),
                                ),
                            ),
                            ds.OwnersConnection.pageInfo.select(ds.PageInfo.count),
                        ),
                    ),
                ),
                ds.ToolApplicationsConnection.pageInfo.select(ds.PageInfo.count),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        connection = (response.get("data") or {}).get("ToolApplications") or {}
        rows = []
        for edge in connection.get("edges") or []:
            node = dict(edge.get("node") or {})
            node.update(node.pop("agentAccessSummary", None) or {})
            owners = node.pop("owners", None) or {}
            node["owners"] = [
                (owner_edge.get("node") or {}).get("identity") or {}
                for owner_edge in owners.get("edges") or []
            ]
            node["owners_count"] = (owners.get("pageInfo") or {}).get("count") or len(node["owners"])
            rows.append(node)
        return rows, (connection.get("pageInfo") or {}).get("count")

    # ------------------------------------------------------------------------------
    # AI agent posture reads (Cosmos AISPM tools). Each returns plain dicts shaped for
    # an LLM.
    #
    # Selections are declared as specs and built by _select from the caller's OWN
    # introspected schema: the apiserver hides fields a role may not read from that
    # role's introspection (a USER's Agent type has no riskLevel), so asking for one
    # would fail before the request is sent. A field the schema lists but the server
    # still refuses comes back null under execute_allow_partial; its dotted path is
    # returned beside the rows. Either way the caller says some fields were withheld.
    # ------------------------------------------------------------------------------

    def _select(self, ds: DSLSchema, type_name: str, spec) -> list:
        """DSL selections for `type_name`, keeping only fields the caller's schema has.

        Each spec item is a field name, or (name, args or None, child type, child spec).
        A nested field none of whose children survive is dropped too.
        """
        schema = self.gql_client.schema
        selections = []
        for item in spec:
            if isinstance(item, str):
                if has_field(schema, type_name, item):
                    selections.append(getattr(getattr(ds, type_name), item))
                continue
            name, args, child_type, child_spec = item
            if not has_field(schema, type_name, name):
                continue
            children = self._select(ds, child_type, child_spec)
            if not children:
                continue
            field = getattr(getattr(ds, type_name), name)
            if args:
                field = field(**args)
            selections.append(field.select(*children))
        return selections

    def _trivial(self, ds: DSLSchema, snippet_fn: Callable[[DSLSchema], Iterable]) -> list:
        """`snippet_fn(ds)`'s fields, minus those the caller's schema lacks.

        The apiserver hides fields a role may not read from that role's introspection.
        The generated list_trivial_fields_<Type> touches each as ds.<Type>.<field>, and
        gql's DSL raises AttributeError on a missing one while the query is built, before
        any request is sent. Relies on the generated functions only doing attribute
        access (scripts/codegen/templates/python/graphql_query_snippets_template.py.j2).
        """
        schema = self.gql_client.schema

        class _Type:
            def __init__(self, type_name: str):
                self._type_name = type_name

            def __getattr__(self, field: str):
                if has_field(schema, self._type_name, field):
                    return getattr(getattr(ds, self._type_name), field)
                return None

        class _Ds:
            def __getattr__(self, type_name: str) -> _Type:
                return _Type(type_name)

        return [f for f in snippet_fn(_Ds()) if f is not None]

    def _withheld(self, type_name: str, spec) -> list:
        """Top-level names in `spec` the caller's schema does not show (role-hidden)."""
        schema = self.gql_client.schema
        names = [item if isinstance(item, str) else item[0] for item in spec]
        return [n for n in names if not has_field(schema, type_name, n)]

    def _run_query(self, ds: DSLSchema, query_name: str, root, args: dict, type_name: str,
                   spec):
        """Run one top-level query with a role-filtered selection.

        `root` is a zero-argument callable returning the literal ds.Query.<name> field.
        It stays a literal at every call site so tool RBAC attribution
        (tools_common/tool_gql_inference.py) can read which query a method issues, and it
        is only called once the caller's schema is known to have the query.

        Returns (data, incomplete_paths, withheld_fields); data is None when the caller's
        schema has no such query at all (an admin-only query for a USER, or an older
        server)."""
        if not has_field(self.gql_client.schema, "Query", query_name):
            return None, [], []
        selections = self._select(ds, type_name, spec)
        if not selections:  # the role sees the query but none of the fields asked for
            return None, [], []
        query = dsl_gql(DSLQuery(root()(**args).select(*selections)))
        data, incomplete = execute_allow_partial(self.gql_client, query)
        return data.get(query_name) or {}, incomplete, []

    @staticmethod
    def _connection(edge_type: str, node_type: str, node_spec, page_info: bool = True):
        spec = [("edges", None, edge_type, [("node", None, node_type, node_spec)])]
        if page_info:
            spec.append(("pageInfo", None, "PageInfo", ["count"]))
        return spec

    @staticmethod
    def _owner_emails(owners: dict | None) -> list:
        return [((edge.get("node") or {}).get("identity") or {}).get("email")
                for edge in (owners or {}).get("edges") or []
                if ((edge.get("node") or {}).get("identity") or {}).get("email")]

    def _agent_list_spec(self) -> list:
        owners = ("owners", {"pageArgs": {"pageSize": AGENT_LIST_OWNERS_PAGE_SIZE}},
                  "OwnersConnection", self._connection(
                      "OwnersEdge", "Owners", [("identity", None, "Identity", ["email"])]))
        ops = ("opsInsights", None, "AgentOpsInsightData",
               ["type", "level", "category", "isAccepted"])
        return list(AGENT_LIST_FIELDS) + list(AGENT_OPTIONAL_FIELDS) + [ops, owners]

    def _agents_query(self, ds: DSLSchema, filters, page_size: int, skip: int, node_spec,
                      root):
        """Agents(filters, pageArgs) with a role-filtered node selection.

        Returns (connection or None, incomplete, withheld)."""
        spec = self._connection("AgentEdge", "Agent", node_spec)
        connection, incomplete, _ = self._run_query(
            ds, "Agents", root,
            {"pageArgs": {"pageSize": page_size, "skip": skip}, "filters": filters},
            "AgentsConnection", spec)
        # Optional fields are absent on older servers for every role: not withheld.
        withheld = [n for n in self._withheld("Agent", node_spec)
                    if n not in AGENT_OPTIONAL_FIELDS]
        return connection, incomplete, withheld

    def fetch_agents_page(self, filters: dict | None, page_size: int,
                          skip: int = 0) -> tuple:
        """One page of AI agents with their posture findings and owners.

        Returns (rows, total, restricted): `restricted` lists the fields left out for the
        caller's role (hidden from its schema, or refused by the server). Each row is the
        scalar fields in AGENT_LIST_FIELDS the role may read, `opsInsights` (type, level,
        category, isAccepted), the first AGENT_LIST_OWNERS_PAGE_SIZE owner emails,
        `owners_count` and `knowledge_bases_count`.
        """
        ds = DSLSchema(self.gql_client.schema)
        # Only the count of knowledge bases / data stores: kept out of _agent_list_spec
        # because the detail query selects the same field with its own page size.
        kb_count = ("knowledgeBases", {"pageArgs": {"pageSize": 1}}, "KnowledgeBaseConnection",
                    [("pageInfo", None, "PageInfo", ["count"])])
        connection, incomplete, withheld = self._agents_query(
            ds, filters, page_size, skip, self._agent_list_spec() + [kb_count],
            lambda: ds.Query.Agents)
        rows = []
        for edge in (connection or {}).get("edges") or []:
            node = dict(edge.get("node") or {})
            if "owners" in node:
                owners = node.pop("owners", None)
                node["owners"] = self._owner_emails(owners)
                node["owners_count"] = ((owners or {}).get("pageInfo") or {}).get("count")
            if "knowledgeBases" in node:
                kbs = node.pop("knowledgeBases", None)
                node["knowledge_bases_count"] = ((kbs or {}).get("pageInfo") or {}).get("count")
            rows.append(node)
        restricted = sorted(set(withheld) | {p.split(".")[-1] for p in incomplete
                                             if not p.split(".")[-1].isdigit()})
        return rows, ((connection or {}).get("pageInfo") or {}).get("count"), restricted

    def _agent_detail_spec(self) -> list:
        page = {"pageArgs": {"pageSize": AGENT_DETAIL_NESTED_PAGE_SIZE}}
        c = self._connection
        return self._agent_list_spec()[:-1] + [
            "description", "createdAt",
            ("owners", page, "OwnersConnection",
             c("OwnersEdge", "Owners", [("identity", None, "Identity", ["email"])])),
            ("excessiveAgencyExplanation", None, "AgentExcessiveAgencyExplanation", [
                "hasExcessiveAgency", "drivingApplicationName", "bound",
                ("applications", None, "AgentExcessiveAgencyApplication", [
                    "applicationName", "state", "agentCapability", "accessorReach",
                    "realizable", "capabilityMeasured"]),
            ]),
            ("applications", page, "AgentApplicationsConnection", [
                ("edges", None, "AgentApplicationsEdge", [
                    ("toolApplication", None, "ToolApplication", ["id", "name", "toolType"]),
                    ("agentApplicationInfo", None, "AgentApplicationInfo", [
                        ("connection", None, "ToolApplicationConnectionSummary",
                         ["name", "authType"]),
                        ("connectors", None, "AgentConnector",
                         ["name", "authType", "credentialMode", "isShared", "transport",
                          "status"]),
                    ]),
                ]),
                ("pageInfo", None, "PageInfo", ["count"]),
            ]),
            ("topTools", {"pageArgs": {"pageSize": 10}}, "AgentTopTools", [
                ("tools", None, "AgentToolUsage",
                 ["toolName", "applicationName", "callCount", "lastUsed"])]),
            ("usersWithAccess", {"pageArgs": {"pageSize": 10}}, "UserConnection",
             c("UserEdge", "User", ["username"])),
            ("models", page, "AgentModelsConnection",
             c("AgentModelEdge", "AgentModel", ["name", "version", "provider", "kind"],
               page_info=False)),
            ("knowledgeBases", page, "KnowledgeBaseConnection",
             c("KnowledgeBaseEdge", "KnowledgeBase", ["name", "type"])),
            ("skills", page, "AgentSkillConnection",
             c("AgentSkillEdge", "AgentSkill",
               ["name", "riskLevel", "riskReasons", "referencedDomains",
                "referencedMcpServers"])),
            ("publishedChannels", page, "AgentPublishingChannelsConnection",
             c("AgentPublishingChannelEdge", "AgentPublishingChannel", ["channelType", "name"],
               page_info=False)),
            ("registryRecord", None, "AgentRegistryRecord",
             ["sponsorEmail", "firstSeenAt", "lastSeenAt", "revokedAt", "lastError"]),
        ]

    def fetch_agent_detail(self, agent_id: str) -> tuple:
        """Everything Cosmos needs to explain one AI agent.

        Returns (agent or None, restricted). The agent carries the list-row fields plus:
        description, createdAt, excessiveAgencyExplanation (per application),
        applications (tool application, connection, connectors), topTools, users with
        access, models, knowledge bases, skills (with their risk reasons), publishing
        channels, owners and the registry record — each only where the caller's role may
        read it. Nested lists are one page of AGENT_DETAIL_NESTED_PAGE_SIZE with their
        total count. `restricted` names the fields left out for the caller's role.
        """
        ds = DSLSchema(self.gql_client.schema)
        connection, incomplete, withheld = self._agents_query(
            ds, {"id": {"equals": agent_id}}, 1, 0, self._agent_detail_spec(),
            lambda: ds.Query.Agents)
        restricted = sorted(set(withheld) | {p.split(".")[-1] for p in incomplete
                                             if not p.split(".")[-1].isdigit()})
        edges = (connection or {}).get("edges") or []
        if not edges:
            return None, restricted
        return self._flatten_agent_detail(dict(edges[0].get("node") or {})), restricted

    @staticmethod
    def _flatten_agent_detail(node: dict) -> dict:
        """Turn the connection shapes of fetch_agent_detail into lists plus counts.
        Fields the caller's role could not read are absent and stay absent."""
        def nodes(conn: dict | None) -> list:
            return [edge.get("node") for edge in (conn or {}).get("edges") or []
                    if edge.get("node")]

        def total(conn: dict | None):
            return ((conn or {}).get("pageInfo") or {}).get("count")

        if "applications" in node:
            apps = node.pop("applications")
            node["applications"] = [
                {**(edge.get("toolApplication") or {}),
                 "connection": (edge.get("agentApplicationInfo") or {}).get("connection"),
                 "connectors": (edge.get("agentApplicationInfo") or {}).get("connectors") or []}
                for edge in (apps or {}).get("edges") or []]
            node["applications_count"] = total(apps)
        if "topTools" in node:
            node["topTools"] = (node.pop("topTools") or {}).get("tools") or []
        if "usersWithAccess" in node:
            users = node.pop("usersWithAccess")
            node["usersWithAccess"] = [u.get("username") for u in nodes(users)
                                       if u.get("username")]
            node["usersWithAccess_count"] = total(users)
        for key in ("models", "publishedChannels"):
            if key in node:
                node[key] = nodes(node.pop(key))
        for key in ("knowledgeBases", "skills"):
            if key in node:
                conn = node.pop(key)
                node[key] = nodes(conn)
                node[f"{key}_count"] = total(conn)
        if "owners" in node:
            owners = node.pop("owners")
            node["owners"] = AndromedaInventory._owner_emails(owners)
            node["owners_count"] = total(owners)
        return node

    def fetch_data_freshness(self) -> dict:
        """Tenant data freshness: when data was collected and processed, and the
        per-provider sync health (the same read as the app's data-freshness chip).
        Empty when the caller's role cannot read it."""
        ds = DSLSchema(self.gql_client.schema)
        issue = ("issue", None, "DataIssue", ["category", "message", "since"])
        spec = [("processingStatus", None, "TenantDataProcessingStatus", [
            ("dataFreshness", None, "TenantDataFreshness", [
                "collectedAt", "processedAt", "processingState", "health", "updating", issue,
                "sourcesTotal", "sourcesUpToDate", "sourcesNeedingAttention",
                ("sources", None, "DataSourceFreshness", [
                    "providerId", "providerName", "providerType",
                    ("freshness", None, "DataFreshness", [
                        "health", "collectedAt", "pendingCollectedAt", "lastAttemptAt", issue]),
                ]),
            ]),
        ])]
        data, _, _ = self._run_query(ds, "TenantData", lambda: ds.Query.TenantData, {},
                                     "TenantData", spec)
        return ((data or {}).get("processingStatus") or {}).get("dataFreshness") or {}

    def _paged_rows(self, ds: DSLSchema, query_name: str, root, connection_type: str,
                    edge_type: str, node_type: str, node_spec, filters, page_size: int,
                    skip: int) -> tuple:
        """One page of a top-level connection query. Returns (rows, total); ([], None)
        when the caller's schema has no such query."""
        data, _, _ = self._run_query(
            ds, query_name, root, {"pageArgs": {"pageSize": page_size, "skip": skip},
                                   "filters": filters},
            connection_type, self._connection(edge_type, node_type, node_spec))
        rows = [edge.get("node") for edge in (data or {}).get("edges") or [] if edge.get("node")]
        return rows, ((data or {}).get("pageInfo") or {}).get("count")

    def fetch_gateway_events_page(self, filters: dict | None, page_size: int,
                                  skip: int = 0) -> tuple:
        """One page of agent gateway events (tool calls through the Andromeda gateway),
        newest first as the server returns them. Returns (rows, total)."""
        ds = DSLSchema(self.gql_client.schema)
        return self._paged_rows(ds, "GatewayEvents", lambda: ds.Query.GatewayEvents, "GatewayEventsConnection",
                                "GatewayEventEdge", "GatewayEvent", [
                                    "timestamp", "agentId", "agentName", "applicationId",
                                    "applicationName", "toolName", "status", "outcome",
                                    "errorReason", "policyId", "delegatorSubject",
                                    "credentialMode", "gatewayId", "sessionId", "latencyMs"],
                                filters, page_size, skip)

    def fetch_agent_access_policies_page(self, filters: dict | None, page_size: int,
                                         skip: int = 0) -> tuple:
        """One page of agent access policies (per application, per tool) with their
        tool effects and guardrails. Returns (rows, total)."""
        ds = DSLSchema(self.gql_client.schema)
        return self._paged_rows(ds, "AgentAppAccessPolicies", lambda: ds.Query.AgentAppAccessPolicies, "AgentAppAccessPolicyConnection",
                                "AgentAppAccessPolicyEdge", "AgentAppAccessPolicy", [
                                    "id", "name", "kind", "origin", "applicationId",
                                    "applicationName", "blastRisk", "blastRiskLevel",
                                    "exceedsApplicationDefault", "toolsExceedingDefault",
                                    "updatedAt",
                                    ("actions", None, "McpToolAction", ["name", "effect"]),
                                    ("guardrails", None, "McpToolGuardrail",
                                     ["tool", "paramPath", "operator", "values", "outcome",
                                      "message"]),
                                ], filters, page_size, skip)

    def fetch_agent_assignments_page(self, filters: dict | None, page_size: int,
                                     skip: int = 0) -> tuple:
        """One page of agent policy assignments: which policy or bundle is bound to
        which agents (runtime principal) and users (subject), and where the binding
        came from (authored, bundle, discovered on the platform, owned agents).
        Returns (rows, total)."""
        ds = DSLSchema(self.gql_client.schema)
        rows, total = self._paged_rows(
            ds, "AgentConfiguredAssignments", lambda: ds.Query.AgentConfiguredAssignments,
            "AgentConfiguredAssignmentConnection",
            "AgentConfiguredAssignmentEdge", "AgentConfiguredAssignment", [
                "policyId", "policyName", "bundleId", "bundleName", "bindingSource",
                "runtimePrincipalName", "runtimePrincipalType", "subjectPrincipalName",
                "subjectPrincipalType", "blastRisk", "syncStatus",
                ("toolApplication", None, "ToolApplication", ["id", "name"]),
            ], filters, page_size, skip)
        for node in rows:
            app = node.pop("toolApplication", None) or {}
            node["applicationId"], node["applicationName"] = app.get("id"), app.get("name")
        return rows, total

    def has_agent_policy_usage(self) -> bool:
        """Whether this apiserver serves agent access-policy usage to this caller."""
        return has_field(self.gql_client.schema, "Query", "AgentAccessPolicyUsageSummaries")

    _POLICY_USAGE_SUMMARY_FIELDS = (
        "policyId", "policyName", "applicationId", "callCount", "allowedCount",
        "deniedCount", "jitCount", "lastUsed", "toolsGranted", "toolsUsed",
        "bindingsTotal", "bindingsUsed", "distinctAgents", "unused", "origin",
        ("opsInsights", None, "PolicyOpsInsightData", ["type", "level"]),
    )

    def fetch_agent_policy_usage_summaries(self, application_id: str | None,
                                           window_days: int) -> dict:
        """Usage of every agent access policy (optionally one application's) over the
        last `window_days`, computed from gateway events, with the policy insights
        (Over-Privileged, Unused, Unused / No Resource Scope)."""
        ds = DSLSchema(self.gql_client.schema)
        args = {"windowDays": window_days}
        if application_id:
            args["applicationId"] = application_id
        data, _, _ = self._run_query(
            ds, "AgentAccessPolicyUsageSummaries",
            lambda: ds.Query.AgentAccessPolicyUsageSummaries, args,
            "AgentAccessPolicyUsageSummariesResponse",
            [("policies", None, "AgentAccessPolicyUsageSummary",
              list(self._POLICY_USAGE_SUMMARY_FIELDS)), "windowStart", "dataSince"])
        return data or {}

    def fetch_agent_policy_usage(self, policy_id: str, window_days: int) -> dict:
        """One agent access policy's usage broken down by tool, binding and resource."""
        ds = DSLSchema(self.gql_client.schema)
        data, _, _ = self._run_query(
            ds, "AgentAccessPolicyUsage", lambda: ds.Query.AgentAccessPolicyUsage,
            {"policyId": policy_id, "windowDays": window_days},
            "AgentAccessPolicyUsageResponse", [
                ("summary", None, "AgentAccessPolicyUsageSummary",
                 list(self._POLICY_USAGE_SUMMARY_FIELDS)),
                ("tools", None, "AgentAccessPolicyToolUsage",
                 ["toolName", "granted", "effect", "callCount", "allowedCount", "deniedCount",
                  "jitCount", "lastUsed", "unused"]),
                ("bindings", None, "AgentAccessPolicyBindingUsage",
                 ["bindingId", "agentId", "agentGroupId", "userGroupId", "callCount",
                  "lastUsed", "distinctAgents", "unused"]),
                ("resources", None, "AgentAccessPolicyResourceUsage",
                 ["resourcePath", "withinPolicyScope", "callCount", "lastUsed"]),
                "unusedResourceScopes", "windowStart", "dataSince",
            ])
        return data or {}

    def fetch_agent_identities_page(self, filters: dict | None, page_size: int,
                                    skip: int = 0) -> tuple:
        """One page of the identities AI agents run as (service accounts, app
        registrations, keys), with risk and the shared / over-privileged / inactive
        flags. Returns (rows, total)."""
        ds = DSLSchema(self.gql_client.schema)
        rows, total = self._paged_rows(
            ds, "AgentIdentities", lambda: ds.Query.AgentIdentities,
            "AgentIdentitiesConnection", "AgentIdentityEdge",
            "AgentIdentity", [
                "id", "name", "type", "state", "riskLevel", "blastRisk", "blastRiskLevel",
                "lastActivityAt", "activityCount",
                ("significanceData", None, "AgentIdentitySignificanceData",
                 ["isSharedAcrossAgents", "isOverprivileged", "hasAdminPrivileges",
                  "hasPrivilegeLeak", "isInactive"]),
            ], filters, page_size, skip)
        for node in rows:
            node.update(node.pop("significanceData", None) or {})
        return rows, total

    def has_application_discovered_tools(self) -> bool:
        """Whether this apiserver serves ToolApplication.discoveredTools to this caller."""
        return has_field(self.gql_client.schema, "ToolApplication", "discoveredTools")

    def fetch_application_discovered_tools(self, application_id: str,
                                           page_size: int = 100) -> tuple:
        """The tools the platform's own (inventory-discovered) policies grant agents on
        one application, deduplicated by name, with the agents granted each tool, its
        risk and access level. Returns (rows, total)."""
        ds = DSLSchema(self.gql_client.schema)
        tools_spec = ("discoveredTools", {"pageArgs": {"pageSize": page_size}},
                      "ToolApplicationDiscoveredToolsConnection",
                      self._connection("ToolApplicationDiscoveredToolEdge",
                                       "ToolApplicationDiscoveredTool",
                                       ["name", "accessLevel", "riskLevel",
                                        ("agents", None, "ToolApplicationDiscoveredToolAgent",
                                         ["id", "name"])]))
        rows, _ = self._paged_rows(ds, "ToolApplications", lambda: ds.Query.ToolApplications, "ToolApplicationsConnection",
                                   "ToolApplicationEdge", "ToolApplication", [tools_spec],
                                   {"id": {"equals": application_id}}, 1, 0)
        if not rows:
            return [], 0
        tools = rows[0].get("discoveredTools") or {}
        found = [edge.get("node") for edge in tools.get("edges") or [] if edge.get("node")]
        return found, (tools.get("pageInfo") or {}).get("count")

    def fetch_events_page(self, filters: dict | None, page_size: int,
                          skip: int = 0) -> tuple:
        """One page of Andromeda events (audit and system events) with the total.
        Returns (rows, total)."""
        ds = DSLSchema(self.gql_client.schema)
        return self._paged_rows(ds, "AndromedaEvents", lambda: ds.Query.AndromedaEvents, "AndromedaEventsConnection",
                                "AndromedaEventsEdge", "AndromedaEventsNode", [
                                    "time", "name", "type", "subtype", "level", "actor",
                                    "actingVia", "eventPrimaryKey", "data"],
                                filters, page_size, skip)

    def as_resources_base_fn(self, filters: dict | None,
            page_size: int = 100, skip: int = 0) -> list:
        """Read resources through the same Resources query the Resources explorer view uses.

        Requests only id, name, type and the owning provider. The explorer view's grid reads
        more fields, and no caller here needs them.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Resources(
                pageArgs={"pageSize": page_size, "skip": skip},
                filters=filters
            ).select(
                ds.ResourceConnection.edges.select(
                    ds.ResourceEdge.node.select(
                        ds.Resource.id,
                        ds.Resource.name,
                        ds.Resource.type,
                        ds.Resource.providerId,
                        ds.Resource.providerName,
                    ),
                ),
                ds.ResourceConnection.pageInfo.select(
                    *gql_snippets.list_trivial_fields_PageInfo(ds),
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        resource_edges = response["data"]["Resources"]["edges"]
        resources = [edge["node"] for edge in resource_edges]
        logger.debug("filters=%s num resources returned %s", filters, len(resources))
        return resources

    def as_resources_itr(self, filters: dict | None = None,
            page_size: int = None) -> Generator[dict, None, None]:
        page_size = page_size if page_size else self.default_page_size
        logger.debug("Fetching resources filters=%s", filters)
        partial_fn_itr = functools.partial(self.as_resources_base_fn, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    # -- Entity tag lookups -------------------------------------------------
    # One method per Taggable entity exposed in GQL. Each fetches a single node by
    # id and returns its raw node dict (id, name, tags) or None when not found.
    # The embedded `tags` field is an unbounded [Tag!] with no pageArgs, so the
    # graph resolver (ListTagsForTaggable) returns every tag in one read — no tag
    # pagination is possible or needed. Callers normalise the node for display.

    def get_resource_tags(self, resource_id: str) -> Optional[dict]:
        """Fetch a single resource's id, name and tags by id.

        Args:
            resource_id: Andromeda resource UUID.

        Returns:
            The resource node ``{id, name, tags: [{key, value}]}``, or ``None`` when
            no resource matches the id.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Resources(
                filters={"id": {"equals": resource_id}},
                pageArgs={"pageSize": 1, "skip": 0},
            ).select(
                ds.ResourceConnection.edges.select(
                    ds.ResourceEdge.node.select(
                        ds.Resource.id,
                        ds.Resource.name,
                        ds.Resource.tags.select(ds.Tag.key, ds.Tag.value),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        edges = response["data"]["Resources"]["edges"]
        return edges[0]["node"] if edges else None

    def get_group_tags(self, group_id: str) -> Optional[dict]:
        """Fetch a single group's id, name and tags by id.

        Args:
            group_id: Andromeda group UUID.

        Returns:
            The group node ``{id, name, tags: [{key, value}]}``, or ``None`` when no
            group matches the id.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Groups(
                filters={"id": {"equals": group_id}},
                pageArgs={"pageSize": 1, "skip": 0},
            ).select(
                ds.GroupsConnection.edges.select(
                    ds.GroupDataEdge.node.select(
                        ds.Group.id,
                        ds.Group.name,
                        ds.Group.tags.select(ds.Tag.key, ds.Tag.value),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        edges = response["data"]["Groups"]["edges"]
        return edges[0]["node"] if edges else None

    def get_policy_tags(self, policy_id: str, provider_id: str) -> tuple[Optional[dict], bool]:
        """Fetch a single policy's id, name and tags, scoped to its provider.

        The policy is queried nested under its provider, so a miss can mean either
        the provider or the policy is absent; the second return value disambiguates.

        Args:
            policy_id: Andromeda policy UUID.
            provider_id: Andromeda provider UUID that owns the policy.

        Returns:
            ``(node, provider_found)`` where ``node`` is ``{id, name, tags:
            [{key, value}]}`` or ``None`` when the policy is not found, and
            ``provider_found`` is False only when the provider itself does not exist
            (so a ``None`` node with ``provider_found=True`` means the provider
            exists but has no such policy).
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            # Providers (list), not Provider(id): the singular root raises a 404 error on
            # a missing provider, the list just comes back empty.
            ds.Query.Providers(
                filters={"id": {"equals": provider_id}},
                pageArgs={"pageSize": 1, "skip": 0},
            ).select(
                ds.ProvidersConnection.edges.select(
                    ds.ProviderEdge.node.select(
                        ds.Provider.policies(
                            filters={"id": {"equals": policy_id}},
                            pageArgs={"pageSize": 1, "skip": 0},
                        ).select(
                            ds.PoliciesConnection.edges.select(
                                ds.PolicyEdge.node.select(
                                    ds.Policy.id,
                                    ds.Policy.name,
                                    ds.Policy.tags.select(ds.Tag.key, ds.Tag.value),
                                )
                            )
                        )
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        providers = response["data"]["Providers"]["edges"]
        if not providers:
            return None, False
        edges = providers[0]["node"]["policies"]["edges"]
        return (edges[0]["node"] if edges else None), True

    def get_account_tags(self, account_id: str, provider_id: str) -> Optional[dict]:
        """Fetch a single account's id, name and tags by id and provider.

        Args:
            account_id: Andromeda account UUID.
            provider_id: Andromeda provider UUID that owns the account.

        Returns:
            The account node ``{id, name, tags}`` (tags are raw provider strings), or
            ``None`` when no account matches. A flat lookup, so a miss cannot say
            whether the account or the provider was wrong.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            # Accounts (list), not Account(id): the singular root raises a 404 error on a
            # missing account, the list just comes back empty.
            ds.Query.Accounts(
                providerId=provider_id,
                filters={"id": {"equals": account_id}},
                pageArgs={"pageSize": 1, "skip": 0},
            ).select(
                ds.AccountsConnection.edges.select(
                    ds.AccountEdge.node.select(
                        ds.Account.id,
                        ds.Account.name,
                        ds.Account.tags,
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        edges = response["data"]["Accounts"]["edges"]
        return edges[0]["node"] if edges else None

    def get_resource_group_tags(self, resource_group_id: str, provider_id: str) -> Optional[dict]:
        """Fetch a single resource group's id, name and tags by id and provider.

        Args:
            resource_group_id: Andromeda resource-group UUID.
            provider_id: Andromeda provider UUID that owns the resource group.

        Returns:
            The resource-group node ``{id, name, tags: [{key, values: [...]}]}``
            (tags are multi-value), or ``None`` when no resource group matches.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.ResourceGroups(
                providerId=provider_id,
                filters={"id": {"equals": resource_group_id}},
                pageArgs={"pageSize": 1, "skip": 0},
            ).select(
                ds.ResourceGroupConnection.edges.select(
                    ds.ResourceGroupEdge.node.select(
                        ds.ResourceGroup.id,
                        ds.ResourceGroup.name,
                        ds.ResourceGroup.tags.select(
                            ds.ResourceGroupTag.key,
                            ds.ResourceGroupTag.values,
                        ),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        edges = response["data"]["ResourceGroups"]["edges"]
        return edges[0]["node"] if edges else None

    # --- JML event history (JmlPolicyRuntime) -------------------------------------------
    # An event is one JmlPolicyRuntime: one JML policy evaluated for one user. These reads
    # keep the rest of the data when one nested field fails (a deleted policy or rule is a
    # NotFound error on that field), return the failed paths, and ask for fields newer than
    # the server (skipReason, ruleEvaluationReason) only when its schema has them.

    def get_jml_policy_runtimes(self, filters: dict, page_size: int,
                                skip: int = 0) -> tuple[dict, list[str]]:
        """One page of JML events (newest first) with their trigger, person, status and
        action counts.

        Args:
            filters: JmlPolicyRuntimeFilters shape.
            page_size: Rows for this page (the apiserver rejects more than 100).
            skip: Rows to skip, for paging.

        Returns:
            (connection {pageInfo {count}, edges [{node}]}, incomplete_paths).
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.JmlPolicyRuntimes(
                filters=filters, pageArgs={"pageSize": page_size, "skip": skip},
            ).select(
                ds.JmlPolicyRuntimeConnection.pageInfo.select(ds.PageInfo.count),
                ds.JmlPolicyRuntimeConnection.edges.select(
                    ds.JmlPolicyRuntimeEdge.node.select(
                        ds.JmlPolicyRuntimeNode.id,
                        ds.JmlPolicyRuntimeNode.jmlPolicy.select(ds.JmlPolicy.id, ds.JmlPolicy.name),
                        ds.JmlPolicyRuntimeNode.triggerSpecification.select(
                            ds.TriggerSpecificationNode.eventType,
                            ds.TriggerSpecificationNode.triggerType,
                            ds.TriggerSpecificationNode.totalAttemptCount,
                            ds.TriggerSpecificationNode.identityId,
                            ds.TriggerSpecificationNode.provider.select(ds.Provider.name),
                            ds.TriggerSpecificationNode.changedAttributes.select(
                                ds.ChangedAttributeNode.name,
                                ds.ChangedAttributeNode.oldValue,
                                ds.ChangedAttributeNode.newValue,
                            ),
                            ds.TriggerSpecificationNode.identity.select(
                                ds.Identity.name,
                                ds.Identity.orgInfo.select(
                                    ds.HrIdentityInfo.hireDate,
                                    ds.HrIdentityInfo.terminationDate,
                                    ds.HrIdentityInfo.department,
                                    ds.HrIdentityInfo.positionTitle,
                                    ds.HrIdentityInfo.managerName,
                                ),
                            ),
                        ),
                        ds.JmlPolicyRuntimeNode.executionStatus.select(
                            ds.ExecutionStatus.status,
                            ds.ExecutionStatus.startedAt,
                            ds.ExecutionStatus.completedAt,
                        ),
                        ds.JmlPolicyRuntimeNode.policyRuntimeSummary.select(
                            ds.JmlPolicyRuntimeSummary.totalActionCount,
                            ds.JmlPolicyRuntimeSummary.actionsGroupedByStatus.select(
                                ds.JmlPolicyRuntimeActionStatusSummary.status,
                                ds.JmlPolicyRuntimeActionStatusSummary.count,
                            ),
                        ),
                    )
                ),
            )
        ))
        data, incomplete = execute_allow_partial(self.gql_client, query)
        return data.get("JmlPolicyRuntimes") or {}, incomplete

    def jml_policy_runtime_base_fn(self, runtime_id: str, *fields) -> tuple[Optional[dict], list[str]]:
        """One JmlPolicyRuntime by id with the given extra selections (each a function of
        the DSLSchema). (None, []) when no event has this id. Shared by the get_jml_policy_
        runtime_* reads; the _base_fn suffix lets the ai-agent tool registry attribute
        JmlPolicyRuntime to them."""
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.JmlPolicyRuntime(id=runtime_id).select(
                ds.JmlPolicyRuntimeNode.id,
                ds.JmlPolicyRuntimeNode.jmlPolicy.select(ds.JmlPolicy.name),
                *[f(ds) for f in fields],
            )
        ))
        try:
            data, incomplete = execute_allow_partial(self.gql_client, query)
        except TransportQueryError as exc:
            if is_not_found(exc):
                return None, []
            raise
        return data.get("JmlPolicyRuntime"), incomplete

    def get_jml_policy_runtime_head(self, runtime_id: str) -> tuple[Optional[dict], list[str]]:
        """One JML event's policy, type, attempt count and status.

        Returns:
            (node or None when no event has this id, incomplete_paths).
        """
        return self.jml_policy_runtime_base_fn(
            runtime_id,
            lambda ds: ds.JmlPolicyRuntimeNode.triggerSpecification.select(
                ds.TriggerSpecificationNode.eventType,
                ds.TriggerSpecificationNode.totalAttemptCount,
            ),
            lambda ds: ds.JmlPolicyRuntimeNode.executionStatus.select(
                ds.ExecutionStatus.status,
                ds.ExecutionStatus.startedAt,
                ds.ExecutionStatus.completedAt,
            ),
        )

    def get_jml_policy_runtime_actions(self, runtime_id: str, filters: dict,
                                       page_size: int) -> tuple[Optional[dict], list[str]]:
        """The actions of one JML event in planned order, with errors and, when the server
        has it, skipReason.

        Args:
            runtime_id: The JmlPolicyRuntime id.
            filters: JmlActionRuntimeFilters shape (e.g. attemptCount, status).
            page_size: Rows to return (at most 100).

        Returns:
            (node {actions {pageInfo, edges}} or None when no event has this id,
            incomplete_paths).
        """
        node_fields = [
            "actionType", "status", "attemptCount", "scheduledAt", "startedAt", "completedAt",
        ]
        if has_field(self.gql_client.schema, "JmlActionRuntimeNode", "skipReason"):
            node_fields.append("skipReason")
        return self.jml_policy_runtime_base_fn(
            runtime_id,
            lambda ds: ds.JmlPolicyRuntimeNode.actions(
                filters=filters, pageArgs={"pageSize": page_size},
            ).select(
                ds.JmlActionRuntimeConnection.pageInfo.select(ds.PageInfo.count),
                ds.JmlActionRuntimeConnection.edges.select(
                    ds.JmlActionRuntimeEdge.node.select(
                        *[getattr(ds.JmlActionRuntimeNode, f) for f in node_fields],
                        ds.JmlActionRuntimeNode.parentJmlRule.select(ds.JmlRule.name),
                        ds.JmlActionRuntimeNode.errorDetails.select(
                            ds.ErrorDetails.errorCode, ds.ErrorDetails.errorMessage),
                    )
                ),
            ),
        )

    def get_jml_policy_runtime_rule_evaluations(
            self, runtime_id: str, filters: Optional[dict],
            page_size: int) -> tuple[Optional[dict], list[str]]:
        """The rule evaluations of one JML event: outcome, per-condition results and, when
        the server has it, ruleEvaluationReason.

        Args:
            runtime_id: The JmlPolicyRuntime id.
            filters: Optional JmlRuleRuntimeFilters shape (e.g. jmlRuleId).
            page_size: Rows to return (at most 100).

        Returns:
            (node {triggerSpecification, executionStatus, rules {pageInfo, edges}} or None
            when no event has this id, incomplete_paths).
        """
        node_fields = ["jmlRuleId", "ruleEvaluationStatus"]
        if has_field(self.gql_client.schema, "JmlRuleRuntimeNode", "ruleEvaluationReason"):
            node_fields.append("ruleEvaluationReason")
        args = {"pageArgs": {"pageSize": page_size}}
        if filters:
            args["filters"] = filters
        return self.jml_policy_runtime_base_fn(
            runtime_id,
            lambda ds: ds.JmlPolicyRuntimeNode.triggerSpecification.select(
                ds.TriggerSpecificationNode.eventType),
            lambda ds: ds.JmlPolicyRuntimeNode.executionStatus.select(
                ds.ExecutionStatus.startedAt, ds.ExecutionStatus.completedAt),
            lambda ds: ds.JmlPolicyRuntimeNode.rules(**args).select(
                ds.JmlRuleRuntimeConnection.pageInfo.select(ds.PageInfo.count),
                ds.JmlRuleRuntimeConnection.edges.select(
                    ds.JmlRuleRuntimeEdge.node.select(
                        *[getattr(ds.JmlRuleRuntimeNode, f) for f in node_fields],
                        ds.JmlRuleRuntimeNode.jmlRule.select(ds.JmlRule.name),
                        ds.JmlRuleRuntimeNode.conditionEvaluations.select(
                            ds.ConditionGroupEvaluation.results),
                    )
                ),
            ),
        )

    def fetch_agents_summary(self, filters: dict | None = None) -> dict:
        """
        Summary of all the AI agents in the tenant, broken down across posture
        dimensions (type, status, risk, activity, ops insights, credential
        posture, model, etc). ``filters`` (AgentsSummaryFilters shape) is applied
        to every breakdown.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.AgentsSummary(
            ).select(
                ds.AgentsSummary.groupedByType(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByType(ds),
                ),
                ds.AgentsSummary.groupedByStatus(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByStatus(ds),
                ),
                ds.AgentsSummary.groupedByRiskLevel(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByRiskLevel(ds),
                ),
                ds.AgentsSummary.groupedByBlastRiskLevel(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByBlastRiskLevel(ds),
                ),
                ds.AgentsSummary.groupedByActivityBucket(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByActivityBucket(ds),
                ),
                ds.AgentsSummary.groupedByActivityStatus(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByActivityStatus(ds),
                ),
                ds.AgentsSummary.groupedByOpsInsight(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentGroupedByOpsInsight(ds),
                ),
                ds.AgentsSummary.groupedByEndUserAuthType(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByEndUserAuthType(ds),
                ),
                ds.AgentsSummary.groupedByCredentialMode(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByCredentialMode(ds),
                ),
                ds.AgentsSummary.groupedBySharedCredential(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedBySharedCredential(ds),
                ),
                ds.AgentsSummary.groupedByConnectionAuthType(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByConnectionAuthType(ds),
                ),
                ds.AgentsSummary.groupedByConnectionStatus(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByConnectionStatus(ds),
                ),
                ds.AgentsSummary.groupedByOutboundIdentity(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByOutboundIdentity(ds),
                ),
                ds.AgentsSummary.groupedByInvocationType(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByInvocationType(ds),
                ),
                ds.AgentsSummary.groupedByModelKind(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByModelKind(ds),
                ),
                ds.AgentsSummary.groupedByModel(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByModel(ds),
                    ds.AgentsGroupedByModel.model.select(
                        ds.AgentModel.name, ds.AgentModel.version,
                        ds.AgentModel.provider, ds.AgentModel.kind,
                    ),
                ),
                ds.AgentsSummary.groupedByAgentClass(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByClass(ds),
                ),
                ds.AgentsSummary.usersWithAccessCount(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentsUsersWithAccessCount(ds),
                ),
                ds.AgentsSummary.groupedByUsersWithAccess(filters=filters).select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                ),
                ds.AgentsSummary.groupedByApplications(filters=filters).select(
                    *gql_snippets.list_trivial_fields_Distribution(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["AgentsSummary"]
        logger.debug("Agents Summary %s", data)
        return data

    def fetch_agent_identities_summary(self, filters: dict | None = None) -> dict:
        """
        Summary of agent identities in the tenant (the credentials/identities used
        by AI agents), broken down by risk level, type, and state. ``filters``
        (AgentIdentitiesSummaryFilters shape) is applied to every breakdown.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.AgentIdentitiesSummary(
            ).select(
                ds.AgentIdentitiesSummary.groupedByRiskLevel(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentIdentitiesGroupedByRiskLevel(ds),
                ),
                ds.AgentIdentitiesSummary.groupedByType(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentIdentitiesGroupedByType(ds),
                ),
                ds.AgentIdentitiesSummary.groupedByState(filters=filters).select(
                    *gql_snippets.list_trivial_fields_AgentIdentitiesGroupedByState(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["AgentIdentitiesSummary"]
        logger.debug("Agent Identities Summary %s", data)
        return data

    def fetch_desktop_agents_summary(self) -> dict:
        """
        Summary of desktop-installed AI agents in the tenant (e.g. Cursor Desktop,
        Claude Desktop), broken down by agent type, registration status, and
        license tier.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.DesktopAgentsSummary(
            ).select(
                *gql_snippets.list_trivial_fields_DesktopAgentsSummary(ds),
                ds.DesktopAgentsSummary.groupedByType.select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByType(ds),
                ),
                ds.DesktopAgentsSummary.groupedByRegistration.select(
                    *gql_snippets.list_trivial_fields_DesktopAgentsGroupedByRegistration(ds),
                ),
                ds.DesktopAgentsSummary.groupedByLicenseType.select(
                    *gql_snippets.list_trivial_fields_AgentsGroupedByLicenseType(ds),
                ),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["DesktopAgentsSummary"]
        logger.debug("Desktop Agents Summary %s", data)
        return data

    def fetch_agent_groups_summary(self) -> dict:
        """
        Summary of Andromeda agent groups in the tenant (groups of AI agents used
        for policy binding), i.e. total group and membership counts. Distinct from
        the provider/IdP groups covered by fetch_groups_summary.
        """
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.AgentGroupsSummary(
            ).select(
                ds.AgentGroupsSummary.totalGroups(),
                ds.AgentGroupsSummary.totalMemberships(),
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        data = response["data"]["AgentGroupsSummary"]
        logger.debug("Agent Groups Summary %s", data)
        return data

    def as_nhi_owners_base_fn(self, identity_id: str,
            page_size: int = 100, skip: int = 0) -> list:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.ServiceIdentity(
                id=identity_id
            ).select(
                ds.ServiceIdentity.id(),
                ds.ServiceIdentity.username(),
                ds.ServiceIdentity.ownersData(
                    pageArgs={"pageSize": page_size, "skip": skip},
                ).select(
                    ds.OwnersConnection.edges.select(
                        ds.OwnersEdge.node.select(
                            *gql_snippets.list_trivial_fields_Owners(ds),
                            ds.Owners.identity.select(
                                *gql_snippets.list_trivial_fields_Identity(ds),
                            ),
                        ),
                    ),
                    ds.OwnersConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        service_identity = response["data"]["ServiceIdentity"] or {}
        owner_edges = (service_identity.get("ownersData") or {}).get("edges", [])
        owners = [edge["node"] for edge in owner_edges]
        logger.debug("identity_id=%s num nhi owners returned %s", identity_id, len(owners))
        return owners

    def as_nhi_owners_itr(self, identity_id: str,
            page_size: int = None) -> Generator[dict, None, None]:
        """Get the human owners of a non-human identity (NHI / service account)."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(self.as_nhi_owners_base_fn, identity_id)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

    def as_human_membership_groups_base_fn(self, identity_id: str, filters: dict | None,
            page_size: int = 100, skip: int = 0) -> list:
        ds = DSLSchema(self.gql_client.schema)
        query = dsl_gql(DSLQuery(
            ds.Query.Identity(
                id=identity_id
            ).select(
                ds.Identity.id(),
                ds.Identity.name(),
                ds.Identity.membershipGroups(
                    pageArgs={"pageSize": page_size, "skip": skip},
                    filters=filters,
                ).select(
                    ds.IdentityGroupMembershipConnection.edges.select(
                        ds.IdentityGroupMembershipEdge.node.select(
                            *gql_snippets.list_trivial_fields_Group(ds),
                            ds.Group.provider.select(
                                *gql_snippets.list_trivial_fields_Provider(ds),
                            ),
                        ),
                    ),
                    ds.IdentityGroupMembershipConnection.pageInfo.select(
                        *gql_snippets.list_trivial_fields_PageInfo(ds),
                    )
                )
            )
        ))
        response = self.gql_client.execute(query, get_execution_result=True).formatted
        identity = response["data"]["Identity"] or {}
        group_edges = (identity.get("membershipGroups") or {}).get("edges", [])
        groups = [edge["node"] for edge in group_edges]
        logger.debug("identity_id=%s num membership groups returned %s", identity_id, len(groups))
        return groups

    def as_human_membership_groups_itr(self, identity_id: str, filters: dict | None = None,
            page_size: int = None) -> Generator[dict, None, None]:
        """Get the groups (typically IDP groups) that a human identity is a member of."""
        page_size = page_size if page_size else self.default_page_size
        partial_fn_itr = functools.partial(self.as_human_membership_groups_base_fn, identity_id, filters)
        for item in self.as_gql_generic_itr(partial_fn_itr, page_size=page_size):
            yield item

def dev_download_resolved_resolved_bindings(ai: AndromedaInventory) -> None:
    """ Download the resolved active bindings for all providers """
    logger.info("Downloading resolved active bindings for all providers")

    for provider in ai.cloud_provider_itr():
        active_bindings = []
        for assignment in  ai.as_provider_user_resolved_assignments_itr(provider['id'], provider, page_size=10):
            active_bindings.append(assignment)
            logger.debug("provider %s assignment %s added to the list", provider['id'], assignment)
        with open(os.path.join(ai.output_dir, f"{provider['id']}-resolved_active_bindings.json"), 'w') as f:
            json.dump(active_bindings, f, indent=2)

def dev_download_application_summary(ai: AndromedaInventory) -> None:
    """ Download the application summary for all providers """
    logger.info("Downloading application summary for all providers")
    app_data = namedtuple('app_data', ['name', 'id', 'configuredUsersCount', 'inactiveUsersCount', 'inactiveUsersPercentage'])

    with open(os.path.join(ai.output_dir, 'application_summary.csv'), 'w') as f:
        csv_writer = csv.DictWriter(f, fieldnames=app_data._fields)
        csv_writer.writeheader()
        for app in ai.app_provider_itr():
            app_stats = app['providerMembersMetadata']
            inactive_users = round(100*app_stats['inactiveUsersCount']/app_stats['configuredUsersCount'] if app_stats['configuredUsersCount'] else 0, 1)
            app_record = app_data(app['name'], app['id'], app_stats['configuredUsersCount'],
                        app_stats['inactiveUsersCount'], inactive_users)
            csv_writer.writerow(app_record._asdict())
            logger.debug("app summary %s", app_record)


def main():
    HELP_STR = """
    This script creates or updates an Andromeda Provider. It takes the parameters from the andromeda_settings.yaml file.

    The output is created at <output_dir>/<tenant_id>/andromeda-inventory.json eg.
    /tmp/andromeda-inventory/9c719c8f-bf6c-40cd-80bd-e18f671411f3/andromeda-inventory.json

    Example with API Token:
        python3 lib/python/sdk/samples/andromeda-inventory.py  --api-token <api_token> --gql-endpoint <gql endpoint> --http-endpoint <http endpoint>

    Example with Session cookie for local with page_size as 50:
        python3 lib/python/sdk/samples/andromeda-inventory.py  --session_cookie='<session_cookie> --page_size=50'
    """

    parser = argparse.ArgumentParser(
        formatter_class=argparse.RawTextHelpFormatter,
        description=(HELP_STR)
    )

    parser.add_argument('--api_token', '-t',
                        help='API token for Andromeda',
                        default="")

    parser.add_argument('--session_cookie', '-c',
                        help='Session Cookie for Andromeda',
                        default="")

    parser.add_argument('--gql_endpoint',
                        default="http://localhost:8088/graphql",
                        help='GQL Endpoint')

    parser.add_argument('--http_endpoint',
                        default="http://localhost:8080",
                        help='HTTP endpoint')

    parser.add_argument('--output_dir', '-o',
                        default="/tmp/andromeda-inventory",
                        help='HTTP endpoint')

    parser.add_argument('--provider_id', '-p',
                        default="",
                        help='ID of the provider to filter on')

    parser.add_argument('--logLevel',
                        default="DEBUG",
                        help='log level for the module when run as a script')

    parser.add_argument('--page_size',
                        default=DEFAULT_PAGE_SIZE, type=int,
                        help='Page size for fetching data. Default is 100')

    parser.add_argument('--development',
                        action='store_true',
                        help='for use during development')

    args = parser.parse_args()

    au = APIUtils(api_endpoint=args.http_endpoint)
    logger.setLevel(getattr(logging, args.logLevel))
    ch = logging.StreamHandler()
    # create formatter and add it to the handlers
    formatter = logging.Formatter('%(asctime)s:%(levelname)s:%(module)s:%(funcName)s:%(lineno)s: %(message)s')
    ch.setFormatter(formatter)
    logger.addHandler(ch)

    api_session = None
    if args.session_cookie:
        logger.debug("Using cookie for session")
        api_session = au.get_api_session_w_cookie(args.session_cookie)
    elif args.api_token:
        logger.debug("Using api token for session")
        api_session = au.get_api_session_w_api_token(
            args.api_token)
    else:
         raise Exception("No API token or session cookie provided")

    if not api_session:
        raise Exception("No API session created")
    ai = AndromedaInventory(None, api_session, output_dir=args.output_dir, default_page_size=int(args.page_size),
                            as_endpoint=args.http_endpoint, gql_endpoint=args.gql_endpoint)

    if not args.development:
        ai.download_inventory(provider_id=args.provider_id)
    else:
        logger.info(json.dumps(ai.fetch_providers_summary(), indent=2))
        #dev_download_resolved_resolved_bindings(ai)
        dev_download_application_summary(ai)

if __name__ == '__main__':
    main()
