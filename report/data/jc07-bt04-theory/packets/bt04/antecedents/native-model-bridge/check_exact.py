#!/usr/bin/env python3
"""Targeted exact checks of explicit NB examples; no optimization routine."""

from fractions import Fraction as F
from itertools import product


checks = 0


def require(condition):
    global checks
    checks += 1
    assert condition, f"check {checks} failed"


def fiber(s, t, ls=F(0), us=F(1), lt=F(0), ut=F(1)):
    return (max(ls*t + lt*s - ls*lt, us*t + ut*s - us*ut),
            min(us*t + lt*s - us*lt, ls*t + ut*s - ls*ut))


names = ("A", "B", "E", "F")
x = dict(p=F(1, 2), A=F(3, 4), B=F(3, 4), E=F(1, 2), F=F(1, 2),
         bA=F(1, 4), bB=F(1, 4), h0=F(5, 4), h1=F(5, 4))
old = dict(zip(names, map(F, [F(1, 4), F(1, 2), 0, F(1, 2)])))
repaired = dict(zip(names, [F(1, 4), F(1, 2), F(1, 4), F(1, 4)]))


def pool_rows(z, w, exact=False):
    require(0 <= z["p"] <= 1)
    require(all(0 <= z[j] <= 1 for j in names))
    require(0 <= z["h0"] <= 4 and 0 <= z["h1"] <= 4)
    require(z["h0"] + z["h1"] == sum(z[j] for j in names))
    require(z["h0"] + z["h1"] <= 4)
    require(sum(w.values()) == z["h1"])
    if exact:
        require(all(w[j] == z["p"] * z[j] for j in names))


def terminal_rows(z, w):
    require(0 <= z["bA"] <= 1 and 0 <= z["bB"] <= 1)
    require(z["A"] + z["bA"] == 1)
    require(z["B"] + z["bB"] == 1)
    require(w["A"] <= F(1, 4))
    require(w["B"] + z["bB"] >= F(3, 4))
    require(z["h0"] + z["bA"] <= 4)
    require(z["h1"] + z["bB"] <= 4)


def relaxation(z, w, selected_boxes=None, cutoff=F(1)):
    pool_rows(z, w)
    terminal_rows(z, w)
    require(z["bA"] + z["bB"] <= cutoff)
    for j in names:
        lo, hi = (selected_boxes or {}).get(j, (F(0), F(1)))
        require(lo <= z[j] <= hi)
        a, b = fiber(z["p"], z[j], lt=lo, ut=hi)
        require(a <= w[j] <= b)


relaxation(x, old)
relaxation(x, repaired)
require(sum(repaired[j] - old[j] for j in names) == 0)
require(old["E"] != x["p"] * x["E"])
require(repaired["E"] == x["p"] * x["E"])
require(x["bA"] + x["bB"] == F(1, 2))
require(x["p"] * x["A"] > F(1, 4))
require(x["p"] * x["B"] < F(3, 4) - x["bB"])

# Nontrivial repaired witness remains feasible on asymmetric and singleton
# selected intervals; these are point checks, not a sampled proof of persistence.
intervals = [(F(0), F(1)), (F(1, 3), F(3, 4)),
             (F(1, 2), F(1)), (F(0), F(1, 2)), (F(1, 2), F(1, 2))]
for ie, iff in product(intervals, repeat=2):
    relaxation(x, repaired, {"E": ie, "F": iff}, cutoff=F(1, 2))

# Whole-pool support, checked separately from terminal specifications.
def pool_support(w):
    states = []
    for p in (F(0), F(1)):
        z = {"p": p}
        for j in names:
            z[j] = 2 * (x[j] - w[j]) if p == 0 else 2 * w[j]
        z["h1"] = p * sum(z[j] for j in names)
        z["h0"] = (1-p) * sum(z[j] for j in names)
        graph = {j: p*z[j] for j in names}
        pool_rows(z, graph, exact=True)
        states.append((z, graph))
    for key in ("p", "h0", "h1") + names:
        require(sum(z[key] for z, _ in states)/2 == x[key])
    for j in names:
        require(sum(graph[j] for _, graph in states)/2 == w[j])
    return states


pool_support(old)
support = pool_support(repaired)
require(all(z["E"] == x["E"] and z["F"] == x["F"] for z, _ in support))

# Full single-terminal hull supports, with explicit graph/specification checks.
terminal_supports = {
    "A": [(F(2, 3), (F(1, 4), F(1), F(1, 4), F(0))),
          (F(1, 3), (F(1), F(1, 4), F(1, 4), F(3, 4)))],
    "B": [(F(1, 3), (F(0), F(1, 4), F(0), F(3, 4))),
          (F(2, 3), (F(3, 4), F(1), F(3, 4), F(0)))],
}
for j, pts in terminal_supports.items():
    require(sum(weight for weight, _ in pts) == 1)
    for weight, (p, f, w, b) in pts:
        require(weight >= 0 and all(0 <= t <= 1 for t in (p, f, w, b)))
        require(w == p*f and f+b == 1)
        require(w <= F(1, 4) if j == "A" else w+b >= F(3, 4))
    target = (x["p"], x[j], repaired[j], x["b"+j])
    require(tuple(sum(weight*point[i] for weight, point in pts)
                  for i in range(4)) == target)


def physical(p, fa, fb, fe=F(1, 2), ff=F(1, 2)):
    z = dict(p=p, A=fa, B=fb, E=fe, F=ff, bA=1-fa, bB=1-fb)
    total = fa+fb+fe+ff
    z.update(h1=p*total, h0=(1-p)*total)
    w = {j: p*z[j] for j in names}
    pool_rows(z, w, exact=True)
    terminal_rows(z, w)
    require(z["bA"] + z["bB"] <= 1)
    return z


optimum = physical(F(1, 4), F(1), F(1, 3))
require(optimum["h1"] == F(7, 12) and optimum["h0"] == F(7, 4))
require(optimum["bA"] + optimum["bB"] == F(2, 3))
incumbent = physical(F(1, 2), F(1, 2), F(1, 2))
require(incumbent["bA"] + incumbent["bB"] == 1)

# Physical endpoint witnesses rule out any sound bound narrowing of the
# five named nonlinear inputs at cutoff one. This is stronger than checking
# one particular propagation algorithm.
endpoints = []
for fe, ff in product((F(0), F(1)), repeat=2):
    for p, fa, fb in ((F(0), F(1), F(1, 4)),
                      (F(1), F(1, 4), F(1)),
                      (F(1), F(0), F(1)),
                      (F(0), F(1), F(0))):
        endpoints.append(physical(p, fa, fb, fe, ff))
for key in ("p",) + names:
    require(min(z[key] for z in endpoints) == 0)
    require(max(z[key] for z in endpoints) == 1)

# Exact rational identity behind the original lower bound, including points
# close to singular endpoints. Endpoints themselves are handled without division.
samples = {F(i, 97) for i in range(1, 97)}
samples.update((F(1, 4), F(3, 4), F(1, 2**80), 1-F(1, 2**80)))
for p in sorted(samples):
    ba = max(F(0), 1-F(1, 4)/p)
    bb = max(F(0), (F(3, 4)-p)/(1-p))
    require(ba+bb >= F(2, 3))
    if F(1, 4) <= p <= F(3, 4):
        require(ba+bb-F(2, 3) == (4*p-1)*(3-4*p)/(12*p*(1-p)))
require(F(3, 4) >= F(2, 3))  # p=0,1 branches

# Zero and degenerate McCormick fibers, also for signed attribute ranges.
for p in (F(-3), F(0), F(2)):
    require(fiber(p, F(0), F(-3), F(2), F(0), F(1)) == (0, 0))
    require(fiber(p, F(2, 5), p, p) == (p*F(2, 5), p*F(2, 5)))
require(x["E"].denominator != 1)  # integer rounding cannot inherit this witness

# Direct native cut boundary, no flow solver: each pool needs 3/5 quality
# mass but the sole terminal accepts at most one. Individual edge bounds
# [0,1] pass; the combined cut deficit is 1/5.
masses = (F(3, 5), F(3, 5))
terminal_cap = F(1)
require(all(0 <= mass <= 1 for mass in masses))
require(sum(masses)-terminal_cap == F(1, 5))
require(sum(masses) > terminal_cap)

# Cyclic native graph: the explicit circulation is a feasible repair even
# though a forest-only recognizer would refuse the 2x2 pool-terminal cycle.
cyclic = {("P", "A"): F(1, 4), ("P", "B"): F(1, 4),
          ("Q", "A"): F(1, 4), ("Q", "B"): F(1, 4)}
for pool in ("P", "Q"):
    require(sum(v for (l, _), v in cyclic.items() if l == pool) == F(1, 2))
for terminal in ("A", "B"):
    require(sum(v for (_, j), v in cyclic.items() if j == terminal) == F(1, 2))
require(len(cyclic) == 4)  # four edges on four connected vertices form a cycle

# NB4(b) formula, with asymmetric concentration endpoints and both boundary
# branches. Build the averages from exact native supports first and recover
# those supports using the formula, without an optimizer or hull package.
for a, b, p in ((F(0), F(1), F(1, 2)),
                (F(1, 5), F(4, 5), F(1, 3)),
                (F(0), F(1), F(1, 2**80))):
    la, lb = (b-p)/(b-a), (p-a)/(b-a)
    fa = [F(1, 3), F(2, 3), F(1, 2)]
    fb = [F(3, 4), F(1, 4), F(1, 2)]
    flow = [la*u+lb*v for u, v in zip(fa, fb)]
    lift = [la*a*u+lb*b*v for u, v in zip(fa, fb)]
    recovered_a = [(b*f-w)/(b-p) for f, w in zip(flow, lift)]
    recovered_b = [(w-a*f)/(p-a) for f, w in zip(flow, lift)]
    require(recovered_a == fa and recovered_b == fb)
    require(la*a+lb*b == p and la+lb == 1)
    require(la*a*sum(fa)+lb*b*sum(fb) == sum(lift))
    require(la*(1-a)*sum(fa)+lb*(1-b)*sum(fb) == sum(flow)-sum(lift))
    require(lift[-1] == p*flow[-1])
    require(recovered_a[-1] == flow[-1] == recovered_b[-1])
for p in (F(1, 5), F(4, 5)):
    require(fiber(p, F(2, 3), F(1, 5), F(4, 5)) == (p*F(2, 3), p*F(2, 3)))

print(f"PASS: {checks} exact assertions; no optimization routine or external package")
print("LP certificate 1/2; original certificate/attainment 2/3; incumbent 1")
print("Checked repaired slice, whole-pool and terminal hull supports, physical faces,")
print("degenerate/signed fibers, cyclic circulation, cut deficit, and integer boundary.")
print("These finite author checks do not replace proofs or two independent reviews.")
