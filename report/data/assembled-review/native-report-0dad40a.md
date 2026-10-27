# Frozen assembled-report audit: native SCIP chapters

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`.
Date: 2026-10-27.
Exact report checkpoint: `0dad40abd5b07dc0d8706b65ec9188f829a4fb65`.
Report repository: `/home/sgusev/worktrees/minlp-campaign-report`.

Verdict: **audit complete; one known source/approval correction is required before this frozen report can receive an unqualified native-chapter approval**. The resource-band chapter still binds the withdrawn `842a7f9f` contract. Apart from that known issue, no additional serious mathematical, implementation-scope or local/server-evidence defect was found in the 18 native chapters reviewed. One nonblocking grid implementation quantifier is noted below.

This is a read-only report audit. Every report input came from `git show` at the checkpoint, or from an extracted copy of that exact Git object. The editor's changing working files were not authority. No shared report or solver worktree was edited, no passed feature tests were rerun, and no remote or benchmark action was taken. Existing exact-commit solver reviews are supporting evidence; this report audit does not silently approve a new source revision or a later decision.

## Required correction F1: resource-band retains a withdrawn source contract

Frozen file: `report/features/scip-resource-band.tex`, SHA-256 `d58dde12584a7328d2c65d40399e48ce5a35efd541bbfcc82815dece0edbdf29`.

The chapter names source `842a7f9fdcba2bd9dd33be6e36f0821859e5b499` at lines 2 and 13. Lines 156–159 claim arithmetic beyond its bound and unsupported domains decline even below a zero scale. Lines 230–236 claim both whole reviewers approve that exact source without required code changes.

The retained primary receipt `resource-band/scip/review-gpt-6.1-sol.md` explicitly withdraws that approval after the erased-child raw-arithmetic overflow bypass. The preserved reproduction shows the old producer fixed 11 variables even though a hidden raw child evaluated to `SCIP_INVALID`. The polynomial canonicalization and carry theorem alone did not establish the claimed raw-tree attainer contract. **The reported optimum stayed -40000; this is not evidence of a wrong optimum or status, and the carry theorem itself remains sound.**

Root has confirmed this known hold and the corrected successor `5b026aa999f5fec5029928487342f79e13831bbc`. That revision has fresh whole reviews in `review-raw-witness-gpt-6.1-sol.md` and `review-raw-witness-independent.md`. Its original and live raw-tree witness checks are a material contract addition, and its new committed/sanitizer counts must be taken from the successor packet rather than relabeling the old 29-case evidence.

Required action: preserve the old hold/reproduction history, bind the corrected chapter to the exact successor and its fresh receipts/evidence, explain its raw original/live witness contract, and review that chapter delta. Do not infer a server measurement or performance outcome for the repair. Root and the report editor are already handling this correction. This audit does not assert that withdrawal had occurred before the original checkpoint was written; it records why that frozen assertion cannot remain the final qualified account.

The detailed source/receipt analysis and frozen line bindings are in `native-finite-0dad40a.md`.

## Nonblocking precision N1: grid assignment checks

Frozen `scip-grid-counts.tex`, lines 27–29, says the implementation “checks every assignment against that lower bound.” The exact `fd6257cc` constructor checks every assignment **row at the constructed point**, recomputes that point's polynomial and matches its value to the count lower bound. Global optimality follows from the preceding theorem, not enumeration of every possible assignment.

If the sentence is edited, use the factual wording “recomputes the source polynomial at the constructed point, checks every assignment row, and matches the point's value to that lower bound.” No mathematics, code change or test is required. This wording does not block the derivation or its implementation review.

## Review coverage and conclusions

I directly reread the complete native diagonal, Boolean, integer-energy, finite-energy-cover and count-frontier chapters, checked their mathematical steps and implementation premises against the exact reviewed sources/retained receipts, and audited the shared introduction, baselines, scope, feature overview and final-comparison limitations. Three fresh independent reviewers handled disjoint additional chapters; none was a chapter author. I read and integrated their signed findings rather than presenting their executions as my own.

The division covers all 18 native chapters included at this checkpoint:

- **Direct review:** diagonal attainment, Boolean complement quotient, integer graph-square infeasibility, finite energy cover and count frontier.
- **Lattice/row review:** grid counts, integer quadratic, binary aliases, cardinality core, constrained counts and integer aggregate row.
- **Finite/count review:** finite fibers, finite log images, Potts elimination, resource band and binary count forest.
- **Assignment review:** assignment flow and matching certificate.

The complete derivations were checked with their stated assumptions, not merely against matching feature names. The audit covered Jensen attainment and strict diagonal uniqueness; analytic directed log/exp tails; signed graph-square residual minima; complement gauges, Walsh costs and bounded DP; complete integer C4/chord covers and the bounded midpoint composition; count-conditioned tree messages and signed convolutions; rational LDL search; alias domination; cardinality/count reductions; finite image/lift/domain arguments; categorical orbit elimination; carry-band necessity; uniform-clique flow prices; and determinant/permanent matching bounds and attainer proposals.

The report correctly distinguishes mathematical bound authority from incumbent authority. In particular, native Boolean and count-frontier bounds are derived freshly from genuinely imposed current rows; they do not require equality with an old source polynomial. Their complete candidate checks and metadata exclusions are separate obligations. Fixing methods retain the stronger whole-model/attainer premises they need. A contradictory imposed row in integer energy does not require feasible attainment or independent-variable closure. A total finite-log graph is a redundant existential extension over its entire admitted positive box; an unused row is not automatically a domain counterexample there. These distinctions agree with the exact retained reviews and avoid imposing one producer's guard policy on unrelated methods.

The signed source references are coherent for the other chapters. Historical approvals are not silently transferred to later revisions. Constrained counts explicitly retains the earlier `1d1bd425` contract while holding its later R204 extension for a new packet. The finite-cover chapter binds `a86d6f2c` and its midpoint reviews, not its older pre-closure source. Diagonal binds `8386e51a`; the Boolean measurement binds `b056113e71`; integer energy binds `9c08dadd`; count-frontier binds `cf98703939`. The newer main-only policies and later decisions are separate deltas, not evidence that these frozen measurements used new code.

No additional serious unsupported derivation or omitted source premise was found outside F1. The chapter-level reasoning and exact source/receipt/evidence bindings for delegated material are retained in the three chunk receipts below.

## Local evidence, server measurement and protocol limits

The report generally preserves the required boundaries:

- Historical prototype measurements and functional admission counts guide scope but are not current solver-speed evidence.
- Tests, exact-option constructed activations and deterministic off-checks establish their stated local contracts. They are not server timings, official-library positive admissions or interaction measurements.
- Prospective cohorts retain refusals and are not selected from observed improvement. Partial censuses are labeled as inspected subsets. In particular, assignment flow's raw `ncontvars=0` screen is not a necessary characterization of every supported explicit-carrier NL input; the frozen chapter's explicit filter and “inspected” wording keep its zero observation restricted.
- The native grid and Boolean chapters preserve their actual measured revisions, all losses and borderline flips, baseline classifications and unresolved attribution. They do not establish absence of copied-subproblem work from a main first-callback census or dismiss changed node counts as identical-tree noise.
- Shared limitations retain exposed development sets, one solve per arm, earlier reused baseline results, limited self-comparison noise inference, objective/bound rather than full-point harness classification, and unmeasured feature combinations. Pending feature decisions and the user's no-merge instruction remain explicit.

For the measured Boolean chapter I independently recomputed the frozen CSV's headline counts: 796 versus 809 solved, 16 gains, three losses and 793 common finished cases. Full/common CSV SGM ratios are `0.9520938528708964` and `0.9765971050461284`, agreeing with the text. All three named losses have base times above 55 seconds; their times/node counts and the extra borderline gain match the frozen table. The five wrong rows preserve status/objective/bound/nodes. The delegated lattice reviewer separately cross-checked the grid headline counts, named flips, times/nodes and SGM analysis. These are read-only checks of retained data, not new benchmark runs or a recommendation to enable either feature.

The finite-cover numerical cancellation example is accurately scoped: its unique point is mathematically correct and both native arms inherit objective accumulation/reporting zero instead of exact one. The feature does not install its exact proof value as a native bound. This limitation is not used as a blanket exemption for future candidate-specific numerical regressions.

## Signed supporting audits and immutable inputs

| Supporting audit | SHA-256 |
| --- | --- |
| `native-lattice-0dad40a.md` | `dcff5afcfac6fa608a5bd51944ee54ea1d1e0c6ab7711af035c528eb05e7f792` |
| `native-finite-0dad40a.md` | `300d998005cd23a122a954468f2969a2b95ce3adacf514054a0bf9c762777e4f` |
| `native-assignment-0dad40a.md` | `1cbdcba7ebd53123b0f0291c0c93c499616fb662bc3729568a35a2167a783223` |

Frozen copies and their Git-blob/SHA-256 inventory are under `frozen-0dad40a/`. The inventory `frozen-0dad40a/source-hashes.json` has SHA-256 `fafbf14536864f27f0a56c7b633387678765b4f11a01eaeffaf25c110303c49c`; it binds all native chapter inputs, referenced theory/shared report files, generated native analyses/tables and the Boolean CSV used directly here. The following table lists every reviewed native chapter's frozen text hash.

| Frozen native chapter | SHA-256 |
| --- | --- |
| `scip-assignment-flow.tex` | `0673d4f5917c46d086cacfc3a13dca8a7d840c0d4c5c257d46d65c1ff1fca92a` |
| `scip-binary-aliases.tex` | `9c7d0c22f7022abc7e783483cd1897452bfbf7b205224bcb2b28488c629e4d00` |
| `scip-binary-count-forest.tex` | `2eceed7d6b2258910c088911ddbff5596e55d238b1057e544462151064cc8ac2` |
| `scip-boolean-lowreach.tex` | `894f1ff0c9fa87415f2be32c798e9e859c5d93a1243861a00fa6ecdcddb6e329` |
| `scip-cardinality-core.tex` | `e0f37a4752e1526c1c67bda5f964eab1edc2cc80cb3b37a64db6a020c8e091aa` |
| `scip-constrained-counts.tex` | `32545b2c8fc186802bc0dd281c9f9c3d3646d7c41240b07967eaeeacf29611b2` |
| `scip-count-frontier.tex` | `42dfc351989bc66a9b14207fc3dad1b20e7ae3e3db89570911b94db7490eea29` |
| `scip-diagonal-attainment.tex` | `c8ac501b4cade53e33aa2b9d131fa9ef71748b58160390e90f98ca084e9bd2d7` |
| `scip-finite-energy-cover.tex` | `a136cb17a7ca99d002ab74422fbfc07be7bf93cb6ff590bc39ff91b62ea31f78` |
| `scip-finite-fibers.tex` | `bf1d6e3d2c8288f4d44a6ef9560b76b91ce2dc26e9445571275b04d38d753f13` |
| `scip-finite-log-images.tex` | `002f6b17073a83f8939ff81c06766946f74dd8bdd2d3ec8adce6d9474fad2a39` |
| `scip-grid-counts.tex` | `8e2c145f7cc2450ac15db31e52912eef7488a738a9ea32f8ca35734e9b968f93` |
| `scip-integer-aggregate-row.tex` | `65ef879115d623f819e007b0a57191c41efc5f923c19039ab8721f632c5295e2` |
| `scip-integer-energy.tex` | `02674a8ebfb395e67d9a00d1e2695c65f1c4217aeb71b9a3d6605c0b747172f9` |
| `scip-integer-quadratic.tex` | `db7719cea59100a7f974b018feb4ae4c708dad244e76a61ed0a0c638c1abf506` |
| `scip-matching-certificate.tex` | `e5716a85247f70d12a340d07d6d42d40b691330085f460442f71ecc6e7141516` |
| `scip-potts-elimination.tex` | `f29d576ea16a7713616b43664567a2758d7db4d527e6933311cde00fa39d500c` |
| `scip-resource-band.tex` | `d58dde12584a7328d2c65d40399e48ce5a35efd541bbfcc82815dece0edbdf29` |

This signature applies only to the named frozen checkpoint and findings. The resource-band successor, the four later feature chapters, any later report edits and later decision results require separate delta review. It neither changes old solver review verdicts nor authorizes publication, server execution, merging or a default flip.
