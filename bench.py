#!/usr/bin/env python3
"""Compare two commits of a solver on a MINLPLib test set.

    bench.py fetch
    bench.py build  --solver discopt|scip --ref REF
    bench.py run    --solver discopt|scip --base REF --cand REF --set NAME
                    [--time-limit S] [--workers N] [--cpus LIST] [--out DIR]
                    [--base-opt K=V ...] [--cand-opt K=V ...] [--fresh-base]
    bench.py report RUN_DIR

Each instance is solved once by the base build and once by the candidate
build. Base results are stored and reused by later runs with the same base
commit, build recipe, options, instances, time limit, workers, CPU placement
and host. --fresh-base solves the base again, side by side with the candidate, and
replaces them. Solvers default to one thread, with optional CPU pinning and
a hard wall-clock kill.
Every result is checked against the MINLPLib reference bounds before timing is
compared; see `classify`.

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
import subprocess
import sys
import threading
import time
import zipfile
from pathlib import Path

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
# make up the build recipe, whose hash names build directories and keys stored
# base results.
RECIPES = {
    "discopt": ["solvers/build_discopt.sh", "solvers/toolchain.env", "solvers/discopt-constraints.txt"],
    "soplex": ["solvers/build_soplex.sh"],
    "papilo": ["solvers/build_papilo.sh"],
    "scip": ["solvers/build_scip.sh", "solvers/build_soplex.sh", "solvers/build_papilo.sh"],
}
DEPS_LOCK = HOME / "conda/scip-deps.lock"  # written by env/setup.sh
DISCOPT_DEPS_LOCK = HOME / "conda/discopt-deps.lock"  # written by env/setup.sh
MINLPLIB_URL = "https://www.minlplib.org/"
ATOL, RTOL = 1e-6, 1e-4
SCIP_PARSE = 2  # version of parse_scip; raise it when the records it returns change
SHIFT = 1.0  # seconds, for shifted geometric means
FINISHED = ("solved", "unverified")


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
    if not nl.exists():
        tmp = DATA / "nl.tmp"
        shutil.rmtree(tmp, ignore_errors=True)
        tmp.mkdir()
        with zipfile.ZipFile(DATA / "minlplib_nl.zip") as z:
            for m in z.namelist():
                if m.endswith(".nl"):
                    (tmp / Path(m).name).write_bytes(z.read(m))
        tmp.rename(nl)
    print(f"{len(list(nl.glob('*.nl')))} instances in {nl}")


def reference():
    with open(DATA / "instancedata.csv") as f:
        return {r["name"]: r for r in csv.DictReader(f, delimiter=";")}


def load_set(name):
    path = ROOT / "sets" / f"{name}.txt"
    if not re.fullmatch(r"[\w-]+", name) or not path.exists():
        sys.exit(f"unknown test set {name!r}; sets are the .txt files in sets/")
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


def recipe(solver, extra=()):
    """Short hash of the build recipe of `solver` and of any `extra` files."""
    h = hashlib.sha256(f"{SOPLEX_REF} {PAPILO_REF}".encode() if solver == "scip" else b"")
    for f in RECIPES[solver] + list(extra):
        h.update(f.encode() + b"\0" + (ROOT / f).read_bytes())
    lock = DISCOPT_DEPS_LOCK if solver == "discopt" else DEPS_LOCK
    if not lock.exists():
        sys.exit(f"{lock} is missing; run env/setup.sh (the Setup workflow)")
    # Only the package lines: the header names the conda version.
    h.update(b"".join(line for line in lock.read_bytes().splitlines(keepends=True)
                      if not line.startswith((b"#", b"@"))))
    return h.hexdigest()[:12]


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

def parse_cpus(spec):
    out = []
    for part in spec.split(","):
        a, _, b = part.partition("-")
        out += list(range(int(a), int(b or a) + 1))
    return out


def clean_env(extra):
    """A minimal environment, so that ambient solver variables cannot leak in."""
    env = {k: os.environ[k] for k in ("HOME", "USER", "LANG", "TMPDIR") if k in os.environ}
    env["PATH"] = "/usr/bin:/bin"
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
        env[k] = "1"
    env.update(extra)
    return env


def solve(task, cpu, run):
    """Run one solve, optionally pinned to `cpu`, and return its record."""
    solver, tl = run["solver"], run["time_limit"]
    arm = run["arms"][task["arm"]]
    nl = DATA / "nl" / f"{task['name']}.nl"
    work = Path(run["dir"]) / "work" / f"{task['name']}.{task['arm']}"
    work.mkdir(parents=True, exist_ok=True)
    if solver == "discopt":
        cmd = [f"{arm['build']}/venv/bin/python", str(ROOT / "solvers/discopt_worker.py"),
               str(nl), str(tl), str(work / "result.json")]
        env = clean_env(arm["opts"])
    else:
        settings = work / "scip.set"
        params = {"limits/time": tl, "limits/memory": run["memory_mb"], "lp/threads": 1,
                  "parallel/maxnthreads": 1, **arm["opts"]}
        settings.write_text("".join(f"{k} = {v}\n" for k, v in params.items()))
        cmd = [f"{arm['build']}/build/bin/scip", "-s", str(settings), "-c", f"read {nl}",
               "-c", "optimize", "-c", "quit"]
        env = clean_env({"LD_LIBRARY_PATH": f"{run['scip_deps']}/lib"})
    if cpu is not None:
        cmd = ["taskset", "-c", str(cpu), *cmd]
    hard = 1.5 * tl + 30
    t0 = time.monotonic()
    with open(work / "out.txt", "w") as out:
        p = subprocess.Popen(cmd, stdout=out, stderr=subprocess.STDOUT,
                             env=env, cwd=work, start_new_session=True)
        try:
            rc, killed = p.wait(timeout=hard), False
        except subprocess.TimeoutExpired:
            os.killpg(p.pid, signal.SIGKILL)
            rc, killed = p.wait(), True
    rec = {"name": task["name"], "arm": task["arm"], "cpu": cpu, "wall": time.monotonic() - t0,
           "rc": rc, "killed": killed, "status": None, "objective": None, "bound": None, "nodes": None}
    text = (work / "out.txt").read_text(errors="replace")
    if solver == "discopt":
        res = work / "result.json"
        if res.exists():
            rec.update(json.loads(res.read_text()))
    else:
        rec.update(parse_scip(text))
    if rec["status"] is None or rec["status"] == "error":
        rec["output_tail"] = text[-3000:]
    return rec


def parse_scip(text):
    """Status and results from SCIP's final statistics.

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
    rec = {"status": status, "objective": number("Primal Bound"), "bound": number("Dual Bound"),
           "nodes": number("Solving Nodes"), "solver_time": number(r"Solving Time \(sec\)")}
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


def run_bench(a):
    if a.workers < 1:
        sys.exit("workers must be at least 1")
    cpus = parse_cpus(a.cpus) if a.cpus else None
    if cpus is not None:
        if len(cpus) < a.workers:
            sys.exit(f"CPU list has {len(cpus)} entries for {a.workers} workers")
        cpus = cpus[:a.workers]
    names = load_set(a.set)
    missing = [n for n in names if not (DATA / "nl" / f"{n}.nl").exists()]
    if missing:
        sys.exit(f"missing instances (run `bench.py fetch`?): {missing[:5]}")
    shas = {"base": resolve(a.solver, a.base), "cand": resolve(a.solver, a.cand)}
    opts = {"base": dict(kv.split("=", 1) for kv in a.base_opt),
            "cand": dict(kv.split("=", 1) for kv in a.cand_opt)}

    # Stored base results are reused only when every setting that affects them matches.
    results_recipe = recipe(a.solver, ["solvers/discopt_worker.py"] if a.solver == "discopt" else [])
    key = {"solver": a.solver, "sha": shas["base"], "recipe": results_recipe, "opts": opts["base"],
           "instances": sorted(names), "time_limit": a.time_limit, "workers": a.workers, "memory_mb": a.memory_mb,
           "cpus": cpus, "host": socket.gethostname()}
    if a.solver == "scip":  # discopt records come from discopt_worker.py, which is in the recipe
        key["parse"] = SCIP_PARSE
    stored = HOME / "baselines" / a.solver / hashlib.sha256(json.dumps(key, sort_keys=True).encode()).hexdigest()[:16]
    reused = None if a.fresh_base or not (stored / "results.jsonl").exists() \
        else json.loads((stored / "source.json").read_text())

    arms = ["cand"] if reused else ["base", "cand"]
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    out = Path(a.out or HOME / "runs" / f"{stamp}-{a.solver}-{a.set}")
    out.mkdir(parents=True, exist_ok=True)
    if (out / "run.json").exists():
        previous = json.loads((out / "run.json").read_text())
        if previous["workers"] != a.workers or previous["cpus"] != cpus:
            sys.exit(f"{out}: workers or CPU placement differ from the existing run; use a new output directory")
    builds = {arm: str(build(a.solver, shas[arm])) for arm in arms}
    run = {
        "solver": a.solver, "set": a.set, "time_limit": a.time_limit, "memory_mb": a.memory_mb,
        "workers": a.workers, "cpus": cpus, "dir": str(out), "shift": SHIFT,
        "arms": {arm: {"ref": ref, "sha": shas[arm], "build": builds.get(arm), "opts": opts[arm]}
                 for arm, ref in (("base", a.base), ("cand", a.cand))},
        "results_recipe": results_recipe, "base_reused_from": reused,
        "scip_deps": str(HOME / "conda/scip-deps"), "host": socket.gethostname(),
        "platform": platform.platform(), "bench_commit": git("-C", str(ROOT), "rev-parse", "HEAD"),
        "started": datetime.datetime.now().isoformat(),
    }
    (out / "run.json").write_text(json.dumps(run, indent=1))

    results = out / "results.jsonl"
    if reused and not results.exists():
        shutil.copy(stored / "results.jsonl", results)

    # Interleave: both arms of an instance are adjacent in the queue, in random order.
    rng = random.Random(0)
    order = names[:]
    rng.shuffle(order)
    tasks = []
    for n in order:
        rng.shuffle(arms)
        tasks += [{"name": n, "arm": arm} for arm in arms]
    done = set()
    if results.exists():
        for line in results.read_text().splitlines():
            r = json.loads(line)
            done.add((r["name"], r["arm"]))
    todo = queue.Queue()
    for t in tasks:
        if (t["name"], t["arm"]) not in done:
            todo.put(t)
    total, lock, counter = todo.qsize(), threading.Lock(), [0]

    def worker(cpu):
        while True:
            try:
                t = todo.get_nowait()
            except queue.Empty:
                return
            rec = solve(t, cpu, run)
            with lock:
                with open(results, "a") as f:
                    f.write(json.dumps(rec) + "\n")
                counter[0] += 1
                print(f"[{counter[0]}/{total}] {t['name']} {t['arm']}: {rec['status']} {rec['wall']:.1f}s", flush=True)

    threads = [threading.Thread(target=worker, args=(c,))
               for c in (cpus if cpus is not None else [None] * a.workers)]
    for th in threads:
        th.start()
    for th in threads:
        th.join()
    run["finished"] = datetime.datetime.now().isoformat()
    (out / "run.json").write_text(json.dumps(run, indent=1))
    if not reused:
        stored.mkdir(parents=True, exist_ok=True)
        base = [line for line in results.read_text().splitlines() if json.loads(line)["arm"] == "base"]
        (stored / "results.jsonl").write_text("\n".join(base) + "\n")
        (stored / "source.json").write_text(json.dumps({"run": str(out), "measured": run["finished"]}))
    report(out)


# ---------------------------------------------------------------- checking and reporting

def fnum(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def tol(v):
    return ATOL + RTOL * max(1.0, abs(v))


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
    if st == "optimal":
        if pb is None:
            return "limit" if killed else "unverified"
        if obj is None or sgn * obj > sgn * pb + tol(pb):
            return "wrong"
        return "limit" if killed else "solved"
    if st == "infeasible":
        return "limit" if killed else "solved" if infeasible else "unverified"
    return "limit"


def gap(a, b):
    """Relative gap |a - b| / max(|a|, |b|), in [0, 1].

    0 if the values agree within the tolerance of `b` (as in `compare`); else 1
    if either is missing or their signs differ. The gap does not depend on the
    objective sense.
    """
    if a is None or b is None:
        return 1.0
    if abs(a - b) <= tol(b):
        return 0.0
    return 1.0 if a * b < 0 else abs(a - b) / max(abs(a), abs(b))


def compare(base, cand):
    """1 if `cand` is lower than `base` beyond the tolerance, -1 if higher, else 0.

    A missing value counts as higher than any value.
    """
    if base is None or cand is None:
        return (base is None) - (cand is None)
    return 1 if cand < base - tol(base) else -1 if cand > base + tol(base) else 0


def sgm(values):
    return math.exp(sum(math.log(v + SHIFT) for v in values) / len(values)) - SHIFT if values else float("nan")


def report(out):
    out = Path(out)
    run = json.loads((out / "run.json").read_text())
    ref = reference()
    tl = run["time_limit"]
    recs = {}
    for line in (out / "results.jsonl").read_text().splitlines():
        r = json.loads(line)
        r["class"] = classify(r, ref.get(r["name"], {}))
        recs[(r["name"], r["arm"])] = r
    names = sorted({n for n, _ in recs if (n, "base") in recs and (n, "cand") in recs})
    B = {n: recs[(n, "base")] for n in names}
    C = {n: recs[(n, "cand")] for n in names}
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
    src = run.get("base_reused_from")
    L.append(f"- Base results: reused from `{src['run']}`, measured {src['measured'][:16]}" if src
             else "- Base results: solved in this run, side by side with the candidate")
    L.append(f"- Test set `{run['set']}`: {len(names)} instances, time limit {tl:g} s, "
             f"{run['workers']} workers on {run['host']}\n")
    wrong = [n for n in names if "wrong" in (B[n]["class"], C[n]["class"])]
    L.append("### Correctness\n")
    if wrong:
        L.append("| Instance | Base | Candidate | Reference primal / dual |\n|---|---|---|---|")
        for n in wrong:
            r = ref.get(n, {})
            fmt = lambda x: f"{x['class']}: {x['status']}, obj {x['objective']}, bound {x['bound']}"
            L.append(f"| {n} | {fmt(B[n])} | {fmt(C[n])} | {r.get('primalbound')} / {r.get('dualbound')} |")
    else:
        L.append("No wrong results in either arm.")
    L.append("\n### Outcomes\n")
    L.append("| Class | Base | Candidate |\n|---|---:|---:|")
    for c in classes:
        L.append(f"| {c} | {count(B, c)} | {count(C, c)} |")
    killed = lambda R: sum(1 for n in names if R[n].get("killed"))
    L.append(f"\nKilled at the hard time limit: base {killed(B)}, candidate {killed(C)}")
    L.append(f"\nFinished only by the candidate ({len(gained)}): {', '.join(gained) or 'none'}  ")
    L.append(f"Finished only by the base ({len(lost)}): {', '.join(lost) or 'none'}\n")
    L.append("### Time\n")
    sb, sc = sgm([time_of(B[n]) for n in names]), sgm([time_of(C[n]) for n in names])
    L.append(f"- All instances (unfinished counted at {tl:g} s): shifted geometric mean "
             f"{sb:.2f} s → {sc:.2f} s, ratio **{sc / sb:.3f}**")
    if both:
        b2, c2 = sgm([B[n]["wall"] for n in both]), sgm([C[n]["wall"] for n in both])
        L.append(f"- Finished by both ({len(both)}): {b2:.2f} s → {c2:.2f} s, ratio **{c2 / b2:.3f}**")
        ratio = lambda n: (C[n]["wall"] + SHIFT) / (B[n]["wall"] + SHIFT)
        ranked = sorted(both, key=ratio)
        fmt = lambda n: f"{n} ({B[n]['wall']:.1f} → {C[n]['wall']:.1f} s)"
        L.append("- Largest speedups: " + (", ".join(fmt(n) for n in ranked[:8] if ratio(n) < 0.9) or "none"))
        L.append("- Largest slowdowns: " + (", ".join(fmt(n) for n in ranked[::-1][:8] if ratio(n) > 1.1) or "none"))
    L.append(f"\nShifted geometric means use a {SHIFT:g} s shift; ratios below 1 favor the candidate. "
             "Times are wall-clock times including model loading.")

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

    # Every instance, as a CSV file and as a collapsed table in the report.
    cols = ["instance", "ref_primal", "ref_dual"] + [f"{arm}_{k}" for arm in ("base", "cand")
                                                     for k in ("class", "status", "time", "objective", "bound", "gap", "nodes")]
    rows = []
    for n in names:
        row = {"instance": n, "ref_primal": ref.get(n, {}).get("primalbound"), "ref_dual": ref.get(n, {}).get("dualbound")}
        for arm, R in (("base", B), ("cand", C)):
            r = R[n]
            row.update({f"{arm}_class": r["class"], f"{arm}_status": r["status"], f"{arm}_time": round(r["wall"], 2),
                        f"{arm}_objective": r["objective"], f"{arm}_bound": r["bound"], f"{arm}_nodes": r["nodes"],
                        f"{arm}_gap": round(gap(fnum(r["objective"]), fnum(r["bound"])), 6)
                        if r["class"] == "limit" else None})
        rows.append(row)
    with open(out / "instances.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    L.append(f"\n<details><summary>All {len(names)} instances</summary>\n")
    L.append("| Instance | Base | Candidate | Base time | Candidate time | Base objective | Candidate objective |")
    L.append("|---|---|---|---:|---:|---:|---:|")
    for r in rows:
        L.append(f"| {r['instance']} | {r['base_class']} | {r['cand_class']} | {r['base_time']} | {r['cand_time']} "
                 f"| {r['base_objective']} | {r['cand_objective']} |")
    L.append("\n</details>")
    text = "\n".join(L) + "\n"
    (out / "report.md").write_text(text)
    summary = {"names": len(names), "wrong": wrong, "gained": gained, "lost": lost,
               "classes": {c: [count(B, c), count(C, c)] for c in classes},
               "killed": [killed(B), killed(C)],
               "sgm": [sb, sc], "limits": limits}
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
    r.add_argument("--cpus", help="pin workers to a CPU list, e.g. 0-23 (default: Linux chooses placement)")
    r.add_argument("--memory-mb", type=int, default=16000, help="SCIP memory limit per solve")
    r.add_argument("--base-opt", nargs="*", default=[])
    r.add_argument("--cand-opt", nargs="*", default=[])
    r.add_argument("--fresh-base", action="store_true",
                   help="solve the base again instead of reusing stored results with the same settings")
    r.add_argument("--out")
    p = sub.add_parser("report")
    p.add_argument("dir")
    a = ap.parse_args()
    if a.cmd == "fetch":
        fetch()
    elif a.cmd == "build":
        print(build(a.solver, resolve(a.solver, a.ref)))
    elif a.cmd == "run":
        run_bench(a)
    else:
        report(a.dir)


if __name__ == "__main__":
    main()
