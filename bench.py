#!/usr/bin/env python3
"""Compare two commits of a solver on a MINLPLib test set.

    bench.py fetch
    bench.py build  --solver discopt|scip --ref REF
    bench.py run    --solver discopt|scip --base REF --cand REF --set NAME
                    [--time-limit S] [--workers N] [--out DIR]
                    [--base-opt key=value ...] [--cand-opt key=value ...]
                    [--feature NAME] [--affected NAME]
    bench.py report RUN_DIR

Each instance is solved once by the base build and once by the candidate
build, side by side and interleaved in the same run. An existing output directory
resumes if its settings match: finished solves are kept. Solvers run with one thread and a hard
wall-clock kill. Results are checked against the available reference bounds
before timing is compared. The holdout and confirmation sets have no reference bounds.

--set takes the name of a list in sets/, or affected/NAME for a list in
sets/affected/. --affected names a list in sets/affected/; it is copied into
run.json and the report gets sections for that set and for the rest. --feature names
the run's feature, whose marker lines or SCIP plugin statistics fill the feat_*
columns of instances.csv.

Options (`--base-opt`, `--cand-opt`) are environment variables for discopt
and SCIP parameters for SCIP. Data, sources and builds live under BENCH_HOME
(default ~/minlp-bench-data).
"""
import argparse
import base64
import csv
import datetime
import hashlib
import json
import math
import os
import platform
import queue
import random
import re
import shutil
import signal
import socket
import statistics
import subprocess
import sys
import threading
import time
import traceback
import zipfile
from pathlib import Path

from holdout import GENERATED_SETS
from tools.check_solutions import (ALL_TIERS, LOOSE_TOL, PASS_TIERS, build_checker, check_run,
                                   load_primal_checks, pack_run_solutions)
from tools.metrics import (FINISHED, affected_sections, compare, correctness, fairness, fairness_controls, fairness_text,
                           fnum, gap, load_noise, load_text, run_options, shift_for, sgm, sgm_ratio, tol)

ROOT = Path(__file__).resolve().parent
HOME = Path(os.environ.get("BENCH_HOME", Path.home() / "minlp-bench-data"))
DATA = HOME / "minlplib"
REPOS = {
    "discopt": "https://github.com/sergey-gusev94/discopt-dev.git",
    "scip": "https://github.com/sergey-gusev94/scip-dev.git",
    "soplex": "https://github.com/scipopt/soplex.git",
    "papilo": "https://github.com/scipopt/papilo.git",
}
SOPLEX_REF = "v8.1.0"  # the SoPlex release bundled with SCIP 10.1.0
PAPILO_REF = "v3.0.2"  # the PaPILO release bundled with SCIP 10.1.0
# Files that define each build. Together with the pinned refs (for SCIP) and the
# resolved conda environment in DEPS_LOCK (DISCOPT_DEPS_LOCK for discopt) they
# make up the build recipe, whose hash names build directories.
RECIPES = {
    "discopt": ["solvers/build_discopt.sh", "solvers/toolchain.env", "solvers/discopt-constraints.txt"],
    "soplex": ["solvers/build_soplex.sh"],
    "papilo": ["solvers/build_papilo.sh"],
    "scip": ["solvers/build_scip.sh", "solvers/build_soplex.sh", "solvers/build_papilo.sh"],
}
DEPS_LOCK = HOME / "conda/scip-deps.lock"  # written by env/setup.sh
DISCOPT_DEPS_LOCK = HOME / "conda/discopt-deps.lock"  # written by env/setup.sh
MINLPLIB_URL = "https://www.minlplib.org/"
# Rows of SCIP's LP statistics that add up to all LP iterations. The first five
# partition SCIP's nlpiterations: the primal, dual, lex dual and barrier rows count
# LPs outside diving and probing, the diving/probing row the LPs inside. Strong
# branching and conflict analysis solve their own LPs and are counted apart. "resolve
# instable" and "(at root node)" are subsets of other rows, so they are left out.
SCIP_LP_ROWS = ("primal LP", "dual LP", "lex dual LP", "barrier LP", "diving/probing LP",
                "strong branching", "conflict analysis")
# What must match for a run to resume in an existing output directory.
RESUME_FIELDS = ("solver", "set", "instances", "time_limit", "memory_mb", "workers", "feature", "affected", "recipe",
                 "bench_commit", *(f"{name}_manifest_sha256" for name in GENERATED_SETS))
LOAD_FILE = Path("/proc/loadavg")
LOAD_INTERVAL = 30.0  # seconds between samples of the server load during a run
SCIP_NAME_WIDTH = 17  # SCIP's statistics tables cut plugin names to this width
FEATURE_LINE = re.compile(r"^\[feature\] name=(\S+) applicable=([01]) acted=([01]) "
                          r"seconds=((?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?)[ \t]*\r?$", re.M)
# A plugin's reason for not acting, kept for diagnosis only.
REFUSAL_LINE = re.compile(r"^\[(\S+)\] refused: (.*)$", re.M)
REFUSAL_CHARS = 200


# ---------------------------------------------------------------- data

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def fetch():
    """Download the pinned MINLPLib files and unpack the .nl instances."""
    DATA.mkdir(parents=True, exist_ok=True)
    pinned = dict(line.split()[::-1] for line in (ROOT / "data/minlplib.sha256").read_text().splitlines() if line.strip())
    for name, digest in pinned.items():
        path = DATA / name
        if not path.exists():
            print(f"downloading {name}", flush=True)
            subprocess.run(["curl", "-sSfL", "-o", str(path), MINLPLIB_URL + name], check=True)
        if sha256(path) != digest:
            sys.exit(f"{path}: checksum differs from data/minlplib.sha256")
    nl = DATA / "nl"
    col = DATA / "col"
    if not nl.exists() or not col.exists():
        with zipfile.ZipFile(DATA / "minlplib_nl.zip") as z:
            for ext, dest in ((".nl", nl), (".col", col)):
                if dest.exists():
                    continue
                tmp = DATA / f"{dest.name}.tmp"
                shutil.rmtree(tmp, ignore_errors=True)
                tmp.mkdir()
                for m in z.namelist():
                    if m.endswith(ext):
                        (tmp / Path(m).name).write_bytes(z.read(m))
                tmp.rename(dest)
    print(f"{len(list(nl.glob('*.nl')))} instances in {nl} ({len(list(col.glob('*.col')))} .col maps in {col})")


def reference(data=None):
    with open((data or DATA) / "instancedata.csv") as f:
        return {r["name"]: r for r in csv.DictReader(f, delimiter=";")}


def prepare_inputs(out, set_name, previous):
    """Use the same generated models for both arms and for later primal checks."""
    if set_name not in GENERATED_SETS:
        return DATA
    from holdout.generate import prepare

    if previous is not None and previous.get(f"{set_name}_manifest_sha256") != sha256(ROOT / set_name / "manifest.csv"):
        sys.exit(f"{out}: {set_name} manifest differs from the existing run")
    data = out / set_name
    prepare(DATA, data, set_name=set_name)
    return data


def load_set(name):
    path = ROOT / "sets" / f"{name}.txt"
    if not re.fullmatch(r"(affected/)?[\w-]+", name) or not path.exists():
        sys.exit(f"unknown test set {name!r} in this checkout of minlp-bench; sets are the .txt files in sets/ "
                 "and, as affected/NAME, in sets/affected/. A list a run uses must be committed to the "
                 "minlp-bench ref the workflow runs on (main), not to the solver's feature branch")
    names = [l.strip() for l in path.read_text().splitlines()]
    return [n for n in names if n and not n.startswith("#")]


# ---------------------------------------------------------------- sources and builds

def git(*args, **kw):
    return subprocess.run(["git", *args], check=True, text=True, capture_output=True, **kw).stdout.strip()


def mirror(solver):
    """Bare mirror of the solver repository, refreshed on every call."""
    path = HOME / "src" / f"{solver}.git"
    url = REPOS[solver]
    token = os.environ.get("SOLVER_REPO_TOKEN")
    auth = []
    if token and solver in ("discopt", "scip"):
        basic = base64.b64encode(f"x-access-token:{token}".encode()).decode()
        auth = ["-c", f"http.extraHeader=Authorization: Basic {basic}"]
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        git(*auth, "clone", "--bare", "--quiet", url, str(path))
    git(*auth, "-C", str(path), "fetch", "--quiet", "--force", "--prune", url,
        "+refs/heads/*:refs/heads/*", "+refs/tags/*:refs/tags/*")
    return path


def resolve(solver, ref):
    return git("-C", str(mirror(solver)), "rev-parse", "--verify", f"{ref}^{{commit}}")


def lock_packages(solver):
    """The package lines of the resolved conda environment of `solver`, as bytes with their newlines."""
    lock = DISCOPT_DEPS_LOCK if solver == "discopt" else DEPS_LOCK
    if not lock.exists():
        sys.exit(f"{lock} is missing; run env/setup.sh (the Setup workflow)")
    # Only the package lines: the header names the conda version.
    return [line for line in lock.read_bytes().splitlines(keepends=True) if not line.startswith((b"#", b"@"))]


def recipe(solver):
    """Short hash of the build recipe of `solver`."""
    h = hashlib.sha256(f"{SOPLEX_REF} {PAPILO_REF}".encode() if solver == "scip" else b"")
    for f in RECIPES[solver]:
        h.update(f.encode() + b"\0" + (ROOT / f).read_bytes())
    h.update(b"".join(lock_packages(solver)))
    return h.hexdigest()[:12]


def deps(solver):
    """The package file names hashed into the recipe, so that a change of the environment can be read."""
    return [line.decode().strip().rpartition("/")[2].partition("#")[0]
            for line in lock_packages(solver) if line.strip()]


def build(solver, sha):
    """Build `sha` once per recipe; later calls reuse the build."""
    prefix = HOME / "builds" / solver / f"{sha}-{recipe(solver)}"
    if (prefix / ".ok").exists():
        return prefix
    if solver == "scip":
        extra = [str(build("soplex", resolve("soplex", SOPLEX_REF))),
                 str(build("papilo", resolve("papilo", PAPILO_REF)))]
    else:
        extra = []
    shutil.rmtree(prefix, ignore_errors=True)
    prefix.mkdir(parents=True)
    log = prefix / "build.log"
    print(f"building {solver} {sha[:10]} (log: {log})", flush=True)
    with open(log, "w") as f:
        p = subprocess.run(["bash", str(ROOT / "solvers" / f"build_{solver}.sh"),
                            str(HOME / "src" / f"{solver}.git"), sha, str(prefix), *extra],
                           stdout=f, stderr=subprocess.STDOUT)
    if p.returncode:
        sys.exit(f"build of {solver} {sha} failed; see {log}")
    (prefix / ".ok").write_text(datetime.datetime.now().isoformat())
    return prefix


# ---------------------------------------------------------------- solving

def clean_env(extra):
    """A minimal environment, so that ambient solver variables cannot leak in."""
    env = {k: os.environ[k] for k in ("HOME", "USER", "LANG", "TMPDIR") if k in os.environ}
    env["PATH"] = "/usr/bin:/bin"
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
        env[k] = "1"
    env.update(extra)
    return env


def discopt_invocation(python, nl, time_limit, result, options, sol=None):
    """The benchmark worker command, clean environment and wall-clock limit."""
    command = [str(python), str(ROOT / "solvers/discopt_worker.py"),
               str(nl), str(time_limit), str(result)]
    if sol is not None:
        command.append(str(sol))
    return command, clean_env(options), 1.5 * time_limit + 30


def wait_with_usage(p, timeout):
    """Wait for p, killing its process group after timeout seconds. Return the exit code, whether it was
    killed, and the kernel's resource usage of the solve (CPU time in the solver's code and in the
    kernel, and minor page faults), which Popen.wait does not report."""
    # Polls like Popen.wait(timeout=): the sleep doubles from 0.5 ms up to 50 ms and never passes the deadline.
    deadline, killed, delay = time.monotonic() + timeout, False, 0.0005
    while True:
        pid, status, usage = os.wait4(p.pid, 0 if killed else os.WNOHANG)
        if pid:
            p.returncode = os.waitstatus_to_exitcode(status)
            return p.returncode, killed, usage
        remaining = deadline - time.monotonic()
        if remaining <= 0:
            os.killpg(p.pid, signal.SIGKILL)
            killed = True
        else:
            delay = min(delay * 2, remaining, 0.05)
            time.sleep(delay)


def solve(task, run):
    """Run one solve and return its record."""
    solver, tl = run["solver"], run["time_limit"]
    arm = run["arms"][task["arm"]]
    save_solutions = bool(run.get("save_solutions", False))
    data = Path(run["dir"]) / run["set"] if run.get("set") in GENERATED_SETS else DATA
    nl = data / "nl" / f"{task['name']}.nl"
    work = Path(run["dir"]) / "work" / f"{task['name']}.{task['arm']}"
    work.mkdir(parents=True, exist_ok=True)
    sol_path = work / f"{task['name']}.sol"
    sol_path.unlink(missing_ok=True)
    if solver == "discopt":
        (work / "result.json").unlink(missing_ok=True)
        cmd, env, hard = discopt_invocation(f"{arm['build']}/venv/bin/python", nl, tl,
                                           work / "result.json", arm["opts"],
                                           sol=sol_path if save_solutions else None)
    else:
        settings = work / "scip.set"
        params = {"limits/time": tl, "limits/memory": run["memory_mb"], "lp/threads": 1,
                  "parallel/maxnthreads": 1}
        if save_solutions:
            params["display/statistics"] = "TRUE"
        params.update(arm["opts"])
        settings.write_text("".join(f"{k} = {v}\n" for k, v in params.items()))
        if save_solutions:
            # SCIP's AMPL mode writes <stub>.sol next to the input .nl file; symlink inside
            # `work` so paired arms cannot collide and keep .col files out of `work`.
            sym = work / f"{task['name']}.nl"
            sym.unlink(missing_ok=True)
            sym.symlink_to(nl)
            cmd = [f"{arm['build']}/build/bin/scip", str(sym), "-AMPL"]
        else:
            cmd = [f"{arm['build']}/build/bin/scip", "-s", str(settings), "-c", f"read {nl}",
                   "-c", "optimize", "-c", "display statistics", "-c", "quit"]
        env = clean_env({"LD_LIBRARY_PATH": f"{run['scip_deps']}/lib"})
        hard = 1.5 * tl + 30
    t0 = time.monotonic()
    with open(work / "out.txt", "w") as out:
        p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT,
                             env=env, cwd=work, start_new_session=True)
        rc, killed, usage = wait_with_usage(p, hard)
    rec = {"name": task["name"], "arm": task["arm"], "wall": time.monotonic() - t0,
           "user_time": usage.ru_utime, "system_time": usage.ru_stime, "minor_faults": usage.ru_minflt,
           "rc": rc, "killed": killed, "status": None, "objective": None, "bound": None, "nodes": None,
           "lp_iterations": None, "root_bound": None, "pdi": None}
    text = (work / "out.txt").read_text(errors="replace")
    if solver == "discopt":
        res = work / "result.json"
        if res.exists():
            rec.update(json.loads(res.read_text()))
    else:
        rec.update(parse_scip(text))
    rec["features"] = parse_features(text)
    refusals = parse_refusals(text)
    if refusals:
        rec["refusals"] = refusals
    rec["wrong_result"] = any(f.get("below_bound_incumbents", 0) > 0 for f in rec["features"].values())
    if rec["status"] is None or rec["status"] == "error":
        rec["output_tail"] = text[-3000:]
    return rec


def parse_features(text):
    """Aggregate the [feature] marker lines per name: applicable and acted as OR, seconds as sum.

    The text after the last newline is skipped: a kill can cut a line anywhere.
    """
    features = {}
    for name, applicable, did_act, seconds in FEATURE_LINE.findall(text.rpartition("\n")[0]):
        f = features.setdefault(name, {"applicable": 0, "acted": 0, "seconds": 0.0})
        f["applicable"] |= int(applicable)
        f["acted"] |= int(did_act)
        f["seconds"] += float(seconds)
    # Audits are complete marker lines too. A positive cumulative counter is a
    # correctness failure regardless of the solver's final status or reference.
    for count in re.findall(r"^\[onehotfloor\] below_bound_incumbents=(\d+)\b[^\n]*$",
                            text.rpartition("\n")[0], re.M):
        if int(count) > 0:
            f = features.setdefault("onehotfloor", {"applicable": 0, "acted": 0, "seconds": 0.0})
            f["below_bound_incumbents"] = max(f.get("below_bound_incumbents", 0), int(count))
    return features


def parse_refusals(text):
    """The last `[<name>] refused: <reason>` line per name, the reason cut to REFUSAL_CHARS.

    Reporting only: no measured value depends on it. As in parse_features, the text after
    the last newline is skipped.
    """
    return {name: reason.rstrip("\r")[:REFUSAL_CHARS]
            for name, reason in REFUSAL_LINE.findall(text.rpartition("\n")[0])}


def scip_table(text, title):
    """The rows of one table of `display statistics`, as {row name: cells after the colon}."""
    rows, inside = {}, False
    for line in text.split("\n"):
        if re.match(rf"{title}\s*:", line):
            rows, inside = {}, True
        elif inside and line.startswith("  "):
            name, _, cells = line.partition(":")
            rows[name.strip()] = cells.split()
        else:
            inside = False
    return rows


def scip_plugins(text):
    """{plugin: {time, calls, changes}} from the presolver and separator tables.

    Time is execution plus setup time. Changes is the sum of the columns after the
    calls, which is enough to tell activity: a separator's cut columns overlap.
    Rows without a setup time are not plugins: the cut pool, the root node row and
    the sub-separators ("> name").
    """
    plugins = {}
    for title, first_change in (("Presolvers", 3), ("Separators", 4)):
        for name, cells in scip_table(text, title).items():
            if len(cells) < first_change or fnum(cells[1]) is None:
                continue
            p = plugins.setdefault(name, {"time": 0.0, "calls": 0, "changes": 0})
            p["time"] = round(p["time"] + (fnum(cells[0]) or 0) + fnum(cells[1]), 2)
            p["calls"] += int(fnum(cells[2]) or 0)
            p["changes"] += int(sum(fnum(c) or 0 for c in cells[first_change:]))
    return plugins


def parse_scip(text):
    """Status and results from SCIP's final output.

    A solve without final statistics (killed or crashed) takes its objective
    and bound from the primal and dual bound of the last complete line of the
    progress table, in the original objective sense.
    """
    def value(s):
        v = fnum(s)
        return v if v is not None and abs(v) < 1e20 else None

    def number(label):
        m = re.search(rf"^{label}\s*:\s*([-+]?[\d.]+(?:e[-+]?\d+)?|[-+]?infinity)", text, re.M | re.I)
        return value(m.group(1)) if m else None

    m = re.search(r"^SCIP Status\s*:\s*.*\[(.*)\]", text, re.M)
    status = None
    if m:
        s = m.group(1)
        status = {"optimal solution found": "optimal", "infeasible": "infeasible",
                  "unbounded": "unbounded", "infeasible or unbounded": "inf_or_unbd",
                  "time limit reached": "time_limit", "memory limit reached": "memory_limit"}.get(s, s)
    # After restarts the line reads "Solving Nodes : 7 (total of 900 nodes in 2 runs)": 7 is the last run alone.
    total_nodes = re.search(r"^Solving Nodes\s*:.*\(total of (\d+) nodes", text, re.M)
    rec = {"status": status, "objective": number("Primal Bound"), "bound": number("Dual Bound"),
           "nodes": float(total_nodes.group(1)) if total_nodes else number("Solving Nodes"),
           "solver_time": number(r"Solving Time \(sec\)")}
    lp = scip_table(text, "LP")
    iterations = [fnum(lp[row][2]) for row in SCIP_LP_ROWS if len(lp.get(row, ())) > 2]
    rec["lp_iterations"] = sum(iterations) if len(iterations) == len(SCIP_LP_ROWS) and None not in iterations else None
    root = scip_table(text, "Root Node").get("Final Dual Bound")
    rec["root_bound"] = value(root[0]) if root else None
    # SCIP integrates the gap in percent (0 to 100) over the solving time, printed as
    # "primal-dual : total avg%". The record holds gap fraction times seconds.
    integral = scip_table(text, "Integrals").get("primal-dual")
    pdi = fnum(integral[0]) if integral else None
    rec["pdi"] = None if pdi is None else pdi / 100
    rec["plugins"] = scip_plugins(text)
    if "best solution is not feasible in original problem" in text:
        rec["orig_sol_infeasible"] = True
    if status is None:
        # A row's columns come from the header line before it; rows with another
        # number of cells (other output) are skipped. The text after the last
        # newline is skipped too: the kill can cut a line anywhere.
        head = last = None
        for line in text.split("\n")[:-1]:
            cells = [c.strip() for c in line.split("|")]
            if "primalbound" in cells and "dualbound" in cells:
                head = cells
            elif head and len(cells) == len(head):
                last = cells[head.index("primalbound")], cells[head.index("dualbound")]
        if last:  # "--" means no value
            rec["objective"], rec["bound"] = map(value, last)
    return rec


def parse_opts(items):
    """Options given as key=value."""
    bad = [item for item in items if "=" not in item]
    if bad:
        sys.exit(f"options must be key=value, not {bad}")
    return dict(item.split("=", 1) for item in items)


def resume_fields(run):
    """The settings of a run that decide whether its results can be continued."""
    arms = run.get("arms") or {}
    return {**{key: run.get(key) for key in RESUME_FIELDS},
            "save_solutions": bool(run.get("save_solutions", False)),
            **{f"{arm} commit": (arms.get(arm) or {}).get("sha") for arm in ("base", "cand")},
            **{f"{arm} options": (arms.get(arm) or {}).get("opts") for arm in ("base", "cand")}}


def read_results(path):
    """The records in results.jsonl. A truncated last line, from a killed job, is ignored."""
    lines = path.read_text().splitlines() if path.exists() else []
    records = []
    for i, line in enumerate(lines):
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            if i < len(lines) - 1:
                raise
    return records


def sample_load(stop, samples, path, interval):
    """Append (1-minute load average, runnable processes) from /proc/loadavg to `samples`, now and
    every `interval` seconds until `stop` is set. Stops silently where the file cannot be read."""
    while True:
        try:
            fields = Path(path).read_text().split()
            samples.append((float(fields[0]), int(fields[3].split("/")[0])))
        except (OSError, ValueError, IndexError):
            return
        if stop.wait(interval):
            return


def load_summary(samples):
    """The summary of load samples stored in run.json; the samples themselves are not stored."""
    loads, runnable = [v for v, _ in samples], [n for _, n in samples]
    return {"samples": len(samples), "min": min(loads), "median": statistics.median(loads), "max": max(loads),
            "runnable": {"min": min(runnable), "median": statistics.median(runnable), "max": max(runnable)},
            "cpus": os.cpu_count()}


def run_bench(a):
    if a.workers < 1:
        sys.exit("workers must be at least 1")
    names = load_set(a.set)
    affected = load_set(f"affected/{a.affected}") if a.affected else None
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    # Absolute, because each solver runs in its own working directory.
    out = Path(a.out or HOME / "runs" / f"{stamp}-{a.solver}-{a.set.replace('/', '-')}").resolve()
    previous = json.loads((out / "run.json").read_text()) if (out / "run.json").exists() else None
    if a.set in GENERATED_SETS and previous is None and (out / "results.jsonl").exists():
        sys.exit(f"{out}: cannot resume {a.set} results without run.json")
    data = prepare_inputs(out, a.set, previous)
    missing = [n for n in names + (affected or []) if not (data / "nl" / f"{n}.nl").exists()]
    if missing:
        sys.exit(f"missing instances (run `bench.py fetch`?): {missing[:5]}")
    shas = {"base": resolve(a.solver, a.base), "cand": resolve(a.solver, a.cand)}
    opts = {"base": parse_opts(a.base_opt), "cand": parse_opts(a.cand_opt)}

    out.mkdir(parents=True, exist_ok=True)
    run = {
        "solver": a.solver, "set": a.set, "instances": names, "time_limit": a.time_limit,
        "memory_mb": a.memory_mb if a.solver == "scip" else None,  # only SCIP has a memory limit
        "workers": a.workers, "dir": str(out), "shift": shift_for(a.time_limit),
        "save_solutions": not getattr(a, "no_save_solutions", False),
        "feature": a.feature, "affected": {"name": a.affected, "instances": affected} if a.affected else None,
        "arms": {arm: {"ref": ref, "sha": shas[arm], "opts": opts[arm]}
                 for arm, ref in (("base", a.base), ("cand", a.cand))},
        "recipe": recipe(a.solver), "deps": deps(a.solver),
        "scip_deps": str(HOME / "conda/scip-deps"), "host": socket.gethostname(),
        "platform": platform.platform(), "bench_commit": git("-C", str(ROOT), "rev-parse", "HEAD"),
        "started": datetime.datetime.now().isoformat(),
    }
    if a.set in GENERATED_SETS:
        run[f"{a.set}_manifest_sha256"] = sha256(data / "manifest.csv")
        # Downloaded run artifacts contain run.json but omit the generated data.
        senses = {name: row["objsense"] for name, row in reference(data).items()}
        if sorted(names) != sorted(senses):
            sys.exit(f"{a.set} set differs from the generated instances")
        run[f"{a.set}_senses"] = senses
    if previous is not None:
        old, new = resume_fields(previous), resume_fields(run)
        changed = [key for key in new if old[key] != new[key]]
        if changed:
            sys.exit(f"{out}: {', '.join(changed)} differ from the existing run; use a new output directory")
        run = {**previous, "dir": str(out)}  # the original metadata stands
    for arm in ("base", "cand"):
        run["arms"][arm]["build"] = str(build(a.solver, shas[arm]))
    (out / "run.json").write_text(json.dumps(run, indent=1))

    results = out / "results.jsonl"

    # Interleave: both arms of an instance are adjacent in the queue, in random order.
    rng = random.Random(0)
    order = names[:]
    rng.shuffle(order)
    tasks, arms = [], ["base", "cand"]
    for n in order:
        rng.shuffle(arms)
        tasks += [{"name": n, "arm": arm} for arm in arms]
    # Rewritten so that new records cannot join a truncated last line.
    finished = read_results(results)
    if results.exists():
        temporary = out / "results.jsonl.tmp"
        temporary.write_text("".join(json.dumps(r) + "\n" for r in finished))
        os.replace(temporary, results)
    done = {(r["name"], r["arm"]) for r in finished}
    todo = queue.Queue()
    for t in tasks:
        if (t["name"], t["arm"]) not in done:
            todo.put(t)
    total, lock, counter = todo.qsize(), threading.Lock(), [0]
    if total > 0:
        # Remove stale check verdicts before solving resumed tasks so a failed or skipped
        # post-run check cannot combine old primal_check.jsonl rows with new results.jsonl rows.
        (out / "primal_check.jsonl").unlink(missing_ok=True)

    # Preflight the external checker binary before starting timed solves so compiler errors
    # surface early and never compete with worker threads, without aborting the run.
    checker_bin = None
    want_check = bool(run.get("save_solutions") and not getattr(a, "no_check_solutions", False))
    if want_check:
        try:
            checker_bin = build_checker(scip_deps=run["scip_deps"], bin_dir=HOME / "bin")
            run.pop("primal_check_error", None)
        except Exception as exc:
            run["primal_check_error"] = repr(exc)
            print(f"warning: building primal checker failed ({exc}); continuing run without blocking",
                  file=sys.stderr, flush=True)
            (out / "run.json").write_text(json.dumps(run, indent=1))

    def worker():
        while True:
            try:
                t = todo.get_nowait()
            except queue.Empty:
                return
            try:
                rec = solve(t, run)
            except Exception as error:  # one failed launch must not stop this worker's other solves
                rec = {"name": t["name"], "arm": t["arm"], "wall": 0.0, "rc": None, "killed": False, "status": "error",
                       "objective": None, "bound": None, "nodes": None, "lp_iterations": None, "root_bound": None,
                       "pdi": None, "features": {}, "error": repr(error), "output_tail": traceback.format_exc()[-3000:]}
            with lock:
                with open(results, "a") as f:
                    f.write(json.dumps(rec) + "\n")
                counter[0] += 1
                print(f"[{counter[0]}/{total}] {t['name']} {t['arm']}: {rec['status']} {rec['wall']:.1f}s", flush=True)

    # The server load while solving. Other jobs on the server can slow one arm more than the other.
    stop, samples = threading.Event(), []
    sampler = threading.Thread(target=sample_load, args=(stop, samples, LOAD_FILE, LOAD_INTERVAL), daemon=True)
    sampler.start()
    threads = [threading.Thread(target=worker) for _ in range(a.workers)]
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    stop.set()
    sampler.join()
    run["finished"] = datetime.datetime.now().isoformat()
    # A resumed run records the load of its latest session that solved anything.
    if total and samples:
        run["load"] = load_summary(samples)
    (out / "run.json").write_text(json.dumps(run, indent=1))
    # Pack saved .sol files whenever solution capture is on, independent of primal checking.
    if run.get("save_solutions"):
        try:
            pack_run_solutions(out)
            run.pop("pack_solutions_error", None)
        except Exception as exc:
            run["pack_solutions_error"] = repr(exc)
            print(f"warning: packing solutions.tar.gz failed: {exc}", file=sys.stderr, flush=True)
    # External primal check runs strictly after all timed solves finish, so it never competes with workers.
    # A checker failure is recorded in run.json and must never prevent report() from running.
    if want_check:
        try:
            run["primal_check"] = check_run(
                out, data_dir=data, workers=a.workers,
                checker=checker_bin, bin_dir=HOME / "bin",
                scip_deps=run["scip_deps"], pack_solutions=False,
            )
            run.pop("primal_check_error", None)
        except Exception as exc:
            run["primal_check_error"] = repr(exc)
            print(f"warning: external primal check failed: {exc}", file=sys.stderr, flush=True)
    if run.get("save_solutions"):
        (out / "run.json").write_text(json.dumps(run, indent=1))
    report(out)


# ---------------------------------------------------------------- checking and reporting

def classify(rec, ref):
    """Return solved, unverified, wrong, limit or error.

    Values are compared in minimization sense. With best known feasible value
    pb and best known bound db from MINLPLib, a result is wrong if it
    - claims infeasibility although a feasible point is known,
    - reports a bound above pb (it cuts off a known feasible point),
    - reports a solution value below db (better than the proven bound), or
    - claims optimality with a value above pb.
    A finished solve that cannot be checked (no reference) is unverified.
    A solve killed at the hard time limit never counts as finished: it is
    limit unless it reported an error or wrong values (checked with the
    status it printed before the kill). Without a status it is an error only
    if it was not killed.
    """
    if rec.get("wrong_result") or any(f.get("below_bound_incumbents", 0) > 0
                                      for f in (rec.get("features") or {}).values()):
        return "wrong"
    if (rec.get("primal_check") or {}).get("tier") == "fail":
        return "wrong"
    st = rec.get("status")
    killed = bool(rec.get("killed"))
    if st == "error" or (st is None and not killed):
        return "error"
    sgn = -1.0 if ref.get("objsense") == "max" else 1.0
    pb, db = fnum(ref.get("primalbound")), fnum(ref.get("dualbound"))
    obj, bnd = fnum(rec.get("objective")), fnum(rec.get("bound"))
    try:  # MINLPLib marks proven infeasible instances with an infinite dual bound
        infeasible = sgn * float(ref.get("dualbound")) == math.inf
    except (TypeError, ValueError):
        infeasible = False
    if st == "infeasible" and pb is not None:
        return "wrong"
    if infeasible and obj is not None:
        return "wrong"
    if pb is not None and bnd is not None and sgn * bnd > sgn * pb + tol(pb):
        return "wrong"
    if db is not None and obj is not None and sgn * obj < sgn * db - tol(db):
        return "wrong"
    pc = rec.get("primal_check") or {}
    if pc.get("tier") in PASS_TIERS and (pc.get("flags") or {}).get("obj_conservative"):
        chosen_ev = (pc.get("polished") if pc.get("tier_vector") == "polished" else pc.get("raw")) or {}
        eval_obj = fnum(chosen_ev.get("obj_eval"))
        if eval_obj is not None:
            pc_sgn = -1.0 if (ref.get("objsense") or pc.get("objsense")) == "max" else 1.0
            if db is not None and sgn * eval_obj < sgn * db - tol(db):
                return "wrong"
            if bnd is not None and pc_sgn * eval_obj < pc_sgn * bnd - tol(bnd):
                return "wrong"
    if st == "optimal":
        if pb is None:
            return "limit" if killed else "unverified"
        if obj is None or sgn * obj > sgn * pb + tol(pb):
            return "wrong"
        return "limit" if killed else "solved"
    if st == "infeasible":
        return "limit" if killed else "solved" if infeasible else "unverified"
    return "limit"


def feature_columns(rec, feature):
    """applicable, acted and seconds of the run's feature for one solve, None when unknown.

    From its marker lines, else from the SCIP plugin of that name. A plugin's statistics
    show an action only through their change counts, which miss a proof of infeasibility or
    optimality, so zero changes leave `acted` unknown rather than false.
    """
    marker = (rec.get("features") or {}).get(feature)
    if marker:
        return marker["applicable"], marker["acted"], marker["seconds"]
    plugin = (rec.get("plugins") or {}).get((feature or "")[:SCIP_NAME_WIDTH])
    if plugin:
        return int(plugin["calls"] > 0), 1 if plugin["changes"] > 0 else None, plugin["time"]
    return None, None, None


def _ev_max(ev, keys):
    if not ev:
        return None
    vals = [ev.get(k) for k in keys]
    if not all(isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) for v in vals):
        return None
    return max(vals)


def _md_cell(text):
    return " ".join(str(text or "").splitlines()).replace("|", "\\|")


def report(out):
    out = Path(out)
    run = json.loads((out / "run.json").read_text())
    set_name = run["set"]
    if set_name in GENERATED_SETS:
        ref = {name: {"objsense": sense} for name, sense in run[f"{set_name}_senses"].items()}
    else:
        ref = reference()
    tl = run["time_limit"]
    shift = shift_for(tl)
    feature = run.get("feature")
    recs = {}
    primal_checks = load_primal_checks(out)
    for r in read_results(out / "results.jsonl"):
        pc = primal_checks.get((r["name"], r["arm"]))
        if pc is not None:
            r["primal_check"] = pc
        r["class"] = classify(r, ref.get(r["name"], {}))
        recs[(r["name"], r["arm"])] = r
    # Every requested instance needs both arms. The others stay in the record, marked as
    # unpaired, and out of the comparisons.
    requested = sorted({n for n, _ in recs} | set(run.get("instances") or ()))
    names = [n for n in requested if (n, "base") in recs and (n, "cand") in recs]
    unpaired = {n: [arm for arm in ("base", "cand") if (n, arm) not in recs] for n in requested if n not in names}
    B = {n: recs[(n, "base")] for n in names}
    C = {n: recs[(n, "cand")] for n in names}

    rows = []
    for n in requested:
        row = {"instance": n, "objsense": ref.get(n, {}).get("objsense"),
               "ref_primal": ref.get(n, {}).get("primalbound"), "ref_dual": ref.get(n, {}).get("dualbound")}
        for arm in ("base", "cand"):
            r = recs.get((n, arm))
            if r is None:
                row[f"{arm}_class"] = "missing"
                continue
            applicable, did_act, seconds = feature_columns(r, feature)
            row.update({f"{arm}_class": r["class"], f"{arm}_status": r["status"], f"{arm}_time": round(r["wall"], 2),
                        f"{arm}_objective": r["objective"], f"{arm}_bound": r["bound"], f"{arm}_nodes": r["nodes"],
                        f"{arm}_gap": round(gap(fnum(r["objective"]), fnum(r["bound"])), 6)
                        if r["class"] == "limit" else None,
                        f"{arm}_lp_iterations": r.get("lp_iterations"), f"{arm}_root_bound": r.get("root_bound"),
                        f"{arm}_pdi": r.get("pdi"), **{f"{arm}_{k}": None if r.get(k) is None else round(r[k], 2)
                           for k in ("user_time", "system_time")},
                        f"{arm}_minor_faults": r.get("minor_faults"), f"{arm}_feat_applicable": applicable,
                        f"{arm}_feat_acted": did_act, f"{arm}_feat_seconds": seconds})
            if primal_checks:
                pc = r.get("primal_check") or {}
                raw_ev = pc.get("raw") or {}
                raw_abs = _ev_max(raw_ev, ("max_cons_abs", "max_bound_abs", "max_int_viol", "max_sos_viol"))
                raw_scaled = _ev_max(raw_ev, ("max_cons_jac", "max_bound_rel", "max_sos_viol"))
                row.update({
                    f"{arm}_primal_tier": pc.get("tier"),
                    f"{arm}_primal_vector": pc.get("tier_vector"),
                    f"{arm}_primal_max_viol_abs": raw_abs,
                    f"{arm}_primal_max_viol_scaled": raw_scaled,
                    f"{arm}_primal_max_int_viol": raw_ev.get("max_int_viol"),
                    f"{arm}_primal_obj_diff": raw_ev.get("obj_diff"),
                })
        rows.append(row)
    paired_rows = [r for r in rows if r["instance"] not in unpaired]
    problems = correctness(rows)
    feature_matched = None if not feature else any(
        feature_columns(r, feature)[2] is not None for r in recs.values())
    classes = ["solved", "unverified", "limit", "wrong", "error"]
    count = lambda R, c: sum(1 for n in names if R[n]["class"] == c)
    time_of = lambda r: r["wall"] if r["class"] in FINISHED else tl
    both = [n for n in names if B[n]["class"] in FINISHED and C[n]["class"] in FINISHED]
    gained = [n for n in names if C[n]["class"] in FINISHED and B[n]["class"] not in FINISHED]
    lost = [n for n in names if B[n]["class"] in FINISHED and C[n]["class"] not in FINISHED]
    arm = run["arms"]
    L = []
    L.append(f"## {run['solver']} benchmark: `{arm['cand']['ref']}` vs `{arm['base']['ref']}`\n")
    L.append(f"- Base: `{arm['base']['ref']}` = `{arm['base']['sha'][:10]}`"
             + (f", options `{arm['base']['opts']}`" if arm['base']['opts'] else ""))
    L.append(f"- Candidate: `{arm['cand']['ref']}` = `{arm['cand']['sha'][:10]}`"
             + (f", options `{arm['cand']['opts']}`" if arm['cand']['opts'] else ""))
    L.append(f"- Test set `{run['set']}`: {len(names)} instances, time limit {tl:g} s, "
             f"{run['workers']} workers on {run['host']}\n")
    wrong = problems["wrong_either"]
    L.append("### Correctness\n")
    if set_name in GENERATED_SETS:
        L.append(f"{set_name.capitalize()} instances have no reference bounds. "
                 "Optimality and infeasibility claims remain unverified.\n")
    if wrong:
        L.append("| Instance | Base | Candidate | Reference primal / dual |\n|---|---|---|---|")
        for n in wrong:
            r = ref.get(n, {})
            def fmt(x):
                if not x:
                    return "missing"
                s = f"{x['class']}: {x['status']}, obj {x['objective']}, bound {x['bound']}"
                if (x.get("primal_check") or {}).get("tier") == "fail":
                    s += f" (primal fail: {_md_cell(x['primal_check'].get('reason') or 'violated')})"
                return s
            L.append(f"| {n} | {fmt(recs.get((n, 'base')))} | {fmt(recs.get((n, 'cand')))} "
                     f"| {r.get('primalbound')} / {r.get('dualbound')} |")
    elif set_name not in GENERATED_SETS:
        L.append("No wrong results in either arm.")
    if problems["disagreements"]:
        L.append("\n**Both arms finished with different objectives**, so at most one can be right:\n")
        L.append("| Instance | Base | Candidate |\n|---|---|---|")
        for n in problems["disagreements"]:
            fmt = lambda x: f"{x['class']}: {x['status']}, obj {x['objective']}"
            L.append(f"| {n} | {fmt(B[n])} | {fmt(C[n])} |")
    if unpaired:
        L.append(f"\n**{len(unpaired)} requested instances lack a result in one or both arms** and are left "
                 "out of every comparison:\n")
        L.append("| Instance | Missing |\n|---|---|")
        L += [f"| {n} | {', '.join(arms)} |" for n, arms in unpaired.items()]
    if feature_matched is False:
        L.append(f"\n**No solve matched the feature name `{feature}`**, so its gate and activity are unmeasured. "
                 "Give the SCIP plugin's name or the name in the marker lines.")
    primal_summary = None
    if run.get("primal_check_error"):
        L.append(f"\n**External primal check error:** `{_md_cell(run['primal_check_error'])}`")
    if primal_checks:
        pcount = lambda R, t: sum(1 for n in names if (R[n].get("primal_check") or {}).get("tier") == t)
        primal_summary = {t: [pcount(B, t), pcount(C, t)] for t in ALL_TIERS}
        L.append("\n### Primal solution check\n")
        L.append("| Tier | Base | Candidate |\n|---|---:|---:|")
        for t in ALL_TIERS:
            if primal_summary[t] != [0, 0] or t in ("zero_fp", "minlplib", "solver", "marginal", "fail", "check_error"):
                L.append(f"| {t} | {primal_summary[t][0]} | {primal_summary[t][1]} |")
        fmt_e = lambda v: "–" if v is None or not math.isfinite(v) else f"{v:.2e}"
        flagged = [
            (n, arm_name, recs[(n, arm_name)]["primal_check"])
            for n in requested for arm_name in ("base", "cand")
            if (n, arm_name) in recs
            and (recs[(n, arm_name)].get("primal_check") or {}).get("tier")
            in ("fail", "check_error", "marginal", "unsupported", "missing")
        ]
        if flagged:
            L.append("\nFlagged primal checks (`fail`, `check_error`, `marginal`, `unsupported`, `missing`):\n")
            L.append("| Instance | Arm | Tier | Max unscaled | Max scaled | Max int | Obj diff | Reason |")
            L.append("|---|---|---|---:|---:|---:|---:|---|")
            for n, arm_name, pc in flagged[:40]:
                raw_ev = pc.get("raw") or {}
                raw_abs = _ev_max(raw_ev, ("max_cons_abs", "max_bound_abs", "max_int_viol", "max_sos_viol"))
                raw_sc = _ev_max(raw_ev, ("max_cons_jac", "max_bound_rel", "max_sos_viol"))
                L.append(f"| {n} | {arm_name} | {pc.get('tier')} | {fmt_e(raw_abs)} | {fmt_e(raw_sc)} "
                         f"| {fmt_e(raw_ev.get('max_int_viol'))} | {fmt_e(raw_ev.get('obj_diff'))} "
                         f"| {_md_cell(pc.get('reason'))} |")
            if len(flagged) > 40:
                L.append(f"\nShowing 40 of {len(flagged)} flagged primal checks; see `primal_check.jsonl`.")
        raw_rescued = [
            (n, arm_name, recs[(n, arm_name)]["primal_check"])
            for n in requested for arm_name in ("base", "cand")
            if (n, arm_name) in recs
            and (recs[(n, arm_name)].get("primal_check") or {}).get("raw_tier") == "fail"
            and (recs[(n, arm_name)].get("primal_check") or {}).get("tier") not in (None, "fail")
        ]
        if raw_rescued:
            L.append("\nRaw point failed check (`raw_tier: fail`) but passed after admissible polishing:\n")
            L.append("| Instance | Arm | Tier | Raw eval errors | Raw max unscaled | Raw max scaled |")
            L.append("|---|---|---|---:|---:|---:|")
            for n, arm_name, pc in raw_rescued[:40]:
                raw_ev = pc.get("raw") or {}
                raw_abs = _ev_max(raw_ev, ("max_cons_abs", "max_bound_abs", "max_int_viol", "max_sos_viol"))
                raw_sc = _ev_max(raw_ev, ("max_cons_jac", "max_bound_rel", "max_sos_viol"))
                L.append(f"| {n} | {arm_name} | {pc.get('tier')} | {raw_ev.get('eval_errors', 0)} "
                         f"| {fmt_e(raw_abs)} | {fmt_e(raw_sc)} |")
            if len(raw_rescued) > 40:
                L.append(f"\nShowing 40 of {len(raw_rescued)} polished-rescue checks; see `primal_check.jsonl`.")
        term_only = []
        for n in requested:
            for arm_name in ("base", "cand"):
                if (n, arm_name) not in recs:
                    continue
                pc = recs[(n, arm_name)].get("primal_check") or {}
                if pc.get("tier") not in PASS_TIERS:
                    continue
                chosen_ev = (pc.get("polished") if pc.get("tier_vector") == "polished" else pc.get("raw")) or {}
                rel = chosen_ev.get("max_cons_rel")
                if (pc.get("flags") or {}).get("term_scale_only") or (
                        isinstance(rel, (int, float)) and math.isfinite(rel) and rel > LOOSE_TOL):
                    term_only.append((n, arm_name, pc, chosen_ev))
        if term_only:
            L.append("\nPassing points that pass on the term scale only (`max_cons_rel > 1e-4`):\n")
            L.append("| Instance | Arm | Tier | Vector | Max RHS-scaled | Max term-scaled |")
            L.append("|---|---|---|---|---:|---:|")
            for n, arm_name, pc, ev in term_only[:40]:
                L.append(f"| {n} | {arm_name} | {pc.get('tier')} | {pc.get('tier_vector') or 'raw'} "
                         f"| {fmt_e(ev.get('max_cons_rel'))} | {fmt_e(ev.get('max_cons_jac'))} |")
            if len(term_only) > 40:
                L.append(f"\nShowing 40 of {len(term_only)} term-scale-only checks; see `primal_check.jsonl`.")
        obj_cons = [
            (n, arm_name, recs[(n, arm_name)]["primal_check"])
            for n in requested for arm_name in ("base", "cand")
            if (n, arm_name) in recs
            and ((recs[(n, arm_name)].get("primal_check") or {}).get("flags") or {}).get("obj_conservative")
        ]
        if obj_cons:
            L.append("\nUnfinished solves with conservative reported objective (`obj_eval` strictly better than reported primal bound):\n")
            L.append("| Instance | Arm | Status | Tier | Reported obj | Evaluated obj |")
            L.append("|---|---|---|---|---:|---:|")
            for n, arm_name, pc in obj_cons[:40]:
                ev = (pc.get("polished") if pc.get("tier_vector") == "polished" else pc.get("raw")) or {}
                L.append(f"| {n} | {arm_name} | {pc.get('reported_status') or ''} | {pc.get('tier')} "
                         f"| {pc.get('reported_objective')} | {ev.get('obj_eval')} |")
            if len(obj_cons) > 40:
                L.append(f"\nShowing 40 of {len(obj_cons)} conservative-objective checks; see `primal_check.jsonl`.")
        notable_dir = out / "notable_solutions"
        exported_sols = []
        if notable_dir.is_dir():
            for meta_path in sorted(notable_dir.glob("*.meta.json")):
                try:
                    meta = json.loads(meta_path.read_text())
                except (OSError, json.JSONDecodeError):
                    continue
                sol_file = meta.get("minlplib_sol") or meta.get("ampl_sol")
                if sol_file and (notable_dir / sol_file).is_file():
                    exported_sols.append(sol_file)
        if exported_sols:
            L.append(f"\nExported {len(exported_sols)} notable solution file(s) in `notable_solutions/`: "
                     + ", ".join(exported_sols[:20])
                     + (" ..." if len(exported_sols) > 20 else ""))
    orig_infeas = [(n, arm_name) for n in names for arm_name in ("base", "cand")
                   if recs[(n, arm_name)].get("orig_sol_infeasible")]
    if orig_infeas:
        L.append("\nSCIP original-model infeasibility warning (`best solution is not feasible in original problem`): "
                 + ", ".join(f"{n} ({a})" for n, a in orig_infeas))
    L.append("\n### Outcomes\n")
    L.append("| Class | Base | Candidate |\n|---|---:|---:|")
    for c in classes:
        L.append(f"| {c} | {count(B, c)} | {count(C, c)} |")
    killed = lambda R: sum(1 for n in names if R[n].get("killed"))
    L.append(f"\nKilled at the hard time limit: base {killed(B)}, candidate {killed(C)}")
    L.append(f"\nFinished only by the candidate ({len(gained)}): {', '.join(gained) or 'none'}  ")
    L.append(f"Finished only by the base ({len(lost)}): {', '.join(lost) or 'none'}\n")
    L.append("### Time\n")
    sb, sc = (sgm([time_of(R[n]) for n in names], shift) if names else None for R in (B, C))
    ratio_of = lambda ns, value_of: sgm_ratio([(value_of(B[n]), value_of(C[n])) for n in ns], shift)
    if names:
        L.append(f"- All instances (unfinished counted at {tl:g} s): shifted geometric mean "
                 f"{sb:.2f} s → {sc:.2f} s, ratio **{ratio_of(names, time_of):.3f}**")
    else:
        L.append("- All instances: n/a, since no instance has results in both arms")
    if both:
        b2, c2 = sgm([B[n]["wall"] for n in both], shift), sgm([C[n]["wall"] for n in both], shift)
        L.append(f"- Finished by both ({len(both)}): {b2:.2f} s → {c2:.2f} s, "
                 f"ratio **{ratio_of(both, lambda r: r['wall']):.3f}**")
        ratio = lambda n: (C[n]["wall"] + shift) / (B[n]["wall"] + shift)
        ranked = sorted(both, key=ratio)
        fmt = lambda n: f"{n} ({B[n]['wall']:.1f} → {C[n]['wall']:.1f} s)"
        L.append("- Largest speedups: " + (", ".join(fmt(n) for n in ranked[:8] if ratio(n) < 0.9) or "none"))
        L.append("- Largest slowdowns: " + (", ".join(fmt(n) for n in ranked[::-1][:8] if ratio(n) > 1.1) or "none"))
    L.append(f"\nShifted geometric means use a {shift:g} s shift; a ratio is taken between the shifted means "
             "before the shift is subtracted, and below 1 favors the candidate. "
             "Times are wall-clock times including model loading.")

    noise = load_noise(ROOT / "report/noise" / f"{run['solver']}.json")
    # A self-comparison has no feature, so all its rows are controls. Otherwise A is the declared list,
    # or every instance without one, as for class B.
    same_arms = arm["base"].get("sha") == arm["cand"].get("sha") and run_options(run)[0] == run_options(run)[1]
    controls = paired_rows if same_arms else fairness_controls(
        paired_rows, set((run.get("affected") or {}).get("instances") or names))
    L.append("\n### Run fairness\n")
    L.append(f"- Time ratio where both arms ran the same search: {fairness_text(fairness(controls, tl, noise))}")
    L.append(f"- Server load: {load_text(run.get('load'))}")
    L.append("\nWhere both arms finish with equal nodes (and equal LP iterations when known) and the base takes at "
             "least 1 s, candidate time over base time should be 1. Only instances the feature cannot have changed "
             "count: those where it did not act, and those outside the affected set with unknown activity and no gate "
             "seconds. A disturbed run is repeated before any decision.")

    # Instances stopped at a limit by both arms, with values in minimization form.
    def minimize(n, v):
        v = fnum(v)
        return None if v is None else -v if ref.get(n, {}).get("objsense") == "max" else v
    neg = lambda v: None if v is None else -v
    lim = [n for n in names if B[n]["class"] == "limit" and C[n]["class"] == "limit"]
    pref = {n: minimize(n, ref.get(n, {}).get("primalbound")) for n in lim}
    known = [n for n in lim if pref[n] is not None]
    obj = {arm: {n: minimize(n, R[n]["objective"]) for n in lim} for arm, R in (("base", B), ("cand", C))}
    bnd = {arm: {n: minimize(n, R[n]["bound"]) for n in lim} for arm, R in (("base", B), ("cand", C))}
    mean = lambda xs: sum(xs) / len(xs) if xs else None

    def changes(pairs):  # lower is better; pairs of (base, cand)
        xs = [compare(b, c) for b, c in pairs if b is not None or c is not None]
        return {"better": xs.count(1), "worse": xs.count(-1), "same": xs.count(0), "missing": len(pairs) - len(xs)}
    limits = {
        "instances": len(lim), "with_reference": len(known),
        "incumbents": [sum(obj[a][n] is not None for n in lim) for a in ("base", "cand")],
        "final_gap": [mean([gap(obj[a][n], bnd[a][n]) for n in lim]) for a in ("base", "cand")],
        "primal_gap": [mean([gap(obj[a][n], pref[n]) for n in known]) for a in ("base", "cand")],
        "dual_gap": [mean([gap(bnd[a][n], pref[n]) for n in known]) for a in ("base", "cand")],
        # A lower incumbent and a higher bound are better.
        "incumbent_change": changes([(obj["base"][n], obj["cand"][n]) for n in lim]),
        "bound_change": changes([(neg(bnd["base"][n]), neg(bnd["cand"][n])) for n in lim]),
    }
    L.append("\n### Stopped at a limit by both arms\n")
    if lim:
        g = lambda x: "–" if x is None else f"{x:.4f}"
        L.append(f"{len(lim)} instances, {len(known)} of them with a reference feasible value.\n")
        L.append("| | Base | Candidate |\n|---|---:|---:|")
        L.append(f"| With an incumbent | {limits['incumbents'][0]} | {limits['incumbents'][1]} |")
        for k, label in (("final_gap", "Mean final gap"), ("primal_gap", "Mean primal gap to reference"),
                         ("dual_gap", "Mean dual gap to reference")):
            L.append(f"| {label} | {g(limits[k][0])} | {g(limits[k][1])} |")
        fmt = lambda c: (f"better on {c['better']}, worse on {c['worse']}, same on {c['same']}, "
                         f"missing in both on {c['missing']}")
        L.append(f"\nCandidate against base: incumbent {fmt(limits['incumbent_change'])}; "
                 f"bound {fmt(limits['bound_change'])}.")
        L.append("\nA gap is |a − b| / max(|a|, |b|), 0 when the values agree within the check tolerance and "
                 "1 when a value is missing or the signs differ. The final gap is between the incumbent and "
                 "the bound; the primal and dual gaps are the distances of the incumbent and the bound to the "
                 "reference feasible value (the best known value), so an incumbent better than a non-optimal "
                 "reference also has a positive primal gap. Lower gaps are better. The better, worse and same "
                 "counts measure improvement, with the check tolerance: in minimization a lower incumbent and "
                 "a higher bound are better, in maximization a higher incumbent and a lower bound; a missing "
                 "value is worse than any value.")
    else:
        L.append("None.")

    if run.get("affected"):
        L.append("")
        L += affected_sections(paired_rows, run["affected"]["instances"], tl, run["solver"], noise)

    # Every instance, as a CSV file and as a collapsed table in the report.
    columns = ("class", "status", "time", "objective", "bound", "gap", "nodes", "lp_iterations", "root_bound", "pdi",
               "feat_applicable", "feat_acted", "feat_seconds", "user_time", "system_time", "minor_faults")
    if primal_checks:
        columns += ("primal_tier", "primal_vector", "primal_max_viol_abs", "primal_max_viol_scaled",
                    "primal_max_int_viol", "primal_obj_diff")
    cols = ["instance", "objsense", "ref_primal", "ref_dual"] + [f"{arm}_{k}" for arm in ("base", "cand") for k in columns]
    with open(out / "instances.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    L.append(f"\n<details><summary>All {len(names)} instances</summary>\n")
    L.append("| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |")
    L.append("|---|---|---|---:|---:|---:|---:|")
    for r in paired_rows:
        L.append(f"| {r['instance']} | {r['base_class']} | {r['cand_class']} | {r['base_time']} | {r['cand_time']} "
                 f"| {r['base_objective']} | {r['cand_objective']} |")
    L.append("\n</details>")
    text = "\n".join(L) + "\n"
    (out / "report.md").write_text(text)
    summary = {"names": len(names), "unpaired": unpaired, "wrong": wrong, "feature_matched": feature_matched,
               "disagreements": problems["disagreements"], "gained": gained, "lost": lost,
               "classes": {c: [count(B, c), count(C, c)] for c in classes},
               "killed": [killed(B), killed(C)],
               "sgm": [sb, sc], "limits": limits}
    if primal_summary is not None:
        summary["primal_check"] = primal_summary
    (out / "summary.json").write_text(json.dumps(summary, indent=1))
    print(text)


# ---------------------------------------------------------------- command line

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("fetch")
    b = sub.add_parser("build")
    b.add_argument("--solver", choices=["discopt", "scip"], required=True)
    b.add_argument("--ref", required=True)
    r = sub.add_parser("run")
    r.add_argument("--solver", choices=["discopt", "scip"], required=True)
    r.add_argument("--base", default="baseline")
    r.add_argument("--cand", required=True)
    r.add_argument("--set", required=True)
    r.add_argument("--time-limit", type=float, default=60)
    r.add_argument("--workers", type=int, default=24)
    r.add_argument("--memory-mb", type=int, default=16000, help="SCIP memory limit per solve")
    r.add_argument("--base-opt", nargs="*", default=[])
    r.add_argument("--cand-opt", nargs="*", default=[])
    r.add_argument("--feature", help="the name in the feature's marker lines or of its SCIP plugin, "
                                     "which can differ from the feature's own name")
    r.add_argument("--affected", help="name of a list in sets/affected/")
    r.add_argument("--out")
    r.add_argument("--no-save-solutions", action="store_true",
                   help="skip exporting solver primal vectors (legacy solve command)")
    r.add_argument("--no-check-solutions", action="store_true",
                   help="save solutions without running the post-run external ASL checker")
    p = sub.add_parser("report")
    p.add_argument("dir")
    c = sub.add_parser("check", help="run external ASL primal checks on an existing run directory and rebuild report")
    c.add_argument("dir")
    c.add_argument("--workers", type=int, default=4)
    c.add_argument("--no-pack", action="store_true")
    a = ap.parse_args()
    if a.cmd == "fetch":
        fetch()
    elif a.cmd == "build":
        print(build(a.solver, resolve(a.solver, a.ref)))
    elif a.cmd == "run":
        run_bench(a)
    elif a.cmd == "check":
        out = Path(a.dir)
        run = json.loads((out / "run.json").read_text())
        local_deps = HOME / "conda/scip-deps"
        scip_deps = local_deps if (local_deps / "include/asl/asl.h").is_file() else (run.get("scip_deps") or local_deps)
        try:
            data = prepare_inputs(out, run.get("set"), run)
            run["primal_check"] = check_run(out, data_dir=data, workers=a.workers,
                                            bin_dir=HOME / "bin",
                                            scip_deps=scip_deps,
                                            pack_solutions=not a.no_pack)
        except RuntimeError as exc:
            sys.exit(str(exc))
        run.pop("primal_check_error", None)
        (out / "run.json").write_text(json.dumps(run, indent=1))
        report(out)
    else:
        report(a.dir)


if __name__ == "__main__":
    main()
