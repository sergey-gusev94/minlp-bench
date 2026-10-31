# IM10: convex on/off-star attainment certificates

IM10 supplies a sufficient exact global-optimality certificate and a lower-only bound. It is not a complete mixed-integer optimizer. This packet rederives the method, runs the previously unrun rational tests, adds proved proposal/cost improvements and binds one complete official source. Both native implementations and performance measurements remain NOT STARTED; `ready_for_code=false`. Mathematical acceptance is determined by two final independent whole-packet reviews; native source/cost readiness is deferred separately. No older review or notes HEAD releases code.

The consequential source/native gate is in `source-native.md`, with immutable inputs and actual results. One positive original model, st_miqp4, closes exactly. Both frozen solvers already solve it quickly; no substantial speed gain has been established. The result is a useful reviewed source/cost deferral with exact theory and a small reopening diagnostic, not an assertion that no broader useful source exists.

## Model, scope and antecedents

There are n feeds and one sink s. Each has independent coordinates y_i∈{0,1}, 0≤x_i≤U_i y_i. The complete minimized objective is

F(x,y)=C+Σ_i(h_i x_i²+c_i x_i+f_i y_i),

with h_i≥0, U_i>0; feed weights a_i>0. Coupling is r(x)=x_s−Σ_feed a_i x_i−d≤0. Additional original constraints and tighter original domains may be retained for full attainment checks; relaxing them only enlarges the set used to compute a bound. c,f,d,C may have either sign. Every function must be defined on the admitted domain. Blocks have distinct selectors; sharing selectors invalidates the independent-block equality unless a new grouped subproblem is proved. No mutable parameters or hidden source semantics may be omitted.

The copied prior kernel deliberately supports the narrower rational h_i>0 class, 1–127 feeds, ≤32 additional affine rows. The mathematical linear-cost case h_i=0 is derived below but is not newly added to that kernel. Rational inputs have no transcendental numerical assumptions.

The underlying tools are standard Lagrangian weak duality and separable minimization (Boyd and Vandenberghe, *Convex Optimization*, chapter 5; primary author slides at https://web.stanford.edu/~boyd/cvxbook/bv_cvxslides.pdf). Perspective convexification is established prior work; see Bestuzheva, Gleixner and Vigerske, *A Computational Study of Perspective Cuts*, https://arxiv.org/html/2103.09573v1, section 2, and published DOI https://doi.org/10.1007/s12532-023-00246-4. No mathematical novelty or historical speed transfer is claimed. The specific sufficient saturated-star proposal is the historical r1391/r1393 pair; exact current copies, earlier proof and bounded disposition review are pinned under `inputs/`. The book PDF request timed out; the author slides and paper HTML were accessible. The proofs here are direct and do not depend on unverified strong duality or any source's timing claim.

IM10 differs from JC08's attractive concave-leaf/min-cut discrete reduction: active costs here are convex and continuous, with signed fixed charges. It also differs from DC01's PSD/Schur and set-function structure: this scalar pricing certificate needs neither a Schur complement nor submodularity. The measured finite-integer diagonal, integer-QP/ellipsoid, finite-fiber, cardinality/count, energy, Potts and transport topics use different domain/row contracts; none licenses this mixed continuous source. In particular, positive integer diagonal admission cannot represent x=0 or independently activated continuous intervals. Ordinary perspective cuts are a real stronger alternative at closure, discussed below; IM10's possible advantage is early cheap certification, not a new superior hull.

## Exact one-block minimum and lower bound

For tilt t define b=c+t. The off value is 0 at (x,y)=(0,0). The active cost is f+hx²+bx on [0,U]. For h>0 its minimizer is z=clip(−b/(2h),0,U), since the derivative 2hx+b increases and changes sign there if interior. Thus

m(t)=min(0,f+hz²+bz).

For h=0 use z=U when b<0 and z=0 otherwise; ties can use either endpoint. This also yields m. Active zero costs f and can beat off when f<0. Never replace y by 1[x>0]. Nonpositive linear slope, endpoint stationarity and active/off ties cause no ambiguity in the value. The prior kernel evaluates off, active zero, cap and any interior stationary point; clipping first needs only one active evaluation plus the off comparison. The formulas agree exactly. No roots or combinatorial enumeration are required per block.

For any exact λ≥0 set

L(λ)=C−λd+Σ_feed m_i(−λa_i)+m_s(λ).

For every original feasible point, independent block minimization gives L(λ)≤F(x,y)+λr(x)≤F(x,y). This is weak duality with a specific sign convention. Additional original rows cannot invalidate the floor: they remove feasible points, while the minimization defining L relaxes them. If the feasible set is empty, L remains a vacuous lower bound, not a proof of infeasibility.

If a **complete original feasible** point p has F(p)=L(λ), p is globally optimal. The exact nonnegative gaps

F(p)−L(λ)=Σ_i(q_i(p_i)+λr_i x_i−m_i(λr_i))−λr(p),

use r_i=−a_i for feeds and r_s=1. Each summand and −λr(p) is nonnegative. Equality therefore implies every block minimizes its tilted cost and λr(p)=0. Conversely those conditions plus complete original feasibility imply attainment. Approximate primal/dual proposals, multipliers and statuses have no such authority until this replay succeeds. No uniqueness is asserted.

A bound alone can be exported without an attainer, and a local-block bound can be useful: if the **complete original objective** is exactly C+Q_star+R, and R≥ρ on a containing original domain, C+L_star+ρ is valid, where L_star excludes C. Extra constraints can be relaxed; omitted costs and constants cannot. Variables or fixed charges shared by independently priced blocks require disjoint accounting or a new joint subproblem. This packet qualifies no such embedded native case.

## Improved sufficient proposals and exact multiplier intervals

Retain independent verification and separate discovery from authority. The historical producer tries feed capacities, all selectors one, with sink flow t=d+Σ a_i U_i. It returns unknown if t∉[0,U_s]. If 0<t<U_s, sink stationarity proposes λ=−(2h_s t+c_s); replay still has to compare each active cost with off and check all original rows.

Define the feed lower endpoint

ℓ=max(0, max_feed (2h_i U_i+c_i)/a_i, max_feed (h_i U_i²+c_i U_i+f_i)/(a_i U_i)).

A feed capacity is the tilted active minimum iff its derivative there is ≤0; it beats off iff its tilted value is ≤0. These are exactly the two feed inequalities in ℓ. At t=U_s, the sink gives upper endpoint

u=min(−(2h_s U_s+c_s), −(h_s U_s²+c_s U_s+f_s)/U_s).

The all-capacity point has a certifying multiplier iff ℓ≤u, apart from additional original restrictions. Use λ=ℓ and replay. Positive U and a justify every denominator.

**Improvement 1: zero-price witness first.** At λ=0 independently choose an off/active block minimizer by the clipped formula. If that complete point satisfies the coupling and every extra row, F=L(0), proving optimality. This O(n) sufficient check catches independent/interior/off optima missed by all-on saturation. An arbitrary deterministic tie choice may fail despite another feasible tied point; failure remains unknown. Do not enumerate 2^n tie assignments by default.

**Improvement 2: handle t=0 by its correct interval.** An active zero sink minimizes its active quadratic iff c_s+λ≥0, and beats off iff f_s≤0. Therefore when t=0 and f_s≤0 choose λ=max(ℓ,−c_s), with no finite upper endpoint. This repairs the old producer's unnecessary zero-sink stationarity equality. With feed (h,c,f,U,a)=(1,0,0,1,1), sink (1,2,0,2), d=−1, the historical λ=−2 proposal fails; λ=2 certifies feeds at 1 and sink zero with value 1. The prototype implements these two cheap checks and otherwise retains the historical producer; it makes at most three public kernel calls on trusted fixtures, without claiming one shared production budget.

**Improvement 3: certify any specified all-active rational point by one interval intersection.** Let β_i=λr_i and suppose y_i=1, 0≤x_i≤U_i for every block. For x_i=0 require c_i+β_i≥0 and f_i≤0. For 0<x_i<U_i require 2h_i x_i+c_i+β_i=0 and h_i x_i²+(c_i+β_i)x_i+f_i≤0. For x_i=U_i require 2h_i U_i+c_i+β_i≤0 and h_i U_i²+(c_i+β_i)U_i+f_i≤0. These are necessary and sufficient: convexity makes the derivative conditions characterize the active minimum, and the value comparison covers off. All are affine inequalities/equalities in λ with rational coefficients. Intersect them with λ≥0. Check r(p)≤0 and restrict λ=0 if r(p)<0. This yields a possibly empty closed rational interval, a singleton, or an unbounded interval. Check all original extra rows separately. Any rational member then certifies the given point; no global source infeasibility conclusion follows from an empty interval. `point_interval` is a trusted-fixture implementation of this exact test, including explicit point-length guarding. It does not handle arbitrary off-block intervals or replace full source certification.

The source st_miqp4 already succeeds under the old saturated interior proposal; no speed credit is assigned to these improvements on it. The seeded 120-model panel is a mathematical regression panel, not a prospective native affected set. Its zero-price stage succeeds frequently because those small instances often have independent feasible minima; 101 certified fixtures do not predict native reach or speed.

## Limits and genuine nonattainment

A feasible optimal point need not attain any L(λ). Consider one feed (1,0,1,1,1), sink (1,−3,0,1), d=C=0. If the feed is off then both flows are zero and the best value is 0. If it is active, the optimum uses x_feed=x_sink=3/4 and costs 2x²−3x+1=−1/8. For fixed feed x≤1, the sink cost x_s²−3x_s is strictly decreasing on [0,x], justifying equality of the flows. At λ=2 the feed has tied minima off at zero and active at one, while sink uniquely minimizes at 1/2; L(2)=−1/4. A half mixture of the feed's two minimizers, and sink at 1/2, satisfies the coupling and has averaged objective −1/4. Evaluating the independent Lagrangian at this mixture shows L(λ)≤−1/4 for **every** λ≥0. Hence max L=−1/4<−1/8 and no multiplier can certify the original optimum. The certificate is sufficient, not complete, even without extra rows.

Another boundary: feed (1,0,0,2,1), sink (1,0,0,1) and d=0 have zero optimum; all-on saturation has sink t=2>1 and declines. The zero-price improvement certifies zero. Additional rows can also destroy attainment without invalidating L: feed (1,0,0,1,1), sink (1,−6,0,3), d=0 have L(4)=−4 at flows 1,1. Add x_feed≤0; the original optimum becomes 0 while the same relaxation floor remains −4. The full original row must reject that witness.

## Existing convexification and improvement dispositions

For one block, the closed convex epigraph hull is t≥h x²/y+cx+fy, 0≤y≤1, 0≤x≤Uy, with the closed value at (0,0). For y>0, writing the point as y times the active point x/y plus 1−y times off proves this hull value: Jensen gives the active lower bound, and that two-point representation attains it. At h=0 the same affine formula holds. The infimum of any linear functional over a set equals the infimum over its convex hull, so its Lagrangian block minimum is unchanged by this hull. Therefore every feasible point of the full block-perspective relaxation has objective ≥L(λ), for every λ≥0. Thus IM10's scalar floor cannot exceed that full convex relaxation's optimal value. We do not need a general strong-duality/finite-dual-attainment claim, nor assume finite native cuts realize the hull.

| Variant | Disposition and reason |
|---|---|
| Clip before evaluating the active minimum | Proved O(n) reduction from up to three active evaluations to one; fixture checked. Not silently patched into the historical snapshot. |
| Zero-price first; zero-sink interval; all-active point interval | Included as proved substantial recognition improvements with exact fixtures; no native timing credit. |
| Multiple checked prices | Taking max of already valid floors is safe, including λ=0; selecting approximate native duals as proposals is safe after exact sign/floor checks. Production work deferred to source/cost diagnostic. |
| Scalar dual bisection/subgradient | L is concave as an infimum of affine functions. At a minimizing block tuple the residual is a supergradient. Price search can improve a floor but cannot remove the exhibited duality gap; switching thresholds may be irrational. No unproved exact rational optimizer or libm certification. |
| Full active-mask enumeration | Exact fixed-mask convex QPs are possible, but 2^(n+1) masks lose the cheap sufficient-certificate contract; no hard source justifies it. Tiny enumeration retained only as an independent checker. |
| Shared selectors, many coupling rows, nonlinear residuals | Need joint minima/new numerical and ownership proofs. The scalar formula is not admitted by relabeling. No native target justifies that expansion. |
| Node-local variant or cached bounds | Can use tighter containing domains only under that node's scope, with complete domain/source identity; not a root global certificate. No cache/framework added. |
| Perspective strengthening | Established alternative; native route must be checked individually. Full hull dominates these scalar floors, while cheap early attainment can still avoid solver work. |

No claim of future unimprovability follows. These choices favor the simplest proved method for the diagnosed opportunity.

## Arithmetic, output, costs and refusal

The copied prior kernel validates exact builtin tuple structure and builtin int/Fraction scalars before comparison/arithmetic; booleans, floats, subclasses and corrupt Fraction components are refused. Problem components have ≤256 bits; witnesses/multipliers/arithmetic results ≤4096 bits; ≥1 and ≤200000 logical work units per call; ≤128 total blocks/32 dense affine rows; ≤1 MiB full canonical problem binding. All phases of each public prior call share one work/deadline object. Its None or Refused proves no infeasibility. `verify` independently reconstructs the floor and complete supplied-problem feasibility/objective equality without calling the producer; it catches refused malformed/resource-limited data and returns False. Explicit comparisons remain effective under Python −O. Input byte binding records the entire supplied problem, including C and rows; it does not prove the caller included every original source row.

Rational operations are exact. At a successful export a lower-only value must be rounded downward to native binary64, rejecting overflow/sentinels/NaN and keeping objective sense/offset units. An original point with nonrepresentable rationals cannot be rounded and called exactly feasible; reconstruct a native representable point and recheck all original constraints/objective with validated arithmetic, or retain only the floor. Directed objective upper/lower bounds and the solver's actual gap rule are separate from literal equality. No ordinary floating-point residual tolerance proves the exact theorem. SCIP's unbounded nlobjvar epigraph can be set to the checked nonlinear objective for a full solution; this does not bound general slack. No product/graph-box/slack substitution is part of IM10.

For n+1 blocks, one λ requires O(n) rational field operations and O(n) storage if retaining a witness (O(1) accumulator beyond stored source for value only). Dense extra-row replay adds O(mn); sparse original replay should cost O(total original row nonzeros). Validating/binding the full source costs at least its input length S; source extraction cannot be hidden as free work. An all-active point interval adds O(n) field operations; the finite proposal sequence adds a constant number of scans, and a k-price improvement adds O(kn). Native primal output needs all original coordinates and required auxiliaries, Ω(N_original), even for an embedded star.

Arithmetic-operation counts are not bit complexity or wall time. With bounded intermediate B-bit rationals, addition/product/division/comparison use integer multiplication and gcd, conservatively polynomial in B (schoolbook O(B²) arithmetic, with extra gcd factors). Sequential sums can grow denominators by O(nB) bits without result caps; the 4096-bit cap can refuse before completion. Each capped operation can form temporary components roughly twice the operand bound before validation; cooperative deadlines do not preempt a running integer operation/serialization. The full binding and dense rows occupy O(S) bounded bytes, with temporary serialization allocations. The improved fixture helper has finite attempted scans but no hardened hostile-input deadline/work API; it is research evidence, not production code. A native port must carry one inherited budget through recognition, pricing, full replay and publication, fail closed on exhaustion and preserve the ordinary solver.

## Evidence and reproducibility

All commands below run from this assigned directory, with PYTHONDONTWRITEBYTECODE=1 when regenerating results. No global verification or CI was run.

- `python checks/run_prior.py` and `python -O checks/run_prior.py`: copied 15 prior unittest methods pass, including strict payloads, exact active-face reference, offsets, extra rows, work/size/deadline boundaries and tampering. Logs are `evidence/prior-tests*.txt`. The retained README/test docstring correctly remains historically UNRUN; these new dated receipts supersede that status only for these exact copies.
- `python checks/run_math.py` and `python -O checks/run_math.py`: PASS. Three previously missed examples repaired; linear endpoint cases; genuine star duality gap; 120 seeded tiny models against independent exact selector/coordinate-face enumeration; 480 lower-bound comparisons; 101 improved proposal certificates; 375 exact interval/grid equivalence checks; all six original st_miqp4 coordinates/four rows/full objective checked and independently optimized. Logs and structured results are in `evidence/`.
- `python checks/source_scan.py`: 1609 byte identities; seven header-selected attempts, four successful exact parses, one complete star candidate. Census is bounded source investigation, not native admission/absence. Full failed/limited cases are retained.
- `python checks/verify_artifacts.py`: verifies pinned input copies and native/corpus identities without solving. See its receipt.
- Native commands/environment/settings and actual return codes are in `evidence/discopt-command.json`, `scip-command.json`, and failed `scip-initial-command.json`; scripts/settings and raw outputs are retained. Observers run sequentially, use no feature rows/bounds, and do not mutate solver trees. No fresh build occurred. Local one-run wall numbers are descriptive, not speed evidence, candidate activation or OFF checks.

The independent tiny reference enumerates every selector mask and lower/upper/free coordinate face, then inactive/active coupling. For free coordinates it solves diagonal KKT equations with rational λ; if coupling is active its denominator is Σ_free r_i²/(2h_i)>0 unless there are no free coordinates. Every optimum has a minimal face and is stationary there, so enumeration includes it; accepting extra feasible nonstationary boundary points cannot lower the actual optimum. It supports ≤3 blocks without extra rows. New fixtures with extra rows use direct feasibility/theorem arguments rather than pretending this reference covers them.

`inputs/manifest.json` pins notes HEAD for context and exact bytes separately; HEAD alone is insufficient for untracked research. The earlier source-disposition acceptance is scoped to chapter37's statements, not to the kernel, native ports or this packet. The adverse addenda record preserves assertion-removal hazards, omitted dependency/readback requirements, rounded-vs-exact feasibility and historical incomplete/timing limitations; no old speed result is imported. Whole-packet reviews bind the same final `subject-hashes.json`; failed reviews/correction responses, if any, remain in `reviews/`. Final `seal.json` binds receipts and reports mathematical acceptance separately from `native_source_cost_ready=false` and `ready_for_code=false`.

The remaining practical work is one complete cost diagnostic on the genuine source, then a harder structurally admitted source if needed. Root must integrate, build, read back and independently check the actual published shared report before releasing even a conditional solver author. Shared report/production/PR/dispatch/default/tag/merge changes were neither needed nor made.
