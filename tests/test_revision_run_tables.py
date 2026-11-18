import re
import subprocess
from pathlib import Path

import pytest

from tools.tables import current_runs, settle

ROOT = Path(__file__).resolve().parent.parent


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


def test_duplicate_collected_run_is_ambiguous():
    row = dict(solver="discopt", name="feature", runs="123", commit="abc")
    data = (dict(solver="discopt", time_limit=60, arms={"cand": {"sha": "abc"}}), [])
    with pytest.raises(ValueError, match="duplicate collected run"):
        current_runs(row, {("discopt-old", "123"): data, ("discopt-new", "123"): data})


def collected(run_id, sha, limit=60, base=None, opts=None, instances=("a",)):
    """A run as `load_runs` gives it: {(collection, run id): (run.json, rows)}."""
    arms = {"base": {"sha": base or "base", "opts": {}}, "cand": {"sha": sha, "opts": {"switch": "1"} if opts is None else opts}}
    return {("discopt-feature", run_id): ({"time_limit": limit, "arms": arms}, [{"instance": n} for n in instances])}


def test_a_row_with_another_commit_shows_the_runs_it_lists():
    # A default flip or a fix keeps the measured run but records its own commit.
    row = dict(solver="discopt", name="feature", runs="1", commit="flip")
    assert current_runs(row, collected("1", "measured"))[60][0] == "1"


def test_self_and_control_runs_are_not_the_measurement():
    runs = {**collected("1", "feat"), **collected("2", "base", base="base", opts={})}
    row = dict(solver="discopt", name="feature", runs="1 2", commit="flip")  # the control is the latest run
    found = current_runs(row, runs)
    assert found[60][0] == "1" and found[60][1]["repeats"] == []


def test_of_runs_of_several_commits_the_rows_commit_decides_else_the_latest():
    runs = {**collected("1", "old"), **collected("3", "old", limit=600), **collected("4", "new")}
    found = current_runs(dict(solver="discopt", runs="1 4 3", commit="old"), runs)
    assert {limit: found[limit][0] for limit in found} == {60.0: "1", 600.0: "3"} and found[60][1]["repeats"] == []
    found = current_runs(dict(solver="discopt", runs="4 1 3", commit="other"), runs)  # listed out of order
    assert {limit: found[limit][0] for limit in found} == {60.0: "4"}
    assert current_runs(dict(solver="discopt", runs="1 3 5", commit="other"), runs) == {}  # run 5 is not collected


def fairness(original_disturbed, repeat_disturbed):
    return {"fairness": [{"run": 0, "kind": "measurement", "measured": True, "disturbed": original_disturbed},
                         {"run": 1, "kind": "fairness repeat", "measured": False, "disturbed": repeat_disturbed}]}


@pytest.mark.parametrize("repeat_disturbed, measured", [(False, "2"), (True, "1"), (None, "1")])
def test_a_listed_fairness_repeat_that_passes_is_the_measurement(repeat_disturbed, measured):
    # The original passes under the current noise reference, but the ledger lists its fairness repeat,
    # which is run only for a disturbed run.
    found = current_runs(dict(solver="discopt", runs="1 2", commit="c"), {**collected("1", "c"), **collected("2", "c")})
    settled = settle(found, fairness(False, repeat_disturbed))
    assert settled[60][0] == measured
    assert [run_id for run_id, _, _ in settled[60][1]["repeats"]] == [{"1": "2", "2": "1"}[measured]]


def test_of_two_passing_fairness_repeats_the_first_replaces_a_disturbed_original():
    runs = {**collected("1", "c"), **collected("2", "c"), **collected("3", "c")}
    found = current_runs(dict(solver="discopt", runs="1 2 3", commit="c"), runs)
    result = {"fairness": [{"run": 0, "kind": "fairness repeat", "measured": False, "disturbed": True},
                           {"run": 1, "kind": "measurement", "measured": True, "disturbed": False},
                           {"run": 2, "kind": "fairness repeat", "measured": False, "disturbed": False}]}
    assert settle(found, result)[60][0] == "2"


@pytest.mark.parametrize("line, fails", [
    ("LaTeX Warning: Label `eq:x' multiply defined.", True),
    ("LaTeX Warning: There were multiply-defined labels.", True),
    ("LaTeX Warning: Reference `eq:x' on page 3 undefined on input line 9.", True),
    ("LaTeX Warning: Citation `a2020b' on page 3 undefined on input line 9.", True),
    ("Output written on build/main.pdf (3 pages).", False)])
def test_the_build_log_check_fails_on_duplicate_labels_and_undefined_references(tmp_path, line, fails):
    pattern = re.search(r'grep -E "([^"]+)" build/main.log', (ROOT / "report/Makefile").read_text()).group(1)
    (tmp_path / "main.log").write_text(line + "\n")
    found = subprocess.run(["grep", "-E", pattern, str(tmp_path / "main.log")], capture_output=True).returncode == 0
    assert found == fails
