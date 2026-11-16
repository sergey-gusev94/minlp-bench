import pytest

from tools.tables import current_runs


@pytest.mark.parametrize("recorded_solver", [False, True])
@pytest.mark.parametrize("collection", ["discopt-onehot-transport-floor", "discopt-conditioned-assignment"])
def test_ledger_run_survives_collection_rename(collection, recorded_solver):
    row = dict(solver="discopt", name="onehot-transport-floor", runs="123", commit="abc")
    run = dict(solver="discopt", time_limit=60, arms={"cand": {"sha": "abcdef"}})
    if not recorded_solver:
        run.pop("solver")
    records = [{"instance": "example"}]
    found = current_runs(row, {(collection, "123"): (run, records)})
    assert found[60][0] == "123"
    assert found[60][2] == records
    assert current_runs({**row, "commit": "other"}, {(collection, "123"): (run, records)}) == {}


def test_duplicate_collected_run_is_ambiguous():
    row = dict(solver="discopt", name="feature", runs="123", commit="abc")
    data = (dict(solver="discopt", time_limit=60, arms={"cand": {"sha": "abc"}}), [])
    with pytest.raises(ValueError, match="duplicate collected run"):
        current_runs(row, {("discopt-old", "123"): data, ("discopt-new", "123"): data})
