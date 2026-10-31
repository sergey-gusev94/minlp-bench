# Independent whole mathematical and code review

Reviewer: `/root/integer_energy/math_review`, independent of the feature author.

Reviewed commit: `725f4bb22c887c62e1698da3d1cf45f8829afb2e`, branch `feat/finite-energy-cover`, frozen discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`.

Implementation: `python/discopt/_relax/finite_energy_cover.py`, SHA-256 `a98f12e2f1dea3204ab9ae2fb17826b2c18f27bb8664a008c7ffc56f5575feb5`. Also reviewed the complete solver integration, appended tuning field, `BOUND_SOURCES` addition and tests. The worktree was clean when this binding was checked.

Verdict: **approved for protocol benchmarking, no remaining correctness finding in the reviewed scope**. The specifically required `gpt-6.1-sol` review is separate; this receipt does not claim that model designation. No solver-speed or novelty claim is established.

## Complete mathematical coverage

**Unique integer minimum fiber.** The positive univariate quadratic attains its bounded or unbounded integer-domain minimum among clamped floor/ceiling vertex candidates. Ties are refused. The exact best alternative is a feasible adjacent neighbor, or infinity for a singleton domain. Every coordinate deviation costs at least its positive alternative gap. Thus a nonnegative energy slack strictly below every gap forces one independent integer vector. The implementation additionally requires a 1e-6 margin. Exact evaluation of every original row and objective is still required. Empty domains and fixed noninteger declared-integer coordinates are refused. Complete proof review is recorded against `singleton-fiber-proof.txt` SHA-256 `3fc2c46dc759bad85280eaf57dc58625c196896c3f5ceb1204de27e461c1e8af`.

**Low-energy bipartite cover.** Exactly normalized unweighted balance equations make a displacement an integral circulation. The selected center satisfies those balances and bounds. Exact vertex potentials for the resource gradient make its linear displacement term vanish, leaving the stated positive diagonal energy. Every nonzero support has minimum degree two. In a simple bipartite graph a support with fewer than six edges is exactly a four-cycle; a five-edge support is impossible. On a four-cycle the alternating common integer amplitude has magnitude one, or costs at least 4*E4. Every other support costs at least E6. Therefore the strict budget below min(E6,4*E4), strengthened by the implementation's margin, leaves only the center and signed unit four-cycles. Global smallest-weight sums, disconnected graphs, absent small cycles and infinity conventions were checked. Complete proof review is recorded against `threshold-proof.txt` SHA-256 `fa80f23b0c3e503262a20066fb01d76b97d3a2fff96177d91aaa0c040766f40c`.

**Implicit separable minimum.** For each pair of first-part vertices, the objective increment of an oriented unit rectangle separates into a first-column and second-column contribution. Bounds are enforced on each directed edge move; resource energy is the sum of the two column-pair energies. Sorting second-column candidates by energy gives the eligible prefix for each first column. The two cheapest distinct labels in that prefix suffice to exclude the first column's own label. Both orientations are represented by the ordered first/second choices. This covers every allowable rectangle and the center. Its minimum is a valid lower bound after additional original rows are omitted. If the selected point satisfies all original rows, the lower bound is attained and proves optimality.

**General quadratic and tied attainment.** The exact objective gradient at the center plus diagonal and cross increments gives the full quadratic change on each sparse four-edge move. The explicit route visits every energy/bound-eligible signed unit rectangle and the center, checking the complete original model. A scan interrupted by any cap declines. Early termination is valid only on a fully feasible original point attaining the already complete implicit lower bound. This also handles ties when the first relaxed minimizer or the center violates another original row.

**Binary signed weighted chord cover.** Exact signed row scaling is checked around every graph edge and cycle. It produces opposite coefficients of one positive amount per binary edge. This contract permits parallel edges and directed nonbipartite graphs; it does not apply the bipartite energy theorem to them. A spanning forest and at most eight chords define a complete set of 2^k chord assignments. For each assignment, leaf balance uniquely determines every forest flow. A flow must be exactly zero or the edge amount, and all remaining residuals must vanish. Thus every original feasible binary vector is included. Full original row checks and the entire quadratic objective retain extra side constraints and cross-component objective interactions. An empty feasible cover declines. The additional independent scoped derivation and checks are in `reviewer-binary/review.md`.

**Free objective carrier.** With sole constraint occurrence a*tau+r(x) sense 0 and original objective k*tau+g(x), the effective slope in the row coordinate is s*k/a. A <= row needs negative effective slope; a >= row needs positive slope. Equality supports either sign. These conditions select the finite endpoint zero, hence tau=-r(x)/a and the exact reduced objective g(x)-(k/a)*r(x). The independent objective remainder is retained. Missing improving endpoints, bounded carriers, extra carrier occurrences and nonlinear carrier dependence are refused. An inequality carrier is uniquely optimal on its fiber, not uniquely feasible. Complete proof review is recorded against `carrier-endpoint-proof.txt` SHA-256 `da59e65046ddc0f48c92f96231d8d4fb5000638f45005ea7d3f4d7386362f442`.

## Complete implementation coverage

Reviewed original scalar source capture, unsupported-child refusal under zero expressions, exact binary64 literal arithmetic, array coordinate identity and negative indices, fixed-coordinate substitution, all variable domains and types, builder/other side-semantics refusal, row normalization, exact pressure and potential tests, every cover's completeness and stopping conditions, full original feasibility and objective checking, exact finite binary64 round trips, maximization, result provenance, and default-off/explicit-selector/callback guards. The new tuning field is appended, preserving prior positional construction.

Before publication, a fresh `_Source` capture uses the same remaining operation and deadline budget. Its exact objective, all rows and senses, variable domains/types, direction and coordinate identities must match the earlier capture. This detects in-place body, sense, objective-expression and constant changes; shallow object identity is not trusted. Arithmetic, work, deadline, term and enumeration failures return no proof. The helper's exact bound is labelled `exact_search`; existing public postvalidation remains in place.

## Findings resolved and re-reviewed

1. Unary negation initially copied a cached polynomial without charging its coefficient payload. Final code charges before copying; a shared large polynomial under many negations now refuses within its allowance.
2. Row orientation initially copied/sign-multiplied complete cached row payloads without charging derived work. Final code charges payload and active-coordinate scans first; repeated shared large rows have a refusal regression.
3. Initial `unchanged` checked identities and bounds/types but missed in-place semantics. Final code performs a fresh exact semantic capture and comparison. Four mutation regressions cover body, sense, objective and literal changes.

These fixes and the carrier endpoint extension were independently reviewed against the previously inspected complete implementation at `74b7ce2c`. The separate sol reviewer then found that the public SolveResult strips sentinel-scale bounds. The final helper imports the owning `SENTINEL_THRESHOLD` constant and refuses exact objectives whose absolute value is at least that threshold. This aligns helper admission with the existing public bound contract for both signs. I independently reviewed this entire scoped diff and six boundary regressions, and reran all 77 tests. No unresolved implementation finding remains.

## Independent checks

Final targeted command:

```sh
env PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-low-energy-network/python \
  /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
  -m pytest -q python/tests/test_finite_energy_cover.py
```

Outcome: **77 passed**, one pytest configuration warning about the unavailable timeout option; no failure or skip. Local test elapsed time is not a solver-speed claim.

Extensive independent algorithm checks on commit `c54f188e`, whose cover, arithmetic, carrier and publication algorithms remain unchanged by the final metadata-admission move:

- `reviewer-network/check_integer_covers.py`: 80 independently generated weighted integer network models, shifted integer centers, exact potential gradients, side rows, minimization/maximization and quadratic objectives. All 80 returned exact attained optima matching complete integer enumeration: 23 implicit and 57 explicit scans.
- `reviewer-network/check_carrier_endpoint.py`: 96 integrated sign/sense cases. All 64 pressure-compatible cases returned the expected exact original point/objective; all 32 wrong-pressure cases declined.
- `reviewer-binary/check_binary_cover.py`: delegated independent review reran 320 models against 31,714 original binary points through both the chord kernel and complete public helper. All 256 feasible models matched exact attained optima; all 64 infeasible models declined. Cases included weighted, parallel, nonbipartite and disconnected graphs, fixed coordinates, carriers and maximization. Another 80 compatible inequality-carrier/remainder cases matched exact search and all 80 wrong-pressure variants declined. A nine-chord boundary was refused.
- Explicit-scan cap challenge: a general-quadratic 2x3 instance first produced its complete rectangle-scan proof. Setting the explicit-point allowance to one then made the same helper decline; it did not publish the partial incumbent.

Earlier independent theorem checks are separately retained: 500 singleton-fiber cases and 1,690 exact budget comparisons; 7,864 graph/circulation/weight threshold cases; and 2,464 exact carrier endpoint comparisons. These support the derivations without replacing their proofs.

## Local protocol evidence checked

Inspected `check.py`, the freshly repeated `local-checks.json`, logs, manifest and source census bound to final `725f4bb2`. All five activations, twelve off-check solves and the complete capped census were regenerated after the sentinel-scale publication guard. The manifest records 77 passing tests. Superseded49, c54 and74b7 packets are retained separately. The exact activation option is `DISCOPT_FINITE_ENERGY_COVER=1`; activation runs use that environment variable with an isolated Python process. All five source-NL activations returned optimal results, zero nodes, the expected objective/bound and `exact_search` provenance. Two are actual pinned `ball_mk2_10/30` inputs; three are separately constructed NL examples.

Each of three off-check models has two baseline and two candidate-off results. Status, objective, bound and node count are identical in all four records. Deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, a 20-node limit and nonbinding 300-second time allowance were used. None of these off-check records activates the feature.

The final source structural census checked 749 of 1,609 pinned files and skipped 860 outside the fixed header size caps. It had no reader errors and found exactly the two ball_mk2 source matches. Its nonbinding recognizer time allowance distinguishes mathematical/source eligibility from activation under the normal 50-millisecond optional allowance. It provides no timing or held-out-performance evidence.

## Limits

The optional deadline is a soft computation/publication deadline; an individual Python operation is not forcibly interrupted. Fixed work and arithmetic limits bound that operation's scope. The code may conservatively refuse supported mathematics or a valid rational attainer that is not exactly publishable in binary64. Original numerical postvalidation may withdraw a helper certificate on severe floating-point objective cancellation; an independent cancellation challenge confirmed that it returns a safe feasible/no-bound public result rather than an invalid bound. The actual target objectives are exactly zero without that cancellation.

The intermediate 49d633 commit moves the existing necessary continuous-layout predicate ahead of expression parsing. Every nonfixed independent coordinate must be integral; at most one nonfixed continuous coordinate is admitted, and it must have bounds (-infinity,+infinity). Exactly fixed finite continuous coordinates remain admitted for substitution. The removed later duplicate check is logically the same predicate. I independently reviewed this complete scoped diff from c54 to 49d633 and ran all 71 tests, including two tests proving no expression parser is called on ineligible layouts and a test preserving fixed continuous coordinates plus one free carrier. No cover, carrier, arithmetic or publication algorithm changed. This reduces needless recognition work without extending admission or granting new authority. Server correctness gates, recognition overhead and solve-speed decisions remain to be measured under the protocol.

## Final binding and review independence

The complete implementation was reviewed at c54 and every change through final 725f4b was independently reviewed. Both scoped follow-ups, metadata admission at 49d633 and sentinel-safe objective publication at 725f4b, were reviewed in full. The final worktree was clean and its source hash was checked. This final code approval therefore supersedes `review-independent-49d633.md` and `review-independent-c54.md`; the earlier extensive checks retain their actual revision identity. The carrier endpoint receipt by this reviewer counts as an independent other-author proof review. A reviewer who helped propose that carrier formula must not be counted as its independent reviewer; the separate required gpt whole-proof review remains necessary.
