"""Local fixtures for the one-off, read-only artifact exporter."""
import importlib.util
import json
from pathlib import Path
import sys

import pytest

SPEC = importlib.util.spec_from_file_location(
    "artifact_recovery", Path(__file__).parents[1] / "tools/recover_discopt_control_artifact.py")
recovery = importlib.util.module_from_spec(SPEC)
sys.path.insert(0, str(Path(__file__).parents[1] / "tools"))
SPEC.loader.exec_module(recovery)
sys.path.pop(0)


@pytest.fixture
def files(tmp_path, monkeypatch):
    source = tmp_path / "original"
    source.mkdir()
    metadata = {"solver": "discopt", "set": "full", "time_limit": 60.0, "memory_mb": 16000,
                "workers": 24, "cpus": None, "bench_commit": recovery.HARNESS,
                "dir": recovery.ORIGINAL_DIR, "base_reused_from": recovery.ORIGIN,
                "arms": {arm: {"sha": recovery.BASELINE, "opts": {}, "ref": "baseline"}
                         for arm in ("base", "cand")},
                "started": "original-start", "finished": "original-finish"}
    (source / "run.json").write_text(json.dumps(metadata))
    (source / "results.jsonl").write_text("".join(
        json.dumps({"name": str(i), "arm": arm, "cpu": None}) + "\n"
        for arm in ("base", "cand") for i in range(1609)))
    for name in ("report.md", "summary.json", "instances.csv"):
        (source / name).write_bytes(b"original bytes\n")
    monkeypatch.setattr(recovery, "SOURCE", source)
    context = {"runner_name": "dantzig", "host": "dantzig.ecn.purdue.edu",
               "workflow_ref": recovery.BRANCH, "workflow_sha": "a" * 40,
               "recovery_run_id": "123", "recovery_attempt": "1",
               "confirmed_original_run": recovery.ORIGINAL_RUN}
    return source, tmp_path / "stage", context


def test_exports_exact_bytes_and_original_metadata(files):
    source, stage, context = files
    before = {p.name: p.read_bytes() for p in source.iterdir()}
    receipt = recovery.recover(stage, context)
    assert receipt["validation_passed"]
    assert receipt["original_run_metadata"]["finished"] == "original-finish"
    for name, content in before.items():
        assert (source / name).read_bytes() == (stage / "original" / name).read_bytes() == content
        item = receipt["files"][name]
        assert item["before_sha256"] == item["copied_sha256"] == item["after_sha256"]


def test_invalid_metadata_is_copied_before_rejection(files):
    source, stage, context = files
    (source / "run.json").write_bytes(b"not json\n")
    receipt = recovery.recover(stage, context)
    assert not receipt["validation_passed"]
    assert len(receipt["files"]) == 5
    assert (stage / "original/run.json").read_bytes() == b"not json\n"
    assert (stage / "recovery-receipt.json").is_file()


def test_wrong_runner_exports_error_receipt_without_reading_originals(files):
    _, stage, context = files
    context["runner_name"] = "different-runner"
    receipt = recovery.recover(stage, context)
    assert not receipt["validation_passed"]
    assert receipt["files"] == {}
    assert (stage / "recovery-receipt.json").is_file()


def test_missing_or_symlink_file_retains_other_originals(files):
    source, stage, context = files
    (source / "summary.json").unlink()
    (source / "report.md").unlink()
    (source / "report.md").symlink_to(source / "run.json")
    receipt = recovery.recover(stage, context)
    assert not receipt["validation_passed"]
    assert set(receipt["files"]) == {"run.json", "results.jsonl", "instances.csv"}
    assert (source / "report.md").is_symlink()


def test_overlapping_stage_is_rejected_without_source_writes(files):
    source, _, context = files
    with pytest.raises(ValueError, match="outside"):
        recovery.recover(source / "stage", context)
    assert not (source / "stage").exists()


def test_existing_stage_is_never_overwritten(files):
    _, stage, context = files
    recovery.recover(stage, context)
    before = (stage / "recovery-receipt.json").read_bytes()
    with pytest.raises(FileExistsError):
        recovery.recover(stage, context)
    assert (stage / "recovery-receipt.json").read_bytes() == before


def test_entrypoint_emits_decodable_exact_originals(files, monkeypatch, capsys):
    source, stage, context = files
    monkeypatch.setattr(recovery.platform, "node", lambda: context["host"])
    for key, value in {"RUNNER_NAME": context["runner_name"], "GITHUB_REF": context["workflow_ref"],
                       "GITHUB_SHA": context["workflow_sha"], "GITHUB_RUN_ID": "123",
                       "GITHUB_RUN_ATTEMPT": "1", "CONFIRM_ORIGINAL_RUN": recovery.ORIGINAL_RUN,
                       "RUNNER_TEMP": str(stage.parent)}.items():
        monkeypatch.setenv(key, value)
    assert recovery.main() == 0
    from artifact_log_bundle import decode_log
    decoded = stage.parent / "decoded"
    decode_log(capsys.readouterr().out, decoded, "123")
    for name in recovery.FILES:
        assert (decoded / "original" / name).read_bytes() == (source / name).read_bytes()
