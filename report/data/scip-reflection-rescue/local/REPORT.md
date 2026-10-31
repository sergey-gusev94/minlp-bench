# Native SCIP reflection rescue: local implementation record

Candidate `881467871d671a92c080dd09b3836329cf4a0a43` on
`feat/reflection-rescue` starts from frozen baseline
`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Enable it with the exact
decision option `presolving/reflectionrescue/enabled=TRUE`. Its default is
false. The source worktree is clean.

The implementation and two independent whole-code/mathematics reviews are
complete locally. Publication, a pull request, the protocol decision run and
the performance decision remain with the campaign coordinator. No push,
server run, PR, merge, tag movement or default change was performed here.

## Purpose and exact result

This is a separate bounded source and memory contract from small-window Boolean
optimization. It recognizes a full Boolean polynomial whose natural reach
exceeds 16, verifies its complete XOR-reflection group, selects an exact
zero-coordinate section, and solves that section by window dynamic programming
when its actual reach is at most 24. It reconstructs an attaining original
point before publishing a carrier bound. An interrupted calculation supplies
neither a partial bound nor an infeasibility claim.

The complete derivation is in the committed `doc/reflectionrescue.md`, also
copied to `theory.md`. The coefficient of character
`chi_S(x)=(-1)^(sum_(i in S)x_i)` is
`(-1)^|S| sum_(M containing S) c_M/2^|M|`. Degree at most four makes sixteen
times every coefficient integral. The exact translation stabilizer is the
GF(2) nullspace of every nonzero character support. A full-rank coordinate
projection of that group gives exactly one zero-pivot representative in each
orbit. The complete section minimum therefore equals the original minimum.

Every monomial is charged at its largest coordinate. Window states retain
all previous coordinates needed by an unfinished term. Two predecessor
states cover the forgotten bit; a new zero bit adds zero and a new one bit
adds an exactly evaluated stage polynomial. Packed predecessor bits recover
the whole original point. Re-evaluating the unchanged original polynomial
must reproduce the complete minimum.

## Source and publication contract

The native source has 25–36 full binary coordinates, declared binary or
integer with exact zero/one bounds; one free continuous carrier with the sole
unit objective coefficient; and one static nonlinear ranged row with a unit
linear carrier coefficient. Degree is at most four. Stored binary64 data must
be bounded exact integers. The complete original and transformed polynomial,
row sides, variable identities, types, domains and objective data must agree.

The adapter refuses extra fixed/aggregated/multiaggregated/negated owners,
cliques, implications, VLB/VUB data and original/global/local holes. It
requires closed standard constraint-handler and event-handler inventories,
and refuses unknown rowless semantics, active pricing/Benders, reoptimization
and active counting. Every handler's complete and checked constraint arrays
must contain exactly the captured current row for its owner and no other row,
including retained inactive rows outside SCIP's global problem array. The
current row must be active and enabled; both original and current rows must
remain checked, enforced, global, static and unmodified.

All operands are audited before cancellation, zero multiplication or zero
powers. Only verified Boolean coordinates use idempotence; the continuous
carrier is never folded as a Boolean square. Source extraction memoizes DAGs,
charges copied terms and refuses unsupported operations or resource limits.

For oriented carrier direction `d` and row coefficient `a`, both signs unit,
select the lower row side when `d*a>0`, otherwise the upper side. Then
`d*z >= d*a*(side-p(x))`. The complete minimum gives the exact attaining
carrier `z=d*minimum`; offsets stay with SCIP. The attaining point must lie in
the current carrier box and pass both original and current native checks.
Source capture repeats after search, after those checks, and after incumbent
submission before the carrier bound is tightened. No Boolean variable is
fixed. A cancellation after point submission can retain the already checked
incumbent; it cannot leave a partial or stale carrier bound.

## Resource limits

- Absolute coefficient mass is strictly below `2^30`. Zeta sums and compatible
  DP transitions consequently fit signed int32; scaled character arithmetic
  fits int64. Parsed literals have magnitude below `2^40`, with checked source
  arithmetic below `2^50`.
- At most 20,000 polynomial terms, 3,000,000 charged extraction operations per
  reader, depth 128, fanout 20,000 and 400,000 cached polynomial terms.
- Complete reflection dimension 1–3, at most 8,192 pivot proposals and
  150 million charged proposal operations.
- At most two billion charged DP operations. With `S=2^r` suffix states and
  `T` forgetting stages, conservative array payload is
  `13*S + T*ceil(S/8)` bytes, limited to 160 MiB. This reserves three int32
  tables, byte-choice scratch and all packed traceback bits. Native code
  does not need the reserved byte-choice scratch. This is not an RSS bound.
- SCIP stop checks and an eight-second optional steady-clock ceiling cover
  capture, proof and publication. A cooperative check does not preempt an
  already running bounded transform block.

## Committed tests and build

`build.sh` configures the same dependency family as the frozen baseline and
builds SCIP plus both focused Criterion targets. The final library/binary
reports GitHash `881467871d`. The final source is clean and
`git diff --check` passes.

```
bash /home/sgusev/work/minlp-campaign/reflection-rescue/scip/build.sh
ctest --test-dir /home/sgusev/work/minlp-campaign/reflection-rescue/scip/build \
  -R '^unittest-presol-reflectionrescue(_core)?$' --output-on-failure
```

Both final CTest targets pass (`ctest-881-final.log`). They contain five
native test functions covering 18 model variants and three core test
functions. The core tests exhaustively enumerate 144 small signed objectives
with quadratic and quartic characters, verify original attaining points,
exercise a three-dimensional reflection group, and check memory, work, degree,
mass, group and stop refusals. A wide original 25-cycle verifies full traceback
after sectioning. Native tests cover disabled behavior, exact activation,
carrier signs/senses/ranges/offsets, hidden stores/current authority, custom
semantics, unchecked or unenforced original rows, hidden zero-factor domains
and cancelled continuous squares.

The author separately ran the producer and full native fixture under UBSan
against the baseline Debug library. The retained-unadded-row fixture exposed a
test teardown assertion: an unadded nonlinear row still held events after
presolving. The final test-only commit adds that redundant row to the problem
*after all refusal assertions*, allowing ordinary teardown to release its
events. The corrected Debug/UBSan fixture passes all five functions and
18 model variants (`cleanup-add.log`). Failed teardown probes remain archived;
they are not passing runs. Production/core/documentation blobs did not change
in this final fixture-only commit.

## Independent reviews

Both reviewers read the complete implementation and mathematics independently
and approve exact final SHA `881467871d671a92c080dd09b3836329cf4a0a43` for
code review only. Their receipts do not approve a server run or publication.

- `review-gpt-6.1-sol.md`: the required GPT gpt-6.1-sol reviewer independently
  compared 121 core cases and 22 native cases under UBSan. Its native cases
  include a separate retained-unadded-owner challenge. It reran both canonical
  CTests on the matching final build.
- `review-independent.md`: the other whole-code/mathematics reviewer
  independently checked 210 source models and 53,064 original assignments
  under UBSan, plus four forced resource/stop refusals, and compared all
  16 disabled-run records.

The initial candidate omitted complete nonlinear-handler ownership checks.
Review found and fixed that source-admission gap in `4b778bf6`. Earlier
approvals of the initial source are superseded. The final `88146787` change is
only fixture cleanup; both reviewers explicitly bind its unchanged production
blobs without describing earlier oracle runs as new executions.

## Local exact-option activation and disabled comparison

Run `python local_checks.py` with the recorded dependency environment. It
saves every settings file, command, solver log and activated point.
`local-results.json` binds final881; `point_replay.py` independently parses the
original NL expressions and exactly evaluates every original row and objective
at each returned binary point.

| Instance | Exact original objective and final bound | Nodes | Reduced reach |
| --- | ---: | ---: | ---: |
| constructed `reflection-cycle-25` | -25 | 0 | 2 |
| `autocorr_bern30-23` | -30460 | 0 | 21 |
| `autocorr_bern35-26` | -55288 | 0 | 24 |

All three use the exact planned option. They activate the feature, finish
optimally, and pass exact original-expression point replay. The 35-variable
case uses pivots 16 and 17 and forecasts 119,537,664 dense payload bytes.
These are local correctness/activation checks, not benchmark speed results or
independent exhaustive optimality oracles for the large instances.

The constructed objective is
`sum_(i=0..23) s_i*s_(i+1) - s_24*s_0`, with `s_i=2*x_i-1`.
Every term is at least -1; alternating spins attain all 25 lower values, so
the exact optimum is -25. Its natural reach is 25 before the pivot section.

For `reflection-cycle-25`, `nvs03`, `nvs06` and `autocorr_bern20-03`, two
baseline and two candidate-disabled runs each use `lp/threads=1`,
`parallel/maxnthreads=1`, one node and nonbinding 3600 seconds. All 16 records
agree on status, objective, bound, nodes and every parsed LP iteration
category, with no feature activation. Environment thread settings are saved
in `local_checks.py`. No local elapsed time is used to claim an improvement.
The archived baseline executable logs `NoGitInfo`; its configured source
archive matches all 2,916 tracked blobs of the frozen baseline exactly.
`baseline-provenance.json` records this check and the executable hash.

## Prospective affected declaration and protocol status

The affected class is defined by the source contract and complete affordable
reflection-section guards above, before inspecting decision-run outcomes.
`census.json` records 1,609 original NL headers, a conservative 26-file header
gate, all 26 full native captures, zero reader errors, and six structural
admissions. The header gate uses 25–37 NL columns and at most one NL row,
allowing for the NL reader's generated objective carrier. Twenty parsed
sources decline: eight ordinary small windows, two without an affordable
section, six without a free unit carrier, two with unsupported binary domains
and two exceeding degree four.

The declared affected instances in `affected.txt` are:

```
autocorr_bern25-19
autocorr_bern25-25
autocorr_bern30-23
autocorr_bern35-18
autocorr_bern35-26
sporttournament08
```

The census checks source, exact coefficients/mass, full group, pivot proposals,
reduced reach and array storage. It suppresses dense DP with a zero work cap;
the normal two-billion-work forecast fits this fixed dimension/reach scope.
It performs no ordinary presolve, optimization, elapsed-time admission or
outcome-based selection. Runtime interruption or a changed current carrier
box may still cause a declared instance to fall back during an actual solve.

The next protocol step, reserved to the coordinator, is one full 60-second
decision run against the frozen baseline, default workers/options except the
exact feature switch, without `fresh_base`. Its `instances.csv` must support
both full and declared-subset views. No decision run, performance outcome or
PR exists in this packet. Historical results are motivation only. The final
report must retain the protocol limitations: the corpus has been seen, each
arm is measured once, reused baseline timings are from an earlier run, and
feature interactions are not measured here.
