# Independent whole-feature review: native SCIP binary aliases

Verdict: **APPROVE** exact clean commit
`a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a` for the separately authorized
protocol measurement. No correctness, mathematical, numerical, native-owner,
scope or local-qualification finding remains unresolved. This is not an ON,
merge or performance recommendation.

Reviewer: `/root/alias_revision_independent`, independent of the implementation
and theory authors and of the required GPT gpt-6.1-sol reviewer. I read
`PROTOCOL.md`, the original ready packet, the complete feature source and
baseline diff, every committed contract, the first-run investigation and
opportunity evidence, and the final revised theory/report packet. A separate
read-only mathematical audit within this review also found no blocker. Neither
reviewer edited solver source. I performed no server or remote action. Native
solves in this review were limited to six committed regression contracts.

## Exact artifact binding

The solver worktree was clean at the exact SHA above when qualification was
audited and again when this receipt was written. Frozen baseline:
`a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The switch remains
`presolving/binaryaliases/enabled=TRUE`, with default `FALSE`.

| Artifact | SHA256 |
| --- | --- |
| `src/scip/presol_binaryaliases.cpp` | `1c46c9b7cbe20a0df40a9d09f171bb240fe7224b6353f69af68c7ea64ea7056d` |
| `tests/src/presol/binaryaliases.c` | `974665672578d29b076153a12199dd56b30ddd7fd79c7c8fd93b22a577bc28a6` |
| `MATHEMATICS.md` | `8613e6afbfbf05776809357dd0ea955bef26315acce94de4763af4ec1ce041c8` |
| `chapter-draft.tex` | `4f73deb4e3572690d11b8dced7183d7be74f35d00d3a27792d49ce74b1f6f195` |
| `theory-handoff.json` | `569001a7b81808e828f09c09a3647277a245d9bd05cc519328d28541890af168` |
| `chapter-check.pdf` | `fe5565606e8d870f0569c9db78c83286b0102ec744a4452100e96a816d103ff2` |
| `qualification-summary.json` | `1306c0bf2c4eb4a25e2a693d26b6d73c3a92b3b7fa3d0efd5413443af85518a1` |
| `local-results.json` | `08af93291a6170534c2d966eff850dfc53595efe2197e3745a98453582231577` |
| `tests-final.log` | `208d0d3fb3baca5a3f4e39679377950f86b8a2e031a1566d07ad9da8f812789c` |

The source paths are in `/home/sgusev/worktrees/minlp-scip-aliases`; the other
artifacts are in this receipt's directory. Qualification and review receipts
are separate from the theory/report text, avoiding circular hash bindings.

## Complete mathematics and native authority

For an admitted current affine equality, the non-selector activity lies in
`[L,U]`, where `L=sum min(0,a_i)` and `U=sum max(0,a_i)`. Attaining either
endpoint forces every nonzero summand to its corresponding endpoint. Exact
alignment of the two selector targets with the two opposite endpoints thus
proves equality or complementarity at every feasible point. The magnitude
screen alone is insufficient; the implementation also requires exact target
and activity alignment. Combined coefficients and activities must have
singleton enclosing intervals. Zero coefficients provide no identity.

The new arity guard counts distinct nonzero coefficients after duplicate
combination and the singleton check. It does not count padded array entries
or canceled map entries. Requiring at least three participants only narrows
this sound theorem. Extra constraints and unrelated variables do not
invalidate a feasibility-implied endpoint identity.

The objective route correctly normalizes the live minimized objective using
the free carrier: for row `p(x)+a*w` and carrier cost `c_w`, the binary
objective is `(-c_w/a)*p(x)+sum c_i*x_i` up to a constant. Equality and the two
admitted one-sided orientations give the best carrier value for every binary
assignment. The transformed objective handles maximization, and direct binary
costs are included. Finite carrier bounds, implied integrality or another
feasibility restriction would invalidate this premise and are refused.

For `s_i=2*x_i-1`, the expansion
`4F=K+sum H_i*s_i+sum q_ij*s_i*s_j`, with
`H_i=2*a_i+sum_j q_ij`, is correct. A field satisfying
`abs(H_i)>sum_j abs(q_ij)` fixes its spin to `-sign(H_i)`. A bond satisfying
`abs(q_ij)>abs(H_i)+sum_(k!=j) abs(q_ik)` proves
`s_i=-sign(q_ij)*s_j`. Violating either identity permits a strictly improving
single-spin flip on the admitted cube. Ties prove neither strict conclusion.
The field and bond substitutions in the code are the exact reduced-spin
algebra; the eliminated mutual bond contributes only a constant.

Here an initial minimizer means a minimizer of the current captured objective
when this feature begins its internal analysis. Earlier native reductions may
already have removed some optima of the original NL source. The final drafts
state this distinction correctly.

The publication filter is jointly safe. Inductively, every initial minimizer
satisfies all preceding internal identities. Substituting them maps that
point to a reduced minimizer: a better reduced point would expand to a better
initial point. The next strict identity therefore holds at every initial
minimizer too. This proves the entire internal chain simultaneously, including
unpublished pendant identities. Publishing any subsequence retains all those
minimizers and cannot introduce a better point. Later identities remain valid
if an earlier lemma was not published or SCIP declined its aggregation.
Unpublished variables remain native variables and require no reconstruction
entry from this plugin.

I checked the complete owner contract, rather than treating one visible row
as proof of a cube. The objective route refuses native cliques, implications,
variable bounds, original/global/local holes, local/global box differences,
inactive variable owners, unknown rowless feasibility handlers and active
counting. Carrier metadata is checked too. I independently verified that
`SCIPgetNFixedVars` includes FIXED, AGGREGATED, MULTAGGR and NEGATED owners;
this closes the retained-original-bound case enforced by `fixedvar`. Explicit
binary/integer source types, a genuinely continuous free carrier, checked and
enforced live rows, and strong-dual permission are required. Pricing, active
Benders, exact mode, unavailable rounding control, disabled aggregation and
stopped entry have their respective refusals.

Current rows, sides, bounds and objective drive the proof. Original syntax is
an additional domain guard, never authority for a stronger obsolete row.
Original and current polynomial validation visits every child even below zero
multipliers or powers. Unsupported domains and handlers decline. Binary
capture does not collapse carrier powers or silently accept carrier products.
SCIP owns the accepted fixing/aggregation equations and reconstruction; the
plugin publishes no independent objective bound.

## Numerical and implementation scope

All coefficient extraction, normalization and replay operations used by the
proof have outward SCIP interval enclosures. Absolute lower bounds on the
dominating quantity exceed enclosing upper bounds on competitors. Removing
the chosen edge's exact upper-bound summand from an enclosing total by
outward subtraction still bounds the remaining competitors. Lost correlation
can suppress a proof but cannot certify a false strict inequality. Direct
factor-two operations are exact binary scaling in the admitted finite range;
invalid or excessive intervals decline. Recognition finishes before native
publication, so arithmetic or work refusal publishes no partial proof chain.

The final production delta from measured `ada5977` contains exactly the two
authorized restrictions and explanatory comments: effective endpoint arity
and omission of selected stored-degree-one bond proposals. All internal
active-state, field and edge substitutions, zero/uncertain entries, greedy
selection, interval arithmetic, work charges and caps remain unchanged. Field
fixings remain publishable. Stored adjacency size is used literally; it is
not certified nonzero degree, a zero-field test or a graph-core algorithm.
There is no family filter, coefficient cutoff, new order policy or copy/depth
restriction.

I also reviewed the header/C linkage, CMake and legacy Makefile registration,
default-plugin integration, copy/free callbacks and default-off early return.
The disabled callback returns before model inspection. The complete baseline
diff remains one coherent native feature. `git diff --check` passes.

## Distinct final checks

The matching final Release qualification records all **33 committed
contracts passing**, including the retained 112 exhaustive small quadratic
models and prior hidden-owner regressions. I inspected the final logs and
complete tests rather than duplicating the broad suite.

I independently compiled the exact frozen production C++ and committed C
tests with `-O0 -g -UNDEBUG -ffp-contract=off`, linking the existing full Debug
baseline SCIP library. I ran only these six changed contracts, each separately:

- `ordinary_pair_equality_is_left_to_linear_handler`
- `canceled_participant_does_not_make_pair_multiway`
- `pendant_bond_is_not_published`
- `interacting_bond_is_published`
- `unpublished_leaf_lemma_enables_later_published_bond`
- `unpublished_leaf_lemma_enables_later_field_fixing`

All six passed, each reporting one test, one pass, zero failures and zero
crashes. This checks legal native API stages and assertions beyond the
Release qualification. Exact commands, selected contracts, final source/test
hashes and Debug library/executable hashes are preserved in
`review-independent-debug-provenance.json`; build and execution logs are
`review-independent-debug-build.log` and
`review-independent-debug-tests.log`. The Debug library SHA256 is
`7980fa0391fcef272447d0681a8c8b44257ea517e035f0883eae589500067a86`.

The corrected unpublished-leaf fixture has `H=(6,-6,4,4)`, `K=18` and, after
the internal substitutions,
`4F=4+4*s2+4*s3+4*s2*s3`. Its three minimizers have objective zero and satisfy
both the omitted and published identities. The first draft's H3=0 fixture
allowed another legitimate reverse pendant step; the final test and both
proof documents correct it. This was a fixture/prose correction, not a
production correctness defect. The distinct leaf-to-field test verifies two
fixings remain published after an unpublished field-transfer lemma.

I independently audited all 16 saved raw OFF logs. Status, objective, bound,
nodes, LP call/iteration/zero-iteration-call columns and first-root-LP
iteration counts match across the two baseline and two feature-OFF solves
for each of four models. The time limit does not bind. The baseline archive
CLI reports `NoGitInfo`; I therefore compared 1,437 native source/build
configuration blobs in its source tree to frozen `a767087e`, with zero
differences. This read-only audit and artifact hashes are retained in
`review-independent-evidence.json`, SHA256
`3e27818c74a8a9a3bdc5aa5d230290802dd2b0bde13c37f268c57b2fe7d78c21`.

The exact candidate option activates native aggregation on the five saved
targets with counts 1,037/1,081/263/1,007/1,042. The two MIS and pooling
one-node scope controls record zero feature reductions. These are local
activation and scope observations, not completed performance or recovery
claims. The separate GPT gpt-6.1-sol review owns its distinct bounded
five-bit/all-minimizer check; I did not duplicate it or claim its execution.

## Theory/report and protocol assessment

The frozen final theory and chapter correctly describe the complete
mathematics, current-native authority, two structural restrictions,
unpublished-lemma induction, corrected regression and completed local
qualification. I checked their final hashes and the five-page successful
LaTeX build without warnings. They make no revised protocol-performance
claim and leave the default off and PR unmerged.

Measured `ada5977` and run `40574992593` remain **USED** initial evidence:
three clear gains, three new clear losses including two severe MIS slowdowns,
two borderline completion losses, and the adverse incumbent/bound outcomes
remain visible. The baseline control does not dismiss the three clear losses.
The unchanged 57-instance declaration remains the conservative affected
cohort, including newly skipped cases. No model is excluded because it lost.

The fixed-six recognition observations are correctly limited to captured
source-state counterfactuals. They are not missing server telemetry or proof
that later/copy reductions vanish, that every loss is repaired, or that gains
survive ordinary solving. Pendant analysis still runs internally, and the
pair guard can expose a later multiway row. The report preserves these limits
and the possibility of forfeiting useful reductions.

The external scope chapter supplements the retained first-measurement report
sections; it does not replace the full affected-instance tables or paired-limit
quality audit during later shared-report integration. A separately authorized
protocol repeat and its correctness/loss investigation remain necessary for a
new performance decision. This exact source and frozen local proof/report
packet are approved for that next stage.
