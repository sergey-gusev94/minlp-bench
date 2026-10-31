# Independent mathematical and adverse-arithmetic review r1

**Verdict: REQUEST_CHANGES. Assigned scope completed unconditionally.**

The reviewed subject is `REVIEW-SUBJECT-r1.json`, SHA256 `2d61138ac011321bb8615afbb986699e111a751eeb3a16d254fffe8327844c3d`. All 44 subject entries match their byte counts and hashes. Because the author issued r2 during review, superseded r1 entries were verified against the retained `history/review-subject-r1/` bytes. Those files were read as evidence; no author or archived program was executed.

## Required finding M1: objective sense is applied twice at the witness boundary

`report-theory.tex:40–44` defines `f` after multiplying the original objective by the sense sign. Thus `f` already denotes the normalized minimization objective. Line 277 then defines the exact witness value as `q = sigma*f(z)`. For maximization that applies the sign twice. The subsequent interval and public objective/bound formulas therefore do not follow from the definitions.

This can produce a false certificate, rather than merely a weak bound. Maximize the original objective `F(x)=-x` on `[0,1]`, with the redundant row `x<=1`. The normalized objective is `f(x)=x`. Price `lambda=1` gives the valid lower floor `L=min(2*x-1)=-1`. The exact original witness `z=1` has normalized value `f(z)=1`. The erroneous formula instead gives `q=-1`, so `L=q=U=-1` appears to close at zero tolerance and the stated public mapping publishes objective and bound equal to `1`. The original maximum is `0`, and this witness has original value `-1`.

Use distinct original and normalized notation, for example `v=f(z)=sigma*f_original(z)`, `U=D_+(v)`, and compare `L<=v`. Retain the existing public mapping and delivered-endpoint gap contract with that normalized value. The source plan already requests the normalized objective correctly. The existing r1 max fixture assertions verify coordinate values but do not exercise this witness/publication sign composition; an explicit arithmetic regression should cover it.

## Completed mathematical coverage

- Checked the weak-duality derivation, inequality price sign, free equality prices, constants, full objective accounting, containing product domain, original-global versus restricted-node scope, and the distinction between a missing finite price bound and original unboundedness/infeasibility. Empty domains correctly decline this certificate.
- Checked positive, zero and negative curvature; continuous closed, singleton and absent sides; integer hulls, fractional sides, empty lattices, negative vertices and ties; Binary intersections, emptiness and singleton outcomes. Strict finite continuous sides preserve the closure infimum without producing an excluded witness. Strict integer sides use `floor(lower)+1` and `ceil(upper)-1`. No new native strict-domain grammar is inferred.
- Checked endpoint derivative tests and increasing forward differences, including their equality/tie cases. They can avoid optional oversized vertex construction but cannot repair required source or arithmetic failure.
- Checked bounded-rational requirements for unreduced intermediates, nonzero tiny coefficients, sign decisions on absent sides, and the illustrative oversized-vertex example. Unbounded Python Fraction fixtures are correctly separated from the proposed native bounded kernel.
- Checked outward rational export on both signs, min/max endpoint reversal, exact-witness versus tolerance-feasible primal roles, `L<=v`, and the distinction between exact objective equality and a closing delivered-endpoint gap. The previously accepted interval theorem itself is reused unchanged, not reopened; M1 concerns its new application.

## Source-bound arithmetic and comparators

The four JSON source maps and raw NL files match both the packet bindings and the prior complete independent source-map review. No new decoder, corpus scan or source-model search was used.

- `st_miqp3`: `lambda=3` gives `r=(-12,0)` and floor `-6`; witness `(1,4)` is exactly feasible with value `-6`. The continuous minimum is also `-6`. Zero price gives `-3*10^15` on the original box, or `-36` after the separately proved row projection. The finite `10^15` side stays finite. These are analytic fixture facts, with no new continuous strength or native solve claim.
- `st_miqp2`: zero-price continuous and integer floors are `-209/16` and `-12`. Fixed integer coordinates `(1,4)` and Binary means `(1/10,1/5)` have zero expected residual in every row and expected objective `-28/5`. Each coordinate infimum is bounded above by its corresponding expected tilted cost, so this proves the stated ceiling for every independent-coordinate price vector without requiring dual attainment. The disjoint on/off calculation at demand price `6` gives block minima `-1` and `-27`, hence floor `30-1-27=2`. Exact witness `(1,4,1,1)` attains `2`. Disjointness, capacity rows and selector charges are essential and are stated.
- `st_miqp1`: zero floor is `0`; on the authenticated Integer `[0,1]` domains the exact identity `x^2=x` makes same-price integer replay equal to the already available linearized box comparator.
- `ex2_1_1`: finite-box concave zero-price floor is `-49/2`, equal to the sum of term-image minima. The all-one minimizing box point violates the resource row. This lower bound is not a primal witness or a nonconvex solver qualification.

## Independent evidence and limits

`independent-r1.py` is a fresh stdlib data/arithmetic reader. Its 1,147 checks passed, including all 44 subject bindings, 500 synthetic finite integer-domain cases, Binary and strict-side cases, unbounded-side sign cases, derivative/difference identities, specified source witnesses and closed-form source arithmetic, directed delivery, and bounded-intermediate examples. Its finite enumerations concern only small synthetic theorem fixtures. The author's script was inspected statically; the existing `math-checks.json` has 793 unique passed assertions and the declared 660 grid comparisons. It was not regenerated by running the author program.

The review covers all assigned new mathematical and arithmetic work and affected application of the accepted interval contract. It does not qualify native arithmetic, extraction, mutation/lifetime, runtime activation, numerical optimization, source-model solving, completion policy, performance, whole-backend behavior, or actual ROOT report integration. No solver import/build/solve/test, archived or author program execution, remote action, Git/shared-repo mutation, corpus scan, or child agent occurred. Writes are confined to this review directory. `ready_for_code=false` and `actual_report_integration_reviewed=false` remain required.
