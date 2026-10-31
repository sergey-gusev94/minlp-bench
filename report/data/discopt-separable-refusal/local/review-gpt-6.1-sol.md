# Independent review receipt

Reviewer: GPT gpt-6.1-sol, independent of the feature author. Date: 2026-10-27.

Reviewed candidate: `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1`, branch `feat/separable-refusal`, worktree `/home/sgusev/worktrees/minlp-separable-refusal`.

Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

Disposition: approved for the next protocol stage. No unresolved correctness, mathematical, implementation, or local-qualification finding. This receipt applies only to the candidate SHA above. It gives no server authorization or performance conclusion.

## Scope and contract

I read the repository protocol, the complete candidate diff, all of `_relax/separable_refusal.py`, the owning `_separable_objective_lower_bound` and its earlier exact-univariate path, integer-power expansion, additive/product flattening, monomial/even-power/reciprocal and affine matchers, distribution estimates and traversal, and affine coefficient folding. I also inspected scalar-slot ownership and the relevant modeling node definitions. I reviewed `manifest.json`, `mathematics.tex`, `pr-body.md`, and `design-audit.md`.

The necessary implication holds: a true guard means this legacy expanded matcher cannot return an accepted bound. Mathematical nonseparability alone would not establish that implication. Here the envelope preserves a nonzero mixed quadratic coefficient through the inspected rewrites, the occurrence upper bound keeps the power-expansion attempt affordable, and the admitted grammar provides no remaining special matcher that could accept a mixed term. `SumOverExpression` opacity can leave an unsupported product; it does not restore a square bound. Separate raw terms cannot cancel an already unsupported mixed term into an accepted result. The raw enclosing scale is only +1 or -1.

The dyadic recurrence correctly aligns denominators, preserves signed exact lanes, and bounds absolute coefficient sums with full source multiplicity. Numerators below `2^53` and denominator exponents at most 900 suffice for exact binary64 coefficient operations in the inspected rewrite. Signed power-of-two division updates both the envelope and lanes correctly. Its literal divisor is inspected directly; it is not an independently summarized polynomial operand. The policy is conservative about syntactic degree, cancellation and zero. Unsupported children still fail capture below a zero multiplier or exponent zero. Shared DAG summaries do not lose multiplicity; active ancestors distinguish cycles. Node, edge and pending-frame checks bound the captured traversal and queued storage. Scalar references must be owned registered variable objects with scalar shape; unused registered array objects do not themselves invalidate that policy.

The upper expansion cap is essential and implemented correctly. I independently constructed a small shared DAG with an occurrence count above `2^20` whose legacy expanded-mode call retains a square and returns the valid bound 0. The guard returns false for it. The minimum occurrence gate is a policy restriction and contributes no proof authority.

The hook follows failed exact-univariate recognition and applies only in expansion mode. It returns `None` for the whole optional bound attempt. It neither drops a term from a remaining bound nor creates optimization authority. With the switch off, the added runtime branch only reads/parses the environment switch; it imports or executes no capture helper. The unexpanded path is unchanged. A true guard can avoid a legacy exception or prolonged traversal as documented; it does not promise the legacy traversal always completes. Local bound preservation does not imply identical finite-time server outcomes.

## Verification performed

Commands used the fresh baseline virtual environment at `/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv`. Candidate test processes set `PYTHONPATH=/home/sgusev/worktrees/minlp-separable-refusal/python` and used its matching native-extension symlink.

```sh
PYTHONPATH=/home/sgusev/worktrees/minlp-separable-refusal/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_separable_refusal.py
PYTHONPATH=/home/sgusev/worktrees/minlp-separable-refusal/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_issue_1542_shift_cancellation.py -m correctness -k 'separable_floor_is_valid_and_tight_under_large_shifts or exact_polynomial_is_exact or polynomial_floor_never_exceeds_true_minimum'
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -I /home/sgusev/work/minlp-campaign/separable-refusal/review-sol-probe.py
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -I /home/sgusev/work/minlp-campaign/separable-refusal/review-sol-local-checks.py
git diff --check 8740242d1688072bd9b444cc106a5b2370ccad86 a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1
```

- All 20 feature tests passed. Selected existing contracts: 2 passed, 1 skipped, 7 deselected. Pytest reported the existing unavailable `timeout` configuration option.
- My independent probe imports the unmodified matcher from the frozen baseline installed package and the candidate helper explicitly by file path. It uses a separate exact Fraction coefficient-map oracle, rather than the helper's recurrence, for 72 large polynomial expressions. These cover signed dyadic factors, products/squares, division, negation, powers one and zero, valid zero factors, shared input graphs, and opaque sums. The exact four lanes matched the oracle in all 72 cases. Of these, 71 had an admitted nonzero witness; all 71 returned `None` from the frozen matcher, including 12 opaque-sum cases. The remaining zero witness was inconclusive.
- Five fixtures with accepted legacy bounds were all unrefused, including an oversized shared-DAG square. Additional checks covered `2^-900` mixed coefficients, rejection beyond the denominator cap, huge computational envelopes hidden by zero, exact cancellation, excessive syntactic degree, and the unchanged unexpanded square bound. Script and results: `review-sol-probe.py` and `review-sol-probe.json`.
- I replayed the author's complete local qualification script into an independent output directory. For `nvs03`, `nvs08`, `autocorr_bern20-03`, and the 64-variable constructed model, two baseline and two candidate-off fresh-process solves matched status, objective, bound and nodes exactly. Settings were deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, five nodes and a nonbinding 600-second limit. Every returned point passed verification.
- With exact `DISCOPT_SEPARABLE_REFUSAL=1`, the 64-variable square, 80-variable square and half-scaled 64-variable square each recorded three true refusals during public solve and reached the expected optima -4096, -6400 and -2048. Public controls retained their expected answers. Script: `review-sol-local-checks.py`; per-process logs and tuple records: `review-sol-local/`.
- Whitespace check passed. Candidate HEAD was rechecked as the reviewed SHA and the feature worktree was clean. I made no feature-source edits, server run, PR, push, or performance claim.

The documented zero admitted original benchmark-DAG terms and six earlier flattening failures remain limitations of the declared source census. Constructed activation supports mechanism correctness; benchmark usefulness requires the prospective decision run.
