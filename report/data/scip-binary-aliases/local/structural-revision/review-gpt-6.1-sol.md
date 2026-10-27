# Independent whole-feature review: SCIP binary aliases, structural revision

Reviewer: GPT gpt-6.1-sol, `/root/alias_revision_sol`, 2026-10-27.
Verdict: **APPROVE for the authorized protocol decision run**, only at clean
source `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a` and the document hashes below.
No blocking finding remains. This is a fresh whole-feature review, not reuse
of the ada5977 approval. I did not author the production code, committed tests
or theory/report draft, and performed no remote or server action.

## Exact bindings

SHA256:

- `src/scip/presol_binaryaliases.cpp`: `1c46c9b7cbe20a0df40a9d09f171bb240fe7224b6353f69af68c7ea64ea7056d`
- `tests/src/presol/binaryaliases.c`: `974665672578d29b076153a12199dd56b30ddd7fd79c7c8fd93b22a577bc28a6`
- `structural-revision/MATHEMATICS.md`: `8613e6afbfbf05776809357dd0ea955bef26315acce94de4763af4ec1ce041c8`
- `structural-revision/chapter-draft.tex`: `4f73deb4e3572690d11b8dced7183d7be74f35d00d3a27792d49ce74b1f6f195`
- `structural-revision/qualification-summary.json`: `1306c0bf2c4eb4a25e2a693d26b6d73c3a92b3b7fa3d0efd5413443af85518a1`
- `structural-revision/local-results.json`: `08af93291a6170534c2d966eff850dfc53595efe2197e3745a98453582231577`
- `structural-revision/tests-final.log`: `208d0d3fb3baca5a3f4e39679377950f86b8a2e031a1566d07ad9da8f812789c`
- `affected.txt`: `df67b0f0f40eb08f6dfa363adf05953c6011c5013621908ecbead69a7264fb65`

I checked the clean worktree and exact production diff from ada5977. It contains
only the two authorized scope restrictions. The full feature diff from frozen
baseline a767087e, including CMake, legacy Makefile, exported C linkage and
default plugin registration, was reviewed.

## Mathematical and native contract review

For an admitted binary equality, the non-selector activity lies in its exact
box interval [L,U]. Attaining L or U forces every nonzero summand to its own
corresponding endpoint. Exact selector targets equal to L and U therefore
prove equality or complementarity at every feasible point. Magnitude balance
alone is insufficient. Coefficients are combined before counting distinct
nonzero participants, so duplicate cancellation and stored zeros cannot turn
an ordinary pair into a multiway row. Requiring three participants narrows a
valid theorem; it leaves ordinary pair handling with the native linear owner.

For the captured minimized quadratic, expansion gives
`4F=K+sum H_i*s_i+sum q_ij*s_i*s_j`, with
`H_i=2*a_i+sum_j q_ij`. A dominating field or bond has a fixed strict sign in
the single-spin contribution for every assignment of the other spins. A
violating spin admits a strictly improving flip. Each accepted identity thus
holds at every minimizer of the admitted current cube; this is not a claim
about original NL optima already removed by earlier native presolve.

Fixing a spin transfers its signed incident bonds into neighboring fields.
Contracting a bond transfers the eliminated field into its target and combines
signed remaining bonds. These are exact substitutions. Inductively, every
minimizer of the initial captured cube satisfies every internal identity: its
restriction must minimize the substituted graph, or expansion of a better
reduced point would improve the initial point. This proves the full chain
jointly, including unpublished degree-one lemmas supporting later relations.
Publishing any subsequence preserves every such minimizer and the optimum.

The new bond guard suppresses only the append at literal stored degree one.
It preserves selection, active state, all interval updates, stored zero edges,
work charging and caps. Field fixings remain publishable. It neither skips a
proof substitution nor computes an exact graph core. Unpublished variables
remain in the native model, with no reconstruction obligation from this
plugin. Each later relation refers to initial native variable coordinates and
remains valid if SCIP declines an earlier aggregation. Native APIs resolve
prior aggregates/fixings, preserve the retained model and own reconstruction.
The published equations use exact unit equality/complement coefficients; the
fixing convention agrees with `s=2*x-1`. No separate bound is published.

I rechecked the full admission boundary: active/enabled/nondeleted,
checked/enforced, global/nonmodifiable source rows; explicit binary/integer
full boxes; free genuinely continuous carrier; carrier orientation and live
transformed objective including direct binary costs and maximization;
strong-dual permission; no inactive variable owners, cliques, implications,
variable bounds, original/global/local holes or local-bound differences;
known implicit owners and inactive counting; pricing/Benders/exact-mode and
aggregation guards. `SCIPgetNFixedVars` includes aggregated, multiaggregated
and negated owners, closing the retained-bound restriction previously found.
Endpoint identities correctly retain separate feasibility authority.

Both current and retained original nonlinear syntax are eagerly checked,
including zero-erased children, before publication. Unsupported domains and
handlers decline. Binary powers collapse only in quadratic capture; carrier
products/squares decline. Outward intervals enclose coefficient combination,
normalization and substitution. Lower absolute bounds dominate upper
competitor bounds strictly; subtracting the chosen exact upper-bound summand
from an enclosing total remains safe. Uncertainty loses activation rather
than validity. Recognition completes before mutation; depth, variable,
monomial and work caps remain bounded. The default-off callback returns before
model inspection, and plugin/parameter copies retain the ordinary contracts.

## Tests and local qualification

I inspected all 33 committed contracts and the final 33/33 passing log, plus
the author's commands, settings, raw logs and qualification summary. New cases
cover pair/canceled-participant refusal, omitted pendant publication, retained
interacting publication, an unpublished leaf enabling a later published bond,
and an unpublished leaf enabling later field fixings. Existing adversarial
owner/domain/orientation contracts remain. The initial four-bit fixture had a
mistaken no-fixing expectation: a reverse leaf contraction was valid. The
suite exposed it; H3=4 now makes both final directions tie. The final algebra,
three minimizing assignments and exact native expectations agree. I also
reviewed the co-reviewer's assertion-enabled Debug evidence for six changed
contracts; I did not duplicate that execution.

Distinct independent execution: `review-fivebit.cpp` includes the actual frozen
producer and calls it after public-API construction/transformation of 128
five-bit quadratics, deterministic seed 901827. Integer spin coefficients are
converted exactly to dyadic binary coefficients. Enumeration checks every one
of 4,096 assignments and all 144 initial minimizers. The actual producer emits
133 relations across 49 models; 79 models emit none. Every emitted relation
holds at every minimizer. This tests longer mixed internal/publication chains
and the stronger all-minimizer contract, without an optimization or timing
comparison. Assertions were enabled. Compile/run both exited zero. Commands,
source/executable/library hashes and full per-model relation output are bound
in `review-fivebit-provenance.json`; log SHA256 is
`62c1386ad8223039b3b2d515ec28bebf4725a532d007e0c60b3c66ffe8f00e4b`.
The matching Release library hash is
`ad946fccef68a079e726afc4f85867114d3bc96c29a858ee7aef0e1546e69968`.

The final exact-option local runs show native aggregation counts
1037/1081/263/1007/1042 on the five declared activation targets. Three one-node
scope controls show zero feature fixings/aggregations. These are bounded
activation observations, not recovery or performance claims. Four OFF-check
instances each repeat baseline and candidate twice: all 16 records agree on
status, objective, bound, nodes and every printed LP calls/iterations/zero-call
column. Both thread settings are one, node limit one, and the nonbinding time
limit is 1000. Candidate logs stamp clean a2a18d40c2. The baseline archive CLI
says NoGitInfo; the independent co-reviewer's recorded comparison of 1437
native source/configuration blobs against a767087e has zero differences and
resolves that provenance explicitly. No local timing claim is made.

## Documentation and decision boundary

I reviewed the complete final mathematics note and chapter draft at the hashes
above. They distinguish current-cube minimizers from original NL optima,
explain unpublished lemmas and native refusal, preserve the literal stored
adjacency meaning and copy caveats, and bind the final local results. The
initial ada5977 measurement, run 40574992593, remains USED with its three clear
gains, three clear losses, severe MIS regressions, borderline flips and adverse
quality evidence retained. The original 57-name cohort is byte-identical to
its archived declaration. No loss-based cohort removal is made.

The revision is still unmeasured by a protocol decision run. This approval
qualifies only the exact frozen implementation/documents for that run; it does
not recommend ON, authorize a default flip or merge, establish a runtime cause,
or promise that prior gains survive or losses recover. Full-set correctness,
side effects, affected-cohort results and the subsequent decision remain
required under PROTOCOL.md.
