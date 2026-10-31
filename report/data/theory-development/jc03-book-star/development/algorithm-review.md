# JC03 algorithm, arithmetic and substantial-improvement development review

This is a development contribution, not an independent final whole-packet review. I read the entire current near-linear note, its entire `algorithm.py` and `check.py`, the acceptance receipt, the positive-star note (including Proposition 4), notes `AGENTS.md`, and campaign `cuts-preflight.md`. No source file was changed, no solver was executed and no note checker was run. The only write is this memo. Algebra below was re-derived from the displayed expressions. Source acceptance remains evidence about its stated older scope, not acceptance of the new report.

The inspected near-linear note/code/check hashes agree exactly with the current acceptance pins:

- `note.md`: `2e886af62342b4d9820b95f038490322c4514192e5cc1ded69f57b570cd95986`.
- `algorithm.py`: `66f487e6f789f927a75a290d780ec678f114834e1711578e144517c08469cbf3`.
- `check.py`: `46f833ea24a5e812c1f455925e7f026dde7907a540b832e5e222d4c51928230e`.
- `parent-checks/nearlinear-book-acceptance/acceptance.json`: `bf0a47151e773a11e4513dc1b082eca5596ff8414b33b89bdb674dd53c781cf1`.
- `positive-star-followup/note.md`: `5e802c9d72ccc3c1424699916852759de9049d86c09fca9bcfad2e415b627052`.

All these relative scientific paths are under `/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/`. The receipt explicitly accepts repeated-role separation, near-linear rational-operation counts, practical rational recovery, and promise-only distinctness; it expressly excludes hull completeness, near-linear bit time and solver speed claims. The stale provisional author header is not its current acceptance status.

## 1. Exact global reduction and source audit

Let the fixed copositive form be

`h = a r²+2b rs+c s² + Σ_j[d_j z_j²+2(e_j r+f_j s)z_j]`, with four roles and `d_j>0`.

For complementary hubs set `r=α(1-t),s=βt`. At a rational query put

`Hrr=1−2p+u, Hrs=p−u, Hss=u`.

A positive leaf literal has `(A,B,D)=(m−V,V,Q)`, and its complement has `(1−p−m+V,p−V,1−2m+Q)`. These formulas are direct expansions of `(1−t)ℓ,tℓ,ℓ²`; they remain query formulas even when the query is outside the actual hull. Repeated physical indices cause no cross-leaf terms, so every such assignment is valid at atoms. Physical leaf-square coefficients sum nonnegative `d_j γ_j²`.

The complementary-hub center-square coefficient is `κ=aα²−2bαβ+cβ²`. Graph validity requires no sign restriction; upward-square-epigraph validity requires `κ>=0`. Copositivity gives `a,c>=0`. Thus all nonnegative scales are epigraph-valid when `b<=0`, including the two-band seed. This sign test concerns the expanded physical square coefficient, not the coefficient of `rs` in the source form.

The exceptional literal-square cases must precede division. If `D<0`, set one role scale to one and both hubs to zero to obtain the valid violated square row `d_j D<0`. If `D=0` and an endpoint coupling `e_j A` or `f_j B` is negative, use that hub endpoint, with hub cost `C`: if `C<0`, use the hub-only row; otherwise set the role scale to `(C+1)/(−2L)` and get value exactly `−1`. Endpoint center curvature is `a` or `c`, hence legal. If both endpoint couplings are nonnegative for every applicable role, this zero-square candidate cannot improve any scale choice and may be discarded. A policy that merely refuses zero squares is sound, but loses this explicitly characterized coverage.

After screening, all useful `D` are positive. With hubs zero the value cannot be negative. Normalize by `α+β>0` to `α=1−x,β=x`, and scale every `γ` by the same positive factor. There is no omitted infinite-ratio case: `x=1` is the hub endpoint.

For each role and literal define

`L_ji(x)=e_j(1−x)A_i+f_j xB_i`,

`λ_ji(x)=−L_ji(x)/sqrt(D_i)`, and `E_j(x)=max(0,max_i λ_ji(x))`.

The optimal role scale is `γ=max(0,−L)/(d_jD)`, and its gain is `−max(0,−L)²/(d_jD)`. Because assignments may repeat, roles minimize independently. Hence global pricing is exactly minimization of

`F(x)=aHrr(1−x)²+2bHrs x(1−x)+cHss x²−Σ_j E_j(x)²/d_j`.

Using `max |λ|` would be wrong: positive `L` has minimizer zero. The explicit zero line is needed.

Each upper envelope has at most `N+1` pieces (`N=n` or `2n`). Sort normalized slopes, retain the greatest normalized intercept at a tied slope, then use an intersection stack. The active slope increases; every retained line is pushed once and popped at most once. Discarding a line active at a singleton tie does not change values. The four envelope event sets have `O(N)` total size. On a merged cell, squaring each active line cancels its single normalizing radical, giving a rational quadratic. Its minimum on that closed cell is attained at an endpoint or, if its leading coefficient is positive, at its rational vertex when admissible. Linear, constant and flat cases use endpoints. In generic epigraph mode insert the at-most-two roots of the rational quadratic `κ(1−x,x)` and examine legal intervals and legal isolated knots separately.

The inspected prototype follows these steps. Its sign-aware one-radical and two-radical comparisons are correct: if `X=A+B sqrt(D)` has sign opposite to `Y=C sqrt(E)`, then `sign(X+Y)=sign(X) sign(X²−Y²)`, and the squared difference contains only one radical. Same-sign cases and zero summands must be handled first. A line intersection lies in `Q(sqrt(D_iD_k))`; comparing two intersections needs only two radicals. The rationalization zero-norm branch is sound because then the radicand has the explicitly recoverable rational square root `abs(w/z)` and the original unequal-slope denominator is nonzero. No accumulated field extension or general sum-of-square-roots oracle occurs.

For the fixed number of roles, decision and algebraic witness construction therefore use `O(n log n)` rational/index operations and `O(n)` rational words. Let `B` bound the bit lengths of all input rational numerators/denominators, including fixed-form data. Each event, comparison, cell polynomial and vertex uses a bounded number of input entries and bounded-depth rational operations, so its rationals have `O(B)` bits, with a constant depending on the fixed role count. There are no cumulative sums over `n` entries in a cell polynomial. A convenient conservative bit formulation is `O(n log n T_rat(CB))`, where `T_rat` bounds a bounded number of exact rational operations including normalization; polynomial total-input bit work follows without a near-linear bit-time claim. Storing the diagrams costs `O(nB)` bits, and the sparse returned row has a constant number of coefficients with polynomial bit length plus four `O(log n)` index records.

For graph mode or `b<=0` epigraph mode, fix a winning assignment at a negative global point and reprice it. At most four rational sign-change roots of its `L_j` split the interval into five rational cells. Check at most six distinct endpoints and five admissible convex vertices: eleven distinct points, not necessarily eleven helper invocations. Every recovered scale and row coefficient is rational. This independent repricing can return a different parameter than the negative algebraic envelope event; it preserves violation and family membership.

## 2. Supported improvement: rational recovery also for generic positive hub coupling

The source deliberately stops at algebraic output for the restricted complementary-hub epigraph family when `b>0`. Rational recovery is still possible with polynomial bit work, although the unchanged `O(n log n)` rational-operation recovery claim should not be made.

After fixing a violating assignment, form its rational clipped quadratics `F` on each of its at-most-five rational clipping cells, together with the rational `κ(x)=a(1−x)²−2b x(1−x)+cx²`. Subdivide each cell at the real roots of `F` and `κ`, sorting quadratic-radical records exactly and coalescing equal roots. Test rational endpoints directly. On every remaining open cell both signs are constant. Any cell with `F<0` and `κ>=0` admits a dyadic rational interior point, whose two signs can then be checked with rational arithmetic. The returned leaf scales remain rational.

Why a negative legal point cannot be missed by the open-cell step: `κ` has positive leading coefficient `a+2b+c` when `b>0`, with `κ(0)=a>=0,κ(1)=c>=0`. Its legal set consists of intervals touching box endpoints, possibly together with isolated endpoint components. Any isolated legal component is at rational `0` or `1`; there is no irrational isolated legal component of a convex quadratic superlevel set. Strict negativity at an irrational legal boundary extends by continuity into its adjacent legal interval. Roots of `F` themselves have value zero and cannot be the sole location of a strict violation. A rational clipping knot has been checked separately.

For a finite algorithm, isolate adjacent distinct algebraic endpoints in disjoint dyadic intervals and take a dyadic rational between them. With `B`-bit rational quadratic coefficients, those degree-at-most-two endpoints have magnitudes at most `2^{O(B)}`. A nonzero difference of two such roots has degree at most four. After clearing denominators, its nonzero algebraic norm has denominator at most `2^{O(B)}` and its other conjugates have magnitude at most `2^{O(B)}`. Thus the separation is at least `2^{−O(B)}`. Exact equality must be detected before refinement. Only `O(B)` dyadic refinements are needed, and the output rational has `O(B)` bits. This establishes a polynomial-bit extension, with an additional bit-length-dependent number of operations, not the source's constant-work rational-recovery theorem. No implementation of this extension was written or tested in this development task.

For this campaign's fixed two-band seed `b=−5/2`, the extension is unnecessary for the initial family; it belongs in the report as a supported general-family extension rather than a production requirement.

## 3. Both hub families and complements

For constant-first-hub cuts `r=α,s=βt`, use `Hrr=1,Hrs=p,Hss=u`; positive literal `(A,B,D)=(m,V,Q)` and complemented literal `(1−m,p−V,1−2m+Q)`. The same elimination, envelope and recovery proof applies. The center-square coefficient is `cβ²>=0`, so all scales are epigraph-valid for every copositive book, with constant-work rational fixed-assignment recovery. The source prototype has no separate constant-hub interface; this is an algebraically proved corollary, not an implementation claim.

For center complementation use `(p,u,V) -> (1−p,1−2p+u,m−V)`; leaf means/squares are unchanged. Leaf complementation doubles the candidate list. Both keep the physical diagonal coefficients nonnegative and use only a constant-factor amount of extra work. Neither requires any leaf–leaf carrier. Constant and complementary hubs should be offered as separate families; no containment or equality of their all-scale families has been established here.

Diagonal rescaling of the supplied form by positive rational role and hub factors, with inverse rescaling of the free nonnegative embedding scales, gives exactly the same all-scale family. Multiplying the form by a positive scalar also adds no strength. It can improve coefficient handling for a fixed finite scale grid, but should not be called a stronger complete family. Setting every leaf diagonal to one would require irrational coefficients when `d=3`; the rational two-band representation is preferable for exact fixed repricing.

## 4. Simpler exact proposals and complete alternatives

A material practical improvement is to allow an exact rational grid proposer. For each of a bounded number `G` of rational `x` values, screen nonpositive squares, compute `L` exactly, and compare the positive scores `max(0,−L)²/D` using rational cross-products. For each role keep a maximizing literal, allowing repeated indices. Send each resulting assignment to the independent fixed-embedding all-scale repricer. This uses `O(Gn)` rational operations, a constant number of sparse candidates per grid point and no radical arithmetic. It is complete over assignments at each tested parameter; after repricing it is complete over all scales of every proposed assignment. It remains incomplete over all embeddings and all parameters. An exact-grid negative result is not a global no-cut certificate. A floating proposer is still a legitimate lower-cost option because exact repricing, not the proposer, owns publication authority.

For genuinely small stars, exhaustive enumeration of `N^4` ordered literal assignments followed by fixed rational repricing is a simple globally complete practical-family separator, using `O(N^4)` rational operations and constant auxiliary storage beyond the query and output. If stopped by a budget, it becomes bounded discovery. Unlike approximate grids, exhaustive completion gives an exact no-cut statement for the searched family. It can serve as a development oracle and a small-degree fallback; it is dominated asymptotically by the near-linear envelope algorithm and should not become an uncapped default for large degrees.

The near-linear complete algorithm is justified when missed-embedding diagnostics or discovery cost show that bounded proposals are materially inadequate on admitted models. Its operation theorem alone does not establish lower solve time. There is no need to implement generic radicals merely to recover validity of a proposed assignment.

A distinct-only global separator on arbitrary queries would require a role-collision assignment constraint, which destroys the four independent envelope reduction. Top-few line levels plus matching may be a route, but were not proved here. This is not an unresolved validity objection to the repeated family: repeated rows are valid and potentially useful even without the full shared baseline promise. Restricting output to four distinct leaves is not needed for safe implementation. No new research into that restriction is required before freezing the supported method.

## 5. Numerical publication, source scope and refusal

The query is the exact rational interpretation of actual stored finite binary64 numbers, not intended decimal values. Exact floating-to-rational capture does not make an incorrect carrier map or an approximate defining equality exact. Every mean, square and product expression must be identified from the original model and the current transformed representation, with all affine coefficients accounted for. A free product-epigraph variable cannot be used as an exact product when its row coefficient has unrestricted sign.

For source bounds `x in[l,u]`, width `w=u−l>0`, the exact normalized moments are `t=(x−l)/w`, `t²=(q_x−2lx+l²)/w²`, and `ty=(v_xy−l_x y−l_y x+l_xl_y)/(w_xw_y)`. Fixed variables can be substituted exactly or rejected; no division by zero. Bounds and transformed definitions must have the authority and lifetime of the proposed row. Local normalization yields a local row unless an independent global proof exists. A root-only initial owner with global bounds reduces this lifetime burden. Carrier aggregation, negation and inactive substitutions must be expanded exactly or refused.

For an exact row `a·z>=b`, choose exported coefficients `a'` and publish a downward-rounded right side `b' <= b+min_box (a'−a)·z`. The minimum is computed coordinatewise from finite, scope-correct ranges, with outward arithmetic or an exact dyadic calculation. This is the correct sign for a greater-than row. It gives `a'·z>=b'` on the range because `a'·z=a·z+(a'−a)·z`. Any later coefficient normalization must be covered by the same directed calculation.

A subtle epigraph issue must be explicit: graph square ranges are finite but epigraph slack can be unbounded. Using `[0,1]` as the range for an unbounded epigraph square is invalid. Two sound options are (i) use actual finite carrier ranges with the correct source authority, or (ii) prove the rounded row on graph atoms using graph ranges and preserve nonnegative exported physical square coefficients so upward diagonal extension remains valid. In option (ii), signs are checked after affine expansion and physical-column coalescing, not merely in the normalized symbolic template. When exact row has zero square coefficient, conversion must not make it negative. For the two-band seed, positive row scaling preserves epigraph signs, but arbitrary coefficient rounding need not.

A rounded row can lose exact-query separation after the directed right-side reserve. Re-evaluate the exported row at the actual query, and require a useful reserve for solver efficacy; this is a performance/admission policy, not an extra validity theorem. Refuse nonfinite input, missing or ambiguous carriers, wrong scope, zero/invalid normalization width, exhausted exact-bit/operation/storage budget, overflow, excessive coefficient range, too-small violation after export, or unsupported algebraic output. Refusal publishes no row and supplies no global no-cut certificate unless the full exact domain was completed.

## 6. Promise and speed limits

The source's four-distinct-leaf consequence uses the separately accepted R15 theorem: the full shared Shor/RLT baseline, including a common dense PSD completion and every leaf–leaf RLT inequality, is exact for the retained star with at most three physical leaves, in its stated graph or epigraph interpretation. A violated valid four-role row on that promised baseline must therefore use four distinct physical leaves with nonzero scales. This does not follow from independent edge PSD/RLT pages. The near-linear reader of `O(n)` star entries cannot verify the dense-completion promise within its claimed operation count. Do not infer that native solver relaxations satisfy it. A caller does not need the promise to use repeated-family valid rows; it only needs it to claim equivalence to distinct-only family separation.

The actual mathematical increment is a coupled sparse valid row over existing star carriers, beyond pairwise consequences and potentially beyond a specified stronger shared relaxation, without adding missing leaf–leaf columns. Constructed gap data establish separation of a named relaxation, not prevalence, native callback reach or solver speed. All-binary stars with represented pairwise tree marginals already have the exact retained star hull; these rows add no strength there. A stronger relaxation is only a plausible mechanism for less branch/LP work. Separator arithmetic, LP density and extra resolve work can outweigh it. Native admission, actual incremental gap and measured whole-solver results remain later gates.

## 7. Disposition summary

- Adopt the rational two-band seed, both leaf literals and both center orientations: elementary validity, modest rational coefficients, no extra carrier types.
- Adopt both hub families as explicit mathematical options: valid nonidentical constructions at a constant-factor cost; do not assume one dominates the other.
- Adopt exact fixed-embedding repricing as row authority, including complete nonpositive-square handling when desired: constant-size rational proof/recovery.
- Adopt bounded exact rational or floating proposal plus repricing as a scoped implementation option: substantially less infrastructure; clearly incomplete discovery.
- Retain near-linear global pricing as the supported complete alternative: justified by actual missed-row or discovery-cost evidence, not by asymptotics alone.
- Retain exhaustive exact assignments as a complete small-star oracle/fallback: simple, but quartic and unsuitable uncapped at large degree.
- Adopt generic positive-coupling rational recovery as a theorem extension with polynomial bit cost: no unchanged near-linear-operation recovery claim and no need in initial seed implementation.
- Treat diagonal rescaling as an equivalent family, not a stronger one; retain rational `d=3` rather than introducing needless square roots.
- Defer arbitrary distinct-only pricing and generic book synthesis: no demonstrated practical need beyond already valid repeated rows, and no new completeness proof supplied.
- Leave normalized efficacy/native speed open for measurement; reject any claim that a stronger row guarantees either.
