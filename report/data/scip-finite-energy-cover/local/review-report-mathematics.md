# Independent whole-report mathematics and source-scope review

Reviewer: `/root/integer_energy/math_review`, independent of the native implementation and chapter author.

Reviewed document: `/home/sgusev/work/minlp-campaign/finite-energy-cover/scip/chapter-draft.tex`.

Exact SHA-256: `8b72d25ac1b5ee4d3b5bf3908c4769c7d3ac04e1ce615c7e8237898dd7102d1a`, independently verified.

Implementation binding: clean SCIP commit `5839c637b7a1c48bac6925962c00fb30fb0d4460`, production source SHA-256 `216becd0f7c0c88c01a120eab33c15a72b7e4e7001e1a6e942a2d183b0f03ff4`, frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

Verdict: **approved; no remaining mathematical, source-scope or local-evidence accuracy finding in this document**. I read the complete chapter, including all displayed mathematics and its qualifications. I reviewed the final wording changes after the preceding complete read. This is an explicit review of the written report, separate from the source/note approval in `review-independent.md`.

## Complete derivation check

- **Singleton fiber:** the two neighboring integer candidates contain every global minimizer of a strictly convex scalar quadratic. A unique minimizer's cheapest adjacent neighbor gives its exact least alternative gap. Every distinct integer vector therefore increases the separable total by at least the least gap. The inequalities M<=0 and -M<min Delta_i force that one vector, strengthened by the implementation's upward-rounded tolerance margin. The chapter correctly states that native minima/gaps are over all of Z, that boxes can cause conservative refusal, and that the full witness must pass all rows and bounds. The target [-1,1] boxes, alpha values, approximate alternative gaps, origin and objective zero agree with the earlier independent exact source calculation.
- **Network energy identity:** exact normalized balances make every displacement's incident sum vanish. Endpoint potentials then annihilate the resource gradient term, leaving precisely the positive diagonal energy. The center must be integral, balanced and within bounds; neither stationarity nor a numerical potential fit is assumed without verification.
- **Complete C4 threshold:** minimum support degree is two. Simplicity and bipartiteness exclude supports with fewer than four edges or exactly five; a supported four-edge graph is C4, and its balances force an alternating common integer amplitude. Nonunit amplitude costs at least 4E4; every other support costs at least E6. The strict min(E6,4E4) test, infinity convention and conservative tolerance margin are correct, including disconnected graphs. No graph theorem is applied to the separate nonbipartite binary route.
- **Implicit separable minimum:** F=s*f consistently orients minimization and maximization. The final document explicitly defines each delta_i^plus/minus as F_i(c_i+/-1)-F_i(c_i). The U/V column split and W energy split therefore give each oriented rectangle's exact increment. An energy-sorted eligible prefix plus its two cheapest distinct IDs suffices to omit the first ID, with ties handled. Including extra bound- or side-row-infeasible moves only relaxes the minimum. A full exact feasible attainer is essential; otherwise complete fallback or attainment of the already complete lower bound is required.
- **General quadratic increment:** for the single-cross-monomial convention, the gradient term plus diagonal h_i^2 and single cross h_i*h_j terms is the full expansion of F(c+h)-F(c). The final text uses the oriented F throughout. All original rows and current bounds remain in witness filtering; interruption does not grant authority to a partial incumbent.
- **Signed weighted binary cover:** the stated current integer domain is contained in {0,1}, which correctly permits tightened original boxes. Exact signed row scales are checked on cycles. Every feasible vector has one enumerated chord assignment; leaf equations uniquely recover every tree edge as zero or its positive amount, and residual balance checks complete the proof. Parallel/nonbipartite graphs and cross-component objective terms are correctly retained.
- **Carrier endpoint:** the admitted band has L<=U; inconsistent bands decline. For a truly free carrier, z=a*tau+r is a bijection and the oriented slope is s*k/a. Its sign selects the finite minimizing endpoint. The lift and raw reduced objective g+(k/a)*(zstar-r) are correct for both signs/senses, equality and ranged rows. The full independent objective remainder is preserved. The chapter correctly distinguishes a unique optimal carrier from a unique feasible one and refuses bounded, multiply occurring, nonlinear or implied-integral carriers. Two independent whole-proof reviews of the shared endpoint note exist; the proposer's receipt is not counted as independent.

The previously undefined delta notation and implicit objective-sense assumption were corrected before this approval. The carrier interval condition was made explicit. These were report clarifications; source algorithms and the earlier complete proofs remain unchanged.

## Source scope and evidence check

The chapter matches the reviewed native source: exact scalar degree-two capture; original/current normalized row and finite-side equality; exact fixed-coordinate substitution; complete active and fixed-variable ownership closure; only true mapped FIXED inactive owners; equal current local/global bounds; original/global/local hole and hidden-relation refusal; positive objective-order proportionality; exact binary64 publication; and full native witness checks. It states the pinned unmodified default-plugin/event scope, custom-event refusal, exact-rational-mode exclusion, strong-dual/reoptimization limits and native stop/time polling. Its caps and soft, nonpreemptive publication deadline agree with the code.

The callback and inactive-owner investigations are described as source-scope closures without inventing a supported candidate-only wrong-answer result. Earlier reviews are explicitly superseded. Empty or interrupted covers do not become infeasibility certificates.

I independently reran the ordinary 21 integration groups (34 fixtures) and 12 C++ kernel groups. I checked the author's 12-group UBSan log; I did not rerun that whole sanitizer suite. The final report now makes that distinction explicit. My separate production-source randomized UBSan/oracle checks remain documented in the code review, not substituted for the author's suite.

I verified final clean-marker 5839 evidence for all nine exact-option activations, zero nodes and LP iterations, expected matching primal/dual values, and all 20 repeated off-check solves with exact status/objective/bound/nodes/LP-iteration identity. The chapter labels constructed targets and makes no local solve-speed claim.

The census accounting matches the complete final TSV and manifest: 1,609 inputs=860 necessary raw-dimension exclusions plus 749 reader attempts; the latter are 744 structural declines, two ball_mk2 admissions and three unsupported-tanh reader errors before recognition. Frozen-baseline read/quit checks reproduce all three reader errors. The private deadline alone is disabled for the source census; native stop/time and deterministic guards remain. The chapter correctly avoids treating errors as refusals, the census as held-out data, or the constructed targets as an established full-library speedup.

The decision run and recommendation remain pending, and the feature remains off and unmerged. No performance, novelty or interaction claim is implied by this approval. The parent reports a clean two-pass six-page PDF build; my review independently checked the complete TeX mathematics and evidence statements, not that build execution.


## Final wording-only revision binding

The final chapter SHA-256 is `0160b9435964461db099e043e818b9fd53372196e5879894d6168290cf137e26`, independently verified. Its only change from the completely reviewed `8b72d25a` text replaces the internal phrase “performance measurement and root operational qualification remain separate” with “publication and performance measurement remain pending.” I verified the exact single substitution by reconstructing the previous file and reproducing its full SHA-256. No mathematics, source scope, qualification data or test statement changed. The complete report approval above therefore applies to this final hash without reservation. The parent reports the rebuilt six-page PDF is clean; no PDF build was run by this reviewer.


## Native numerical cancellation clarification and final hash

Final reviewed chapter SHA-256: `a1eea097d29baf0f639230cdfdbf0b428d92b4f0f2ec5bf1b8e5e93f0c6975a8`, independently verified. The added cancellation paragraph is the only change from the approved 0160 text; removing that paragraph exactly reproduces the previous full SHA-256. All earlier whole-report mathematics/source approval remains applicable.

I independently checked the complete new paragraph, stress CIP, commands and both retained logs in `reviewer-publication-cancellation/`. Completing the squares gives sum_i(x_i-1)^2<=0, hence the unique point (1,1,1) even over the reals. Its exact literal objective 10^16+1-10^16 is 1 and is exactly binary64-representable. Both the frozen baseline and candidate logs report objective/primal/dual 0 at that same point; the candidate log confirms all three feature fixings. These are inherited numerical reporting values, not the exact proof value.

I also rechecked the final production publication code: `answer.value.exactDouble()` is a representability guard, while `SCIPsetSolVal`, native solution submission and `SCIPfixVar` publish coordinates. The exact answer value is not installed as a native objective bound. Thus the feature preserves the mathematically correct unique optimal assignment in this stress case; this observation does not withdraw the source approval or require a new guard. The paragraph correctly states the numerical limitation and does not claim a feature-only wrong-answer regression or a speed result. The source remains clean 5839/source 216becd0; qualification records are unchanged.

Verdict: **the complete report approval extends to final hash a1eea097 with no remaining finding**. The parent reports the rebuilt six-page PDF is clean; this reviewer independently inspected the TeX and stress evidence, not the PDF build execution.
