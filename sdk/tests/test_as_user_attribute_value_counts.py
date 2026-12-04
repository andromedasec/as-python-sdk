"""as_user_attribute_value_counts_*, end to end against an in-process GraphQL server.

The query the SDK builds is executed (graphql-core) against a schema that mirrors what make
gen produces from UserAttributeKeyEntry.value_counts (identity_service.proto), with the input
types copied from the generated schema: IdentityTypeFilter.equals is the IdentityType ENUM,
so a wrong literal fails coercion here exactly as it would on the apiserver. The resolvers
implement the field's contract (rpc/user_attributes_service.go GetUserAttributeValueCounts):
the key is looked up with the same identity type, values are counted largest first, ties by
value, filtered by value/provider, paged, and pageInfo.count is the number of distinct values.

What this cannot catch: the generated schema differing from this mirror. After make gen,
validate one query against the real schema (see the module's last test, skipped until then).
"""
import re
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from graphql import build_schema, execute, print_ast, validate

from sdk.as_inventory import AndromedaInventory

_SDL = """
enum IdentityType { HUMAN IDENTITY_TYPE_UNSPECIFIED SERVICE }
input SearchFilter { equals: String icontains: String in: [String!] }
input IdentityTypeFilter {
  all: [IdentityType!] equals: IdentityType in: [IdentityType!]
  notEquals: IdentityType notIn: [IdentityType!]
}
input UserAttributeFilters {
  identityType: IdentityTypeFilter isPrimary: Boolean key: SearchFilter
  or: UserAttributeFilters providerId: SearchFilter value: SearchFilter
}
input PageArgs { cursor: String pageSize: Int skip: Int sort: String }
type PageInfo { count: Int! endCursor: String hasNextPage: Boolean }
type UserAttributeValueCount { value: String! identityCount: Int! }
type UserAttributeValueCountEdge { node: UserAttributeValueCount! }
type UserAttributeValueCountsConnection {
  edges: [UserAttributeValueCountEdge!]! pageInfo: PageInfo!
}
type UserAttributeKeyValueEntry { value: String! }
type UserAttributeKeyValueEdge { node: UserAttributeKeyValueEntry! }
type UserAttributeKeyValuesConnection {
  edges: [UserAttributeKeyValueEdge!]! pageInfo: PageInfo!
}
type UserAttributeKeyEntry {
  key: String!
  values(pageArgs: PageArgs, filters: UserAttributeFilters): UserAttributeKeyValuesConnection
  valueCounts(pageArgs: PageArgs, filters: UserAttributeFilters): UserAttributeValueCountsConnection
}
type UserAttributeKeyEdge { node: UserAttributeKeyEntry! }
type UserAttributeKeysConnection { edges: [UserAttributeKeyEdge!]! pageInfo: PageInfo! }
type Query {
  UserAttributes(filters: UserAttributeFilters, pageArgs: PageArgs): UserAttributeKeysConnection
}
"""

# (key, identity type, provider) -> {value: identity ids}. Mirrors user_attributes rows
# after the SQL's row selection; the fake only has to rank, filter and page them.
_DATA = {
    ("department", "HUMAN", "p-hr"): {"Finance": {"i1", "i2", "i3"}, "Claims": {"i3", "i4"},
                                      "Legal": {"i5"}, "Benefits": {"i6", "i7"}},
    ("department", "HUMAN", "p-ad"): {"Finance": {"i8"}},
    ("owner", "SERVICE", "p-hr"): {"Platform": {"n1", "n2"}},
}


class _Server:
    """Resolvers for the schema above, recording what each call received."""

    def __init__(self, data):
        self.data = data
        self.key_lookups: list[dict] = []
        self.count_calls: list[dict] = []
        self.schema = build_schema(_SDL)
        self.schema.query_type.fields["UserAttributes"].resolve = self._keys
        self.schema.get_type("UserAttributeKeyEntry").fields["valueCounts"].resolve = self._counts

    @staticmethod
    def _type(filters) -> str:
        return ((filters or {}).get("identityType") or {}).get("equals") or "HUMAN"

    def _keys(self, _root, _info, filters=None, pageArgs=None):
        self.key_lookups.append(filters)
        wanted, itype = filters["key"]["equals"], self._type(filters)
        found = any(k == wanted and t == itype for k, t, _ in self.data)
        edges = [{"node": {"key": wanted, "identity_type": itype}}] if found else []
        return {"edges": edges, "pageInfo": {"count": len(edges)}}

    def _counts(self, entry, _info, pageArgs=None, filters=None):
        self.count_calls.append({"pageArgs": pageArgs, "filters": filters})
        filters = filters or {}
        if filters.get("or") is not None:
            raise ValueError("valueCounts does not support filters.or")
        itype, provider = self._type(filters), (filters.get("providerId") or {}).get("equals")
        needle = ((filters.get("value") or {}).get("icontains") or "").lower()
        holders: dict[str, set] = {}
        for (key, t, prov), values in self.data.items():
            if key != entry["key"] or t != itype or (provider and prov != provider):
                continue
            for value, ids in values.items():
                if needle in value.lower():
                    holders.setdefault(value, set()).update(ids)
        ranked = sorted(holders.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        size, skip = (pageArgs or {}).get("pageSize") or 100, (pageArgs or {}).get("skip") or 0
        page = ranked[skip:skip + size]
        return {"edges": [{"node": {"value": v, "identityCount": len(ids)}} for v, ids in page],
                "pageInfo": {"count": len(ranked)}}


def _client(server: _Server):
    """A gql client stand-in that EXECUTES each request against the server's schema."""
    client = MagicMock(schema=server.schema)
    client.sent = []

    def run(request, **_):
        document = getattr(request, "document", request)
        client.sent.append(document)
        errors = validate(server.schema, document)
        assert errors == [], errors
        result = execute(server.schema, document)
        if result.errors:                 # gql's Client raises on errors; so does this
            raise RuntimeError(result.errors)
        out = MagicMock()
        out.formatted = {"data": result.data}
        return out

    client.execute.side_effect = run
    return client


@pytest.fixture
def server():
    return _Server(_DATA)


@pytest.fixture
def inv(server):
    inventory = AndromedaInventory.__new__(AndromedaInventory)
    inventory.default_page_size = 100
    inventory.gql_client = _client(server)
    return inventory


HUMAN = {"identityType": {"equals": "HUMAN"}}


# --- the base function: one page and the total ----------------------------------------------

def test_counts_are_largest_first_with_ties_by_value_and_total_of_distinct_values(inv):
    items, total = inv.as_user_attribute_value_counts_base_fn("department", HUMAN, 10, 0)
    assert items == [{"value": "Finance", "identityCount": 4},   # p-hr 3 + p-ad 1
                     {"value": "Benefits", "identityCount": 2},  # tie with Claims: by value
                     {"value": "Claims", "identityCount": 2},
                     {"value": "Legal", "identityCount": 1}]
    assert total == 4


def test_paging_reaches_the_server_and_total_stays_the_whole_count(inv, server):
    items, total = inv.as_user_attribute_value_counts_base_fn("department", HUMAN, 2, 1)
    assert [i["value"] for i in items] == ["Benefits", "Claims"]
    assert total == 4
    assert server.count_calls[-1]["pageArgs"] == {"pageSize": 2, "skip": 1}


def test_a_page_past_the_end_is_empty_but_keeps_the_total(inv):
    assert inv.as_user_attribute_value_counts_base_fn("department", HUMAN, 10, 50) == ([], 4)


def test_value_and_provider_filters_reach_the_counts_typed(inv, server):
    filters = {**HUMAN, "value": {"icontains": "fin"}, "providerId": {"equals": "p-hr"},
               "isPrimary": True}
    items, total = inv.as_user_attribute_value_counts_base_fn("department", filters, 10, 0)
    assert items == [{"value": "Finance", "identityCount": 3}] and total == 1
    received = server.count_calls[-1]["filters"]
    assert received["value"] == {"icontains": "fin"}
    assert received["providerId"] == {"equals": "p-hr"}
    assert received["isPrimary"] is True
    assert received["identityType"] == {"equals": "HUMAN"}, "coerced as the IdentityType enum"


def test_the_key_lookup_gets_only_the_key_and_identity_type(inv, server):
    """The value search narrows the counted values, never which key is found."""
    inv.as_user_attribute_value_counts_base_fn(
        "department", {**HUMAN, "value": {"icontains": "zzz"}}, 10, 0)
    assert server.key_lookups[-1] == {"key": {"equals": "department"},
                                      "identityType": {"equals": "HUMAN"}}


def test_an_nhi_key_is_found_and_counted_only_as_service(inv):
    service = {"identityType": {"equals": "SERVICE"}}
    assert inv.as_user_attribute_value_counts_base_fn("owner", service, 10, 0) == (
        [{"value": "Platform", "identityCount": 2}], 1)
    assert inv.as_user_attribute_value_counts_base_fn("owner", HUMAN, 10, 0) == ([], 0)


def test_without_an_identity_type_the_key_lookup_sends_none(inv, server):
    """The server then defaults to HUMAN (identityTypeFilterSQL), as for the values field."""
    assert inv.as_user_attribute_value_counts_base_fn("department", {}, 10, 0)[1] == 4
    assert server.key_lookups[-1] == {"key": {"equals": "department"}}


def test_an_unknown_key_is_empty_not_an_error(inv):
    assert inv.as_user_attribute_value_counts_base_fn("shoeSize", HUMAN, 10, 0) == ([], 0)


def test_a_server_error_is_raised_not_read_as_no_values(inv):
    with pytest.raises(RuntimeError, match="does not support filters.or"):
        inv.as_user_attribute_value_counts_base_fn(
            "department", {**HUMAN, "or": {"value": {"equals": "x"}}}, 10, 0)


@pytest.mark.parametrize("value", ["Finance & Accounting", 'Say "hi"', "R&D \\ Ops", "Ünïcödé"])
def test_search_text_is_sent_as_data_whatever_it_contains(inv, server, value):
    """The search is user text: quotes, backslashes and unicode must arrive unchanged."""
    inv.as_user_attribute_value_counts_base_fn(
        "department", {**HUMAN, "value": {"icontains": value}}, 10, 0)
    assert server.count_calls[-1]["filters"]["value"] == {"icontains": value}


def test_the_query_selects_only_what_is_read(inv):
    inv.as_user_attribute_value_counts_base_fn("department", HUMAN, 10, 0)
    text = re.sub(r"\s+", "", print_ast(inv.gql_client.sent[-1]))
    assert "valueCounts(" in text and "identityCount" in text and "pageInfo{count}" in text
    assert "values(" not in text, "the catalog values field is a different, uncounted read"


# --- the iterator ----------------------------------------------------------------------------

def test_itr_pages_through_every_value_and_stops_at_the_total(inv, server):
    rows = list(inv.as_user_attribute_value_counts_itr("department", page_size=2))
    assert [r["value"] for r in rows] == ["Finance", "Benefits", "Claims", "Legal"]
    # 4 values in pages of 2: the total ends the loop without a trailing empty probe page.
    assert [c["pageArgs"]["skip"] for c in server.count_calls] == [0, 2]


def test_itr_starts_at_skip_and_passes_identity_type(inv, server, monkeypatch):
    monkeypatch.setattr("sdk.as_inventory.time.sleep", lambda _s: None)
    rows = list(inv.as_user_attribute_value_counts_itr("department", page_size=1, skip=2,
                                                        identity_type="HUMAN"))
    assert [r["value"] for r in rows] == ["Claims", "Legal"]
    assert [c["pageArgs"]["skip"] for c in server.count_calls] == [2, 3]
    assert server.key_lookups[0]["identityType"] == {"equals": "HUMAN"}


def test_itr_does_not_mutate_the_callers_filters(inv):
    filters = {"value": {"icontains": "a"}}
    list(inv.as_user_attribute_value_counts_itr("department", value_filters=filters,
                                                identity_type="HUMAN"))
    assert filters == {"value": {"icontains": "a"}}


# --- after make gen: the same query against the real generated schema -------------------------

_REPO = Path(__file__).resolve().parents[4]
# What make gen writes (.github/gql-schema-outputs.txt); gitignored, so absent in a fresh clone.
_GENERATED = [*sorted((_REPO / "lib/go/api/graphql/schema").glob("*.graphqls")),
              *sorted((_REPO / "records/graphql").glob("*.graphqls"))]


def _generated_schema():
    text = "\n".join(p.read_text(encoding="utf-8") for p in _GENERATED if p.exists())
    if "valueCounts(" not in text:
        return None
    # The generated SDL uses directives it does not declare (requiresRole, internal, ...).
    # Match GraphQL names only: docstrings carry text like nhi.create_key@2, and @2 is
    # not a valid directive name.
    names = sorted(set(re.findall(r"@([A-Za-z_]\w*)", text))
                   - set(re.findall(r"directive @(\w+)", text)))
    decls = "".join(f"directive @{n}(roles: [String], preferences: [String]) on "
                    "FIELD_DEFINITION | OBJECT | INPUT_FIELD_DEFINITION | ENUM_VALUE | "
                    "ARGUMENT_DEFINITION | INPUT_OBJECT | INTERFACE | UNION | ENUM | SCALAR\n"
                    for n in names)
    # The files only `extend type Query` (and Mutation, ...); gqlgen declares the base types
    # elsewhere. Give each extended type with no definition an empty base to extend.
    defined = set(re.findall(r"^(?:type|input|interface|enum|union|scalar) (\w+)", text, re.M))
    for name in sorted(set(re.findall(r"^extend type (\w+)", text, re.M)) - defined):
        decls += f"type {name} {{ _base: Boolean }}\n"
    # gqlgen also binds scalars (Time, Map, ...) declared outside these files: declare each
    # one the build reports as unknown, then build again.
    for _ in range(100):
        try:
            return build_schema(decls + text, assume_valid_sdl=True)
        except TypeError as exc:
            unknown = re.search(r"Unknown type: '(\w+)'", str(exc))
            if not unknown:
                raise
            decls += f"scalar {unknown.group(1)}\n"
    raise AssertionError("could not build the generated schema")


@pytest.mark.skipif(_generated_schema() is None,
                    reason="generated schema without valueCounts: run make gen first")
def test_query_is_valid_against_the_generated_schema():
    schema = _generated_schema()
    sent = []
    inventory = AndromedaInventory.__new__(AndromedaInventory)
    inventory.gql_client = MagicMock(schema=schema)
    empty = MagicMock(formatted={"data": {"UserAttributes": {"edges": []}}})
    inventory.gql_client.execute.side_effect = (
        lambda req, **_: sent.append(getattr(req, "document", req)) or empty)
    inventory.as_user_attribute_value_counts_base_fn(
        "department", {**HUMAN, "value": {"icontains": "fin"}, "isPrimary": True}, 25, 0)
    assert validate(schema, sent[0]) == []
