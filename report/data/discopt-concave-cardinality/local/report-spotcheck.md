# Independent report-only spotcheck

Reviewer: `/root/discopt_boolean`, 2026-10-27. Requested by `/root/local_environment` through `/root/lp_unused_prework` for root-authorized final pair p37.

Verdict: **APPROVED**. The two outside final chapters accurately describe the exact-source qualification already reviewed. No unresolved mathematical, source-authority, evidence, provenance or performance-claim finding remains in these files.

## Exact files and source identities

- Discopt: `discopt/chapter-final.tex`, SHA-256 `c78e8e685a73105a4023b08e402a77d33731866f50c8301794f821c3717ebc41`. Reviewed source `efc711c59354eaa56cc56eb9a3890396a82bd999`, frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`.
- SCIP: `scip/chapter-final.tex`, SHA-256 `811060321f241d049eeb268b42e282cd6408ce662acf63981fe7c72ace2ddf19`. Reviewed source `dda08aca5abdcdc59a718176babdf4b84dbf26ed`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

These hashes were recomputed from the final files and agree with `report-final-hashes.json`. The preview PDF hashes also agree with that manifest. Existing final-preview logs report successful five-page builds with no warning, error, overfull or underfull diagnostic. I did not rebuild or visually inspect the PDFs.

## Mathematics and implementation contracts

Both chapters give the full attained-chord and complete-sweep argument. The resource extrema cover every permitted cardinality and signed weights. The chord residual is nonnegative throughout the feasible resource interval; opposite weight orders at score ties find endpoint attainment. Failure to attain requires the complete sweep.

The conjugate identity has the correct sign and positive curvature denominator. The finite joint minimum commutes and is attained. At a global optimizer's matching parameter, every tied affine minimizer at its count is also globally optimal. Thus an adjacent open-interval prefix suffices even at simultaneous events; identical lines can retain index order. The event construction, equal-score contiguous components, simultaneous block changes, changed-prefix coverage, both unbounded intervals, zero/full counts and final reconstruction establish completeness. The arithmetic operation and storage bounds are stated separately from rational bit complexity and whole-solver speed.

Discopt's exact binary64-rational source capture, full rank-one coefficient identities including absent and diagonal terms, complete cardinality rows and explicit scalar Boolean domains match its final source receipt. The dispatch gates, unsupported operands before cancellation, bounded shared-DAG handling, checked intermediate arithmetic, exact original-point verification, central sentinel refusal and `exact_search` publication are represented correctly. The final text explicitly makes the one-second deadline cooperative, clipped to the remaining solve allowance, without a hard preemption claim.

SCIP's narrower integer source grammar, split linear/carrier objective, offset handling, exact Hessian factorization, signed-128-bit bounds, work/storage/depth limits and 0.1-second solving-clock polling match its final receipt. The text preserves the complete original/live authority requirements and hidden-store exclusions, direct loose variable mappings, handler ownership, original/live full point checks and strong dual permission. It correctly distinguishes fixing one optimizing Boolean vector from publishing a cut, objective bound, carrier fixing or incumbent. Its cooperative time-limit caveat is explicit.

## Evidence and provenance

The Discopt count is correctly **45 focused tests: 44 feature tests plus one existing provenance test**, with 63 existing tests deselected. Its 45 complete-source exhaustive cases are not presented as 45 distinct committed tests. Native qualification is correctly **25 committed contracts** in Release and against the matching baseline Debug library with UBSan. The committed 160-case exhaustive loop is now called **160 exhaustive kernel instances checked against complete Boolean enumeration through both optimization routes**, separate from the reviewers' original-input source-model checks. The Debug wording does not imply a separate full candidate Debug library build.

For each solver, six constructed actual NL inputs activate the exact candidate switch and produce the stated optimal objectives at zero nodes, with three chord and three kinetic examples. The chapters keep constructed activation separate from official benchmark activation. The repeated off-check panels correctly describe two baseline and two candidate-off solves on each of four instances, with matching recorded tuples and solver-specific settings; Discopt's existing 31-node batch on `nvs02` is disclosed despite its requested 20-node cap.

The later header-based census evidence supports 290 dimension-eligible Discopt sources with zero exact matches and no census-budget refusals, and 492 native candidates with 491 successful reads, zero matches and the disclosed unsupported `tanh` reader case. The native earlier 135-input metadata census is explicitly superseded. Both chapters distinguish the empty exact source-match list from the conservative, outcome-independent 1,609-instance pre-run coverage superset. No source census is represented as a runtime activation or speedup.

All four quoted whole-code/mathematical review receipt hashes were recomputed and match:

- Discopt GPT: `3e793ab10917019d57b2cbfecf6e243a3c10fb047096f96455d93a9628ead6d3`.
- Discopt independent: `b70be0b31f03d974816d2daae19bee57a22c63cd0828a6f8ffbf34ac3b8ff0c8`.
- SCIP GPT: `7519e3286d0d67aab5e6cc71a5c15c2bdcd5de58d5197750d003c2fa9c32bc53`.
- SCIP independent: `10521f65ca092795e64110981543e886d26924dd7a585aafca4a3672b3043c87`.

Both quoted coverage-list hashes equal `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`. Exact source identities agree with the previously approved receipts. No local solver time, historical prototype measurement, official-set gain or premature protocol decision is claimed. Publication and decision-run metadata remain pending; the switches remain off and PRs must remain unmerged.

## Report-only findings and scope

Two wording clarifications were requested and applied by the chapter author before this receipt: distinguish native exhaustive kernel inputs from complete original-input source-model checks; state Discopt's cooperative deadline semantics explicitly. I checked the final changed paragraphs and final hashes after the author's clean preview recompilation. No remaining change is requested.

This spotcheck read only the outside final chapters and existing qualification receipts/evidence. It did not reopen a solver audit, rerun a solver or test, edit feature source/tests, change the shared report, act remotely or alter the frozen qualification receipts. The only file written by this reviewer was this report-only receipt. This approval is bound to the chapter hashes above and is not a benchmark performance decision.
