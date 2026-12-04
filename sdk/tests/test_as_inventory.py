
import os
import logging
import json
import pytest
from sdk.as_inventory import AndromedaInventory, AndromedaProvider
from sdk.api_utils import APIUtils
from api.graphql import graphql_query_snippets as gql_snippets

logger = logging.getLogger(__name__)
logging.getLogger("gql").setLevel(logging.ERROR)

# Every test here talks to a running apiserver, so the whole module is gated
# behind the `live` marker (deselected by `make test`, run by `make test.live`).
pytestmark = pytest.mark.live


def _missing_fixture(message: str):
    """Fail in strict mode, skip otherwise. Never returns.

    Mirrors policy_author/tests/test_catalog_tools.py. Credentials prove you can
    reach an apiserver; they say nothing about what the tenant contains. A local
    bringup typically has no JIT eligibility data, so tests that need it skip
    rather than fail. Set AS_LIVE_STRICT=1 (make test.live LIVE_STRICT=1) against
    a seeded tenant, where absent data IS a regression.
    """
    if os.getenv("AS_LIVE_STRICT", "").lower() not in ("", "0", "false", "no"):
        raise AssertionError(f"{message}\n(AS_LIVE_STRICT is set, so this is a failure)")
    pytest.skip(f"{message}\nSet AS_LIVE_STRICT=1 to make this a failure instead.")


@pytest.fixture(name="ai", scope="module")
def ai_fixture():
    au = APIUtils(api_endpoint="http://localhost:8080")
    session_cookie = os.getenv("AS_SESSION_COOKIE")
    api_token = os.getenv("AS_API_TOKEN")
    if api_token:
        api_session = au.get_api_session_w_api_token(api_token)
    elif session_cookie:
        api_session = au.get_api_session_w_cookie(session_cookie)
    else:
        msg = (
            "sdk live tests need a logged-in tenant: export AS_API_TOKEN "
            "(or AS_SESSION_COOKIE) and run against a local apiserver. "
            "Use `make test.live` in services/ai-agent, which checks this up front."
        )
        # In CI a missing token means the job is misconfigured — fail loudly so it
        # can't pass vacuously. Locally, skip so the suite stays green without creds.
        if os.getenv("CI"):
            pytest.fail(msg)
        pytest.skip(msg)
    gql_endpoint = os.getenv("AS_GQL_ENDPOINT", "http://localhost:8088/graphql")
    ai = AndromedaInventory(None, api_session, output_dir="/tmp/andromeda-inventory/test_as_inventory/", gql_endpoint=gql_endpoint)
    return ai

def test_provider_summmary(ai: AndromedaInventory):
    provider_summary = ai=ai.fetch_providers_summary()
    logger.info("Provider summary: %s", provider_summary)
    assert provider_summary

def test_idp_applications_data(ai: AndromedaInventory):
    filters = {"type": {"equals": "PROVIDER_TYPE_IDP_APPLICATION"}}

    for provider in ai.app_provider_itr(filters=filters, page_size=10):
        assert provider["id"]
        logger.debug("IDP Applications provider data: %s", provider["name"])
        assert provider['idpApplicationData']

def test_provider_human_eligible_data(ai: AndromedaInventory):
    filters = {"type": {"equals": "PROVIDER_TYPE_IDP_APPLICATION"}}
    for provider in ai.app_provider_itr(filters=filters, page_size=10):
        provider_id = provider["id"]
        for human in ai.provider_humans_itr(provider_id, provider):
            assert human
            logger.debug("IDP Applications provider human data: %s", human)
            assert human["identityProviderData"]

def test_idp_applications_assignments_data(ai: AndromedaInventory):
    filters = {"type": {"equals": "PROVIDER_TYPE_IDP_APPLICATION"}}
    for provider in ai.app_provider_itr(filters=filters, page_size=10):
        provider_id = provider["id"]
        if provider_id not in ai.provider_map:
            ai.provider_map[provider_id] = AndromedaProvider()
        ai.provider_map[provider_id].update(provider)
        provider = ai.provider_map[provider_id]
        assert provider["id"]
        logger.debug("IDP Applications provider data: %s", provider)
        assert provider['idpApplicationData']
        #assert provider['node']['idpApplicationData']['logo']['url']
        assignments = ai._fetch_application_assignments(provider_id, provider)
        logger.debug("IDP Applications provider assignments: %s", assignments)
        # assert assignments, f"No assignments found for {provider_data}"

        assignableUsers = ai._fetch_assignable_users(provider_id, provider)
        logger.debug("IDP Applications provider assignable users: %s", assignableUsers)
        #assert assignableUsers, f"No assignable users found for {provider_data}"

def test_idp_applications_assignable_data(ai: AndromedaInventory):
    filters = {"type": {"equals": "PROVIDER_TYPE_IDP_APPLICATION"}}
    for provider in ai.app_provider_itr(filters=filters, page_size=10):
        provider_id = provider["id"]
        if provider_id not in ai.provider_map:
            ai.provider_map[provider_id] = AndromedaProvider()
        ai.provider_map[provider_id].update(provider)
        provider = ai.provider_map[provider_id]
        assert provider["id"]
        logger.debug("IDP Applications provider data: %s", provider)
        assert provider['idpApplicationData']

        assignableUsers = ai._fetch_assignable_users(provider_id, provider)
        logger.debug("IDP Applications provider assignable users: %s", assignableUsers)
        #assert assignableUsers, f"No assignable users found for {provider_data}"

        assignableGroups = ai._fetch_assignable_groups(provider_id, provider)
        logger.debug("IDP Applications provider assignable users: %s", assignableGroups)
        #assert assignableUsers, f"No assignable users found for {provider_data}"

def test_full_inventory(ai: AndromedaInventory):
    data_file = ai.download_inventory()
    assert os.path.exists(data_file)
    with open(data_file, "r") as f:
        data = json.load(f)
        assert data
    data_file_cached = ai.download_inventory(use_cached=True)
    assert os.path.exists(data_file_cached)
    assert data_file == data_file_cached, f"{data_file} != {data_file_cached}"
    with open(data_file_cached, "r") as f:
        data2 = json.load(f)
        assert data2
    assert data == data2

# def test_provider_inventory(ai: AndromedaInventory, e2e_provider: dict):
#     provider_id = e2e_provider["id"]
#     data_file = ai.download_inventory(provider_id=provider_id)
#     assert os.path.exists(data_file)
#     with open(data_file, "r") as f:
#         data = json.load(f)
#         assert data
#     #logger.debug("Provider data: %s", json.dumps(data, indent=2))
#     data_file_cached = ai.download_inventory(provider_id=provider_id, use_cached=True)
#     assert os.path.exists(data_file_cached)
#     assert data_file == data_file_cached, f"{data_file} != {data_file_cached}"
#     with open(data_file_cached, "r") as f:
#         data2 = json.load(f)
#         assert data2
#     assert data == data2

# def test_access_requests(ai: AndromedaInventory, e2e_provider: dict):
#     for request in ai.as_provider_access_requests_itr(e2e_provider["id"]):
#         logger.debug("Access request: %s reviews %s",
#                      request['requestId'], len(request.get('reviews', [])))

# def test_as_access_keys(ai: AndromedaInventory, e2e_provider: dict):
#     for key in ai.as_access_keys_itr(e2e_provider["id"]):
#         logger.debug("Access keys: %s",  key)


# def test_as_groups(ai: AndromedaInventory, e2e_provider: dict):
#     for group in ai.as_provider_groups_itr(e2e_provider["id"], e2e_provider):
#         logger.debug("group keys: %s",  group)

def test_user_provider_resolved_assignments(ai: AndromedaInventory):
    """
    Test the user provider resolved assignments
    This test is to ensure that the user provider resolved assignments are fetched correctly
    for all the users in the inventory.
    This test is to ensure that the user provider resolved assignments are fetched correctly
    """

    human = next(ai.as_humans_itr())

    # for this human get the origins
    logger.debug("Human origins: %s origins %s", human['username'], len(human["origins"]))
    for origin_node in human["origins"]['edges']:
        origin = origin_node['node']
        user_id = origin["originUserId"]
        # get user providers
        user_providers = ai.as_user_providers_with_assignments_itr(user_id)
        for user_provider in user_providers:
            provider_id = user_provider["id"]
            for assignment in ai.as_user_provider_resolved_assignments_itr(user_id, provider_id):
                logger.debug("User provider resolved assignments: %s", assignment)
                logger.debug("user %s provider %s Assignment: %s",
                             user_id, provider_id, assignment)
                assert assignment["principalUsername"]
                assert assignment["providerName"]
                assert assignment["roleName"]

def test_identity_eligible_providers(ai: AndromedaInventory):
    """
    Test the identity eligible providers
    This test is to ensure that the identity eligible providers are fetched correctly
    """
    identity_filter = {"email": {"icontains": "mike.richard@beatles.ai"}}
    identity = next(ai.as_humans_itr(filters=identity_filter))
    logger.debug("Identity: %s eligible providers count %s", identity["id"],
        len(list(ai.as_identity_eligible_providers_itr(identity["id"]))))
    for provider in ai.as_identity_eligible_providers_itr(identity["id"]):
        logger.debug("Identity eligible providers: %s", provider)
        assert provider["id"]
        assert provider["name"]
        assert provider["type"]
        assert provider["category"]
        assert provider["mode"]

def test_identity_eligibility_details(ai: AndromedaInventory):
    """
    Test the identity eligibility details
    This test is to ensure that the identity eligibility details are fetched correctly
    """
    identity_filter = {"email": {"icontains": "mike.richard@beatles.ai"}}
    identity = next(ai.as_humans_itr(filters=identity_filter))
    logger.debug("Identity: %s eligibility details %s", identity["id"],
        len(list(ai.as_identity_eligibility_details_itr(identity["id"]))))
    for eligibility in ai.as_identity_eligibility_details_itr(identity["id"]):
        logger.debug("Identity eligibility details: %s", eligibility)
        assert eligibility["providerId"]
        assert eligibility["providerName"]
        assert eligibility["eligibleUser"]

def test_identity_access_requests(ai: AndromedaInventory):
    """
    Test the identity eligibility details
    This test is to ensure that the identity eligibility details are fetched correctly
    """
    identity_filter = {"email": {"icontains": "mike.richard@beatles.ai"}}
    identity = next(ai.as_humans_itr(filters=identity_filter))
    logger.debug("Identity: %s eligibility details %s", identity["id"],
        len(list(ai.as_identity_access_requests_itr(identity["id"]))))
    for request in ai.as_identity_access_requests_itr(identity["id"]):
        logger.debug("Identity access request: %s", request)
        assert request["requestId"], f"Request ID is missing for {request}"
        assert request["providerDetailsData"]['id'], f"Provider ID is missing for {request}"
        assert request["providerDetailsData"]['name'], f"Provider name is missing for {request}"
        assert request["requesterUser"], f"requester user is missing for {request}"

def test_identity_eligible_resources(ai: AndromedaInventory):
    """
    Test the identity eligible resources
    This test is to ensure that the individual resources an identity is eligible to
    request JIT access to (RESOURCE_ACCESS) are fetched correctly
    """
    identity_filter = {"email": {"icontains": "bobbie.landry"}}
    identity = next(ai.as_humans_itr(filters=identity_filter))
    resources = list(ai.as_identity_eligible_resources_itr(identity["id"]))
    logger.debug("Identity: %s eligible resources count %s", identity["id"], len(resources))
    if not resources:
        # Without this the loop below body-never-executes and the test passes vacuously.
        _missing_fixture(
            f"identity {identity['id']} has no JIT-eligible resources; this tenant "
            "has no eligibility policies seeded"
        )
    for resource in resources:
        logger.debug("Identity eligible resource: %s", resource)
        assert resource["serviceType"], f"Service type is missing for {resource}"
        assert resource["scopeId"], f"Scope ID is missing for {resource}"
        # A specific-resource record carries eligibleResource details; an
        # allResources=True record (service-type-wide) intentionally has none.
        if not resource["allResources"]:
            assert resource["eligibleResource"]["id"], f"Resource ID is missing for {resource}"
            assert resource["eligibleResource"]["name"], f"Resource name is missing for {resource}"

def test_identity_eligible_resource_roles(ai: AndromedaInventory):
    """
    Test the identity eligible resource roles
    This test is to ensure that the eligible roles for a chosen resource are fetched correctly
    """
    identity_filter = {"email": {"icontains": "bobbie.landry"}}
    identity = next(ai.as_humans_itr(filters=identity_filter))
    resource = next(ai.as_identity_eligible_resources_itr(identity["id"]), None)
    if resource is None:
        # Bare next() here raised StopIteration, which surfaces as an inscrutable
        # test error rather than "this tenant has no eligibility data".
        _missing_fixture(
            f"identity {identity['id']} has no JIT-eligible resources; this tenant "
            "has no eligibility policies seeded"
        )
    filters = {
        "scopeId": {"equals": resource["scopeId"]},
        "serviceType": {"equals": resource["serviceType"]},
    }
    if resource["allResources"]:
        filters["allResourcesFilter"] = True
    else:
        filters["eligibleResourceId"] = {"equals": resource["resourceId"]}
    logger.debug("Identity: %s eligible resource roles count %s", identity["id"],
        len(list(ai.as_identity_eligible_resource_roles_itr(identity["id"], filters=filters))))
    for role in ai.as_identity_eligible_resource_roles_itr(identity["id"], filters=filters):
        logger.debug("Identity eligible resource role: %s", role)
        assert role["policyId"], f"Policy ID is missing for {role}"
        assert role["policyName"], f"Policy name is missing for {role}"

def test_non_human_identities(ai: AndromedaInventory):
    """
    Test the non human identities
    This test is to ensure that the non human identities are fetched correctly
    """
    for nhi in ai.as_non_humans_identities_itr():
        logger.debug("Non human identities: %s", nhi)
        assert nhi["id"]
        assert nhi["serviceIdentityType"]
        assert nhi["username"]

def test_human_identities(ai: AndromedaInventory):
    """
    Test the non human identities
    This test is to ensure that the non human identities are fetched correctly
    """
    filters = {
        "or": {
            "email": {"icontains": "mike"},
            "name": {"icontains": "mike"},
        }
    }
    hi = next(ai.as_humans_itr(filters=filters))
    assert hi


@pytest.mark.parametrize("method", ["as_humans_identity_set_page",
                                    "as_non_humans_identity_set_page"])
def test_identity_set_page_and_its_group_breakdown(ai: AndromedaInventory, method: str):
    """A page of identities comes back with ids and a total, and cohortAnalysis splits
    exactly those identities into members and non-members of each group."""
    nodes, total = getattr(ai, method)({}, 5, 0)
    if not nodes:
        _missing_fixture(f"{method}: tenant has no identities of this kind")
    assert total >= len(nodes)
    ids = [node["id"] for node in nodes]
    assert all(ids)

    breakdown = ai.as_identity_cohort_group_breakdown(
        ids, page_size=10, with_member_ids=True, with_identities_with_none=True)
    assert breakdown["found"] == len(set(ids))
    assert 0 <= breakdown["identitiesWithNone"] <= breakdown["found"]
    for edge in breakdown["groups"]:
        assert edge["node"]["id"]
        split = edge["members"]["identityIds"] + edge["nonMembers"]["identityIds"]
        assert sorted(split) == sorted(set(ids))


def test_events(ai: AndromedaInventory):
    """
    Test the events
    This test is to ensure that the events are fetched correctly
    """
    as_enable_skipped_assertions = False
    for event in ai.as_events_itr():
        logger.debug("Event: %s", event)
        assert event["id"], f"Event ID is missing for {event}"
        assert event.get("type", None), f"Event type is missing for {event}"
        assert event.get("subtype", None), f"Event subtype is missing for {event}"
        assert event["data"], f"Event data is missing for {event}"
        assert event["time"], f"Event time is missing for {event}"

    filters = {
        "eventSubtype": {"equals": "ACCESS_REQUEST"},
    }
    jit_txns = {}
    for event in ai.as_events_itr(filters=filters):
        logger.debug("Event: %s", event)
        assert event["id"], f"Event ID is missing for {event}"
        assert event["type"], f"Event type is missing for {event}"
        assert event["subtype"] == "ACCESS_REQUEST", f"Event subtype is missing for {event}"
        assert event["data"], f"Event data is missing for {event}"
        assert event["time"], f"Event time is missing for {event}"
        if 'eventPrimaryKey' in event:
            if event['eventPrimaryKey'] not in jit_txns:
                jit_txns[event['eventPrimaryKey']] = set()
            jit_txns[event['eventPrimaryKey']].add(event['id'])
        else:
            logger.debug("Event primary key is missing for access request %s", event)
        assert event.get("eventPrimaryKey", None) or not as_enable_skipped_assertions, (
            f"Event primary key is missing for access request {json.dumps(event, indent=2)}"
        )

    logger.debug("JIT txns: %s", len(jit_txns))
    if len(jit_txns) == 0:
        return
    jit_event_txn = next(iter(jit_txns.keys()))
    # check filters this jit event
    filters = {
        "eventPrimaryKey": {"equals": jit_event_txn},
    }
    for event in ai.as_events_itr(filters=filters):
        logger.debug("Event: %s", event)
        assert event["id"], f"Event ID is missing for {event}"
        assert event["type"], f"Event type is missing for {event}"
        assert event["subtype"] == "ACCESS_REQUEST", f"Event subtype is missing for {event}"
        assert event["data"], f"Event data is missing for {event}"
        assert event["time"], f"Event time is missing for {event}"
        assert event.get("eventPrimaryKey", None), f"Event primary key is missing for {event}"
        assert event["eventPrimaryKey"] in jit_txns, (
            f"Event primary key {event['eventPrimaryKey']} is not in the jit txns"
        )
        assert event["id"] in jit_txns[event["eventPrimaryKey"]], (
            f"Event ID {event['id']} is not in the jit txns"
        )

def test_recommendations(ai: AndromedaInventory):
    for recommendation in ai.as_recommendations_itr():
        assert recommendation['id'], f"recommendation missing id {recommendation}"
        assert recommendation['category'], f"recommendation missing category {recommendation}"

def test_provider_itr(ai: AndromedaInventory):
    count = 0
    for provider in ai.provider_itr():
        assert provider['id'], f"provider missing id {provider}"
        assert provider['name'], f"provider missing name {provider}"
        assert provider['category'], f"provider missing category {provider}"
        assert provider['type'], f"provider missing type {provider}"
        assert provider['mode'], f"provider missing mode {provider}"
        count += 1
    assert count > 0, "no providers found"


def test_tenant_departments_itr(ai: AndromedaInventory):
    """Departments iterator returns items with a department field."""
    dept = next(ai.as_tenant_departments_itr())
    logger.debug("First department: %s", dept)
    assert "department" in dept, f"department key missing in {dept}"
    assert dept["department"] is not None, f"department value is empty in {dept}"


def test_tenant_departments_itr_with_filter(ai: AndromedaInventory):
    """Departments iterator respects icontains filter on department name."""
    dept = next(ai.as_tenant_departments_itr())
    first_name: str = dept["department"]
    search_prefix = first_name[:3]
    results = list(ai.as_tenant_departments_itr(
        filters={"department": {"icontains": search_prefix}}
    ))
    logger.debug("Departments matching %r: %s", search_prefix, results)
    assert results, f"No departments returned for prefix {search_prefix!r}"
    for item in results:
        assert item["department"].lower().find(search_prefix.lower()) != -1, (
            f"department {item['department']!r} does not contain {search_prefix!r}"
        )


def test_user_attribute_values_itr(ai: AndromedaInventory):
    """user_attribute_values_itr returns value dicts for a known key."""
    # Discover a real key first so the test is not hardcoded to tenant data.
    attr = next(ai.as_user_attributes_itr())
    key = attr["key"]
    logger.debug("Testing user attribute values for key=%r", key)
    value = next(ai.as_user_attribute_values_itr(key=key))
    logger.debug("First value for key=%r: %s", key, value)
    assert "value" in value, f"'value' key missing in {value}"
    assert value["value"], f"value is empty for key={key!r}"


def test_user_attribute_values_itr_with_search(ai: AndromedaInventory):
    """user_attribute_values_itr respects icontains value filter."""
    attr = next(ai.as_user_attributes_itr())
    key = attr["key"]
    first_value: str = next(ai.as_user_attribute_values_itr(key=key))["value"]
    search_prefix = first_value[:3]
    results = list(ai.as_user_attribute_values_itr(
        key=key, value_filters={"value": {"icontains": search_prefix}}
    ))
    logger.debug("Values for key=%r matching %r: %s", key, search_prefix, results)
    assert results, f"No values returned for key={key!r} prefix={search_prefix!r}"
    for item in results:
        assert item["value"].lower().find(search_prefix.lower()) != -1, (
            f"value {item['value']!r} does not contain {search_prefix!r}"
        )


def test_user_attributes_itr(ai: AndromedaInventory):
    """user_attributes_itr returns {key, values} items with no filter."""
    attr = next(ai.as_user_attributes_itr())
    logger.debug("First user attribute: %s", attr)
    assert "key" in attr, f"'key' missing in {attr}"
    assert attr["key"], f"key is empty in {attr}"
    assert "values" in attr, f"'values' missing in {attr}"
    assert isinstance(attr["values"], list), f"values is not a list in {attr}"


def test_user_attributes_itr_key_search(ai: AndromedaInventory):
    """user_attributes_itr filters by key icontains."""
    attr = next(ai.as_user_attributes_itr())
    key: str = attr["key"]
    search_prefix = key[:3]
    results = list(ai.as_user_attributes_itr(
        filters={"key": {"icontains": search_prefix}}
    ))
    logger.debug("Attributes matching key prefix %r: %s", search_prefix, results)
    assert results, f"No attributes returned for key prefix {search_prefix!r}"
    for item in results:
        assert item["key"].lower().find(search_prefix.lower()) != -1, (
            f"key {item['key']!r} does not contain {search_prefix!r}"
        )


def test_user_attributes_itr_value_search(ai: AndromedaInventory):
    """user_attributes_itr filters by value icontains."""
    attr = next(ai.as_user_attributes_itr())
    if not attr["values"]:
        pytest.skip(f"No values for key={attr['key']!r}, skipping value_search test")
    first_value: str = attr["values"][0]
    search_prefix = first_value[:3]
    results = list(ai.as_user_attributes_itr(
        filters={"value": {"icontains": search_prefix}}
    ))
    logger.debug("Attributes matching value prefix %r: %s", search_prefix, results)
    assert results, f"No attributes returned for value prefix {search_prefix!r}"
    for item in results:
        matched = any(v.lower().find(search_prefix.lower()) != -1 for v in item["values"])
        assert matched, f"No value in {item['values']} contains {search_prefix!r}"


def test_user_attributes_itr_combined_filter(ai: AndromedaInventory):
    """user_attributes_itr with both key and value filter returns consistent results."""
    attr = next(ai.as_user_attributes_itr())
    key: str = attr["key"]
    if not attr["values"]:
        pytest.skip(f"No values for key={key!r}, skipping combined filter test")
    first_value: str = attr["values"][0]
    results = list(ai.as_user_attributes_itr(
        filters={
            "key": {"icontains": key[:3]},
            "value": {"icontains": first_value[:3]},
        }
    ))
    logger.debug("Attributes with combined key/value filter: %s", results)
    for item in results:
        assert item["key"].lower().find(key[:3].lower()) != -1, (
            f"key {item['key']!r} does not match key filter"
        )

# --- user attribute value counts (UserAttributeKeyEntry.valueCounts) -------------------------

_HUMAN = {"identityType": {"equals": "HUMAN"}}


def _counted_key(ai: AndromedaInventory) -> tuple[str, dict]:
    """(key, filters) to count: department when the tenant has it, else the first key with
    counts. Primary rows first, as the Explorer filter reads them; a stack whose rows are not
    marked primary yet (kepler's is_primary backfill has not run) falls back to all rows, so
    the query is still exercised end to end."""
    keys = [a["key"] for a in ai.as_user_attributes_itr()]
    if not keys:
        _missing_fixture("tenant has no user attributes")
    for filters in (_HUMAN, {**_HUMAN, "isPrimary": False}):
        for key in ["department", *keys]:
            if key in keys and ai.as_user_attribute_value_counts_base_fn(key, filters, 1, 0)[1]:
                return key, filters
    _missing_fixture("no user attribute key has counted values")


def _all_counts(ai: AndromedaInventory, key: str, filters: dict, page_size: int = 50) -> list:
    rest = {k: v for k, v in filters.items() if k != "identityType"}
    return list(ai.as_user_attribute_value_counts_itr(
        key, value_filters=rest, page_size=page_size, identity_type="HUMAN"))


def test_value_counts_live_are_ranked_and_totalled(ai: AndromedaInventory):
    key, filters = _counted_key(ai)
    items, total = ai.as_user_attribute_value_counts_base_fn(key, filters, 25, 0)
    logger.info("value counts key=%r filters=%s total=%s", key, filters, total)
    assert items and total >= len(items)
    order = [(-i["identityCount"], i["value"]) for i in items]
    assert order == sorted(order), "largest first, ties by value"
    assert all(i["identityCount"] >= 1 and i["value"].strip() for i in items)


def test_value_counts_live_pages_cover_every_value_once(ai: AndromedaInventory):
    key, filters = _counted_key(ai)
    first, total = ai.as_user_attribute_value_counts_base_fn(key, filters, 25, 0)
    every = _all_counts(ai, key, filters, page_size=2)        # small pages: many round trips
    values = [r["value"] for r in every]
    assert len(values) == total and len(set(values)) == total
    assert every[:len(first)] == first, "paging keeps the same order"


def test_value_counts_live_search_narrows_without_changing_counts(ai: AndromedaInventory):
    key, filters = _counted_key(ai)
    every = {r["value"]: r["identityCount"] for r in _all_counts(ai, key, filters)}
    needle = next(iter(every))[:3]
    found, total = ai.as_user_attribute_value_counts_base_fn(
        key, {**filters, "value": {"icontains": needle.upper()}}, 200, 0)
    assert found and total == len(found)
    assert all(needle.lower() in r["value"].lower() for r in found)
    assert {r["value"]: r["identityCount"] for r in found} == {
        v: n for v, n in every.items() if needle.lower() in v.lower()}


def test_value_counts_live_match_the_identities_filter(ai: AndromedaInventory):
    """A value's count is the number of humans the Explorer user-attribute filter returns.
    That filter reads primary rows only, so this needs a stack with primary rows."""
    key, filters = _counted_key(ai)
    if "isPrimary" in filters:
        _missing_fixture("no primary user_attributes rows: the Explorer filter matches nobody")
    every = _all_counts(ai, key, filters)
    checked = 0
    for row in [every[0], every[len(every) // 2], every[-1]]:
        if row["identityCount"] > 2000:
            continue                                   # keep the cross-check cheap
        humans = list(ai.as_humans_itr(filters={"userAttributes": [
            {"key": {"equals": key}, "value": {"equals": row["value"]}}]}))
        assert len(humans) == row["identityCount"], row
        checked += 1
    assert checked


def test_value_counts_live_values_are_in_the_catalog(ai: AndromedaInventory):
    key, filters = _counted_key(ai)
    counted = {r["value"] for r in _all_counts(ai, key, filters)}
    catalog = {r["value"] for r in ai.as_user_attribute_values_itr(key=key, identity_type="HUMAN")}
    assert counted - catalog == set(), "a counted value the catalog does not list"


def test_value_counts_live_unknown_key_is_empty(ai: AndromedaInventory):
    assert ai.as_user_attribute_value_counts_base_fn("no-such-key-zz", _HUMAN, 10, 0) == ([], 0)
