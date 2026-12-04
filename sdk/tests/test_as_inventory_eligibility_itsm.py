"""The eligibility-details query's opt-in access request profile selection.

A profile that requires an ITSM ticket is only readable per eligibility row
(accessRequestProfile.itsmSettings.validItsmTicketCheckEnabled), and the server resolves an
effective profile for every row it is asked for. So the selection is opt-in, is made only
through fields the caller's schema shows, and must not turn one row's unresolvable profile
(a bundle row has no provider) into a failure of the whole page.
"""
from pathlib import Path
from unittest.mock import MagicMock

import pytest
from gql.transport.exceptions import TransportQueryError
from graphql import build_schema, print_ast

from sdk.as_inventory import AndromedaInventory

_REPO_ROOT = Path(__file__).resolve().parents[4]
_PROFILE_LINE = "accessRequestProfile: PolicyAccessRequestProfile"


def _sdl() -> str:
    files = sorted((_REPO_ROOT / "lib/go/api/graphql/schema").glob("*.graphqls"))
    if not files:
        pytest.skip("generated GraphQL schema absent (make gen)")
    files += sorted((_REPO_ROOT / "records/graphql").glob("*.graphqls"))
    return "type Query\n" + "\n".join(p.read_text() for p in files)


def _inventory(sdl_edit=None):
    sdl = _sdl()
    if sdl_edit:
        sdl = sdl_edit(sdl)
    inv = AndromedaInventory.__new__(AndromedaInventory)
    inv.gql_client = MagicMock()
    inv.gql_client.schema = build_schema(sdl, assume_valid_sdl=True)
    inv.default_page_size = 25
    inv.gql_client.execute.return_value.formatted = {"data": _data([{"providerId": "p1"}])}
    return inv


def _data(nodes):
    return {"Identity": {"eligibilityDetails": {
        "edges": [{"node": n} for n in nodes], "pageInfo": {"count": len(nodes)}}}}


def _query_text(inv) -> str:
    return print_ast(inv.gql_client.execute.call_args.args[0].document)


def _drop_profile_field(sdl):
    """Rename the field, as a schema from a server that lacks it would not list it."""
    assert _PROFILE_LINE in sdl
    return sdl.replace(_PROFILE_LINE, "oldAccessRequestProfile: PolicyAccessRequestProfile")


def test_the_query_is_unchanged_without_the_opt_in():
    inv = _inventory()
    inv.as_identity_eligibility_details_base_fn("id-1")
    assert "accessRequestProfile" not in _query_text(inv)


def test_the_opt_in_selects_the_itsm_requirement_only():
    inv = _inventory()
    inv.as_identity_eligibility_details_base_fn("id-1", include_access_request_profile=True)
    text = " ".join(_query_text(inv).split())
    assert "accessRequestProfile { itsmSettings { validItsmTicketCheckEnabled } }" in text


def test_the_summary_projection_never_selects_the_profile():
    inv = _inventory()
    inv.as_identity_eligibility_details_base_fn(
        "id-1", summary=True, include_access_request_profile=True)
    assert "accessRequestProfile" not in _query_text(inv)


def test_a_schema_without_the_field_gets_the_plain_query_and_no_error():
    inv = _inventory(_drop_profile_field)
    items, _ = inv.as_identity_eligibility_details_base_fn(
        "id-1", include_access_request_profile=True)
    assert "accessRequestProfile" not in _query_text(inv)
    assert items == [{"providerId": "p1"}]


def test_a_row_whose_profile_fails_keeps_the_page():
    """A bundle row has no provider, so its profile resolver answers NotFound. The field is
    nullable, so the server returns the page with that field null plus an error."""
    inv = _inventory()
    rows = [{"providerId": "p1", "accessRequestProfile": {"itsmSettings": {
                 "validItsmTicketCheckEnabled": True}}},
            {"providerId": None, "accessRequestProfile": None}]
    inv.gql_client.execute.side_effect = TransportQueryError(
        "not found",
        errors=[{"message": "not found", "path": [
            "Identity", "eligibilityDetails", "edges", 1, "node", "accessRequestProfile"]}],
        data=_data(rows))

    items, total = inv.as_identity_eligibility_details_base_fn(
        "id-1", include_access_request_profile=True)

    assert items == rows
    assert total == 2


def test_an_error_with_no_data_still_raises():
    inv = _inventory()
    inv.gql_client.execute.side_effect = TransportQueryError(
        "boom", errors=[{"message": "boom"}], data=None)
    with pytest.raises(TransportQueryError):
        inv.as_identity_eligibility_details_base_fn("id-1", include_access_request_profile=True)


def test_the_bounded_variant_passes_the_opt_in_to_every_page():
    inv = _inventory()
    inv.as_identity_eligibility_details_base_fn = MagicMock(
        side_effect=[([{"a": 1}], 2), ([{"a": 2}], 2)])
    items, total, too_large = inv.as_identity_eligibility_details_bounded(
        "id-1", page_size=1, include_access_request_profile=True)
    assert (items, total, too_large) == ([{"a": 1}, {"a": 2}], 2, False)
    for call in inv.as_identity_eligibility_details_base_fn.call_args_list:
        assert call.kwargs["include_access_request_profile"] is True
