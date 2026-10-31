# IM03: continuous concave-resource projections

Decision: **bounded honest deferral for both solvers; ready_for_code=false**.
The useful output is a self-contained proof and exact offline checker for safe
coordinate/subset interval hulls on one resource equality and an identical
normalized concave square-root budget with heterogeneous caps. No official
source qualified in this bounded screen. The packet does not release code.

This is existing inventory family IM03, within the unchanged 45-family roadmap.
IM04 curvature-ratio allocation, JC07 quadratic-star support, integer C11,
arbitrary powers, moment/tangent portfolios and general nonlinear certificate
frameworks are outside this task. There is no PR, dispatch, measurement,
merge, default, baseline or tag change.

## Reading and source reach

Read the minlp-notes AGENTS instructions and the current report and tools
READMEs. The complete original chapter 30 (1,640 lines) was read, including the
nearby R15 and moment developments to establish separation. Relevant chapter
20 passages cover transfer/attainment, common-cap vertices, projections and the
historical G01 evidence. The exact U01 source is r243
`theory/extended-concentration-theory.md`. Static kernel inspection includes
`concave_extensions1076.py`, `concave_shifted1079.py`, their retained test
bodies, and `concave_resource1073.py` (exact-rational radical dependency).
Those original files were never imported or executed. Consolidated producer
and adapter scope was checked: ROOT_METHODS lists structural, count-assignment,
energy, network and resource-band; source admission at lines 392–394 of the
captured file refuses nonzero nonlinear constraint bodies. The finite scan
cannot establish an absent hidden bridge.

`source-map.json` binds captured source bytes to original paths, immutable Git
objects for frozen solver files, and SHA256 values. Existing solver checkouts
were used exclusively for immutable `git show`, `ls-tree` and `rev-parse`
reads. No HEAD assumption, build, write, branch switch or shell checkout was
made. The inspected frozen commits are:

- Discopt: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- SCIP: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`.
- Harness: `255831890a6a446257916e8f9e2df039976a9456` is the user-specified
  frozen reference; no harness or solver experiment ran.

The screen preceded algorithm development. It selects exact stored affine
and square-root rows and requires resource coefficients proportional to the
squares of the positive cost coefficients. It does not use model names to
recognize structure. The selected complete original grammar is continuous
zero-lower finite-box variables, one full-support resource equality, one
full-support square-root upper budget and an affine objective. It binds
objective sense/offset even though projection uses neither. Extra parsed
ordinary rows permit only containing-domain restrictions; the current
conservative parser refuses unsupported expressions across the complete
model rather than silently deleting them.

`evidence/source-screen-r1.json` retains all 1,609 directory entries, exact
limited search bounds, per-file outcomes and hashes of files read. The exact
bounds are 262,144 bytes per file; 2–64 variables; at most 128 rows; one
objective; text NL only; no discrete headers or defined expressions;
20,000 expression nodes and depth 100. The lexical prefilter recognizes
`o39` or one of three written half constants; it deliberately misses equivalent
syntax. A half constant unrelated to a root can trigger it. This is a
conservative exposure diagnostic, not a completeness detector. The outcomes
are 291 byte-cap skips, 1,154 lexical refusals, 24 non-ASCII refusals, 93
dimension/objective refusals, 22 discrete-header refusals, six unsupported
opcode refusals and 19 complete parses refused by the direct grammar.

The 19 full parses retain original NL bytes and canonical exact dyadic ASTs
in `sources/official/`, including every row, domain, sense and objective
constant. The two failure categories there are eight outside-grammar powers
and 11 nonconstant multipliers/divisors. These are rejection observations,
not infeasibility claims. None is admitted as a complete IM03 source, and none
provides original optimum, activation or performance evidence. Remaining
files, alternative normalizations, implicit expressions, subblocks and
containing-domain structures are unknown. The next reach diagnostic is a
separately authorized bounded inspection of these 19 parses for directly
owned resource/budget subblocks, preserving all original rows and mappings;
no new broad detector or model-name exception is justified now.

## Result and authority

`report-theory.tex` is the self-contained mathematical result. It proves the
heterogeneous capped-simplex minimum by prefix majorization and a finite
piecewise-linear concavity argument, exact group projection by disjoint
attainment, a cell partition and a safe bounded endpoint certificate. It
also derives exact square-root normalization and guarded two-radical
comparisons, gives the exact integer-square-root enclosure contract and
covers shifted-cost failures, containing-domain authority, sense/offset,
conditional cutoff ownership and outward coefficient delivery.

Only interval hulls are delivered. The four-variable example retains feasible
subset sums 0, 1 and 2 with forbidden neighborhoods in between; an affine cut
cannot delete the holes while keeping all three points. The two-variable
heterogeneous-cap example has exact singleton projection but the bounded
checker deliberately returns the weaker certified hull [0,1/256]. The
counterexample to shifting gives costs 2+sqrt(2) versus 1+sqrt(5). Exact
normalization fails after heterogeneous shifts; that observation is retained,
not bypassed. A lower-only omitted-row bound needs no full original attainer.
Original feasibility and optimum still require every original row/domain and
objective check. Empty **containing** pair proves source infeasibility only
if a complete source implication has first been authenticated; no such
original inference is made here.

No approximate minimum prunes. Endpoint lower bounds must strictly exceed
the budget. Equality or overlapping radical enclosures retain the interval.
Input domains, precision and subdivision caps refuse invalid work. A native
port must additionally cap exact input bit size and elapsed arithmetic work;
this checker is an offline fixture, not that production owner. Conditional
cutoff bounds remain in the current search/sublevel owner and never become
declared global source bounds.

## Native baseline and cost owners

These are frozen-source observations, not runtime baseline observations.
`source-cost-gates.json` records separate closed gates and concrete owners.

For Discopt, `_root_presolve.py:142` implements
`tighten_root_bounds_with_fbbt`, calls the Rust FBBT binding, maps block bounds
to flat tree bounds and handles conservative infeasibility. Rust `fbbt.rs`
contains the forward/backward interval owner. `presolve_pipeline.py:319`
provides the generic model-bound bridge and at lines 387–391 rejects globally
propagating optimality-derived boxes. Its Rust orchestrator owns sweeps and
budgets. The captured Python `_relax/obbt.py:1071` implements min/max LP probes
on the relaxation, normalized objective cutoff/offset and safe bound checks.
The captured Rust `obbt.rs` alone is not the whole native OBBT route. The
spatial propagator shows existing zero-LP per-node interval propagation;
its source comments about old experiments are historical, not fresh evidence.

For SCIP, `cons_nonlinear.c:97–99` gives frequency one, before-LP propagation;
`reversePropQueue` is at 2523. Variable delivery calls `SCIPtightenVarLb/Ub`
at 2137/2151. `prop_obbt.c:80–128` supplies after-LP timing, frequency zero,
filtering and iteration limits. Its min/max LP probes and nonlinear
propagation already compete with this proposed hull deduction. Defaults
alone do not prove that any particular official row reaches the owner.
A subset aggregate requires a qualified row consumer; only existing scalar
bound APIs have been identified here. No hole/disjunction consumer is admitted.

A matching pair might let a projection avoid LP probes or branches by coupling
the resource equality to the concave budget. It might also add no bound at all:
for many symmetric pairs every coordinate endpoint is feasible, so the hull is
unchanged. FBBT/OBBT can reproduce or improve the proposed hull. Sorting,
source traversal, canonical rebuilding, conversion, directed arithmetic and
bound publication all cost time. No native cost was measured, and the offline
checker intentionally recomputes sorted fills. Arithmetic counts, rows and LP
gaps do not establish speed. Both source and cost gates remain closed.

## Improvement dispositions

| Improvement considered | Disposition and reason |
| --- | --- |
| Identical costs with heterogeneous caps | Retain exact theorem and offline checks; no official native witness yet. |
| Cellwise certified exclusion with interval hull export | Retain; gives safe bounds without owning disjunctions. May lose all useful holes. |
| Prefix caching and binary-search demand queries | Defer implementation until a live consequential source and cost owner qualify; avoids speculative data structures. |
| More precision on equality cases | Retain unknown on overlap; bounded work is mandatory and no approximate infeasibility is allowed. |
| Arbitrary heterogeneous shifts | Reject transfer of greedy rule; explicit lower-cost competing allocation defeats it. |
| Common-cap whole-vertex shifted relaxation | Explain safe lower-only cancellation; not part of selected port. Original upper attainment and caps remain separate. |
| Fractional-knapsack normalization from a different row | Explain lower-only rule; never replace the original equality projection by its relaxed minimizer. |
| Single affine cut for holes | Reject; would remove feasible middle values or require unqualified disjunction ownership. |
| Broad automatic detector | Defer; old cold-call overhead and source failures remain adverse. |
| Integer common lattice and IM04/R15/moment portfolio | Out of this continuous IM03 task. |

## Adverse evidence and investigative failures

Historical reports are preserved, not rerun. Original chapter 20 reports 96
cold detector calls, 88 strict original acceptances, eight SCIP tolerance
failures in both arms, SCIP solve-window ratio 8.9745 (0.084238 to 0.755990 s)
and Discopt ratio 1.01838 (7.520330 to 7.658563 s). These are unqualified
historical windows, not current baseline controls or speed advice. Chapter 30
and the original U01 note report 2,099 square-root checks and 553 shifted checks,
not proof of a current full original-row bridge. Its adjacent moment history
retains held-out cases 5 and 15 with support objective 10/9 above the supplied
assignment, cases 8 and 9 repairing only at theta=0, 64 certificates/eight
unresolved/four declines in 76 cases, fixed-screen six positive-slack
exclusions versus 12 for stronger comparators, and seven exact-R15 wins in
the fused warm comparison. They are not IM03 implementation measurements.

Earlier independent MCG-R1-01 identified shifted-domain/attainment and
multi-cell exclusion scope errors; the captured revised chapter explicitly
repairs the displayed mathematics, while its historical independent R2
acceptance was still pending. MCG-R1-02 required retaining adverse outcomes.
This packet rederives its own narrower result; it does not upgrade old code
or historical reviews.

One attempted immutable read of `python/discopt/solve.py` failed because that
path does not exist at the frozen commit; the failed capture is retained in
`source-map.json`. The actual file is `python/discopt/solver.py`. A static
kernel docstring's `theory1072.md` reference was absent in its research
directory; the authoritative U01 source above was available and read.
Initial overly broad text/path listings and some combined chapter output
were truncated; subsequent bounded chapter reads filled those gaps. Truncated
listings were not treated as coverage or proof. All per-file scanner refusals
and every constructed limitation remain in evidence. No solver result failed
because no solver was run.

## Targeted validation and publication boundary

Only this topic's offline scripts and local TeX preview were run, as required
by the minlp-notes AGENTS instructions. No project-wide verifier or CI status
was inspected. Fresh executions must write new output files; do not rerun
captures/checkers in place over sealed evidence. The targeted scripts are:

- `checks/projection_check.py OUTPUT`: 546 independent bound-vertex comparisons,
  5,049 sign-guard comparisons, 992 grid-point observations, multiple holes,
  a coordinate tightening, pair infeasibility, singleton and four refusals.
- `checks/source_check.py OUTPUT`: one explicitly synthetic complete grammar,
  dyadic rather than decimal parsing, positive JSON qualification roundtrip,
  shifted/wrong-exponent/wrong-resource/
  hidden-record/defined-expression refusals, and validation of all 19
  immutable official full parses. It reads, but never rewrites, captures.
- `checks/source_screen.py OUTPUT`: the bounded offline official scan, not
  a production detector or solver feature. Native runs: zero.
- `checks/packet_check.py OUTPUT`: payload identities, required closed gates,
  unchanged captured ROOT context and the expected source/evidence contracts.

`standalone.tex` builds the packet chapter independently; its PDF/text readback
is only a targeted author check, not ROOT's actual report build/readback.
The payload manifest binds the final authored content, exact fixtures,
source snapshots and evidence. Two fresh independent whole-packet reviews
must bind the identical final manifest. `readiness.json` records review and
seal results; mathematical acceptance is separate from production release.

ROOT's supplied current publication binding remains PR
https://github.com/sergey-gusev94/minlp-bench/pull/1 at
`a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548`, 957-page PDF SHA256
`7303f9a43f6efee8e130db421271c9aefe3efdb1786effccf43389091caa6e51`.
The actual JC07/BT04 gate SHA256 is
`150e11025295f50b9a27a859ee39d4fa9f7384e25a00f6e9bcff8efe8940660f`;
its captured bytes match. The supplied prior whole-review manifest is
`6782b78df99994eb63873cffedcf50d84d15c9c4796e7105b7f68d37acf97bb6`;
current descriptor pin is
`5a432553fa2d10b4de137ae51c60d0a2b77d698efa13177bca9f74186da39a47`.
Those are context, not an IM03 release. Counts remain 22/43/13 ON/30 OFF,
no R2 admission; both JC07/BT04 production gates remain closed.
ROOT must actually integrate/build/read back/review this report before any
separate explicit implementation release. Shared report and solver files
were not edited.

## Final independent review corrections

The two fresh whole-packet reviewers both requested two bounded corrections
on the initial manifest `1fbbc95df62ee752ba57504c0f5a1164dc12cbe54cfe684e4375d61dbde8001e`.
IM03-A-01 / IM03-B-02 add explicit `0<p<1`, positive coefficients and
nonnegative variables to the general-power normalization aside. It remains
an explanatory lower-only statement, outside the implemented grammar.
IM03-B-01 / IM03-A-02 fix the positive offline qualification's objective
serialization: sorted `(kind,index,value)` records replace tuple dictionary
keys. A fresh positive JSON serialization/roundtrip check verifies exact
dyadic coefficients, objective sense/offset and caps. The original all-negative
official scan is unchanged. Reviewer B's failure reproduction, reviewer A's
reproduction, both initial change requests and all original payload preimages
remain in `reviews/`. Reviewer B's independent temporary-script variable
error is also preserved and corrected in its own directory. Neither failure
is hidden or attributed to a solver. The final PDF is rebuilt into a fresh
build directory; the final seal requires both reviewers to bind the identical
corrected complete-packet manifest.

Final metadata correction IM03-B-03 (also independently observed by reviewer A):
the corrected scope paragraph pushed the final two sentences onto page five.
`evidence/author-validation-r2.json` incorrectly recorded four pages and is
retained byte-identical as superseded adverse history. The authoritative final
receipt is `evidence/author-validation-r3.json`: `pdfinfo` and the original
build log both report **five pages**; the final fifth page was separately
rasterized and visually read, including the complete ROOT gate. The final
PDF, proof and mathematical checker did not change for this correction.
`packet_check.py` now verifies the latest receipt against actual PDF page
metadata so a stale page-count receipt cannot pass that check again.
