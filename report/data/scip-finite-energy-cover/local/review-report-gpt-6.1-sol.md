# Independent whole-report mathematics and source review

Reviewer: GPT gpt-6.1-sol, `/root/sol_protocol_review`, independent of the implementation and chapter authors.
Date: 2026-10-27.

Verdict: **APPROVED** for the complete native finite-energy-cover chapter draft with SHA-256 `a1eea097d29baf0f639230cdfdbf0b428d92b4f0f2ec5bf1b8e5e93f0c6975a8`.

Reviewed file: `/home/sgusev/work/minlp-campaign/finite-energy-cover/scip/chapter-draft.tex`.
The report describes exact source commit `5839c637b7a1c48bac6925962c00fb30fb0d4460`, production module SHA-256 `216becd0f7c0c88c01a120eab33c15a72b7e4e7001e1a6e942a2d183b0f03ff4`, against frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

I read the entire chapter, including every derivation, implementation/scope description, qualification statement and limitation. I checked the final added cancellation paragraph after reviewing the full preceding draft, and verified the final file hash. This is a whole-report check, not approval limited to its endpoint lemma or latest prose change. No draft, production source or committed test was edited by this reviewer.

The report agrees with the whole-code/mathematics review already signed in `review-gpt-6.1-sol.md`. The following report derivations and qualifications are sound:

- The unique integer minimum and least-neighbor alternative gap prove the singleton resource fiber. The report correctly distinguishes the native whole-integer-line specialization from a bounded-box theorem, requires a strict conservative tolerance margin, and grants no infeasibility authority to a failed attainer.
- Exact uniform balance normalization and endpoint potentials eliminate the resource's linear displacement term. The support-degree argument on a simple bipartite graph proves that fewer than six nonzero edges force a four-cycle. Alternating integer amplitude then proves the strict `B < min(E6,4*E4)` cover, including disconnected graphs and infinity conventions. This stronger threshold is justified in the chapter rather than asserted from the earlier notes.
- The implicit optimization section explicitly uses the sense-normalized minimization objective `F=s*f`, defines every single-coordinate increment, and explains both orientations, energy prefixes, distinct column IDs and ties. Its lower bound is over a necessary cover; infeasible minimizers require a complete fallback scan or a feasible tie attaining that lower bound.
- The general quadratic increment has the correct single-cross-monomial convention. Gradient, diagonal and changed-coordinate cross terms give the complete difference. The report does not authorize a higher feasible value before all lower possibilities are excluded.
- Exact signed weighted incidence scaling, all cycle checks, exhaustive chord bits and forest leaf elimination give a complete binary cover. Side rows, disconnected components and cross-component objective terms remain relevant and are correctly retained.
- The free-carrier derivation includes the entire independent objective remainder, both objective senses and coefficient signs. The finite improving endpoint follows from the sign of `s*k/a`; `L<=U` is explicit. The report distinguishes unique optimal endpoint from unique feasible carrier, and correctly refuses missing endpoints, finite carrier boxes, additional occurrences and implicit-integrality metadata.
- The source description matches original/current exact polynomial and side comparison, genuine row ownership, active/inactive variable closure, strict type and domain admission, native metadata refusal, positive objective scaling and the whole-model witness check. The report honestly states the conservative stock-plugin/event assumptions, the static-model scope and the soft publication budget. It does not present arbitrary model-changing callbacks as a supported candidate-only wrong-answer regression.
- Local test attribution is accurate: both whole-feature reviewers reran the ordinary 21 integration and 12 kernel groups, while the author's 12-group UBSan execution is identified separately. My additional independent 10,000-case UBSan prefix/delta oracle is documented in the code receipt. The nine activations, twenty deterministic off-check solves and structural census agree with the verified final packet. Constructed network examples are distinguished from the two admitted original NL inputs; no local speed or novelty claim is made.

## Cancellation scope

I inspected `reviewer-publication-cancellation/cancellation.cip`, `checks.json` and both retained logs, and checked the relevant final publication code. The forcing row is equivalent to `sum((x_i-1)^2)<=0`, so its unique feasible point is `(1,1,1)`. The exact original objective `10^16*x0+x1-10^16*x2` is one there. Both the frozen baseline and final candidate report primal/dual zero; the candidate nevertheless fixes the correct unique point.

The new paragraph correctly identifies an inherited numerical reporting limitation. An exact rational value being representable as binary64 does not ensure that SCIP's ordinary floating-point accumulation evaluates the original expression to that value. This feature uses exact arithmetic to choose an optimal assignment and makes optimum-preserving fixings; it does not install `answer.value` as a native objective bound. Its native incumbent comparison can make recognition decline, but does not replace exact cover minimization with numerical ranking.

This concrete evidence therefore requires the report caveat now present, rather than a source guard or withdrawal of the correct fixing proof. It is not a general exemption for future candidate-specific numerical regressions: any such decision-run result still requires the protocol's correctness investigation. The report makes no broader exact-native-reporting guarantee.

No mathematical, source-description or evidence-attribution correction remains in the reviewed chapter. The PDF build log reports a clean six-page output. Publication, benchmark dispatch, performance conclusions and default-setting decisions remain outside this receipt.
