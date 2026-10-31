# Narrow verification and review inventory

2026-10-27. **LI0–LI5 and every supporting helper/example/cost: 0/2 full
independent mathematical/issue reviews.** No review vote is implied by
this checker, the accepted FP dependency or the source audit.

The read-only standard-library checker validates all pinned inputs,
imports the frozen CP full model and frozen FP nominal schema audit,
then rebuilds every ordinary plane for three native upper/q-box states.
It checks each state's 1,537 boxes and 5,705 rows at its zero section.
It also exactly replays a supplied old root and its half-scaled point
as a nonoptimal **synthetic geometric** feasibility regression: its
T=V/2 is not claimed original-valid (and is above the reviewed original
incumbent). It is not a proposed native lower cut. The actual
original-valid example T=Lcert+4 is already proved in frozen FP/OG;
this packet does not reacquire it. The universal statement comes
from the raw/template proof, not the finite cases. No new numeric LP
or exact endpoint optimization is performed.

Eight small boundary groups have explicit rational primal attaining
points and nonnegative raw-row dual combinations, checked coefficientwise
by endpoint(). These prove the claimed small endpoint values without a
solver or vertex search. Parameter/empty-set boundaries have direct
algebra in the proof, with branch regressions for zero values/T=0/T=U.

The code is read-only by default. From the repository root run:

```
python research-20261026-bound-tightening/directions/retained-coupled-lower-image/check_exact.py
```

To capture a new report explicitly (including from a frozen review copy):

```
python research-20261026-bound-tightening/directions/retained-coupled-lower-image/check_exact.py --repo /home/sgusev/repo/minlp-notes --output /tmp/li-checks.json
```

The explicit --repo option avoids assumptions about review-copy depth.
Without --output the report must exactly match checks.json. Imports
disable bytecode output. No files outside this author directory were
edited. The initial author capture and read-only replay are recorded
below; no CI or project-wide verification is used.

| Result | Complete fresh review coverage required | Current |
|---|---|---|
| LI0 | compactness/order/section/cut domains, empty cases | 0/2 |
| LI1 | both upward-closure inclusions, zero division, signed boundary | 0/2 |
| LI2 | exact/approximate cache sandwich, maximal cone, dual scope | 0/2 |
| LI3 | complete native identities, changed-upper templates, clipping | 0/2 |
| LI4 | 1,711/3,074 count, matched-state scope, all work/bit/output costs | 0/2 |
| LI5 | every endpoint primal/dual, cut/bound/row counterexample, parameters | 0/2 |

Publication priority, runtime effects and net LP savings are unestablished.
Old exact cache acquisition is paid, and no new support optima on the
retained model are acquired by this package.

## Author checks actually run

Both the explicit capture command with `--output` targeting this directory's
checks.json and the read-only command above passed on 2026-10-27. The
final read-only summary was:

```
{"boundary_groups": 9, "ordinary": 3074, "screened": 1711, "source_pins": 23, "status": "PASS"}
```

The source-hash scan read 2,358,122 pinned bytes. The nominal matrix has
58,072 sparse row coefficients (boxes/objective are separate). Three
rebuilt zero-section fixtures each passed all 5,705 rows/1,537 boxes.
The synthetic half-scaling fixture strictly decreases 180 non-q
coordinates. Its old/scaled point encodings, if materialized as the
specified compact JSON string arrays, require 126,958/126,986 bytes;
maximum coordinate numerator/denominator lengths are 1,247/1,248 bits
in both. These are representation costs, not a claim that this cache
operation requires emitting a full point or computing new support optima.
