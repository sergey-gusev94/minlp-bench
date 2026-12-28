#!/usr/bin/env python3
"""External primal-solution checker and MINLPLib solution exporter.

Uses `tools/nl_check.c` linked against classic AMPL Solver Library (`ampl-asl`,
installed in the `scip-deps` conda environment) to check solver primal vectors
against the exact `.nl` files solved in benchmarks.

Subcommands:
    check_solutions.py build [--out PATH] [--bin-dir DIR] [--scip-deps DIR] [--force]
    check_solutions.py check MODEL.nl SOL_FILE [--reported-obj VAL] [--f64]
                             [--col FILE] [--export-minlplib OUT.sol] [--raw]
    check_solutions.py run RUN_DIR [--nl-dir DIR] [--col-dir DIR]
                           [--workers N] [--checker PATH] [--timeout S]
"""
import argparse
import concurrent.futures
import csv
import hashlib
import io
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from holdout import GENERATED_SETS  # noqa: E402
from tools.metrics import fnum, tol  # noqa: E402

HOME = Path(os.environ.get("BENCH_HOME", Path.home() / "minlp-bench-data"))
DATA = HOME / "minlplib"
SCIP_DEPS = HOME / "conda/scip-deps"
CHECKER_SRC = ROOT / "tools/nl_check.c"
DEFAULT_BIN_DIR = HOME / "bin"

# Graduated feasibility thresholds.
MINLPLIB_TOL = 1e-8                 # benchmark's MINLPLib bar (unscaled violation)
SOLVER_CONS_TOL = 1e-6              # benchmark tolerance for scaled row/bound/SOS
SOLVER_INT_TOL = 1e-5               # benchmark tolerance for integrality (Discopt default; SCIP uses 1e-6)
LOOSE_TOL = 1e-4                    # marginal warning bar; above this is a hard failure
LOOSE_BOUND_TOL = LOOSE_TOL + 1e-6  # covers Discopt's 1e-6 + 1e-4|b| bound allowance
DEFAULT_TIMEOUT = 60.0              # seconds per single-instance check
DEFAULT_MEMORY_MB = 4096            # virtual memory limit (RLIMIT_AS) per nl_check process

PASS_TIERS = ("zero_fp", "minlplib", "solver")
EVAL_TIERS = ("zero_fp", "minlplib", "solver", "marginal", "fail")
TIER_RANK = {t: i for i, t in enumerate(EVAL_TIERS)}
ALL_TIERS = (
    "zero_fp", "minlplib", "solver", "marginal", "fail",
    "missing", "no_incumbent", "unsupported", "check_error",
)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def _finite(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _empty_flags():
    return {
        "zero_fp": False,
        "minlplib": False,
        "solver": False,
        "marginal": False,
        "obj_ok": False,
        "obj_conservative": False,
        "term_scale_only": False,
    }


def clean_check_env(scip_deps=SCIP_DEPS):
    env = {k: os.environ[k] for k in ("HOME", "USER", "LANG", "TMPDIR") if k in os.environ}
    env["PATH"] = "/usr/bin:/bin"
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "RAYON_NUM_THREADS"):
        env[k] = "1"
    lib = Path(scip_deps) / "lib"
    if lib.is_dir():
        env["LD_LIBRARY_PATH"] = str(lib)
    return env


def find_c_compiler(scip_deps=SCIP_DEPS):
    deps = Path(scip_deps)
    for candidate in (deps / "bin/x86_64-conda-linux-gnu-cc", deps / "bin/cc", deps / "bin/gcc"):
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    for name in ("cc", "gcc"):
        found = shutil.which(name)
        if found:
            return found
    raise RuntimeError("no C compiler found (checked scip-deps and PATH)")


def checker_binary_path(bin_dir=DEFAULT_BIN_DIR, scip_deps=SCIP_DEPS):
    """Return the content-addressed binary path `bin_dir/nl_check-<hash16>`."""
    deps = Path(scip_deps).resolve()
    h = hashlib.sha256()
    h.update(CHECKER_SRC.read_bytes())
    h.update(b"\0")
    h.update(str(deps).encode("utf-8"))
    return Path(bin_dir) / f"nl_check-{h.hexdigest()[:16]}"


def build_checker(out=None, scip_deps=SCIP_DEPS, bin_dir=DEFAULT_BIN_DIR, force=False):
    """Compile tools/nl_check.c against ampl-asl in scip_deps if missing.

    When `out` is None, writes to an immutable content-addressed name
    `bin_dir/nl_check-<hash16>` so concurrent worktrees cannot overwrite each other.
    Raises RuntimeError on missing dependencies or compiler failure.
    """
    deps = Path(scip_deps)
    inc = deps / "include/asl"
    lib = deps / "lib"
    if not (inc / "asl.h").is_file() or not any(lib.glob("libasl.*")):
        raise RuntimeError(f"ampl-asl not found in {deps} (expected include/asl/asl.h and lib/libasl.*)")
    target = Path(out) if out is not None else checker_binary_path(bin_dir=bin_dir, scip_deps=deps)
    if not force and target.is_file() and os.access(target, os.X_OK):
        return target
    target.parent.mkdir(parents=True, exist_ok=True)
    cc = find_c_compiler(deps)
    tmp = target.with_name(f"{target.name}.tmp.{os.getpid()}")
    cmd = [
        cc, "-O2", "-Wall", "-Wextra",
        f"-I{inc}", str(CHECKER_SRC),
        f"-L{lib}", f"-Wl,-rpath,{lib}", "-lasl", "-lm", "-o", str(tmp),
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        tmp.unlink(missing_ok=True)
        raise RuntimeError(f"building nl_check failed:\n{p.stderr or p.stdout}")
    os.replace(tmp, target)
    return target


def _ev_metrics_finite(ev):
    return all(_finite(ev.get(k)) for k in (
        "max_cons_abs", "max_cons_rel", "max_cons_jac",
        "max_bound_abs", "max_bound_rel", "max_int_viol", "max_sos_viol",
    ))


def _obj_status(ev, rep_obj, objsense="min", allow_conservative=False):
    """Return (obj_ok, obj_conservative) comparing evaluated vs reported objective.

    Optimal solves (allow_conservative=False) require two-sided agreement within
    `tol(obj_eval)`. Unfinished solves (allow_conservative=True) still fail any
    optimistic claim (evaluated objective strictly worse than reported), while
    accepting conservative epigraph slack (evaluated objective strictly better than
    reported, as with SCIP's nonlinear-objective epigraph inequality) as
    `(True, True)`.
    """
    if not ev or ev.get("obj_error"):
        return False, False
    if rep_obj is None:
        return True, False
    ov = ev.get("obj_eval")
    od = ev.get("obj_diff")
    if not (_finite(ov) and _finite(od)):
        return False, False
    if od <= tol(ov):
        return True, False
    if allow_conservative:
        sgn = -1.0 if objsense == "max" else 1.0
        if sgn * ov < sgn * rep_obj - tol(ov):
            return True, True
    return False, False


def _classify_vector(ev, rep_obj, objsense="min", allow_conservative=False):
    """Apply the full tier ladder (errors, objective, residuals) to one evaluated vector."""
    obj_ok, obj_conservative = _obj_status(
        ev, rep_obj, objsense=objsense, allow_conservative=allow_conservative,
    )
    if not ev or ev.get("eval_errors", 0) != 0 or not obj_ok or not _ev_metrics_finite(ev):
        flags = _empty_flags()
        flags["obj_ok"] = obj_ok
        flags["obj_conservative"] = obj_conservative
        return "fail", flags

    unscaled = max(ev["max_cons_abs"], ev["max_bound_abs"], ev["max_int_viol"], ev["max_sos_viol"])
    zero_fp = unscaled == 0.0
    minlplib = unscaled <= MINLPLIB_TOL
    solver = (
        ev["max_bound_rel"] <= SOLVER_CONS_TOL
        and ev["max_int_viol"] <= SOLVER_INT_TOL
        and ev["max_sos_viol"] <= SOLVER_CONS_TOL
        and ev["max_cons_jac"] <= SOLVER_CONS_TOL
    )
    marginal = (
        ev["max_bound_rel"] <= LOOSE_BOUND_TOL
        and ev["max_int_viol"] <= LOOSE_TOL
        and ev["max_sos_viol"] <= LOOSE_TOL
        and ev["max_cons_jac"] <= LOOSE_TOL
    )

    if zero_fp:
        tier = "zero_fp"
    elif minlplib:
        tier = "minlplib"
    elif solver:
        tier = "solver"
    elif marginal:
        tier = "marginal"
    else:
        tier = "fail"

    flags = {
        "zero_fp": zero_fp,
        "minlplib": minlplib,
        "solver": solver or minlplib,
        "marginal": marginal or solver or minlplib,
        "obj_ok": obj_ok,
        "obj_conservative": obj_conservative,
        "term_scale_only": tier in PASS_TIERS and ev["max_cons_rel"] > LOOSE_TOL,
    }
    return tier, flags


def _fail_reason(ev, rep_obj, objsense="min", allow_conservative=False):
    if not ev:
        return "missing evaluation summary"
    reasons = []
    if ev.get("eval_errors", 0) > 0:
        reasons.append(f"eval_errors={ev['eval_errors']}")
    obj_ok, _ = _obj_status(ev, rep_obj, objsense=objsense, allow_conservative=allow_conservative)
    if not obj_ok:
        reasons.append(f"obj_diff={ev.get('obj_diff')}")
    for key, label, limit in (
        ("max_cons_jac", "cons_jac", LOOSE_TOL),
        ("max_bound_rel", "bound_rel", LOOSE_BOUND_TOL),
        ("max_int_viol", "int_viol", LOOSE_TOL),
        ("max_sos_viol", "sos_viol", LOOSE_TOL),
    ):
        v = ev.get(key)
        if not _finite(v):
            reasons.append(f"{label}=nonfinite")
        elif v > limit:
            reasons.append(f"{label}={v:.3g}")
    return "; ".join(reasons) or "exceeds loose tolerance"


def classify_eval(result, reported_obj=None, sol_export_error=None, reported_status=None):
    """Assign graduated tolerance flags and one summary tier to an nl_check JSON result.

    Only an evaluated violation on `status == "ok"` produces `fail`.
    Missing or malformed/truncated `.sol` files produce `missing` (when an objective was
    reported) or `no_incumbent`. Unsupported `.nl` constructs produce `unsupported`.
    Checker errors, timeouts, and memory limits produce `check_error`.

    For `status == "ok"`, the full tier ladder is applied to the raw vector and, when
    polishing is admissible (raw finite bound <= 1e-6 rel, int <= 1e-5, SOS <= 1e-6),
    also to the polished vector. The verdict takes the better tier (preferring polished
    on a tie unless polished relies solely on the term scale while raw does not, or both fail).
    """
    status = result.get("status")
    rep_obj = fnum(reported_obj)
    base_non_ok = {
        "tier_vector": None,
        "raw_tier": None,
        "polished_tier": None,
        "polish_admissible": False,
        "flags": _empty_flags(),
    }
    if status == "unsupported":
        return {"tier": "unsupported", **base_non_ok, "reason": result.get("reason")}
    if status in ("missing_primal", "missing_file", "sol_error"):
        if rep_obj is None:
            reason = f"sol_export_error: {sol_export_error}" if sol_export_error else None
            return {"tier": "no_incumbent", **base_non_ok, "reason": reason}
        parts = []
        if sol_export_error:
            parts.append(f"sol_export_error: {sol_export_error}")
        if result.get("reason"):
            parts.append(str(result["reason"]))
        return {"tier": "missing", **base_non_ok, "reason": "; ".join(parts) or status}
    if status != "ok":
        return {
            "tier": "check_error",
            **base_non_ok,
            "reason": result.get("reason") or f"checker status={status}",
        }

    raw = result.get("raw") or {}
    pol = result.get("polished") or {}

    polish_admissible = (
        bool(raw)
        and _finite(raw.get("max_bound_rel"))
        and _finite(raw.get("max_int_viol"))
        and _finite(raw.get("max_sos_viol"))
        and raw["max_bound_rel"] <= SOLVER_CONS_TOL
        and raw["max_int_viol"] <= SOLVER_INT_TOL
        and raw["max_sos_viol"] <= SOLVER_CONS_TOL
    )

    objsense = result.get("objsense") or "min"
    allow_conservative = (
        reported_status is not None
        and reported_status != "optimal"
        and result.get("n_obj", 1) >= 1
    )

    raw_tier, raw_flags = _classify_vector(
        raw, rep_obj, objsense=objsense, allow_conservative=allow_conservative,
    )
    if polish_admissible:
        pol_tier, pol_flags = _classify_vector(
            pol, rep_obj, objsense=objsense, allow_conservative=allow_conservative,
        )
    else:
        pol_tier, pol_flags = None, None

    use_pol = False
    if pol_tier is not None:
        if TIER_RANK[pol_tier] < TIER_RANK[raw_tier]:
            use_pol = True
        elif TIER_RANK[pol_tier] == TIER_RANK[raw_tier] and pol_tier != "fail":
            if not (pol_flags["term_scale_only"] and not raw_flags["term_scale_only"]):
                use_pol = True

    if use_pol:
        tier, tier_vector, flags = pol_tier, "polished", pol_flags
    else:
        tier, tier_vector, flags = raw_tier, "raw", raw_flags

    reason = None
    if tier == "fail":
        r_reason = _fail_reason(raw, rep_obj, objsense=objsense, allow_conservative=allow_conservative)
        if polish_admissible:
            p_reason = _fail_reason(pol, rep_obj, objsense=objsense, allow_conservative=allow_conservative)
            reason = r_reason if p_reason == r_reason else f"raw: {r_reason}; polished: {p_reason}"
        else:
            reason = r_reason

    return {
        "tier": tier,
        "tier_vector": tier_vector,
        "raw_tier": raw_tier,
        "polished_tier": pol_tier,
        "polish_admissible": polish_admissible,
        "flags": flags,
        "reason": reason,
    }


def _limit_memory_preexec(memory_mb):
    if memory_mb is None or memory_mb <= 0:
        return None
    limit_bytes = int(memory_mb) * 1024 * 1024

    def _apply():
        try:
            import resource
            _soft, hard = resource.getrlimit(resource.RLIMIT_AS)
            limit = min(limit_bytes, hard) if hard != resource.RLIM_INFINITY else limit_bytes
            resource.setrlimit(resource.RLIMIT_AS, (limit, hard))
        except (ImportError, OSError, ValueError):
            pass

    return _apply


def check_one(nl_path, sol_path, reported_obj=None, raw_f64=False, checker=None,
              scip_deps=SCIP_DEPS, timeout=DEFAULT_TIMEOUT, memory_mb=DEFAULT_MEMORY_MB,
              write_raw_f64=None, write_polished_f64=None, sol_export_error=None,
              reported_status=None):
    """Run nl_check on one (model, point) pair and return a classified record."""
    nl_path = Path(nl_path)
    sol_path = Path(sol_path) if sol_path is not None else None
    rep_obj = fnum(reported_obj)
    if sol_path is None or not sol_path.is_file():
        data = {
            "status": "missing_file",
            "reason": "no solution file" if rep_obj is not None else None,
        }
        data.update(classify_eval(data, rep_obj, sol_export_error=sol_export_error))
        return data
    if checker is None:
        checker = checker_binary_path(scip_deps=scip_deps)
    cmd = [str(checker), str(nl_path), str(sol_path)]
    if raw_f64:
        cmd.append("--f64")
    if rep_obj is not None:
        cmd += ["--reported-obj", f"{rep_obj:.17g}"]
    if write_raw_f64 is not None:
        cmd += ["--write-raw-f64", str(write_raw_f64)]
    if write_polished_f64 is not None:
        cmd += ["--write-polished-f64", str(write_polished_f64)]
    try:
        p = subprocess.run(
            cmd,
            env=clean_check_env(scip_deps),
            capture_output=True,
            text=True,
            timeout=timeout,
            preexec_fn=_limit_memory_preexec(memory_mb),
        )
    except subprocess.TimeoutExpired:
        data = {"status": "timeout", "reason": f"nl_check timed out after {timeout:g}s"}
        data.update(classify_eval(data, rep_obj, sol_export_error=sol_export_error))
        return data
    if p.returncode != 0 or not p.stdout.strip():
        data = {
            "status": "error",
            "reason": (p.stderr or p.stdout or f"nl_check rc={p.returncode}").strip()[:300],
        }
        data.update(classify_eval(data, rep_obj, sol_export_error=sol_export_error))
        return data
    try:
        data = json.loads(p.stdout)
    except json.JSONDecodeError as e:
        data = {"status": "error", "reason": f"invalid nl_check JSON: {e}"}
        data.update(classify_eval(data, rep_obj, sol_export_error=sol_export_error))
        return data
    verdict = classify_eval(
        data, rep_obj, sol_export_error=sol_export_error, reported_status=reported_status,
    )
    data.update(verdict)
    return data


def read_raw_f64_vector(f64_path, nvar):
    raw = Path(f64_path).read_bytes()
    if len(raw) != nvar * 8:
        raise ValueError(f"{f64_path}: got {len(raw)} bytes, expected {nvar * 8}")
    vals = list(struct.unpack(f"<{nvar}d", raw))
    if not all(math.isfinite(v) for v in vals):
        raise ValueError(f"{f64_path}: non-finite value")
    return vals


def export_minlplib_sol(nl_path, sol_path, col_path, out_path, use_polished=True,
                        raw_f64=False, checker=None, bin_dir=DEFAULT_BIN_DIR,
                        scip_deps=SCIP_DEPS, timeout=DEFAULT_TIMEOUT,
                        memory_mb=DEFAULT_MEMORY_MB):
    """Convert an AMPL .nl-order point to MINLPLib's GAMS-named ASCII .sol format.

    Always delegates reading and optional polishing to `nl_check` so the exported vector
    and evaluated objective match the exact checked vector. Omits exact zeros, and writes
    a synthetic `objvar <eval_obj>` line only when `n_obj >= 1` and `objvar` is not
    already a variable name in `.col`.
    """
    checker = build_checker(checker, scip_deps=scip_deps, bin_dir=bin_dir)
    names = [line.strip() for line in Path(col_path).read_text().splitlines() if line.strip()]
    with tempfile.TemporaryDirectory() as tmp:
        vec_f64 = Path(tmp) / ("polished.f64" if use_polished else "raw.f64")
        res = check_one(
            nl_path, sol_path, raw_f64=raw_f64, checker=checker, scip_deps=scip_deps,
            timeout=timeout, memory_mb=memory_mb,
            write_polished_f64=vec_f64 if use_polished else None,
            write_raw_f64=None if use_polished else vec_f64,
        )
        if res.get("status") != "ok" or not vec_f64.is_file():
            raise ValueError(f"cannot export {sol_path}: {res.get('reason') or res.get('status')}")
        nvar = res["n_var"]
        nobj = res.get("n_obj", 0)
        if len(names) != nvar:
            raise ValueError(f"dimension mismatch: nl={nvar}, col={len(names)}")
        vals = read_raw_f64_vector(vec_f64, nvar)
        ev = res["polished"] if use_polished else res["raw"]
        obj_val = ev.get("obj_eval") if not ev.get("obj_error") else None

    out_lines = []
    if nobj >= 1 and "objvar" not in names and _finite(obj_val):
        v = 0.0 if obj_val == 0.0 else float(obj_val)
        out_lines.append(f"objvar {v:.17g}")
    for name, val in zip(names, vals):
        if val == 0.0:
            continue
        out_lines.append(f"{name} {val:.17g}")
    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_out = out_path.with_name(f"{out_path.name}.tmp.{os.getpid()}")
    tmp_out.write_text("\n".join(out_lines) + "\n")
    os.replace(tmp_out, out_path)
    return out_path


def _improves_reference(eval_obj, ref):
    """True if eval_obj strictly improves on MINLPLib's primalbound beyond tolerance.

    Returns False when no reference row is present.
    """
    if not ref:
        return False
    obj = fnum(eval_obj)
    if obj is None:
        return False
    pb = fnum(ref.get("primalbound"))
    if pb is None:
        return True  # reference row exists, with no known feasible point in MINLPLib
    sgn = -1.0 if ref.get("objsense") == "max" else 1.0
    return sgn * obj < sgn * pb - tol(pb)


def _read_results_jsonl(path):
    if not path.is_file():
        return []
    out = []
    lines = path.read_text().splitlines()
    for i, line in enumerate(lines):
        try:
            out.append(json.loads(line))
        except json.JSONDecodeError:
            if i < len(lines) - 1:
                raise
    return out


def _load_reference(data_dir):
    csv_path = Path(data_dir) / "instancedata.csv"
    if not csv_path.is_file():
        return {}
    with open(csv_path) as f:
        return {r["name"]: r for r in csv.DictReader(f, delimiter=";")}


def _find_work_sols(run_dir):
    """Return {arcname: Path} for every .sol saved under RUN_DIR/work/<name>.<arm>/."""
    work_dir = Path(run_dir) / "work"
    found = {}
    if not work_dir.is_dir():
        return found
    for sub in sorted(work_dir.iterdir()):
        if not sub.is_dir() or "." not in sub.name:
            continue
        name, arm = sub.name.rsplit(".", 1)
        for cand in (sub / f"{name}.sol", sub / "model.sol"):
            if cand.is_file():
                found[f"{name}.{arm}.sol"] = cand
                break
    return found


def pack_run_solutions(run_dir):
    """Pack saved .sol files from RUN_DIR/work/ into RUN_DIR/solutions.tar.gz.

    If RUN_DIR/solutions.tar.gz already exists, archive-only members not present in
    work/ are preserved so a partial work/ folder never drops archived points.
    Returns the number of members in the written archive (0 if work/ has no .sol files).
    """
    run_dir = Path(run_dir)
    work_sols = _find_work_sols(run_dir)
    if not work_sols:
        return 0
    tar_path = run_dir / "solutions.tar.gz"
    tmp_tar = run_dir / f"solutions.tar.gz.tmp.{os.getpid()}"
    written = 0
    try:
        with tarfile.open(tmp_tar, "w:gz") as out_tf:
            if tar_path.is_file():
                with tarfile.open(tar_path, "r:gz") as old_tf:
                    for member in old_tf.getmembers():
                        if (member.isfile() and "/" not in member.name
                                and member.name.endswith(".sol")
                                and member.name not in work_sols):
                            src = old_tf.extractfile(member)
                            if src is not None:
                                data = src.read()
                                info = tarfile.TarInfo(name=member.name)
                                info.size = len(data)
                                info.mtime = member.mtime
                                out_tf.addfile(info, io.BytesIO(data))
                                written += 1
            for arcname, sol_path in sorted(work_sols.items()):
                out_tf.add(sol_path, arcname=arcname)
                written += 1
        os.replace(tmp_tar, tar_path)
    except Exception:
        tmp_tar.unlink(missing_ok=True)
        raise
    return written


def _locate_sol(run_dir, name, arm, unpacked_dir=None):
    candidates = [
        Path(run_dir) / "work" / f"{name}.{arm}" / f"{name}.sol",
        Path(run_dir) / "work" / f"{name}.{arm}" / "model.sol",
    ]
    if unpacked_dir is not None:
        candidates.append(Path(unpacked_dir) / f"{name}.{arm}.sol")
    for p in candidates:
        if p.is_file():
            return p
    return None


def _ensure_col_dir(data_dir, col_dir):
    """Extract .col variable-name maps from minlplib_nl.zip into col_dir if absent."""
    col_dir = Path(col_dir)
    if col_dir.is_dir() and any(col_dir.glob("*.col")):
        return col_dir
    zip_path = Path(data_dir) / "minlplib_nl.zip"
    if not zip_path.is_file():
        return col_dir
    import zipfile
    tmp = col_dir.with_name(f"{col_dir.name}.tmp.{os.getpid()}")
    shutil.rmtree(tmp, ignore_errors=True)
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        with zipfile.ZipFile(zip_path) as z:
            for member in z.namelist():
                if member.endswith(".col"):
                    (tmp / Path(member).name).write_bytes(z.read(member))
        try:
            tmp.rename(col_dir)
        except OSError:
            shutil.rmtree(tmp, ignore_errors=True)
    except Exception:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return col_dir


def check_run(run_dir, nl_dir=None, col_dir=None, data_dir=DATA, workers=4,
              checker=None, bin_dir=DEFAULT_BIN_DIR, scip_deps=SCIP_DEPS,
              timeout=DEFAULT_TIMEOUT, memory_mb=DEFAULT_MEMORY_MB,
              pack_solutions=True):
    """Check all saved solutions of a benchmark run directory after solves finish.

    Writes:
      - RUN_DIR/primal_check.jsonl   (one record per (instance, arm))
      - RUN_DIR/solutions.tar.gz     (when pack_solutions=True and work/ has .sol files)
      - RUN_DIR/notable_solutions/   (MINLPLib-named .sol + .meta.json for improved/unverified/failed points)
    """
    run_dir = Path(run_dir)
    results_path = run_dir / "results.jsonl"
    if not results_path.is_file():
        raise RuntimeError(f"{run_dir}: missing results.jsonl")

    records = _read_results_jsonl(results_path)
    # Deduplicate by (name, arm), keeping the last record as bench.py report does.
    latest = {}
    for r in records:
        latest[(r["name"], r["arm"])] = r
    items = sorted(latest.items())

    tar_path = run_dir / "solutions.tar.gz"
    has_work_sols = bool(_find_work_sols(run_dir))
    has_tar = tar_path.is_file()
    any_objective = any(fnum(r.get("objective")) is not None for r in latest.values())
    if not has_work_sols and not has_tar:
        if any_objective or not (run_dir / "work").is_dir():
            raise RuntimeError(
                f"{run_dir}: no solution source found (neither work/*.sol nor solutions.tar.gz)"
            )

    run_meta = json.loads((run_dir / "run.json").read_text()) if (run_dir / "run.json").is_file() else {}
    set_name = run_meta.get("set")
    generated = set_name in GENERATED_SETS
    data_dir = Path(data_dir)
    if generated and data_dir == DATA:
        data_dir = run_dir / set_name
    nl_dir = Path(nl_dir) if nl_dir else data_dir / "nl"
    col_dir = Path(col_dir) if col_dir else _ensure_col_dir(data_dir, data_dir / "col")
    if generated:
        manifest = data_dir / "manifest.csv"
        if not manifest.is_file() or sha256_file(manifest) != run_meta.get(f"{set_name}_manifest_sha256"):
            raise RuntimeError(f"{run_dir}: missing or mismatched {set_name} data. Use bench.py check to prepare it.")
        with manifest.open() as f:
            pins = {r["name"]: r for r in csv.DictReader(f)}
        # The standalone command also accepts explicit model and column directories.
        for name in {name for name, arm in latest}:
            for folder, ext in ((nl_dir, "nl"), (col_dir, "col")):
                path = folder / f"{name}.{ext}"
                if name not in pins or not path.is_file() or sha256_file(path) != pins[name][ext + "_sha256"]:
                    raise RuntimeError(f"{path}: input differs from the {set_name} manifest")
    checker = build_checker(checker, scip_deps=scip_deps, bin_dir=bin_dir)
    # A point on a generated model cannot establish a MINLPLib improvement.
    ref = {} if generated else _load_reference(data_dir)

    unpacked_ctx = None
    unpacked_dir = None
    if has_tar:
        unpacked_ctx = tempfile.TemporaryDirectory()
        unpacked_dir = Path(unpacked_ctx.name)
        with tarfile.open(tar_path, "r:gz") as tf:
            for member in tf.getmembers():
                if member.isfile() and "/" not in member.name and member.name.endswith(".sol"):
                    src = tf.extractfile(member)
                    if src is not None:
                        (unpacked_dir / member.name).write_bytes(src.read())

    try:
        def job(item):
            (name, arm), rec = item
            rep_obj = fnum(rec.get("objective"))
            sol_export_error = rec.get("sol_export_error")
            sol_path = None
            try:
                if rep_obj is None:
                    res = {
                        "status": "no_incumbent",
                        "tier": "no_incumbent",
                        "tier_vector": None,
                        "raw_tier": None,
                        "polished_tier": None,
                        "polish_admissible": False,
                        "flags": _empty_flags(),
                        "reason": f"sol_export_error: {sol_export_error}" if sol_export_error else None,
                    }
                else:
                    nl_path = nl_dir / f"{name}.nl"
                    sol_path = _locate_sol(run_dir, name, arm, unpacked_dir)
                    if not nl_path.is_file():
                        res = {
                            "status": "error",
                            "tier": "check_error",
                            "tier_vector": None,
                            "raw_tier": None,
                            "polished_tier": None,
                            "polish_admissible": False,
                            "flags": _empty_flags(),
                            "reason": f"missing .nl file: {nl_path}",
                        }
                    else:
                        res = check_one(
                            nl_path, sol_path, reported_obj=rep_obj,
                            checker=checker, scip_deps=scip_deps,
                            timeout=timeout, memory_mb=memory_mb,
                            sol_export_error=sol_export_error,
                            reported_status=rec.get("status"),
                        )
            except Exception as exc:
                res = {
                    "status": "error",
                    "tier": "check_error",
                    "tier_vector": None,
                    "raw_tier": None,
                    "polished_tier": None,
                    "polish_admissible": False,
                    "flags": _empty_flags(),
                    "reason": f"checker exception: {exc!r}",
                }
            entry = {
                "name": name,
                "arm": arm,
                "reported_status": rec.get("status"),
                "reported_objective": rep_obj,
                **res,
            }
            if sol_path is not None and sol_path.is_file():
                entry["sol_file"] = f"{name}.{arm}.sol"
            return entry

        results = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, int(workers))) as pool:
            for entry in pool.map(job, items):
                results.append(entry)

        # Write primal_check.jsonl atomically.
        out_jsonl = run_dir / "primal_check.jsonl"
        tmp_jsonl = run_dir / f"primal_check.jsonl.tmp.{os.getpid()}"
        tmp_jsonl.write_text("".join(json.dumps(r) + "\n" for r in results))
        os.replace(tmp_jsonl, out_jsonl)

        if pack_solutions and has_work_sols:
            pack_run_solutions(run_dir)

        # Build notable_solutions in a temporary directory and swap atomically.
        notable_dir = run_dir / "notable_solutions"
        tmp_notable = run_dir / f"notable_solutions.tmp.{os.getpid()}"
        shutil.rmtree(tmp_notable, ignore_errors=True)
        exported = 0
        try:
            for entry in results:
                name, arm = entry["name"], entry["arm"]
                rec = latest[(name, arm)]
                inst_ref = ref.get(name, {})
                tier = entry["tier"]
                sol_path = _locate_sol(run_dir, name, arm, unpacked_dir)
                if sol_path is None or entry.get("status") != "ok":
                    continue
                use_polish = entry.get("tier_vector") == "polished"
                chosen_ev = (entry.get("polished") if use_polish else entry.get("raw")) or {}
                chosen_obj = chosen_ev.get("obj_eval") if not chosen_ev.get("obj_error") else None

                reasons = []
                if tier in PASS_TIERS and _improves_reference(chosen_obj, inst_ref):
                    reasons.append("improves_primalbound")
                if (inst_ref and tier in PASS_TIERS and rec.get("status") == "optimal"
                        and fnum(inst_ref.get("primalbound")) is None):
                    reasons.append("unverified_optimal")
                if tier in ("fail", "marginal"):
                    reasons.append(f"primal_{tier}")
                if not reasons:
                    continue

                nl_path = nl_dir / f"{name}.nl"
                col_path = col_dir / f"{name}.col"
                tmp_notable.mkdir(parents=True, exist_ok=True)
                meta = {
                    "instance": name,
                    "arm": arm,
                    "solver": run_meta.get("solver"),
                    "sha": ((run_meta.get("arms") or {}).get(arm) or {}).get("sha"),
                    "reasons": reasons,
                    "tier": tier,
                    "tier_vector": entry.get("tier_vector"),
                    "raw_tier": entry.get("raw_tier"),
                    "polished_tier": entry.get("polished_tier"),
                    "polish_admissible": entry.get("polish_admissible"),
                    "flags": entry.get("flags"),
                    "reported_objective": entry.get("reported_objective"),
                    "chosen_obj_eval": chosen_obj,
                    "ref_primal": fnum(inst_ref.get("primalbound")),
                    "ref_dual": fnum(inst_ref.get("dualbound")),
                    "raw": entry.get("raw"),
                    "polished": entry.get("polished"),
                    "nl_sha256": sha256_file(nl_path),
                    "sol_sha256": sha256_file(sol_path),
                }
                if col_path.is_file():
                    out_sol = tmp_notable / f"{name}.{arm}.sol"
                    try:
                        export_minlplib_sol(
                            nl_path, sol_path, col_path, out_sol,
                            use_polished=use_polish, checker=checker, scip_deps=scip_deps,
                            timeout=timeout, memory_mb=memory_mb,
                        )
                        meta["minlplib_sol"] = out_sol.name
                        meta["minlplib_sol_polished"] = use_polish
                        exported += 1
                    except Exception as exc:
                        meta["minlplib_export_error"] = repr(exc)
                else:
                    shutil.copy(sol_path, tmp_notable / f"{name}.{arm}.ampl.sol")
                    meta["ampl_sol"] = f"{name}.{arm}.ampl.sol"
                    exported += 1
                (tmp_notable / f"{name}.{arm}.meta.json").write_text(json.dumps(meta, indent=2) + "\n")

            backup_notable = None
            try:
                if notable_dir.exists():
                    backup_notable = run_dir / f"notable_solutions.old.{os.getpid()}"
                    shutil.rmtree(backup_notable, ignore_errors=True)
                    notable_dir.rename(backup_notable)
                if tmp_notable.is_dir():
                    tmp_notable.rename(notable_dir)
                if backup_notable is not None and backup_notable.exists():
                    shutil.rmtree(backup_notable, ignore_errors=True)
            except Exception:
                if backup_notable is not None and backup_notable.exists() and not notable_dir.exists():
                    backup_notable.rename(notable_dir)
                raise
        except Exception:
            shutil.rmtree(tmp_notable, ignore_errors=True)
            raise

        counts = {t: sum(1 for r in results if r["tier"] == t) for t in ALL_TIERS}
        return {"checked": len(results), "counts": counts, "exported_notable": exported}
    finally:
        if unpacked_ctx is not None:
            unpacked_ctx.cleanup()


def load_primal_checks(run_dir):
    """Return {(instance, arm): record} from RUN_DIR/primal_check.jsonl, or {} if absent."""
    path = Path(run_dir) / "primal_check.jsonl"
    if not path.is_file():
        return {}
    out = {}
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        r = json.loads(line)
        out[(r["name"], r["arm"])] = r
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    b = sub.add_parser("build", help="Compile tools/nl_check.c against ampl-asl")
    b.add_argument("--out", help="Explicit output path (default: content-addressed under --bin-dir)")
    b.add_argument("--bin-dir", default=str(DEFAULT_BIN_DIR))
    b.add_argument("--scip-deps", default=str(SCIP_DEPS))
    b.add_argument("--force", action="store_true")

    c = sub.add_parser("check", help="Check one .nl + .sol/.f64 pair")
    c.add_argument("nl")
    c.add_argument("sol")
    c.add_argument("--reported-obj", type=float)
    c.add_argument("--status", help="Optional solver status (e.g. optimal, time_limit)")
    c.add_argument("--f64", action="store_true")
    c.add_argument("--col", help="Optional .col file for MINLPLib export")
    c.add_argument("--export-minlplib", help="Write MINLPLib-named .sol to this path")
    c.add_argument("--raw", action="store_true", help="Force exporting the raw vector with --export-minlplib")
    c.add_argument("--checker")
    c.add_argument("--bin-dir", default=str(DEFAULT_BIN_DIR))
    c.add_argument("--scip-deps", default=str(SCIP_DEPS))
    c.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    c.add_argument("--memory-mb", type=int, default=DEFAULT_MEMORY_MB)

    r = sub.add_parser("run", help="Check all saved solutions of a benchmark run directory")
    r.add_argument("run_dir")
    r.add_argument("--nl-dir")
    r.add_argument("--col-dir")
    r.add_argument("--data-dir", default=str(DATA))
    r.add_argument("--workers", type=int, default=4)
    r.add_argument("--checker")
    r.add_argument("--bin-dir", default=str(DEFAULT_BIN_DIR))
    r.add_argument("--scip-deps", default=str(SCIP_DEPS))
    r.add_argument("--timeout", type=float, default=DEFAULT_TIMEOUT)
    r.add_argument("--memory-mb", type=int, default=DEFAULT_MEMORY_MB)
    r.add_argument("--no-pack", action="store_true")

    a = ap.parse_args()
    try:
        if a.cmd == "build":
            built = build_checker(a.out, scip_deps=a.scip_deps, bin_dir=a.bin_dir, force=a.force)
            print(built)
        elif a.cmd == "check":
            checker = build_checker(a.checker, scip_deps=a.scip_deps, bin_dir=a.bin_dir)
            res = check_one(
                a.nl, a.sol, reported_obj=a.reported_obj, raw_f64=a.f64,
                checker=checker, scip_deps=a.scip_deps, timeout=a.timeout, memory_mb=a.memory_mb,
                reported_status=a.status,
            )
            if a.export_minlplib:
                if not a.col:
                    sys.exit("--export-minlplib requires --col")
                use_polished = False if a.raw else (res.get("tier_vector") == "polished")
                export_minlplib_sol(
                    a.nl, a.sol, a.col, a.export_minlplib,
                    use_polished=use_polished, raw_f64=a.f64, checker=checker,
                    scip_deps=a.scip_deps, timeout=a.timeout, memory_mb=a.memory_mb,
                )
            print(json.dumps(res, indent=2))
        elif a.cmd == "run":
            summary = check_run(
                a.run_dir, nl_dir=a.nl_dir, col_dir=a.col_dir, data_dir=a.data_dir,
                workers=a.workers, checker=a.checker, bin_dir=a.bin_dir,
                scip_deps=a.scip_deps, timeout=a.timeout, memory_mb=a.memory_mb,
                pack_solutions=not a.no_pack,
            )
            print(json.dumps(summary, indent=2))
    except RuntimeError as exc:
        sys.exit(str(exc))


if __name__ == "__main__":
    main()
