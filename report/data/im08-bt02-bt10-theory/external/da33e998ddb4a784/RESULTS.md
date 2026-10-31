# A component section preserves every ordinary endpoint after an objective floor

2026-10-27. **CCFP0–CCFP5, all supporting identities, helpers, examples, cache and cost claims: candidate, 0/2 fresh full independent mathematical/issue reviews.** Accepted dependencies do not supply review coverage for this packet. Repository sources only; no new numerical LP, endpoint optimum, multiplier or basis search.

On the complete retained `sppb0pq` relaxation, a deterministic symbolic partition gives 21 quality-flow components. Deleting every component except one preserves uncut LP feasibility at the declared zero-lower states. Each retained component has a cheap, explicit objective lower bound; all 21 bounds are at least -11310, above the accepted global original incumbent value `J≈-40835.979012843585`.

Consequently, adding any **globally nominal-original-valid** objective floor preserves the joint projection onto q plus any one whole component, when the upper cutoff U also satisfies T≤U. It therefore preserves **all 3,074 ordinary coordinate endpoint values** at that matched eligible state. This includes the 1,363 non-q upper directions left open by LI. The result transfers values already certified at that state; it does not acquire those values. Individual component projections can stay unchanged while the full joint non-q projection shrinks and the economic LP minimum increases.

Deletion, convex interpolation and row aggregation are classical. The candidate contribution is the complete source-specific recognition, 21 explicit section-cost certificates, and resulting all-endpoint scope. No generic novelty, unrestricted OBBT trajectory equality or runtime advantage is asserted.

## CCFP0. Model, components and eligible states

All indices are zero-based raw OSiL indices. Use the pinned full RCE constructor and raw decoder in `sources.json`. The matrix fingerprint is

```
85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec.
```

The complete original model has 1,537 continuous fields and 1,957 raw rows: 804 affine rows and 1,153 definitions `W=q*y`. There are 174 q fields, 210 primitive flows y (including affine-only direct flows), and 1,153 W fields. Each product has one actual primitive partner y and one q. The 115 complete columns `sum_i W_iy=y` belong to 17 disjoint unit q simplexes. The full LP retains all 804 affine rows, 4,612 ordinary McCormick planes, 115 columns and all 174 fixed capacity-RLT rows, including `rlt:0:114`: 5,705 rows. The original objective is `v=c*z`, with 1,203 nonzero coefficients, zero q coefficients and zero constant.

Construct **one symbolic partition**, before reading any q value. In every raw affine flow/quality row whose finite bounds are all zero, replace every W index by its actual y owner for support purposes only. Join all primitive owners in that row, regardless of coefficient signs. Take transitive components. There are 714 such rows, 21 components covering all 210 primitive flows, and no q/flow mixed raw affine row. Assign each W to its partner's component; write Z_C for all primitive and W fields assigned to C. The 21 sets Z_C partition all 1,363 non-q fields. No fixed-q cancellation or proposal-dependent partition is used.

An eligible state R is the uncut LP with:

1. Each q interval a closed subinterval `[l_i,u_i]` of its nominal `[0,1]`.
2. Each non-q box `[0,d_j]`, where `0≤d_j≤nominal_upper_j`.
3. Every raw affine row, complete column and fixed capacity-RLT row retained unchanged. Each of the four ordinary McCormick planes for `W=q*y` is built on the **current** q interval and current primitive box `[0,d_y]`. Independent W upper clipping also fits item 2.

Every generated strengthening is valid for the original graphs: a complete column follows from `W=q*y` and the unit simplex; the complete pool cap becomes `sum_outlets y≤P`, and multiplying by q≥0 gives its fixed RLT row. The checker binds their complete actual supports. No extra rows or positive non-q lower bounds are silently included. R is compact and convex, possibly empty. A later state is covered only if it satisfies these premises. A q box may have an infeasible simplex; that causes no exception to an empty-set statement.

## CCFP1. Whole-component deletion is feasible

For each C define D_C p to keep every q and every field in Z_C, and set all other non-q fields to zero. For every p in an eligible R, `D_C p in R`.

The full raw support gate, recorded by row ID in `scan.json`, is:

| Raw affine role | Rows | Reason deletion is valid |
|---|---:|---|
| q-only unit simplexes | 17 | q is unchanged |
| One component, zero compatible | 735 | 714 homogeneous quality rows and 21 terminal-cap rows are either wholly retained or set to zero |
| Shared resource caps across components | 52 | Each is an upper inequality with nonnegative unit coefficients, so deleting nonnegative fields cannot increase activity |

This exhausts all 804 affine rows. Zero lies in every non-q box. Every column is wholly retained or becomes `0=0`. Every RLT has the checked form `sum W-P*q≤0`, P≥0; deletion decreases its nonnegative W sum while holding q fixed.

For a retained product, y and W stay unchanged. For a deleted product, y=W=0; with q in `[l,u]` and current primitive upper d≥0, its four planes reduce to

```
0≤0;       d*q≤d*u;       -d*q≤-d*l;       0≤0.
```

All hold, including d=0 or l=u. Thus every current plane is covered symbolically. The checker also compares every one of the 4,612 nominal actual planes and all 115 columns/174 RLT rows with their complete templates. These finite checks bind the actual model; the displayed inequalities prove the whole eligible state family.

D_C retains relaxed W inside C and is generally **LP-only**. Original validity of a floor alone does not bound `v(D_C p)`. The independent uniform section-cost certificates below are required for this proof.

## CCFP2. A deterministic cost certificate for every component

For each primitive y with a complete product column define

```
alpha_y = min_i c_Wiy,       beta_y = c_y+alpha_y.
```

For a direct primitive without a column set `alpha_y=0, beta_y=c_y`. Nonnegative W and `sum W=y` give

```
v(D_C p) ≥ sum_(y in C) beta_y*y.                   (1)
```

The committed rule scans literal raw unit-coefficient upper-cap rows. It accepts a cap only if subtracting whole complete columns gives **exactly** `sum_(y in C)y≤K`, with zero coefficients on every other field. If several qualify, choose the lowest raw row ID, not the best K. If none qualifies, the predefined fallback is `sum min(0,beta_y)*nominal_upper_y`. No fallback is needed here; every component has one accepted complete cap. No multiplier optimization, alternate partition or second cost rule was tried.

Let `mu_C=min(0,min_(y in C) beta_y)` and `B_C=K_C*mu_C`. Then

```
v(D_C p) ≥ sum beta_y*y ≥ mu_C*sum y ≥ mu_C*K_C = B_C.  (2)
```

The last inequality uses mu_C≤0. It is uniform over every eligible state because it uses fixed raw caps/columns and nonnegative boxes, without relying on nominal q cancellation or a graph equation.

| Component root | Primitive fields | All non-q fields | Raw cap | K | B_C |
|---:|---:|---:|---:|---:|---:|
| 174 | 14 | 103 | 69 | 206 | -6386 |
| 175 | 10 | 72 | 71 | 137 | -4384 |
| 176 | 11 | 65 | 52 | 172 | -5160 |
| 177 | 10 | 50 | 53 | 290 | -11310 |
| 178 | 11 | 53 | 59 | 20 | -700 |
| 179 | 8 | 59 | 61 | 150 | -4500 |
| 180 | 12 | 85 | 62 | 21 | -735 |
| 181 | 9 | 50 | 63 | 240 | -9120 |
| 183 | 11 | 58 | 68 | 78 | -2886 |
| 185 | 11 | 79 | 65 | 242 | -8470 |
| 189 | 13 | 57 | 67 | 16 | -464 |
| 192 | 7 | 49 | 54 | 63 | -2394 |
| 193 | 9 | 61 | 60 | 287 | -9184 |
| 194 | 10 | 67 | 72 | 7 | -217 |
| 201 | 9 | 48 | 66 | 22 | -836 |
| 202 | 9 | 59 | 70 | 136 | -5032 |
| 205 | 11 | 68 | 55 | 182 | -5460 |
| 206 | 10 | 87 | 56 | 280 | -8960 |
| 218 | 9 | 58 | 57 | 149 | -4917 |
| 219 | 7 | 42 | 58 | 88 | -2816 |
| 256 | 9 | 93 | 64 | 108 | -3240 |

`scan.json` stores every full symbolic support, beta, cap ID, K and column subtraction, plus the predefined primitive-upper and independent-box baselines. Cardinalities are not used as substitutes for coefficient identities.

For a cap activity A_C z and column `col_y=sum W-y`, write
`A_C z=sum_C y+sum_y nu_y*col_y(z)`. The checker replays the full identity

```
v(D_C p)-B_C
 = sum_(Wiy in Z_C) (c_Wiy-alpha_y)*Wiy
   + sum_(y in C) (beta_y-mu_C)*y
   + (-mu_C)*(K_C-A_C z)
   + sum_(column y in C) (alpha_y-mu_C*nu_y)*col_y(z).   (3)
```

Every bound/slack multiplier is nonnegative; column prices are signed. Each identity has **1,537 variable coefficients plus one constant**, all checked, including zero coefficients outside C. These are finite-space certificates, not assertions of optimal section bounds. All 21 B_C are at least -11310, and exact replay verifies `B_C≥J` for the accepted original incumbent J. Its original graphs and all full LP rows are rechecked.

## CCFP3. Projection equality, all endpoints and global floors

Fix one eligible R, finite T,U with `T≤U`, and a component C for which `T≤B_C`. Put

```
K={p in R:v(p)≤U},       B={p in R:T≤v(p)≤U},
Pi_C(p)=(q,z_C).
```

Then `Pi_C(K)=Pi_C(B)`. Indeed, B⊆K gives one inclusion. For the reverse take p in K. If v(p)≥T, keep p. Otherwise CCFP1/2 give `s=D_C p in R` and `v(s)≥B_C≥T>v(p)`. Set

```
tau=(T-v(p))/(v(s)-v(p)),       p'=(1-tau)*p+tau*s.    (4)
```

The denominator is positive, `0<tau≤1`, p' is in the uncut convex R, `v(p')=T≤U`, and Pi_C p'=Pi_C p. The section s itself need not satisfy U. This proves the reverse inclusion. Empty K/B, equality `T=B_C`, `T=U`, and ties at v(p)=T are included; there is no zero division. Compactness is needed for attained endpoints, not for the pointwise projection argument.

If T≤min_C B_C, each individual component projection is preserved. Every field is either q or belongs to a unique Z_C, so both ordinary endpoints of every field agree: `2*1537=3074`. **This does not preserve the joint union of all components.** The constructed points can differ by component, and the economic objective is spread over many components.

For an already acquired, validated exact old support bound and attaining primal in K, choose its component and apply (4); its coordinate objective is identical, and the old outer bound remains valid by B⊆K. Thus its exact value transfers. A feasible approximate attainer preserves its old certified bracket by the same argument. A no-floor dual embeds with a zero multiplier on the added floor. Arbitrary floor-dependent prices do not automatically survive replacing a floor. Old acquisition, encoding and current-state/cutoff validation are still paid. No endpoint optimum is acquired in this packet.

There is a useful uniform interpretation for **globally nominal-original-valid floors**. Let M be the nominal original minimum. The accepted original point proves `M≤J≤B_C` for every C. Hence every globally valid lower floor T satisfies `T≤M≤J≤B_C`. A genuine global incumbent cutoff U satisfies `M≤U`, so T≤U. CCFP3 therefore applies at every matched eligible state, even if that state excludes the particular incumbent point used for the nominal comparison. The component bound is uniform and does not require that point locally.

A floor valid only for a later node can exceed J if the node excludes that incumbent. Such a floor is covered only by the direct `T≤min_C B_C` gate or a separately proved appropriate local comparison; it is not covered merely by the global argument. Global validity is also separate from constructing any particular supplied floor. The fixture below uses the accepted CTR3 original-valid floor; CCFP's interpolation proof does not itself establish original validity.

Matched-state equality does not identify supports across different boxes, rows or U. In particular, installing lower-support updates can create positive non-q lower bounds and destroy deletion feasibility. There is no theorem of equality for arbitrary mixed OBBT trajectories. Additional cuts require their own deletion/section check. Unchanged scalar supports do not imply useless dual information or net runtime savings.

## CCFP4. One exact nominal fixture: joint loss and economic gain

Use only the existing RCE root p and accepted CI original point, at the one nominal state and U=-40835. Recheck the full lower certificate including every finite-box residual, obtaining Lcert, and the root value V with `0<V-Lcert<1e-7`. Set the supplied geometric floor

```
G=Lcert+81/20
 = -499865365815341667911038569027629/10995116277760000000000000000
 ≈ -45462.490180883986.
```

The accepted immutable CTR3 dependency, `reviews/inputs/retained-coupled-cut-retargeting-r1/RESULTS.md`, proves every nominal original-feasible value is strictly greater than G by its gamma 81/20 minor certificate. Thus G is a legitimate global original floor here. Its `artifacts/gap-refinement.json` exact threshold and shared Lcert are pinned and bound by this checker; this helper does not duplicate CTR3's whole minor proof. Acceptance of that dependency supplies this premise, not review coverage for any new CCFP claim. Existing OG+4 validity alone would be insufficient to justify G.

For the single fixture retain the actual component containing flow 303, root 194. The section s=D_194 p has value approximately -130.2383201806014, above U; it is uncut feasible. Formula (4) uses `tau≈0.0000893323836798479` and yields p' with objective exactly G, the same complete q and all 67 fields in Z_194, satisfying all 5,705 rows and 1,537 boxes. The CI point has value `J≈-40835.979012843585≤U` and all 1,153 original graphs pass. Root/section/retarget have 262/17/262 graph failures, respectively, and are LP points, not new original incumbents.

There are four distinct full replayed points: two inherited points and two derived points (section and retarget), with one state and one floor. No endpoint minimizer was proposed or acquired. `fixture.json` stores a compact deterministic handle for the retarget, exact tau/values and point bit/output sizes; dense points can be reconstructed from the pinned root.

The root's whole non-q vector z is in the old projection but not the band projection: its objective is V<G and every q objective coefficient is zero. Changing q while keeping all z cannot repair this. Thus the whole joint non-q projection strictly shrinks, although each individual component projection and every ordinary scalar endpoint is unchanged.

Let L* be the old economic LP minimum (also the old upper-cut minimum, because the root has V≤U). The replayed lower/primal certificates give `Lcert≤L*≤V`. The new band minimum is exactly G by its floor and the attaining p'. Therefore

```
81/20-(V-Lcert) ≤ G-L* ≤ 81/20,
4.05-1e-7 < G-L* ≤ 4.05.
```

This is not an exact old optimum claim. It illustrates an LP economic change invisible to all ordinary endpoint supports, not an acquired original incumbent, objective gain caused by rebuilding alone, or a solver speed result.

## CCFP5. Full paid-work and scope contract

Let N be fields, Y primitive flows, P products, A raw affine rows, C components, Gp pools, H total expanded incidence plus boxes/objective/product data, Hr raw incidence, and Bsrc the total pinned bytes. After decoding, the union-find support partition costs `O((Hr+Y)*Y+N+P)` index/arithmetic work: this implementation uses path compression but no union-by-rank/size, and a find has height at most Y. The remaining row/ownership gate costs `O(H+N+P+Y*Q+Gp*P)`, where Q is total q fields; the additional terms charge its repeated pool/set matching for every complete partner column. The implemented deterministic cap recognition scans raw rows and checks complete column incidences separately for every component: a conservative bound is `O(C*A*(P+N)+C*H+N)`, not a free linear-time adapter. It records all matching cap candidates and selects lowest ID; it does not optimize multipliers. The full cost decompositions add O(C*N+H) coefficient work and O(C*N+H) entries if dense verification vectors are materialized; the stored supports are sparse.

The inherited constructor is separately charged: it searches raw supports per pool and paths per q. A conservative additional charge is `O(Gp*(Hr+A)+sum_g Q_g*P_g+H+N)`, plus sorting, XML parsing, exact-decimal conversion, fingerprint serialization and source hashing. Every helper execution repeats the work it actually calls. The checker currently constructs the model twice (once in structural-scan replay and once in complete certificate/fixture checking); this is disclosed, not amortized away. Its additional RLT-template verification also rescans each pool path list for every q, adding another `O(sum_g Q_g*P_g)` pass beyond those constructors.

Given a trusted decoded eligible state, checking its supplied bound contract costs O(N); rebuilding all current planes costs O(P). A section and interpolation each cost O(N), plus objective evaluation. A full untrusted point replay costs O(H+N+P), including graphs when original feasibility is asserted. The fixture performs four such full replays per checker execution. The checker also replays all 122 inherited nonzero row prices, all 1,537 residuals and the complete finite-box correction; inherited numerical acquisition is already paid and is not part of the zero-new-LP claim. No discovery or point encoding is free.

All counts above are rational/index-operation counts. If input rational numerator/denominator lengths are bounded by b, a direct sum of t terms has a conservative O(t*b) intermediate bit bound. Charge each addition, multiplication, comparison and gcd at its actual length. Template products have O(b) length; cap/cost sums have O((H+N)*b) conservative length. For one supplied point of maximum length b', its objective and section sums have O((N+1)*(b+b')) length; the quotient in (4) and output coordinates remain polynomial in N,b,b' and floor lengths. This is not unit-cost or near-linear bit complexity. Actual fixture maxima are 1,565 numerator bits and 1,559 denominator bits for the retarget; its dense JSON encoding would be 191,948 bytes. Hashing reads O(Bsrc) bytes. Expanding k dense witnesses costs at least Omega(k*N) fields plus their actual bytes; compact handles do not remove reconstruction/replay costs when requested.

The recorded work is one deterministic initial scan, repeated same-rule checks as listed in VERIFICATION.md, and one fixture state. Replays do not introduce a second partition recipe, radius, multiplier or optimization search. There is no numerical LP, endpoint acquisition, optimizer invocation, new basis search, solver integration or project-wide/CI run. Native prevalence beyond this exact retained source, practical benefits from avoiding solves, alternative stronger cuts, and publication priority remain unestablished. Every claim in this packet awaits the fresh full review pair.
