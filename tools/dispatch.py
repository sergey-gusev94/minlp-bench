#!/usr/bin/env python3
"""A queue of benchmark runs, submitted one at a time.

    dispatch.py add --name N --solver S --candidate REF --set SET --time-limit T
                    [--base REF] [--base-opts "key=value ..."] [--cand-opts "key=value ..."]
                    [--feature F] [--affected LIST]
    dispatch.py once       the scheduled tick
    dispatch.py status     a table of the queue

The queue is the file ~/minlp-queue/queue.jsonl (env MINLP_QUEUE), one JSON object
per line, with status pending, submitted, done, failed or cancelled. GitHub cancels a job that
waits more than 24 hours for the runner, so a run is submitted only when no
Benchmark run is queued or in progress. A 600 s self-comparison (same candidate, base and options)
fills idle time: it is submitted only when no other entry is pending. Runs use the workflow and the sets of `main`
of minlp-bench: `add` refuses a set or affected list that is not there yet, wherever
the feature's pull request lives.
"""
import argparse
import fcntl
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import uuid
from pathlib import Path

REPO = "sergey-gusev94/minlp-bench"
QUEUE = Path(os.environ.get("MINLP_QUEUE", "~/minlp-queue/queue.jsonl")).expanduser()
FIND_RUN_ATTEMPTS, FIND_RUN_WAIT = 5, 3.0  # seconds; GitHub lists a new run after a moment
LOST_AFTER = 1800.0  # seconds without a run on GitHub before a submission counts as lost


def gh(*args):
    """Run gh and return its output; a failure raises CalledProcessError."""
    return subprocess.run(["gh", *args], check=True, text=True, capture_output=True, timeout=120).stdout


def read_queue(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()] if path.exists() else []


def write_queue(path, entries):
    """Replace the queue file in one step."""
    with tempfile.NamedTemporaryFile("w", dir=path.parent, prefix=path.name, delete=False) as f:
        f.write("".join(json.dumps(e) + "\n" for e in entries))
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)


def lock(path, wait):
    """The queue's lock, or None if another invocation holds it and `wait` is false."""
    path.parent.mkdir(parents=True, exist_ok=True)
    handle = open(f"{path}.lock", "w")
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | (0 if wait else fcntl.LOCK_NB))
    except BlockingIOError:
        handle.close()
        return None
    return handle


def workflow_runs():
    runs = json.loads(gh("run", "list", "-R", REPO, "--workflow", "bench.yml", "--limit", "100",
                         "--json", "databaseId,status,conclusion,event,displayTitle"))
    return {r["databaseId"]: r for r in runs}


def update(entries, runs, now):
    """Attach run ids to submissions and close finished entries. True if anything changed."""
    changed = False
    claimed = {e.get("run_id") for e in entries}
    for e in entries:
        if e["status"] != "submitted":
            continue
        if e.get("run_id") is None:
            # Only a run labelled with this entry's token: another dispatch can also have started.
            new = [i for i, r in runs.items() if i > e["after_run_id"] and r["event"] == "workflow_dispatch"
                   and i not in claimed and e["token"] in r.get("displayTitle", "")]
            if new:
                e["run_id"] = min(new)
                claimed.add(e["run_id"])
                e.pop("ambiguous", None)
                changed = True
            elif now - e["submitted_at"] > LOST_AFTER:
                if e.get("ambiguous"):  # GitHub never had it, so submitting again cannot run it twice
                    for key in ("ambiguous", "token", "after_run_id", "submitted_at"):
                        e.pop(key, None)
                    e["status"] = "pending"
                else:
                    e["status"] = "failed"
                    e["error"] = "GitHub accepted the submission, but no run appeared"
                changed = True
                continue
            else:
                continue
        run = runs.get(e["run_id"])
        if run is None:  # older than the list, or deleted
            try:
                run = json.loads(gh("run", "view", str(e["run_id"]), "-R", REPO, "--json", "status,conclusion"))
            except subprocess.CalledProcessError as error:
                if "HTTP 404" not in (error.stderr or ""):
                    raise
                e["status"] = "failed"
                e["error"] = "the run was deleted"
                changed = True
                continue
        if run["status"] == "completed":
            e["status"] = "done" if run["conclusion"] == "success" else "failed"
            e["conclusion"] = run["conclusion"]
            changed = True
    return changed


def submit(entry):
    args = ["workflow", "run", "bench.yml", "-R", REPO, "--ref", "main"]
    for field in ("solver", "candidate", "base", "set", "time_limit", "base_opts", "cand_opts", "feature", "affected", "token"):
        if entry.get(field) not in (None, ""):
            args += ["-f", f"{field}={entry[field]}"]
    gh(*args)


def idle_only(entry):
    """A 600 s self-comparison, which waits until nothing else is pending.

    Same commit and same options in both arms; a same-commit run whose arms differ
    by options measures a switch and is an ordinary run."""
    return (entry["candidate"] == entry["base"] and str(entry["time_limit"]) == "600"
            and (entry.get("base_opts") or "") == (entry.get("cand_opts") or ""))


def blocks_runner(run, entries):
    """A cancelled submission can leave a queued record with no jobs on GitHub."""
    if run["status"] == "completed":
        return False
    run_id = run["databaseId"]
    if (run["status"] == "queued" and run.get("event") == "workflow_dispatch"
            and run.get("displayTitle") == "Benchmark"
            and any(e["status"] == "cancelled" and e.get("unstarted_run_id") == run_id for e in entries)):
        # Only a manually identified record qualifies. Check every time so
        # even the first waiting job on that run restores the normal block.
        jobs = json.loads(gh("api", f"repos/{REPO}/actions/runs/{run_id}/jobs?filter=all&per_page=1"))
        return jobs["total_count"] != 0
    return True


def once(path=QUEUE, sleep=time.sleep, clock=time.time):
    held = lock(path, wait=False)
    if held is None:
        print("another invocation holds the queue")
        return
    with held:
        entries = read_queue(path)
        if not any(e["status"] in ("pending", "submitted") for e in entries):
            return
        runs = workflow_runs()
        if update(entries, runs, clock()):
            write_queue(path, entries)
        if any(e["status"] == "submitted" for e in entries) or any(blocks_runner(r, entries) for r in runs.values()):
            return
        pending = [e for e in entries if e["status"] == "pending"]
        entry = next((e for e in pending if not idle_only(e)), pending[0] if pending else None)
        if entry is None:
            return
        # Recorded before the call and ambiguous until gh answers: after a crash or a timeout GitHub may
        # have the run. Later ticks look for it, and only then can the entry go back to pending.
        entry.update(status="submitted", token=f"q{entry['id']}-{uuid.uuid4().hex[:8]}", ambiguous=True,
                     after_run_id=max(runs, default=0), submitted_at=clock())
        write_queue(path, entries)
        try:
            submit(entry)
        except subprocess.SubprocessError as error:
            text = getattr(error, "stderr", "") or str(error)
            if re.search(r"HTTP 4(00|04|22)", text):  # GitHub rejected it, so no run exists
                entry.update(status="failed", error=text.strip()[-500:])
                write_queue(path, entries)
            print(f"entry {entry['id']}: submission failed: {text.strip()}", file=sys.stderr)
            return
        entry.pop("ambiguous")
        write_queue(path, entries)
        for _ in range(FIND_RUN_ATTEMPTS):
            sleep(FIND_RUN_WAIT)
            if update(entries, workflow_runs(), clock()):
                write_queue(path, entries)
            if entry.get("run_id") is not None:
                break
        print(f"entry {entry['id']} submitted: run {entry.get('run_id')}")


def on_main(path):
    """Whether a file exists on main of minlp-bench."""
    try:
        gh("api", f"repos/{REPO}/contents/{path}?ref=main", "--silent")
    except subprocess.CalledProcessError as error:
        if "HTTP 404" in (error.stderr or ""):
            return False
        raise
    return True


def add(a, path=QUEUE):
    bad = [item for item in (a.base_opts + " " + a.cand_opts).split() if "=" not in item]
    if bad:
        sys.exit(f"options must be key=value, not {bad}")
    # bench.py accepts only these names; refuse others here instead of failing on the server.
    if not re.fullmatch(r"(affected/)?[\w-]+", a.set) or (a.affected and not re.fullmatch(r"[\w-]+", a.affected)):
        sys.exit(f"set {a.set!r} or affected list {a.affected!r} is not a name bench.py accepts: a .txt file directly "
                 "in sets/ (NAME) or in sets/affected/ (affected/NAME)")
    wanted = [f"sets/{a.set}.txt"] + ([f"sets/affected/{a.affected}.txt"] if a.affected else [])
    absent = [f for f in wanted if not on_main(f)]
    if absent:
        sys.exit(f"not on main of minlp-bench: {', '.join(absent)}. Runs check out main, so commit these lists there "
                 "first; a list on a solver branch or a pull request here is not seen.")
    with lock(path, wait=True):
        entries = read_queue(path)
        entry = {"id": max((e["id"] for e in entries), default=0) + 1, "name": a.name, "solver": a.solver,
                 "candidate": a.candidate, "base": a.base, "set": a.set, "time_limit": a.time_limit,
                 "base_opts": a.base_opts, "cand_opts": a.cand_opts, "feature": a.feature, "affected": a.affected,
                 "status": "pending", "run_id": None}
        write_queue(path, entries + [entry])
    print(f"added entry {entry['id']}")


def status(path=QUEUE):
    columns = ("id", "name", "solver", "candidate", "set", "time_limit", "status", "run_id")
    rows = [columns] + [tuple(str(e.get(c) if e.get(c) is not None else "-") for c in columns) for e in read_queue(path)]
    widths = [max(len(row[i]) for row in rows) for i in range(len(columns))]
    for row in rows:
        print("  ".join(cell.ljust(width) for cell, width in zip(row, widths)).rstrip())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add")
    p.add_argument("--name", required=True, help="<solver>-<feature>, the data directory of the run")
    p.add_argument("--solver", choices=["scip", "discopt"], required=True)
    p.add_argument("--candidate", required=True)
    p.add_argument("--base", default="baseline")
    p.add_argument("--set", required=True, help="a list in sets/, or affected/NAME")
    p.add_argument("--time-limit", required=True)
    p.add_argument("--base-opts", default="", help="space-separated key=value pairs")
    p.add_argument("--cand-opts", default="", help="space-separated key=value pairs")
    p.add_argument("--feature", default="", help="the name in the feature's marker lines or of its SCIP plugin")
    p.add_argument("--affected", default="", help="name of a list in sets/affected/")
    sub.add_parser("once")
    sub.add_parser("status")
    a = ap.parse_args()
    try:
        if a.cmd == "add":
            add(a)
        elif a.cmd == "once":
            once()
        else:
            status()
    except subprocess.SubprocessError as error:
        sys.exit(f"gh failed: {getattr(error, 'stderr', None) or error}")


if __name__ == "__main__":
    main()
