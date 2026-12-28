"""Exercise both numerical draws without building or running solvers."""
import csv
import hashlib
import json
import resource
import shutil
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

import bench
from tools import check_solutions


@pytest.mark.parametrize("solver", ["scip", "discopt"])
@pytest.mark.parametrize("draw, name", [("holdout", "x_h"), ("confirmation", "x_c")])
def test_generated_inputs_and_offline_report(tmp_path, monkeypatch, solver, draw, name):
    source, out = tmp_path / "minlplib", tmp_path / "run"
    source.mkdir()
    (source / "instancedata.csv").write_text("name;objsense;primalbound;dualbound\nx;min;1;1\n")
    (tmp_path / "sets").mkdir()
    (tmp_path / "sets" / f"{draw}.txt").write_text(f"{name}\n")
    manifest = tmp_path / draw / "manifest.csv"
    manifest.parent.mkdir()
    empty = hashlib.sha256(b"").hexdigest()
    manifest.write_text(f"name,nl_sha256,col_sha256\n{name},{empty},{empty}\n")
    data = out / draw

    def prepare(original, dest, *, set_name):
        assert (original, dest, set_name) == (source, data, draw)
        (dest / "nl").mkdir(parents=True, exist_ok=True)
        (dest / "nl" / f"{name}.nl").touch()
        (dest / "col").mkdir(exist_ok=True)
        (dest / "col" / f"{name}.col").touch()
        (dest / "instancedata.csv").write_text(f"name;objsense;primalbound;dualbound\n{name};max;;\n")
        shutil.copyfile(manifest, dest / "manifest.csv")

    record = {"status": "optimal", "objective": 5, "bound": 5, "nodes": 1}
    inputs = []

    def launch(cmd, **kwargs):
        if solver == "scip":
            model = Path(cmd[1])
            model.with_suffix(".sol").touch()
        else:
            model = Path(cmd[2])
            Path(cmd[4]).write_text(json.dumps(record))
            Path(cmd[5]).touch()
        inputs.append(model.resolve())

    monkeypatch.setitem(sys.modules, "holdout.generate", SimpleNamespace(prepare=prepare))
    monkeypatch.setattr(bench, "ROOT", tmp_path)
    monkeypatch.setattr(bench, "HOME", tmp_path)
    monkeypatch.setattr(bench, "DATA", source)
    monkeypatch.setattr(bench, "subprocess", SimpleNamespace(Popen=launch, STDOUT=-2))
    monkeypatch.setattr(bench, "wait_with_usage", lambda *args: (0, False, resource.getrusage(resource.RUSAGE_SELF)))
    monkeypatch.setattr(bench, "parse_scip", lambda text: record)
    for method in ("build", "resolve", "recipe", "deps", "git", "build_checker", "pack_run_solutions"):
        monkeypatch.setattr(bench, method, Mock(return_value="stub"))
    monkeypatch.setattr(check_solutions, "build_checker", Mock())
    check = Mock(return_value={"status": "ok", "tier": "solver", "raw": {"obj_eval": 5}})
    monkeypatch.setattr(check_solutions, "check_one", check)

    run_cmd = ["bench.py", "run", "--set", draw, "--solver", solver, "--cand", "next",
               "--out", str(out), "--workers", "1"]
    monkeypatch.setattr(sys, "argv", run_cmd)
    bench.main()
    assert inputs == [data / "nl" / f"{name}.nl"] * 2
    assert [call.args[0] for call in check.call_args_list] == inputs
    run = json.loads((out / "run.json").read_text())
    assert run[f"{draw}_manifest_sha256"] == bench.sha256(manifest)
    assert run[f"{draw}_senses"] == {name: "max"}
    assert run["primal_check"]["checked"] == 2
    assert not (out / "notable_solutions").exists()

    # Downloaded artifacts omit generated inputs. Reporting needs only run metadata.
    shutil.rmtree(data)
    bench.report(out)
    with (out / "instances.csv").open() as f:
        row, = csv.DictReader(f)
    assert (row["instance"], row["objsense"], row["ref_primal"], row["ref_dual"]) == (name, "max", "", "")
    assert row["base_class"] == row["cand_class"] == "unverified"
    assert f"{draw.capitalize()} instances have no reference bounds" in (out / "report.md").read_text()
    with pytest.raises(RuntimeError, match=f"missing or mismatched {draw} data"):
        check_solutions.check_run(out, workers=1)

    check_cmd = ["bench.py", "check", str(out), "--workers", "1", "--no-pack"]
    monkeypatch.setattr(sys, "argv", check_cmd)
    check.reset_mock()
    bench.main()
    assert [call.args[0] for call in check.call_args_list] == inputs

    (data / "nl" / f"{name}.nl").write_text("different model")
    with pytest.raises(RuntimeError, match=f"input differs from the {draw} manifest"):
        check_solutions.check_run(out, workers=1)

    manifest.write_text("changed\n")
    for cmd in (run_cmd, check_cmd):
        monkeypatch.setattr(sys, "argv", cmd)
        with pytest.raises(SystemExit, match=f"{draw} manifest differs"):
            bench.main()
    assert check.call_count == 2
    assert len(inputs) == 2
