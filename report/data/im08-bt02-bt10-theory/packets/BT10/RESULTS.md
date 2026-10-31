# BT10: pooling support transfer after a lower-floor-only event

This packet proves a conditional way to reuse already certified scalar supports. Both solver ports are **deferred**: the bounded local scan did not establish an actual original-valid lower-floor-only event with existing certified supports and pending repeated endpoint work. `ready_for_code=false`; `report_integration_pending=true`. No measurement, feature implementation, default recommendation, or family-count change follows. This is the existing BT10 family, distinct from BT01 residual-dual transport and BT12 upper-cutoff changes.

The assignment is bound by `next-launch-after-followup/root-release.json`: published report commit `3dbdf186668e3c7b9817c269116f9a3c5b1e0b79`, actual report gate SHA256 `ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598`, and its two PASS reviews. These authorize this research packet, not code or a new event. ROOT retains report integration/build/readback and any later implementation release. All writes stay in this task directory. No native probe, numerical LP, solver build, benchmark, remote action, PR, tag, baseline or runtime-default change occurred.

## 1. State and authority

Work in minimization units with a fixed affine economic objective f. R is a compact convex relaxation inside finite closed boxes; all its rows, product roles and ordinary envelopes are fixed during the comparison. Split its point x=(q,z). The fundamental structural premise is

\[
(q,z)\in R\quad\Longrightarrow\quad (q,0)\in R,\qquad f(q,0)=0. \tag{S}
\]

This is a same-q section for every represented q, not just one zero-flow point. q can be correlated or nonzero; no assumption that the origin in all coordinates is feasible is needed. For finite U,T with T<=min(U,0), define K={x in R:f(x)<=U} and B_T={x in R:T<=f(x)<=U}. The zero section is taken in R, not necessarily K: it may violate a negative U.

There are three separate authorities. (i) Theorems below compare exact mathematical sets. (ii) A certificate can be exported only after complete source, sign, residual and feasible-primal validation in its actual representation. (iii) Native use additionally requires an authenticated native matrix/state, original-valid floor, matching scope, existing certificates, real event and useful pending consumer. Accepted notes, filenames, finite arithmetic checks and a solver's numerical OPTIMAL status do not discharge (iii). Interpolated LP witnesses need not obey original product graphs, and supply no original incumbent.

An original-valid floor means f(x)>=T on every original feasible point in its stated global or node scope. The interpolation theorem does not construct such a cut. A node-local floor may exceed a global incumbent outside that node, so global comparisons cannot be reused silently.

## 2. Same-q projection theorem and economic value

Given p=(q,z) in K, keep p if f(p)>=T. Otherwise f(p)<T<=0 implies f(p)<0, and

\[
\alpha=T/f(p)\in[0,1),\qquad p'=(q,\alpha z)=\alpha p+(1-\alpha)(q,0). \tag{1}
\]

Convexity in R gives p' in R, affineness and (S) give f(p')=T<=U, and q is unchanged. Since B_T is a subset of K, both inclusions prove equality of the **entire joint q projection**, not just its coordinate intervals. Consequently every q-linear support, with arbitrary signed coefficients and mixed q directions, agrees.

All sign/division cases are explicit. At f(p)=0 the point is kept. At T=0 a point below T has alpha=0. At T=U<=0 interpolation lands on that hyperplane. Positive U is allowed; the zero section then itself satisfies the upper cutoff. If K is empty, B_T is empty; there is no finite attained support. If K is nonempty, (1) proves B_T nonempty. If T>U or T>0, this theorem is not admitted. Zero-width finite boxes cause no division. Compactness is used for attained minima, not for the projection inclusions.

Writing ell=min_R f when R is nonempty, (S) gives ell<=0. If K is nonempty, ell<=U and

\[
\min_{B_T}f=\max(\ell,T). \tag{2}
\]

If ell>=T, keep its minimizer; otherwise apply (1) to that minimizer. Thus the economic value can improve while every q support stays fixed. Equality of coordinate intervals alone would not prove joint projection equality (a diagonal and a square have the same coordinate intervals). Neither statement preserves z values, the joint z projection, original physical feasibility of a general LP point, economic optima, duals, bases, LVBs or policy choices.

A prescribed exact q-only serial or parallel OBBT schedule can be compared inductively if each common updated q box again satisfies (S), every other datum including U matches, and directions are prescribed rather than chosen from changed duals or economic values. This is not a mixed-variable or numerical-policy trajectory theorem. The event algorithm below deliberately needs only a single matched state.

## 3. Robust lower-image contract and maximal direction cone

Additionally assume z>=0. From (1), every p in K has p' in B_T with the same q and 0<=z'<=z. Define Up(X)={(q,z+r):(q,z) in X,r>=0}, without clipping it to R's box. Then

\[
\operatorname{Up}(K)=\operatorname{Up}(B_T). \tag{3}
\]

Indeed a point above z is also above z', and the reverse inclusion follows from B_T subset K. For a minimization query d(q,z)=a^Tq+b^Tz+d0 with arbitrary a and b>=0, a minimizer p of K yields d(p')<=d(p). Therefore

\[
\min_Kd\le\min_{B_T}d\le d(p')\le d(p)=\min_Kd, \tag{4}
\]

so all inequalities are equalities. For an exact minimizer that is strictly scaled, (1-alpha)b^Tz=0; a positive decrease would contradict optimality on K. For a feasible approximate minimizer, a decrease is allowed and can improve its primal bracket.

This cone is maximal **universally under these premises**. If b_j<0, fix q and all other z at zero, let 0<=z_j<=1, f=-z_j, U=-1/2,T=-3/4. Its old minimum is b_j and its new minimum is 3b_j/4>b_j. An arbitrary q coefficient contributes only a fixed constant in this example. This does not prove loss for any particular retained-model direction. If z may be negative, even b>=0 fails: z in [-1,0], f=z,U=-1/4,T=-1/2 raises min z from -1 to -1/2.

The retained schema has 174 q and 1,363 non-q fields. The robust cone screens 2*174+1363=**1,711 of 3,074** ordinary endpoints: both q sides and each non-q lower side. The other 1,363 upper directions being outside the cone does not prove any of their scalar supports improves. The joint non-q projection can shrink without any individual interval changing.

## 4. Retained source schema and the stronger component contract

The complete local exact-decimal source is `research-20260922/pooling-multiattribute/code/spp_data/pooling_sppb0pq.osil`, SHA256 `59c425121fcc924c77eda60e7f3b5f67b1f7f36ab533dd285f7e72099e9e0851`. The frozen full constructor is `reviews/inputs/retained-coupled-protection-r1/model.py`, SHA256 `d226be472728daf2df506fc8df0ac068fe3fd5e84cf61659557b3e2bcee4623f`. Its full matrix fingerprint is `85e10fe73f2e82b6dbaa323f4165e3b2d893ae68efd7afe353ceb3c54e6ddfec`. Paths in this section otherwise use the notes bound-tightening topic root. The task authenticates these complete retained bytes and schema; native representation remains unauthenticated.

There are 1,537 continuous fields, 1,957 raw rows, 1,153 distinct direct products W=q*y, and 804 affine rows. The full 5,705-row LP contains all 804 affine rows, 4,612 ordinary McCormick planes, 115 column equalities and all 174 fixed capacity-RLT rows, with 58,072 sparse coefficients. No target row is omitted. The new checker independently decodes every raw XML sparse entry, quadratic term, box and objective; compares them to the pure mathematical constructor; and independently generates and compares every LP row template and identity. Its use of that constructor is a comparison dependency, not execution of the notes' verification suite or a solver import.

The 17 disjoint pure-q unit simplexes are the only affine rows touching q. All 787 other affine rows admit z=0; all non-q bounds are finite [0,d_j]. q costs and objective offset are zero and the raw sense is minimize. All columns are sum W-y=0. Fixed RLT rows are sum W-Pq<=0 with P>=0. At a q box [l,u] inside [0,1], partner box [0,d], and W=y=0, the four planes reduce to 0>=0, 0>=d(q-u), 0<=d(q-l), 0<=0. Hence (S) holds under simultaneous q subboxes and non-q upper tightenings within nominal uppers, with zero lower bounds and all declared fixed rows retained. Optional natural product upper clipping contains zero. This proves the structural family; checking one fixture does not prove it. It does not identify supports **across** changes in those boxes or planes. New cuts, rounding changes or positive lowers require revalidation.

The stronger all-3,074 claim is source-specific. Accepted CCFP partitions all 1,363 non-q fields into 21 components. Deleting all but a queried component C preserves q and z_C in R at eligible zero-lower states. Its row gate exhausts 17 q simplexes, 735 one-component rows (714 quality and 21 terminal caps), and 52 nonnegative shared upper caps. Columns are retained whole or zeroed; RLT activity can only fall; retained product planes are unchanged and deleted products have the same zero-section inequalities. With complete product columns set alpha_y=min_i c_Wiy, beta_y=c_y+alpha_y (or beta_y=c_y for direct primitives), mu_C=min(0,min beta_y). A checked cap sum_C y<=K_C gives

\[
f(D_Cp)\ge\sum_C\beta_y y\ge\mu_C\sum_Cy\ge\mu_C K_C=:B_C. \tag{5}
\]

Column identities justify aggregating W; they do not assume original W=q*y on LP points. Every complete coefficient/constant cost identity belongs to accepted CCFP, not to a new optimizer here. min_C B_C=-11310, above the accepted original incumbent J approximately -40835.979012843585. For a globally nominal-original-valid T, T<=M<=J<=B_C, where M is the nominal original minimum. For a node-only floor the direct T<=B_C gate must instead be established.

If f(p)<T<=B_C, interpolate p toward D_Cp with tau=(T-f(p))/(f(D_Cp)-f(p)) in (0,1]. It is feasible in R, has value T<=U and keeps q,z_C. Thus each joint q/component projection and all 3,074 ordinary endpoints agree at that matched state. Joint projection on all components need not agree; different queries may need different interpolated points. T=B_C and T=U are included. Component certificates, fixed rows/current canonical planes, original validity, and zero-admitting boxes are additional premises beyond the robust cone. They do not give a universal enlargement of b>=0 and are not authenticated as a native state here.

Accepted CFB revision 2 further handles positive lowers by retaining every owner of a positive non-q lower endpoint, W included, plus the query's owner, and checking the sum of component lower costs. At most three mandatory owners suffice for all endpoints for globally nominal-original-valid floors because the four-smallest sum is -38574>J. The five-smallest sum -47044<J limits that sufficient comparison, not actual projection preservation. R1 is unaccepted historical evidence; its full-buffer storage correction and old reviews remain preserved. BT10 does not implement this budget, acquire positive bounds or extend it without a useful event. The smaller robust screen is the first candidate.

## 5. Exact values, certified gaps and representation

For an already certified no-floor support L=min_K d with feasible attainer p, the old outer certificate stays valid on B_T. In an explicit dual, assign price zero to the new floor row; no coefficient or residual changes. Interpolate p using section (S) and (4), or the separately admitted same-query component section. Its d value remains L for an exact optimum. This reuses existing certification; it never acquires L or p.

For a valid bracket ell_d<=min_K d<=d(p) with a **validated feasible** p, the robust cone gives ell_d<=min_B d<=d(p')<=d(p). The bracket can stay scalar with checked theorem/state/certificate provenance. No dense vector need be emitted merely to answer the scalar query. A consumer requesting p' must pay reconstruction and full replay. Arbitrary approximate row feasibility is insufficient. Finite-box dual residual completion addresses stationarity residuals; it does not repair wrong row-price signs, primal violations or false raw rows.

Between any two admissible floors at the same R,U, (4) gives equal true minima through K. Hence an already proved scalar value or bracket transfers semantically, including a bound originally proved using an old floor, when the applicable theorem and source identity are recorded. This does **not** give the same old price vector, stationarity equation or LVB after replacing its floor. A nominal no-floor certificate with zero new-row price is the simplest explicit flat record. If a consumer demands flat floor-free prices from an old floor-priced record, use the separately checked recompletion below or decline. No basis or useful dual-information identity is promised.

For upper endpoints use d=-x_i. A certified interval [ell,u] for min d becomes [-u,-ell] for max x_i, reversing both signs and endpoints. For pruning x_i, -ell is the certified upper bound. Directed rational/dyadic export must round a lower bound down and an upper bound up; nearest binary floating conversion is insufficient. A native adapter must authenticate objective sense, offset, row scaling, exact binary values or sound enclosures, index mapping and node/global scope. Exact-decimal feasibility does not imply feasibility of rounded rows. No native numerical adapter is supplied.

### 5.1 Optional strict-margin precision transport

Let R be a finite-box polyhedron X=[l,u], f=c^Tx+c0, d=h^Tx+d0. Supply a same-d section s(p) in R for every p in K with f(s(p))>=b>T and U>T. These are extra premises; the robust cone's nonincreasing d section alone is insufficient for arbitrary approximate p. Set sigma=min(b-T,U-T)>0 and H=T+sigma. Keep p if f(p)>=H; otherwise theta=(H-f(p))/(f(s(p))-f(p)) in (0,1] supplies p+=(1-theta)p+theta s(p), feasible in B_T, of the same d value and floor slack at least sigma.

Use <= prices y_i<=0 and unrestricted equality prices for every row a_i x<=beta_i other than the normalized floor -c x<=c0-T. Price that floor -eta, eta>=0. A scaled row kappa(T-f)<=0 with raw price -eta_hat has eta=kappa eta_hat. Set m_X(r)=sum_j min(r_j l_j,r_j u_j) and

\[
r=h-\sum_i y_i a_i-\eta c,\quad
L=d0+\sum_i y_i\beta_i+\eta(T-c0)+m_X(r). \tag{6}
\]

For exactly feasible x in B_T,

\[
d(x)-L=\sum_{i\text{ inequality}}(-y_i)(\beta_i-a_i x)
 +\eta(f(x)-T)+\sum_j[r_jx_j-\min(r_jl_j,r_ju_j)]. \tag{7}
\]

Equality terms vanish; all remaining terms are nonnegative. At the same-d p+, delta=d(p)-L>=eta sigma, so eta<=delta/sigma. delta is an endpoint certificate gap, not the economic root gap or a feasibility tolerance. An exact optimal completed certificate has eta=0 by applying (7) to a strictly slack endpoint attainer. No Slater or unique basis premise is needed, but both strict margins are needed.

Delete only the floor price, keep other prices and recomplete on the same box:

\[
r_0=r+\eta c,\quad L_0=d0+\sum_i y_i\beta_i+m_X(r_0),\quad f_{box}=c0+m_X(c). \tag{8}
\]

This is valid on K. Since m_X(r+eta c)>=m_X(r)+eta m_X(c), the **actual** loss satisfies

\[
(L-L_0)_+\le\eta(T-f_{box})_+
\le \delta(T-f_{box})_+/\sigma. \tag{9}
\]

The new gap is at most delta plus that allowance. Compute L0; the allowance need not be small and is not an observed loss. If L0>L the loss is zero. A separately admitted replacement-floor theorem can embed L0 with zero new price; arbitrary old floor prices do not transfer.

The exact check uses x,z in [0,1], f=-x-z, d=-x, T=-3/2,U=-1/2, base row -z<=0, and section (x,0). Then b=-1,sigma=1/2. For every eta in [0,1], prices -eta on base and floor give r=(-1+eta,0), L=-1-eta/2. At p=(1,0), delta=eta/2. Deletion gives r0=(-1,-eta), L0=-1-eta and actual loss eta/2, exactly the allowance. At eta=0,2/5,1, the computed (L,L0,loss) are (-1,-1,0), (-6/5,-7/5,1/5), (-3/2,-2,1/2). The interval formulas prove the whole family; samples supplement them. When U=T=-1 and d=0, opposite floor/upper prices of arbitrary magnitude cancel and eta need not vanish. When d=f=-x, b=T=-1,U=0, an exact certificate can have eta=1. Both give sigma=0. PT supplies no native priced record or dual optimizer; it is optional and deferred operationally.

## 6. Mixed-event failure: exact envelope-rebuild example

The generic original model is w=qy, 2w=y, 5y<=6q on unit boxes, objective -y. If y>0 then q=1/2 and y<=3/5; y=0 gives value zero. Thus its original minimum is -3/5, attained at (1/2,3/5,3/10). The incumbent (1/2,1/2,1/4) gives U=-1/2; the floor T=-5/8 is original-valid and strictly below the original optimum.

Nominal planes are w>=0,w>=q+y-1,w<=q,w<=y. With w=y/2 and y>=1/2 they give q>=5y/6 and q<=1-y/2. Both with and without floor y<=5/8 the q projection is [5/12,3/4], with endpoints at y=1/2. Declaring the already-implied y>=1/2 box without rebuilding changes no cutoff-feasible point (but removes the uncut zero section).

Rebuilding on q in [0,1], y in [1/2,1] gives w>=q/2,w>=q+y-1,w<=q,w<=y+q/2-1/2. Thus q<=y, q<=1-y/2, q>=y/2, q>=1-y and q>=5y/6. The no-floor projection is [5/11,2/3], attained at (5/11,6/11,3/11) and (2/3,2/3,1/3). With the same floor it is [5/11,5/8], whose upper attainer is (5/8,5/8,5/16). The change is 1/24. All six states have economic minimum -3/4 without floor or -5/8 with floor; the floor already improves the nominal value by 1/8. The rebuilt-floor original gap is 1/40.

Scaling the rebuilt old upper witness by 15/16 in y,w while holding q gives (2/3,5/8,5/16). It satisfies the positive y box, every side row and all other planes, but q/2-w=1/48 violates the new LL plane. This is a changed envelope contract, not an installation-order effect at identical final rows. The declared y upper endpoint in every plane stays 1; the floor remains an added row. This generic example establishes no sppb0pq prevalence. Any event bundled with this rebuild must be refused by BT10 unless a separate exact contract is proved.

## 7. Minimal semantic algorithm and baseline comparison

This is a proposed mathematical admission procedure, not a cache/session engine or native implementation.

1. Before adding work, ask whether existing stored bounds, propagation, current LP endpoint attainers, generalized bounds or already paid no-event reuse already satisfy the requested consumer. If so, perform no BT10 action. A consumer needing new precision or useful LVBs is not served merely by an unchanged scalar optimum.
2. Require a real before/after event and already certified supports with paid provenance. Authenticate the full original source, variable/product map, current boxes, all ordinary planes, fixed/raw/RLT/column rows, objective sense/offset, U, representation/rounding and node/global scope. All must match except the designated lower floor. Refuse missing fields rather than treating unknowns as equality. Validate each floor's original validity and the applicable section theorem's scalar domain. For floor addition compare K to B_T; for replacement admit both floors through the same K.
3. Require an actual pending repeated scalar endpoint task that the baseline would otherwise execute and that the transferred precision satisfies. Match its exact signed direction and classify b>=0. If it is outside, defer unless the separately authenticated component section/cost gate applies. Never solve a new support LP to manufacture this reuse opportunity.
4. Return the old exact value or retained certified scalar interval with immutable source/state/certificate and theorem references. Use zero new-row price for a supplied no-floor flat certificate. Reconstruct/replay a primal only if requested; use (1) and the sandwich, or the separately admitted same-d section. If a consumer requires an old priced vector/basis/LVB, decline or separately evaluate (8), actual loss and its acceptable precision.
5. Stop at any mutation of fixed identity. A later state satisfying the section can be screened afresh, but old supports do not cross that mutation by implication. No forced native trigger, new floor event or general backend is created.

No-event reuse is the first alternative because it costs no floor-specific reconstruction. Semantic scalar transfer is cheaper than dense witness copying. The robust cone is preferred before CCFP/CFB because it requires fewer source/cost premises and no ownership budget. CCFP can be materially stronger on this retained source, so its precise all-endpoint option is preserved, not called false. PT recompletion is useful only for an actual flat-record consumer and acceptable computed loss; there is none in the scan. Full vector caching, general event engines, dual optimization, positive-lower extensions and broader source searches are deferred because the actual event/consumer gate has already failed. No claim says future improvements are impossible.

## 8. Complete costs and possible payoff

Let N be fields, P products, H expanded row/bound/objective/role incidence, Q requested already certified scalar directions, E actual matched events, Bsrc total source bytes read. Every support acquisition, exact attainer/outer validation, original-valid floor proof and source decoding is paid. The O(H+N) indexed role/template schema scan is **not** the complete retained helper cost: its pool raw-support scans and per-q path rescans additionally cost conservatively O(G*(Hraw+Rraw)+sum_g |Q_g|*|paths_g|+H+N), plus XML/decimal parsing, sorts, serialization and fingerprinting. Our comparison checker also repeats a per-q RLT template rescan. Component/cap/cost recognition is separate and can be much more expensive; it is not charged as the robust scan.

Untrusted state equality requires comparing all relevant fields/bytes, O(H+N) index/rational work plus representation bytes, not just a short hash. A trusted immutable handle or monotone revision record can avoid rescanning only if its validation, binding and collision/tampering policy are supplied; this packet implements none. Each dense query classification is O(N), or O(nnz d) under trusted indexing. Theorem-backed ordinary endpoint classification can be constant index work after full schema admission. Q scalar outputs still cost Omega(Q) records and their encoded lengths. An unchanged event requires no algorithmic action.

Given an already validated dense p, (1) costs objective evaluation plus O(N) rational scaling if materialized. An untrusted point replay costs O(H+N). Q full witnesses cost at least Omega(QN) fields and all their bytes, plus replays. PT recompletion costs O(N) with trusted residual and retained-price handles (or the actually touched sparse objective terms with cached sums); full row-price copying/printing additionally pays each stored price and ID. A scalar record is cheap only while its provenance remains referenced and valid.

Input rationals of B numerator/denominator bits can yield O(tB)-bit intermediates in a t-term dot product. The ratio T/f uses those evaluated lengths; scaled coordinates, row residuals and gcds use their actual resulting lengths. A small sigma can make PT division and the allowance large. Sum the integer multiplication/addition/comparison/gcd costs; no unit-cost rational or near-linear bit-time claim is made. Hashing reads Bsrc bytes; these scripts use whole-file buffers, so transient source storage includes the largest file Bmax, with decoded matrices/Fractions/output additional. Retained constructor/fingerprint work and repeated checker runs are real costs, not amortized away by the final receipt.

A hypothetical payoff inequality is: baseline endpoint work actually avoided **after** existing warm solves/filtering/propagation must exceed admission/matching, validation, lookup, copying, optional reconstruction and export costs. It must repay any nonshared source setup and storage. Without existing support certificates, their acquisition belongs on the cost side. Without repeated pending work, the avoided-work term is zero. No frequency, native timing, cold-2N-LP baseline, prevalence, speedup, recommendation or experiment release can be inferred from 1,711/3,074 or zero new LP calls.

## 9. Exact verification and unresolved work

`check_exact.py` is an independent task-owned standard-library rational checker. It authenticates the source manifest, imports only pinned standard-library mathematical constructors, independently decodes all raw coefficients and regenerates all declared LP rows. It checks the retained LP root and zero section against all boxes/LP rows, and the zero section against **all raw original rows**, including every quadratic graph. The original root is LP-only. No retained checker main, whole notes suite, native numerical LP or solver import is used.

Tiny primal/dual certificates cover correlated q with q1+q2=1 and z<=q1, min(2q1-q2)=-1/4, min(2q1-q2+4z)=3/4, and a negative-b upper support change -1 to -1/2. A feasible approximate bracket shrinks from [3/4,6] to [3/4,4]. Branch checks cover fixed q, negative/zero values, T=0,T=U, positive U, zero-admitting finite upper/zero-width boxes, empty/incompatible states, signed-z failure and an approximately feasible point refused as a certificate. Specifically, with epsilon=1/10^9, (q1,q2,z)=(1/4-epsilon,3/4+epsilon,1/4) satisfies every box, the simplex and cutoff; its only violation is z-q1=epsilon. At T=-1/2 the retarget branch keeps this point unchanged and leaves that violation. The original weaker fixture and both first-round findings are preserved in `history/r1` and `reviews/a`, `reviews/b`; `review-history.md` records the correction. A bounded synthetic event predicate refuses every changed fixed-identity field and missing validity/acquisition/pending flag; it is an admission regression, not evidence of any real event. Directed dyadic rounding and upper-interval sign reversal are checked. The six envelope states have complete rational row-combination lower/upper certificates and feasible attainers, with the 1/48 violation replayed exactly. PT records compute L0 and actual losses, plus both strictness boundaries and box residual signs. General theorems and the whole eta interval are proved above, not inferred from finite samples.

The half-root lower-image fixture in the historical LI checker uses T=V/2, above the known original incumbent. It remains synthetic geometric feasibility evidence, **not** an original-valid floor, actual endpoint optimum, or native event. This packet does not run that fixture or reinterpret it. FP's actual T=Lcert+4 original validity relies on its exact accepted OG proof; CCFP's stronger +81/20 fixture has its separate CTR dependency. Neither becomes a recorded solver event.

| Unresolved gate or limit | Present evidence | Disposition |
|---|---|---|
| Authentic retained bytes/schema | Exact raw and 5,705-row comparison PASS | Retained mathematical authority only |
| Native representation and live complete state | No authenticated native mapping/rounding snapshot | Both ports deferred |
| Original-valid floor-only native event | Research floors; Discopt skips floor; SCIP cutoff route is upper | Neither port admitted |
| Existing certified supports and repeated pending workload | Historical 114 q raw-endpoint certificates, no live pending queue | No amortization or speed claim |
| All 3,074 directions | Additional accepted component/cost premises | Conditional option; not robust cone count |
| Old floor prices, basis, LVB reuse | Optional PT analytic loss; no native record | No automatic transfer |
| Envelope/bound/row/cutoff/scope change | Exact generic failure and synthetic rejection checks | Refuse mixed events |
| Report integration/build/readback | Task-local LaTeX supplied | ROOT pending; code remains false |

Prior acceptance does not transfer review votes to BT10. Current FP/FER/LI/PT wrappers and ACCEPTED reconcile historical author-time 0/2 labels to paired complete acceptance; source hashes and prior full reports are preserved in `source-manifest.json`. CFB r1 remains unaccepted history and r2 has a fresh pair. Cost clarifications in FP/FER and whole-file buffer correction in CFB are retained. Classical convex interpolation, zero-throughput pooling, order arguments, finite-box residual completion, warm reuse and native OBBT filtering are antecedents; no publication priority or new general convexity/dual result is claimed.
