"""Fresh standard-library source/data checks; never imports or runs Discopt.

This is a mathematical reader and static source audit, not a production-path
test or a native reproduction. It accepts only the one captured NL fixture.
"""
from pathlib import Path
from fractions import Fraction as F
import ast
import hashlib
import json
import math

ROOT = Path(__file__).resolve().parent
checks = []


def check(name, condition):
    if not condition:
        raise RuntimeError(name)
    checks.append(name)


def sha(data):
    return hashlib.sha256(data).hexdigest()


for rec in json.loads((ROOT / "source-bindings.json").read_text()):
    if rec.get("absent"):
        continue
    data = (ROOT / rec["local"]).read_bytes()
    check("source-sha:" + rec["label"] + ":" + rec["path"], sha(data) == rec["sha256"])
    check("source-git-blob:" + rec["label"] + ":" + rec["path"],
          hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest() == rec["git_blob"])
for name, rec in json.loads((ROOT / "initial-input-bindings.json").read_text()).items():
    data = (ROOT / name).read_bytes()
    check("antecedent-copy:" + name, len(data) == rec["bytes"] and sha(data) == rec["sha256"])

# Decode the complete tiny source independently of the historical checker.
raw = (ROOT / "inputs/fixture/st_miqp3.nl").read_bytes()
source = raw.decode().splitlines()
prior = json.loads((ROOT / "inputs/fixture/st_miqp3.json").read_text())
check("fixture-source-sha", sha(raw) == prior["source_binding"]["sha256"])
check("fixture-size", len(raw) == 566)
check("header-shape", source[1].split("#")[0].split() == ["2", "1", "1", "0", "0"])
check("header-discrete", source[6].split("#")[0].split() == ["0", "1", "0", "0", "1"])
check("header-no-common-expressions", source[9].split("#")[0].split() == ["0"] * 5)
check("bounded-source", source[10] == "b" and [source[11].split(), source[12].split()] == [["0", "0", "3"], ["0", "0", "1e15"]])
bounds = [(F(x.split()[1]), F(x.split()[2])) for x in source[11:13]]
check("finite-means-finite", bounds == [(F(0), F(3)), (F(0), F(10**15))])
check("row-and-objective-tags", source[13:18] == ["r", "1 0", "C0", "n0", "O0 0"])


def polyadd(a, b):
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v}


def polymul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            key = tuple(sorted(ka + kb))
            out[key] = out.get(key, F(0)) + va * vb
    return {k: v for k, v in out.items() if v}


def expr(i):
    line = source[i]
    if line.startswith("n"):
        return {(): F(line[1:])}, i + 1
    if line.startswith("v"):
        return {(int(line[1:]),): F(1)}, i + 1
    if line == "o2":
        a, j = expr(i + 1)
        b, j = expr(j)
        return polymul(a, b), j
    raise ValueError("unexpected fixture grammar: " + line)


objective, end = expr(18)
check("objective-prefix-complete", end == 23)
check("jacobian-gradient-tail", source[23:26] == ["k1", "1", "J0 2"] and source[28] == "G0 2" and len(source) == 31)
row = {(int(p.split()[0]),): F(p.split()[1]) for p in source[26:28]}
for pair in source[29:31]:
    j, value = pair.split()
    objective = polyadd(objective, {(int(j),): F(value)})
check("original-row-polynomial", row == {(0,): F(-4), (1,): F(1)})
check("original-objective-polynomial", objective == {(0, 0): F(6), (1,): F(-3)})
check("historical-map-agrees", prior["integer_indices"] == [0, 1] and prior["objective"]["degree"] == 2 and prior["all_rows_affine"])

Q = (F(12), F(0))
c = (F(0), F(-3))
d = F(0)
check("Q-half-convention", Q[0] / 2 == objective[(0, 0)] and c[1] == objective[(1,)] and d == 0)
check("Q-PSD-exact", all(q >= 0 for q in Q))
check("safe-projection", F(4) * bounds[0][1] == 12 and 12 < bounds[1][1])
check("no-origin-shift-needed", all(lo <= 0 <= hi for lo, hi in bounds))


def f(x):
    return sum(Q[j] * x[j] * x[j] / 2 + c[j] * x[j] for j in range(2)) + d


def a(x):
    return -4 * x[0] + x[1]


# These points check the exact structural/logical map; they are not QP solves.
map_points = [(F(i, 4), F(j, 4)) for i in range(13) for j in range(49)]
for x in map_points:
    s = 4 * x[0] - x[1]
    check("map-point:" + str(x), a(x) + s == 0 and (a(x) <= 0) == (s >= 0))
    check("objective-map:" + str(x), f(x) == 6 * x[0]**2 - 3 * x[1])
z = (F(1), F(4))
check("checked-primal-fixture", a(z) == 0 and f(z) == -6 and all(v.denominator == 1 for v in z))
# The valid box-only lower bound follows by nonnegativity of 6*x0^2 and
# -3*x1 >= -36 for 0<=x1<=12. It need not be a feasible-point value.
check("valid-independent-box-bound", F(-36) < f(z))
check("separate-primal-and-dual", f(z) - F(-36) == 30)
Px = (F(12), F(0))
g = tuple(Px[j] + c[j] for j in range(2))
delta = (F(-1), F(8))
t0 = sum(g[j] * delta[j] + Q[j] * delta[j]**2 / 2 for j in range(2))
mag = sum(abs(z[j]) * Q[j] * abs(z[j]) + abs(c[j]) * abs(z[j]) for j in range(2))
s0 = abs(g[0] * delta[0]) + Q[0] * delta[0]**2 / 2 + Q[0] * (abs(z[0]) + abs(delta[0])) * abs(delta[0]) + abs(g[1]) * (abs(delta[1]) + abs(z[1]))
check("box-minimum-exact", f(z) + t0 == -36 and t0 == -30)
check("roundoff-data-exact", mag == 24 and s0 == 78 and mag + s0 + abs(f(z)) == 108)
ell = -36.0 - math.ulp(1.0) * 108.0
check("weak-bound-binary64", ell == float.fromhex("-0x1.2000000000003p+5") and ell < -36)

# A transparent abstract trace, not execution/emulation of production code.
prior_incumbent = -6.0
raw_bound, point_value = ell, -6.0
check("conditional-tree-update-guard", raw_bound < prior_incumbent)
claimed_primal = raw_bound  # the documented raw_lower_bound assignment
empty_frontier_bound = claimed_primal
check("conditional-empty-frontier-gap", claimed_primal == empty_frontier_bound)
check("final-drift-opens-gap", point_value > claimed_primal and point_value - empty_frontier_bound > 29.9)
check("repaired-contract-requires-role-separation", raw_bound != point_value)

# Static assertions on actual captured code; parse syntax, never compile/exec.
baseline = (ROOT / "inputs/baseline/python/discopt/solver.py").read_text()
tree = ast.parse(baseline)
funcs = {node.name: node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
segments = {name: ast.get_source_segment(baseline, node) for name, node in funcs.items()}
for name in ("_convex_qp_node_lower_bound", "_linear_node_verified_empty"):
    node = funcs[name]
    check("no-deadline-parameter:" + name, not any(a.arg in {"time_limit", "deadline", "operation"} for a in node.args.args + node.args.kwonlyargs))
for name in ("_pounce_snap_incumbent", "_pounce_round_incumbent"):
    check("recovery-primal-tuple:" + name, "return rec[1], rec[2]" in segments[name])
check("bound-producer-role", 'return ("optimal", bound, x_r)' in segments["_pounce_recover_node_bound"])
check("clean-import-dual-role", "result_lbs[i] = lb_vals[i]" in segments["_solve_miqp_bb"])
check("nonclean-primal-in-dual-slot", "lbs[i] = float(obj_val)" in segments["_solve_miqp_bb"])
check("serial-positive-time-floor", "time_left = max(0.5, time_limit - (time.perf_counter() - t_start))" in segments["_pounce_qp_relaxation_nodes"])
check("round-rung-positive-time-floor", "share = max(0.5, left / float(max(1, _ROUND_MAX_TRIES - attempt)))" in segments["_pounce_round_incumbent"])
check("postsolve-positive-time-floor", "time_limit=max(0.1, time_limit - (time.perf_counter() - t_start))" in segments["_solve_miqp_bb"])
rust = (ROOT / "inputs/baseline/crates/discopt-core/src/bnb/tree_manager.rs").read_text()
check("native-incumbent-raw-bound", "let value = result.raw_lower_bound;" in rust and "self.incumbent_value = value;" in rust)
check("tree-trust-is-finite-bound", "bound_trusted: r.lower_bound.is_finite() && r.lower_bound < SENTINEL_THRESHOLD" in rust)
check("point-integrality-does-not-use-python-feasible-flag-only", "|| is_integer_feasible(&result.solution, &self.integer_vars)" in rust)
check("native-bound-slot-floored", "node.local_lower_bound = effective_lb.max(node.local_lower_bound);" in rust)
check("exit-recomputes-point", "_obj_at_point = _objective_at_reported_point" in segments["_solve_miqp_bb"] and "_obj_drifted = _obj_at_point > float(obj_val)" in segments["_solve_miqp_bb"])
check("exit-checks-final-pair", "_withhold_stale_certificate(" in segments["_solve_miqp_bb"])
candidate = (ROOT / "inputs/candidate/python/discopt/solver.py").read_text()
cnodes = {node.name: node for node in ast.parse(candidate).body if isinstance(node, ast.FunctionDef)}
stub = ast.get_source_segment(candidate, cnodes["_solve_miqp_bb"])
check("candidate-driver-suspended", "suspend(" in stub and len(stub.splitlines()) < 40)

result = {
    "status": "PASS",
    "check_count": len(checks),
    "map_points": len(map_points),
    "production_execution": False,
    "source_only_conditional_trace": True,
    "weak_bound": {"mathematical": "-36", "binary64_margin_value": ell, "hex": ell.hex()},
    "independently_evaluated_point": {"x": ["1", "4"], "source_value": "-6"},
    "checks": checks,
}
print(json.dumps(result, indent=2))
