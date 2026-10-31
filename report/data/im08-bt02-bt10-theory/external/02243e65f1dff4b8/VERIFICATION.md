# Actual exact checks

Only this new direction and its own checks are written. No CP/CTR/FP/EC/OG
producer or frozen file is edited. There are zero numerical LP/nonlinear
solver calls, no numerical-library imports, no external access or install,
and no integration, CI or project-wide check.

Ran, from the repository:

```
python3 -S -B research-20261026-bound-tightening/directions/floor-after-envelope-rebuild/check_exact.py --output research-20261026-bound-tightening/checks/floor-after-envelope-rebuild/result.json
```

Exit0. Standard-library Fraction arithmetic checks the incumbent/original
attainer, every explicit LP projection/objective witness, all short
signed row certificates, every scaled-point row and all six exact LP
states. The analytic continuum proof of the original optimum is in
RESULTS, not inferred from testing its attainer.

An independent two-dimensional vertex enumeration substitutes the exact
equality w=y/2, intersects every pair of nonparallel boundary lines and
checks every reduced inequality before retaining a vertex. It finds
respectively 3,4,3,4,4,4 vertices for nominal, nominal-floor, bound-only,
bound-only-floor, rebuilt and rebuilt-floor. The complete exact vertices
and pair/parallel counts are saved in `result.json` and `verification.log`.
Their q extrema/objective minima match the independent row bounds and
attainers. Bound-only vertex sets equal their nominal counterparts.

The scaled point fails ONLY the new LL row by 1/48 and passes the new
flow lower bound. The zero origin at q2/3 fails three new requirements:
y lower box1/2, LL1/3 and UL1/6. The generic companion zero-section
statement is proved symbolically; sample endpoint/interior origin checks
are sanity checks, not its universal proof.

The producer's default is read-only and prints JSON. `--output PATH`
explicitly permits a new report. Final nested-path replay is

```
python3 -S -B FROZEN_PACKAGE/check_exact.py
```

Site packages are disabled. `packaging-check.json` records success,
unchanged original/copied artifact hashes and no new default files.
The checker builds its complete tiny model in memory and needs no
external model/data artifact. Reports are proof records, not runtime
inputs; no saved numerical objective or solver status is trusted.

The recorded internal elapsed time is an observation of this tiny
check through report assembly, not a whole-process duration, benchmark,
complexity proof or net savings claim. Every Fraction determinant,
division/gcd/comparison and requested coefficient/vertex/JSON bit is paid.
All FER0–FER4 units, including companion cases and cost/source scope,
require a fresh full A/B pair before promotion.
