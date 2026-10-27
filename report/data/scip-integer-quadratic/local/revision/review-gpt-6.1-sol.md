# Independent whole-code and mathematics review: qualified native Q03

Reviewer: GPT gpt-6.1-sol, `/root/sol_counts_review`.
Date: 2026-10-27.
Verdict: **approve the exact final source for protocol qualification; no unresolved blocking finding or required source change.**

Commit: `e7656bcdfcac49d6eeed20e714bc23d7b609976e`.
Worktree: `/home/sgusev/worktrees/minlp-scip-integer-quadratic`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
The worktree is clean. I made no feature-source or committed-test edits.

SHA-256 bindings:

- `src/scip/presol_integerquadratic.cpp`:
  `cecaa9dbe076110c461967b3a9555ebbb11f29ae39ca8577dbf3d04d25faa4ec`.
- `tests/src/presol/integerquadratic.c`:
  `ecde8209480e66feadc5f317542f41664dcfd23b01c5f2165115c655f5a57970`.
- Extracted complete `minimize()` function:
  `cab289e651b08a99c2bb2c5185b7275c50ca278ebdde5b269134f6d7446d8afa`.
  I independently compared its bytes with measured `b67082bb`; they are equal.

I reviewed the complete 736-line producer, all 606 committed test lines,
public header, optional-Boost Make/CMake integration and default registration,
the full source/LDL/sphere/live/replay/publication path, current mathematics,
raw-witness interpretation and decision investigation. This is a fresh whole
review, not an approval inferred from the unchanged kernel or another review.
The qualification adds raw numerical witness replay and copied-instance scope
containment. This review establishes local code/mathematical readiness, not
ON/default status, a speed result, publication permission or permission to merge.

## Mathematical proof

Finite native binary64 coefficients are captured as their exact dyadic
rationals. The frexp conversion preserves subnormals and signs. Canonical
polynomials retain every supported operand, including zero-erased children;
unsupported functions and powers decline. Original finite box endpoints are
rounded inward to the exact permitted integers. All finite row sides are
retained, including both sides of ranged rows.

For either original objective sense, let s be its minimization sign. A unique
free continuous carrier occurs linearly in a one-sided row oriented as
`a*e+p(x)<=r`. The requirement `-s*c_e/a>0` is precisely the condition for
attained finite minimization in that carrier direction. Eliminating it gives
`q(x)=(-s*c_e/a)*(p(x)-r)+s*sum c_i*x_i+s*c_0`. Other carrier occurrences,
extra continuous coordinates and implied-integer carriers decline. Native
linear objective terms and the original objective offset are included.

The quadratic coefficient matrix puts diagonal monomials on the diagonal
and divides off-diagonal monomials equally between symmetric entries.
Exact LDL with strictly positive pivots proves positive definiteness.
Solving `A*z=-b/2` yields the rational center and continuous minimum m.
Completing the square gives

`q(x)=m+sum_k D_k*(x_k-z_k+sum_(i>k)L_ik*(x_i-z_i))^2`.

A feasible adjacent-cell seed is checked against every retained original row
before search. No seed means refusal, not original infeasibility. With a fixed
suffix, the accumulated nonnegative energy and next square bound every
completion. Reverse enumeration visits both integer rays monotonically away
from their conditional center, clipped to the finite source box. Once one
ray reaches energy at least the incumbent gap, more distant values on that
ray cannot strictly improve it. A decreasing incumbent preserves earlier
exclusions. Every completed leaf independently checks the energy identity,
objective and all potentially nonconvex row restrictions. A completed search
therefore excludes every strictly better integer point. Tied optima need not
be enumerated because strong dual reduction preserves one optimum.

The left/right selection, clipping, signed floor, zero-gap case and updated
incumbent cutoff are consistent with that proof. No convexity of the other
rows or feasibility of all seed corners is assumed. Work/node exhaustion
throws refusal; a partial winner or frontier has no fixing authority.

## Original and current model authority

The exact full witness includes the rational carrier reconstruction. Mapped
integer coordinates retain explicit integer/binary types; the carrier remains
continuous without implied integrality. Live boxes may narrow the original
boxes but cannot expand them, and the exact full witness must satisfy global
and local live bounds. Unsupported aggregation/negation states, domain holes,
cliques, implication lists and VLB/VUB stores decline. Unknown active or fixed
live coordinates decline, including bounded inactive extra owners represented
in SCIP's fixed/aggregated inventory. Active pricing, Benders and counting
semantics are refused.

Every live row must be active, enabled, enforced, checked, global,
nonmodifiable and nondeleted, with supported exact capture. The witness must
satisfy it exactly. Every finite original source inequality must also occur
identically among the current canonical inequalities. This establishes the
needed containment direction: extra/tightened live restrictions can be
accepted only when the original optimum remains feasible; deletion, weakening
and box expansion cannot silently reuse the original lower bound. Positive
scaling of the signed original objective on unfixed coordinates preserves
objective ordering; fixed terms and offsets are constants.

This review assumes static stock-handler semantics and supported root
presolving API lifecycles. Unknown row-free checkers are refused. I separately
audited the absence of an explicit full checked-handler-list closure loop:
at root presolving, public local/node addition promotes constraints into the
global inventory, and the checked-list invariants require active transformed
owners. I found no supported public-API counterexample and request no
speculative change. This is not a claim of support for arbitrary internally
injected handler arrays, stock-handler impersonation or callbacks mutating
source during fixing. The other reviewer independently reached the same
bounded ownership conclusion.

Only after all exact and numerical checks, with strong dual reductions allowed
and a final stop check, are the exactly representable integer coordinates
fixed. The carrier is left for ordinary SCIP. No rational objective is rounded
into a native global bound and no independent solution is published.

## Raw numerical witness qualification

The old zero-weight overflow observation is a numerical scope distinction,
not a refutation of the exact polynomial theorem. Its hidden child is finite
in exact real arithmetic and the old ON/OFF/control solves still end near the
correct optimum within native tolerance. The retained evidence does not
establish a wrong final optimum/status or a cause for benchmark losses.

The final replay visits original and current raw linear/nonlinear rows at the
same converted full point. It uses supported type/value/child getters and
explicit arithmetic, not expression-evaluation, constraint-handler checking
or solution callbacks. Every child is visited even under a zero coefficient,
product coefficient or power zero. Literals, coefficients, coordinates,
products, squares and partial sums must be finite with absolute value strictly
below SCIP_INVALID. This conservatively rejects invalid/range arithmetic.

Original/global/local bounds and raw row sides are checked through ordinary
scalar SCIP feasibility comparisons. Integer coordinates are exactly
representable; a rational carrier can be rounded for this additional check.
The exact rational proof and attainer remain separate. The code and current
mathematics correctly avoid claiming this explicit sequential replay is
bit-identical to every native expression handler's floating evaluation.
Original-only checks would be insufficient: the distinct live-only overflow
regression correctly exercises the second replay. The finite 2^300 control
continues to qualify.

## Copy provenance, integration and limits

After the switch read and before optional source work, a private copied-plugin
marker or public sub-SCIP depth greater than zero causes DIDNOTRUN. The copy
callback marks the newly included plugin, the marker survives free/retransform
cycles, and the free callback owns its allocation. The data allocation's
initial registration-error path is cleaned up. Public-depth and plugin-only
depth-zero regressions exercise the separate conditions.

This is deliberately not a universal detector for every auxiliary factory.
A factory which independently includes default plugins and copies parameters
can create a fresh depth-zero instance without copying this plugin. The
ordinary LP-row factory has an affine source, which independently fails the
positive-definite quadratic test before sphere search. No absence of all
registration/dispatch/refusal cost is inferred. The scope restriction is not
a demonstrated explanation or repair of the initial timing losses.

Caps are 1--10 integer coordinates, at most 11 total original variables,
24 original/current rows, boxes inside [-1e6,1e6], 78 polynomial terms, depth64,
4096-bit checked rational numerator/denominator values, 200,000 shared charged
proof/replay checkpoints and 16,384 sphere nodes. These are per attempt,
not a universal parent-solve budget. Source recursion and replay charge work
before recursive descent; shared subtrees cannot evade the work cap. Bounded
polynomial maps prevent symbolic allocation blowup. The counter counts
checkpoints, not every low-level machine instruction. Temporary arithmetic
is bounded by the bounded operands; no unbounded rational-growth path was
found. SCIP stop polling and the final stop check precede fixing.

Default off returns before provenance/source/proof work. Make/CMake and public
default-plugin registration consistently expose the feature. Optional Boost
availability has its own macro; unavailable builds retain a default-false
parameter whose explicit TRUE request fails and restores FALSE.

## Independent checks on the final source

1. Proper CMake executable: **29/29 committed Criterion tests passed**.
   These include original/live raw overflow, finite control, copy-marker
   persistence and public depth, plus retained source/native/callback guards.
2. Newly wrote `revision/reviewer_sol_oracle.cpp`, compiled with UBSan.
   **1,600 rational SPD models of dimensions1--5, 243,593 original box points**:
   **1,280 exact accepted optima and 320 safe refusals**. The independent
   objective is evaluated in factored sum-of-squares form, separate from the
   producer polynomial and LDL recurrence. Cases include nonuniform signed
   boxes, dyadic coefficients and nonconvex quadratic constraints.
   Every accepted point is integral, in its box, feasible and equals the
   independently enumerated original minimum.
3. That driver also passed **2,185 signed-floor checks**, seven binary64
   conversion boundaries including subnormal/minimum/maximum/one-ULP values,
   and the exact 4096/4097-bit refusal boundary. An initial fixture assertion
   was corrected for unsigned random-offset promotion in the external harness;
   it was not a producer failure.
4. Newly wrote `revision/reviewer_sol_replay.cpp`, compiled with UBSan.
   Sentinel equality, both signs, infinity/NaN and just-below-sentinel checks
   pass. Finite2^300 passes; overflow2^1200, children erased by SUM/PROD/power0,
   depth65 and shared work exhaustion all decline. No UBSan diagnostic was
   emitted by either driver. Instrumentation covers the included producer and
   probes, not the shared SCIP dependency.
5. Recompiled the unavailable-Boost stub from the exact final source: default
   FALSE, explicit TRUE returns SCIP_INVALIDCALL, and FALSE remains installed.
   The expected explanatory errors are not a test failure. This is an object/
   runtime stub check, not a claim of a newly completed whole no-Boost build.
6. Three fresh ordinary NL solves using exact
   `presolving/integerquadratic/enabled=TRUE`, single threads, node limit1 and
   nonbinding600-second limit all activate and finish at zero B&B nodes:
   **nvs18 -778.4, nvs23 -1125.2, nvs24 -1033.2**, with matching native primal/
   dual values. Reviewer logs are under `revision/reviewer-sol-*.log`.
7. Inspected **20 final recorded baseline/off observations** over five cases,
   two processes per build: status, objective, bound, nodes and all recorded
   LP categories agree within each case and none activate. Those repeated
   baseline/off processes are the author's evidence, not fresh processes
   claimed by this reviewer.

No new source finding requires an edit. Initial run40530506259 remains the
USED initial measurement of b670 and is not relabeled as a wrong-code run,
erased, or presented as measurement of this narrower successor. This local
review supplies no causal attribution of the borderline flips and no new
performance decision. Root retains publication, PR updates, any combined-scope
measurement, final ON/default judgment and merge authority.

## Final documentation check

I reviewed the complete chapter and final publication-contract wording against
this exact source and evidence. Documentation bindings:

- `chapter-draft.tex` SHA-256:
  `5ce39e525891dbc72fb6183f5224c173e42d5db3f5caa1c31c25ceeb80c94079`.
- `MATHEMATICS.md` SHA-256:
  `23b5a6d5826ddc220195f276c664564705bff0b4228275bbc47d995110017a50`.

The carrier orientation, LDL identity, strict-improvement search, live
containment, separate raw numerical replay and copy/factory limitation match
the producer. The final wording explicitly retains strong-dual permission,
static model and pinned stock-handler semantics. Its raw-overflow discussion
correctly reports a native witness-scope gap without claiming a false exact
polynomial theorem, wrong final optimum/status or a causal benchmark repair.

I independently checked all 15 affected-instance table rows against the
retained initial instances.csv, and recomputed the full/common/subset shifted
geometric means, 796/795 solved totals, 11 zero-node and nine positive-to-zero
subset counts, and the 1.001267 subset self-comparison ratio. The 12 unchanged
wrong/error records match in class/status/objective/bound/nodes. Retained raw
JSON confirms the three focused incumbent/node/bound/wall observations and
their stated differences. These checks use retained files, not new solver
runs, and do not establish their cause. The initial b670 run remains explicitly
USED, while e765 reviews and pending combined-scope repeat remain separate.
No remaining derivation or factual correction is required in this chapter.

This documentation append changes no source approval or source SHA. I did not
edit feature source, committed tests or the shared report, compile the chapter,
perform remote queries/actions, dispatch a run or make an ON/default decision.
The PR/workflow status is reviewed as retained author/coordinator evidence,
not represented as independently refreshed remote state.
