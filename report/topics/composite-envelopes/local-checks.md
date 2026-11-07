# Composite bounds: code re-check validation

The revision fixes tolerance-expanded remainder bounds, removes every SCIP child
and carrier activity registration, meters radial component walks, and retains
scalar root-cache hits after the lookup allowance. Both features remain default
off and class C. Exact candidate options are:

- SCIP: `nlhdlr/composite/enabled=TRUE`.
- Discopt: `DISCOPT_COMPOSITE_ENVELOPES=1`.

The marker/plugin name is `composite`. Both producers' real lines parse with
`bench.parse_features` from the primary checkout and end after `seconds=<float>`.
The affected sets remain 333 SCIP and 305 discopt entries. Capture grammars are
unchanged; the native-activity and affordable-split requirements restrict action.

## Correctness and identity

SCIP's standalone tests pass, including the new remainder reproducer. The original
checker accepts `x=1, z=1.0000009, y=1267.8794412` for
`0.001*x*exp(-x)+1000*z-1000-0.000001*y == 0`; the new output bound preserves it.
Remainders use private outward evaluation on tolerance-expanded inputs, not native
activities as an inclusion proof. Unsupported syntax gives the whole line. The
native row allowance is still added before output-coefficient division.

The handler requests no new activity maintenance. A fallback child must already
have native activity users, or be a variable or value, otherwise publication
refuses. The committed MINLPLib `ex6_1_4` fixture tests applicable-but-nonacting
node/LP identity at a fixed 100-node limit with heuristics off. The full solves below
also agree exactly on objective, bound, nodes and LP iterations for `ex6_1_4`,
`ex8_5_3`, `sssd25-08` and `hs62`.

Before a first actual publication, SCIP permits only 250000 shared work units;
action unlocks a total of 2500000 without resetting spent work. Each group retains
its first enclosing certificate across sibling subtrees; a bootstrap proof can
upgrade once on its original box after unlocking.
A cheap probe must beat a finite maintained native group interval before receiving
the full refinement allowance. Three unproductive root callbacks stop new covers;
valid cached covers remain reusable while the shared work allowance remains. This limits work without changing the
inclusion argument. The side/infinity audit still finds no row-side equality
inference, and the native interval-sentinel regressions pass.

Discopt's **35 feature tests pass**, including cached scalar ranges after 4096
lookups, shared/deep recognition, accepted endpoints, partial covers, recapture,
and charged many-component walks. A complete first parent and both children must
fit before retaining a radial source model. For the panel's one-atom objective with
8001 affine-square components, radial certification refuses that unaffordable
initial split. The public 10-second solve spends about **0.305 feature seconds**
and processes three native nodes with a finite bound. The earlier panel run spent
the whole limit in the cover and produced zero nodes and no bound. The marker can
also include scalar work on this model. At a 60-second native limit, both the
switch-off and switch-on arms finish optimal with the same incumbent and three
nodes; the on arm spends under half a second in the feature.

## SCIP 60-second sample

Each solve uses one solver/numerical-library thread, the 5 GiB wrapper limit and an
85-second external timeout. Local concurrency is two for this sample. These are
shared-machine observations, not controlled timing comparisons.

| Model | Baseline → revised nodes | Baseline → revised LP iterations | Feature CPU (s) |
| --- | ---: | ---: | ---: |
| ex6_1_4 | 568 → 568 | 3037 → 3037 | 0.062 |
| ex8_5_3 | 68087 → 68087 | 93725 → 93725 | 0.048 |
| sssd25-08 | 41732 → 41732 | 471376 → 471376 | 0.000 |
| hs62 | 150742 → 150742 | 71439 → 71439 | 0.047 |
| arki0016 | 1 → 1 | 117590 → 122721 | 0.333 |
| nvs09 | 37 → 45 | 492 → 577 | 0.735 |
| kriging_peaks-full050 | 3661 → 2984 | 633266 → 539133 | 0.565 |
| kriging_peaks-full500 | 1 → 3 | 185447 → 456958 | 1.047 |

The full500 root bound stays near `-50.52`, versus baseline `-1649.92`.
`nvs09` still has visible initial certification overhead; retaining the first
certificate removes sibling replacement work, not that initial cost.

## Discopt budget comparison at 60 seconds

The old column uses the reviewed 8000-atom policy on the same local environment.
The revised policy uses a structural reference allowance for a 1024-leaf cover,
with an 8000-atom floor, a universal 160000-atom short ceiling and component-work ceilings.
The initial pass remains 8000 atoms and 32000 component visits. Further bounded
passes start after native root processing. The method and metadata state the full
rule, including the supplied time limit and long tier, before benchmarking.

| Model | Old → revised status | Old → revised proved bound | Old → revised feature (s) | Revised wall (s) |
| --- | --- | ---: | ---: | ---: |
| kriging_peaks-red020 | feasible → feasible | 0.3689757 → 0.3723394 | 2.50 → 3.45 | 61.07 |
| kriging_peaks-red030 | feasible → optimal | -2.897294 → -1.586665 | 2.15 → 4.41 | 7.58 |
| kriging_peaks-red050 | feasible → optimal | -4.635906 → -1.156691 | 2.22 → 19.08 | 24.51 |
| kriging_peaks-red100 | feasible → optimal | -31.029 → -2.637706 | 2.22 → 26.34 | 35.45 |
| kriging_peaks-red200 | feasible → feasible | -178.242 → -7.005688 | 2.23 → 39.42 | 62.07 |
| pricing050 | feasible → feasible | -1058.108 → -1061.268 | 1.34 → 1.22 | 60.36 |

The larger allowance restores the red030, red050 and red100 short-profile solves.
It spends more feature time on red200 too, while producing a much stronger bound
and retaining an incumbent and native processing. This is an explicit cost/strength
trade-off. Red020 remains feasible, with a stronger bound. The paired baseline-off
results, incumbents, work counters and source identifiers are in
[the detailed record](local-checks.json).

The separate 600-second checks retain the long-tier benefit:

- kriging_peaks-red200: optimal, 129.0 s wall, incumbent -3.890199, bound -3.890472.
- kriging_peaks-red500: optimal, 360.1 s wall, incumbent -4.927979, bound -4.928452.

## Full suite and repository checks

The final discopt switch-on suite has **18922 passes and three failures**.
All failures are the saved unavailable-cyipopt tests. An earlier run had the wrong
working directory and inherited benchmark-only marker/concurrency settings; its
22 failures and two fixture errors included the three saved cyipopt failures and
additional setup failures. The complete suite was rerun from the worktree with
those overrides removed. No worker crash recurred.
The cause of the earlier HiGHS crash remains uncertain; this run does not establish
an upstream baseline bug.

Minlp-bench passes **296 tests and 60 subtests**. `tools/check_repo.py`, `make report`
and the standalone method build pass. The earlier whole-A sweeps remain historical
evidence for the previous panel heads, with 15 baseline-matched failures/resource
limits. This revision reruns the requested reproducers, identity checks, focused
60-second samples and full switch-on suite; it does not claim a new whole-A sweep.
Raw results remain in the topic scratch folder. No decision benchmark is queued.
The branches stop for the short verification panel.
