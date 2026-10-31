# HiGHS decision run 40526250898: author investigation

The completed run passes the harness correctness gate and gains two clear
completions, with no lost completion. Its one required slowdown, `nous1`, is
explained by a changed LP/search trajectory and additional fallback work. The
slowdown is retained as a material cost of the feature. This is the feature
author's investigation; the separate independent CSV review remains distinct.
No measured solver source, default, tag or baseline was changed, and no
additional server run was started.

## Exact scope and evidence

- PR: https://github.com/sergey-gusev94/discopt-dev/pull/5.
- Decision run: https://github.com/sergey-gusev94/minlp-bench/actions/runs/40526250898.
- Candidate: `1e36857ba96807ac8d025385532cb2fb89ee3278`, branch
  `feat/highs-node-lp-v2`, exact option `DISCOPT_NATIVE_LP=highs`.
- Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`; base results
  reused from self-comparison run `40441271447`.
- Inputs: full, 60 s, 48 workers, default remaining options, no fresh base.
- Declared affected subset: original metadata `int(nnlfunc)>0` intersected
  with full. All 1609 instances satisfy this prospective structural superset.
  Membership supplies no activation evidence.
- Source artifacts read:
  `/home/sgusev/work/minlp-campaign/downloads/40526250898/bench-40526250898/`
  (`instances.csv`, `summary.json`, `report.md`, `run.json`, and raw
  `results.jsonl`). Report copies are in the campaign report worktree under
  `report/data/discopt-highs-node-lp-v2/40526250898/`.
- Reproducible author-side data audit: `limit-analysis.py`,
  `limit-analysis.json`, and `limit-analysis.md` next to this note. It imports
  the unchanged harness classification/comparison functions and reproduces all
  3218 raw-record classes and all limit counts and raw gap means.

## Run results and borderline cases

| Quantity | Baseline | Candidate |
| --- | ---: | ---: |
| Solved | 604 | 606 |
| Unverified | 1 | 1 |
| Limit | 1004 | 1002 |
| Wrong | 0 | 0 |
| Error | 0 | 0 |
| Hard killed | 4 | 4 |

From the rounded CSV, the all-instance shifted geometric means are
23.2815226582 and 23.2772821970 s, ratio **0.999817861517**. For the 605
instances finished by both arms they are 4.26483527383 and 4.28056210784 s,
ratio **1.00368755954**. These are the protocol's CSV-based report numbers.
The artifact summary uses full-precision raw times and gives all-instance
23.2735158623 to 23.2693203596 s, ratio 0.999819730599; the small difference
is CSV rounding, not another measurement.

| Gained instance | Base status/time/nodes | Candidate status/time/nodes | Candidate objective/bound |
| --- | --- | --- | --- |
| ex1244 | time_limit / 60.41 s / 3154 | optimal / 18.79 s / 5093 | 82042.90521959156 / 82034.91729034299 |
| tln6 | time_limit / 60.42 s / 24213 | optimal / 22.36 s / 20676 | 15.299999999999827 / 15.299999999983527 |

Neither candidate completion is after 55 s. The baseline arms did not finish;
their time-limit times near 60 s do not make these gains borderline. There is
no candidate-lost completion, borderline or otherwise. Every instance in both
arms was reclassified against the frozen reference with the unchanged harness;
there is no new wrong result, missing-status error or unexplained class flip.

## Complete required slowdown investigation: nous1

Enumerating **all 1609 rows**, exactly one row satisfies both strict conditions
`candidate time > 2 * baseline time` and `candidate time - baseline time > 5`:

| Instance | Base time/nodes | Candidate time/nodes | Time ratio | Added time |
| --- | --- | --- | ---: | ---: |
| nous1 | 20.30 s / 11685 | 47.75 s / 21862 | 2.35221675 | 27.45 s |

For comparison, `kall_circlespolygons_c1p13` goes 10.38 to 20.50 s
(1.97495x), so it is a real near-twofold slowdown but does not meet the
protocol's strict greater-than-twofold threshold. `kan_peaks_h1_n2_g3`
(18.85 to 27.16 s) and `ex8_4_1` (30.31 to 40.53 s) also remain visible in
full data. None is a lost completion.

The `nous1` baseline self-comparison was 20.30 to 20.40 s, with identical
objective, bound and 11685 nodes. The decision slowdown is well outside that
side-by-side noise observation. The server raw records place the work inside
the solver: `solver_time` rises 19.9096921631 to 47.3788051740 s while
model loading stays 0.00350 to 0.00376 s. Server node count rises **87.1%**.
Wall time per reported node also rises about **25.7%**; that quotient includes
all solve overhead and is not a measured per-LP cost. The artifact contains
no route, LP counters, basis or node trace, so it cannot apportion the server
seconds between search and LP setup/fallback.

### Separate fixed-work local diagnosis

I ran the **same frozen optimized candidate build** with either
`DISCOPT_NATIVE_LP=simplex` or `DISCOPT_NATIVE_LP=highs` in separate processes.
Each used the public original `nous1.nl` model, `deterministic=True`,
`max_nodes=1000`, a nonbinding 300 s cap, one thread and
`DISCOPT_MILP_CONCURRENT_CROSS=0`. External, read-only hooks around the
existing native binding recorded input array hashes and node observations.
They did not edit solver sources or replace any mathematical operation.
Each engine was repeated in a second fresh process. Every input hash,
observed box/LP-array hash, status, objective, safe bound, basis-status hash
and pivot count reproduced exactly within each engine. These are local
mechanism checks and support no local timing claim.

The two engines receive **identical native input arrays**. At the root,
the numerical LP objectives agree to rounding:
`-0.7587309836663100` versus `-0.7587309836663102`. Their exported basis
status arrays differ already at that root. The first LP/box-array divergence
occurs at observed node **6**, whose parent is node 5 in both traces.
From then on they explore different boxes. This directly demonstrates that
the engine change alters search, rather than merely adding a fixed startup
cost to the same search.

| Fixed 1000-node diagnostic | Simplex | HiGHS |
| --- | ---: | ---: |
| Native spec columns / original columns | 104 / 50 | 104 / 50 |
| Final valid lower bound | 1.1961656391147901 | 1.1938239118603364 |
| Incumbent | absent | absent |
| Node LP solves, including fallback work | 1003 | 1165 |
| Actual HiGHS calls | 0 | 986 |
| HiGHS refused proposals / owning-simplex fallbacks | 0 | 179 |
| Reported main-node pivots (incomplete LP-work counter) | 19762 | 15496 |
| Spatial score picks | 792 | 823 |
| Convex forms / added cuts | 0 / 0 | 0 / 0 |
| Uncertified / undecided main nodes | 0 / 0 | 0 / 0 |

The HiGHS arm performs **162 more actual LP solves** on this equal main-node
budget: its 986 actual HiGHS calls plus 179 owning-simplex fallbacks total
1165 solves, versus 1003 in the simplex arm. These aggregates do not identify
how many refusals happened before versus after a HiGHS run. The different
searches can request different numbers of probe and other LP solves, so the
simplex arm's request count cannot be substituted for the HiGHS arm's.
The instrumentation also does not distinguish status, primal-audit and basis
reasons for refusals. Reported `n_node_pivots` omits refused HiGHS work and
integer/strong-branch probe work; its lower total must not be read as lower
complete LP effort. There are no convex cut forms in either trace, ruling
out newly activated separation as the cause in this check.

The supported explanation is therefore two-sided: differing LP outputs,
including points, bases and valid safe dual bounds, can change branch choices
and frontier ordering, while refused proposals can require both engines to
work on one relaxation. The local traces show changed bases, LP results and
search on `nous1`, plus documented fallback work. They do not isolate which
particular LP output caused the first branch difference. The server's increased
node count is consistent with an adverse search effect.
The server timing magnitude is retained as measured, not replaced by local
seconds or explained away as noise. The diagnostic does not claim that its
deterministic 1000-node tree is the exact ordinary-budget server tree.

Both server arms still satisfy their requested gap contract. The candidate
incumbent 1.5671719070571384 is about 0.0000999071 above the reference
1.567072; its bound is 1.5670719416543728. The candidate's final absolute
gap is 0.0000999654 and its relative gap is approximately
0.0000637871, below the default relative tolerance 0.0001. The baseline
returned the closer incumbent 1.567072000036497. The candidate therefore
trades a worse but permitted incumbent and substantially more search for
its completion; this is a real adverse instance and not a false answer.

### Diagnostic artifacts

- `decision_trace.py`: external observer wrapper and original-model runner.
- `decision-diagnostic-commands.txt`: exact reproduction commands.
- `decision-local/nous1.{simplex,highs}.1000.json` and corresponding
  `1000-repeat.json`: complete scalar and hash traces.
- `decision-local/nous1-trace-comparison.json`: first basis and LP/box
  divergences, common input hashes and final counters.
- `decision-local/nous1-repeat-summary.json`: exact same-engine repeat checks.
- Original native input arrays and the first four observed LP arrays are
  retained as compressed NPZ files. They are diagnostic original-data arrays,
  not additional decision observations.

## Separate local activation and answers on the gained instances

I also replayed the two gained original models through the public solver at
the exact candidate commit and exact option `DISCOPT_NATIVE_LP=highs`.
These local replays used ordinary timing policy, one thread,
`DISCOPT_MILP_CONCURRENT_CROSS=0`, `max_nodes=100000`, and a 120 s cap so
external observation could complete. They are activation/correct-answer
checks, not a new performance comparison or another server run.

- `ex1244`: the native route made **3607 actual HiGHS calls** with three
  fallbacks. It returned optimal with objective 82042.90521959156,
  bound 82034.91729034299, 5093 nodes and `gap_certified=True`.
  Those scalar results match the decision candidate. Its LP callbacks priced
  the original objective, and the final objective matches the reference
  82042.90522. The relative final gap is about 0.00009736, below 0.0001.
  It had no registered convex quadratic forms or newly added cuts.
- `tln6`: two local native-tree calls made **17332 actual HiGHS calls**
  in total, with 841 fallbacks. The public result was optimal, objective
  15.299999999999827, bound 15.299999999983527 and
  `gap_certified=True`, matching the reference 15.3 and the decision
  candidate's scalar values. The local total node count was 57517,
  different from the server's 20676 because ordinary outer budget/race
  scheduling and observation can change work. No same-tree or speed
  claim is made. The final native tree had no convex cut forms.

Detailed local records are `decision-local/{ex1244,tln6}.highs.json`;
`gained-activation-summary.json` gives the non-timing summary. Neither local
activation record establishes which server LPs used HiGHS: the server artifact
omits that telemetry. The source control and exact option, together with
local activation, support the intended mechanism without inventing server
counter output.

## Both arms unfinished: complete accounting and practical interpretation

There are 1002 paired limit results, 960 with a reference feasible value.
Incumbents are available on 553 baseline versus 556 candidate results.
Using the original objective sense and unchanged harness comparison tolerance:

| Value | Better | Worse | Same | Missing in both |
| --- | ---: | ---: | ---: | ---: |
| Incumbent | 10 | 6 | 542 | 444 |
| Bound | 97 | 40 | 600 | 265 |

The author audit enumerates **every one of the 16 changed incumbent rows and
137 changed bound rows**, with objective sense, both values, both node counts
and references, in `limit-analysis.md` and machine-readable JSON. All 153
changed values pass reference-direction checks: no bound excludes a known
feasible reference, and no incumbent beats a proven bound beyond tolerance.
A known feasible reference need not be optimal; reference distance is not a
signed optimality shortfall. The harness compares objective values, not the
full returned MINLP point, so this audit does not independently certify
original-model feasibility of every limit incumbent.

Notable improvements include the following measured server outcomes:

- `watertreatnd_flow` incumbent 360420.097126 to 350575.712492,
  towards feasible reference 348337.0417.
- `pooling_epa2` incumbent -4468.81481437 to -4557.95090444,
  towards feasible reference -4567.355812.
- `genpooling_meyer15` lower bound approximately zero to 658261.28845,
  still below feasible reference 943734.0436; reported nodes 17 to 140.
- `hvb11` lower bound zero to 38704.740623 and a newly found incumbent
  46961.9999522; reference feasible value 46962 and reported nodes 1 to 316.
- `graphpart_clique-70` lower bound about 1 to 907.99999459,
  still below feasible value 6348; reported nodes 23 to 435.

Adverse outcomes are retained, including:

- `cesam2cent` incumbent -163.656853737 to -62.4568514331. Its feasible
  reference is +0.5079604248 and no proven dual reference is listed, so
  neither negative incumbent is contradicted by a reference bound. Both
  distance-to-reference gaps are 1 under the documented opposite-sign rule.
- `kissing2` incumbent 155.587759120 to 157.220249934, both above its
  proven optimum/reference 100.
- `waterno2_03`, `waterno2_04`, `waterno2_06` lower bounds
  41.725343501 to 28.550289108, 19.013810253 to 11.569561240,
  and 9.158133143 to 2.312027221. These remain valid lower bounds,
  but are weaker relative to feasible references 115.0045167,
  145.4397918 and 282.8880374.
- Previously available incumbents are missing on `autocorr_bern30-30`
  and `rocket400`; neither changed row was hard killed in either arm.
  New incumbents occur on `faclay30h`, `hvb11`, `oil`,
  `pooling_sppa0pq`, and `sepasequ_complex`. No previously available
  limit bound is lost; six previously absent bounds become available.

Mean final gap changes 0.825029496256 to 0.818316501854, mean primal
reference distance 0.473780685656 to 0.470905240188, and mean dual
reference distance 0.705928792121 to 0.694296862341. These favorable
means do not erase the listed adverse rows.

LP engine changes can affect valid dual multipliers, their safe-bound
quality, primal LP points, branching decisions and how many relaxations fit
inside a solve; the separate `nous1` trace demonstrates this directly. The
artifact alone does **not** identify that causal path for each changed limit
row. Seven of the 16 changed incumbent rows and 21 of the 137 changed bound
rows even have equal reported node counts, so attributing every movement to
"more nodes" would be incorrect. Ordinary clock-limited outer phases also
remain part of the unchanged solver. For these rows the report should state
the observed paired value and reference relation, without assigning unobserved
server route, LP fallback or certificate causes. A full per-row causal claim
would require server output that is not in the artifact.

## Decision implications and limits

Under the fixed protocol rule, the positive net solved gain (+2 clear
completions), passing correctness gate, no lost completions, explained
`nous1` slowdown and all-instance ratio below 1.01 support the default
recommendation **on**. The aggregate time ratio is effectively neutral and
both-finished speed is slightly worse; this is a solved-count recommendation,
not a demonstrated library-wide speedup. The real `nous1` loss in speed and
40 adverse unfinished bounds remain reasons to avoid overstating the gain.
The code maintains the existing mathematical certificate owners, and two
independent whole-code reviews passed before the run. The two gained cases
and broad valid-bound improvements make retaining this isolated engine useful
in spite of that maintenance cost. The root decides after independent data
review; this author recommendation does not change the runtime default or
merge the PR.

This remains one exposed full-library development run with each arm measured
once. The base was reused from an earlier run; the baseline self-comparison
measures side-by-side variation, not between-run variation. Local diagnostic
elapsed times are not used as performance evidence. Feature interactions are
unmeasured. Candidate branch/default and baseline remain unchanged, and the
user's no-merge instruction is preserved.

## Investigation correction

Independent saved-evidence and native-counter review identified an unsupported
exact pre-run/post-run refusal split in the earlier author draft. The original
draft is preserved under `superseded/` by its SHA-256. This corrected note
retains the measured aggregates and removes that inferred split, distinguishes
observed LP/basis/trajectory changes from isolated basis causality, and states
the full limitation of the pivot counter. Source, reviews, measurements and
raw diagnostic records are unchanged; no solver or test was rerun. The review
is recorded in `../report-highs-investigation-review.md`.
