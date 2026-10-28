"""Copy existing control artifacts; never import or execute benchmark code."""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import shutil
import stat

from artifact_log_bundle import emit_bundle

ORIGINAL_RUN = "40644002760"
ORIGINAL_DIR = "/local/scratch/a/sgusev/minlp-bench-data/runs/40644002760-discopt-full"
SOURCE = Path(ORIGINAL_DIR)
FILES = ("run.json", "results.jsonl", "report.md", "summary.json", "instances.csv")
BRANCH = "refs/heads/ops/recover-discopt-control-40644002760"
BASELINE = "8740242d1688072bd9b444cc106a5b2370ccad86"
HARNESS = "255831890a6a446257916e8f9e2df039976a9456"
ORIGIN = {"run": "/local/scratch/a/sgusev/minlp-bench-data/runs/40616068911-discopt-full",
          "measured": "2026-10-28T00:26:20.770985"}


def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def inspect_copies(original: Path, receipt: dict) -> None:
    errors = receipt["validation_errors"]
    try:
        metadata = json.loads((original / "run.json").read_text())
        receipt["original_run_metadata"] = metadata
        expected = {"solver": "discopt", "set": "full", "time_limit": 60.0,
                    "memory_mb": 16000, "workers": 24, "cpus": None,
                    "bench_commit": HARNESS, "dir": ORIGINAL_DIR, "base_reused_from": ORIGIN}
        for key, value in expected.items():
            if key not in metadata or metadata[key] != value:
                errors.append(f"original run.json {key} differs")
        for arm in ("base", "cand"):
            value = metadata.get("arms", {}).get(arm, {})
            if value.get("sha") != BASELINE or value.get("opts") != {} or value.get("ref") != "baseline":
                errors.append(f"original {arm} source/options/ref differ")
    except Exception as exc:
        errors.append(f"copied run.json: {type(exc).__name__}: {exc}")
    try:
        pairs, names = set(), {"base": set(), "cand": set()}
        counts, duplicates, invalid = {"base": 0, "cand": 0}, 0, 0
        with (original / "results.jsonl").open() as stream:
            for line in stream:
                row = json.loads(line)
                arm, name = row.get("arm"), row.get("name")
                if arm not in counts or not isinstance(name, str) or "cpu" not in row or row["cpu"] is not None:
                    invalid += 1
                    continue
                pair = (name, arm)
                duplicates += pair in pairs
                pairs.add(pair)
                counts[arm] += 1
                names[arm].add(name)
        receipt["raw_shape"] = {"counts": counts, "duplicates": duplicates,
                                "invalid_records": invalid, "same_names": names["base"] == names["cand"]}
        if counts != {"base": 1609, "cand": 1609} or duplicates or invalid or names["base"] != names["cand"]:
            errors.append("raw rows do not form unique complete 1609-instance automatic-placement arms")
    except Exception as exc:
        errors.append(f"copied results.jsonl: {type(exc).__name__}: {exc}")


def recover(stage: Path, context: dict) -> dict:
    source, stage = SOURCE.resolve(), stage.resolve()
    if stage == source or source in stage.parents or stage in source.parents:
        raise ValueError("staging must be outside the original measurement directory")
    stage.mkdir(parents=True, exist_ok=False)
    originals = stage / "original"
    originals.mkdir()
    receipt = {"role": "artifact-only export; no new benchmark or control execution",
               "original_run_id": ORIGINAL_RUN, "original_directory": ORIGINAL_DIR,
               "resolved_original_directory": str(source), "staging_directory": str(stage),
               "recovery_context": context, "started_at": dt.datetime.now(dt.timezone.utc).isoformat(),
               "files": {}, "validation_errors": [], "benchmark_invoked": False,
               "originals_or_cache_written": False}
    errors = receipt["validation_errors"]
    if (context.get("runner_name") != "dantzig" or context.get("host", "").split(".")[0] != "dantzig"
            or context.get("workflow_ref") != BRANCH or context.get("confirmed_original_run") != ORIGINAL_RUN
            or not re.fullmatch(r"[0-9a-f]{40}", context.get("workflow_sha", ""))
            or not re.fullmatch(r"[0-9]+", context.get("recovery_run_id", ""))
            or not re.fullmatch(r"[1-9][0-9]*", context.get("recovery_attempt", ""))):
        errors.append("runner or recovery workflow identity differs")
    if SOURCE.is_symlink() or not source.is_dir():
        errors.append("original measurement directory is absent or a symlink")
    if not errors:
        # Preserve every available original before interpreting its contents.
        for name in FILES:
            src, dst = source / name, originals / name
            try:
                before_stat = src.lstat()
                if not stat.S_ISREG(before_stat.st_mode):
                    raise ValueError("source is not a regular file")
                before = digest(src)
                with src.open("rb") as reader, dst.open("xb") as writer:
                    shutil.copyfileobj(reader, writer)
                receipt["files"][name] = {"before_sha256": before, "copied_sha256": digest(dst),
                                           "bytes": dst.stat().st_size,
                                           "before_size": before_stat.st_size,
                                           "before_mtime_ns": before_stat.st_mtime_ns}
            except Exception as exc:
                errors.append(f"copy {name}: {type(exc).__name__}: {exc}")
        for name, evidence in receipt["files"].items():
            try:
                src = source / name
                after_stat = src.stat()
                evidence.update(after_sha256=digest(src), after_size=after_stat.st_size,
                                after_mtime_ns=after_stat.st_mtime_ns)
                if (len({evidence[k] for k in ("before_sha256", "copied_sha256", "after_sha256")}) != 1
                        or evidence["before_size"] != evidence["after_size"]
                        or evidence["before_mtime_ns"] != evidence["after_mtime_ns"]):
                    errors.append(f"original/copy stability check differs for {name}")
            except Exception as exc:
                errors.append(f"post-copy {name}: {type(exc).__name__}: {exc}")
        inspect_copies(originals, receipt)
    receipt["finished_at"] = dt.datetime.now(dt.timezone.utc).isoformat()
    receipt["validation_passed"] = not errors and len(receipt["files"]) == len(FILES)
    (stage / "recovery-receipt.json").write_text(json.dumps(receipt, indent=2) + "\n")
    return receipt


def main() -> int:
    context = {"runner_name": os.environ.get("RUNNER_NAME", ""), "host": platform.node(),
               "workflow_ref": os.environ.get("GITHUB_REF", ""), "workflow_sha": os.environ.get("GITHUB_SHA", ""),
               "recovery_run_id": os.environ.get("GITHUB_RUN_ID", ""),
               "recovery_attempt": os.environ.get("GITHUB_RUN_ATTEMPT", ""),
               "confirmed_original_run": os.environ.get("CONFIRM_ORIGINAL_RUN", "")}
    if not re.fullmatch(r"[0-9]+", context["recovery_run_id"]) or not re.fullmatch(r"[1-9][0-9]*", context["recovery_attempt"]):
        raise ValueError("invalid recovery run or attempt")
    temporary = Path(os.environ["RUNNER_TEMP"])
    if not temporary.is_absolute():
        raise ValueError("RUNNER_TEMP must be absolute")
    stage = temporary / f"discopt-control-recovery-{ORIGINAL_RUN}-{context['recovery_run_id']}-{context['recovery_attempt']}"
    receipt = recover(stage, context)
    print(json.dumps(receipt, indent=2))
    try:
        emit_bundle(stage, context["recovery_run_id"])
    except ValueError:
        # The normal artifact uploader still runs and preserves the receipt/copies.
        return 1
    return 0 if receipt["validation_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
