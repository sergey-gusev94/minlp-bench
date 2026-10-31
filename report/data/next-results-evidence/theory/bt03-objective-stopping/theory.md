# BT03: objective-only stopping for one frozen OBBT round

This packet re-derives the accepted AF1/AF2 contract and a cheap frozen-point variant. It authorizes no solver change. `ready_for_code=false` until ROOT integrates the actual report, builds it and reads it back, then separately decides whether the source/cost evidence warrants implementation. The diagnostic inner box MUST NEVER become search bounds.

## 1. Problem, family and authority

Minimize `f(x)=c0+c^T x+sum_e q_e x_j(e)x_k(e)` subject to a finite rational original box B0, `Ax<=d, Ex=g`. Squares and shared inputs are allowed. Normalize to minimization first, including objective offset and cutoff. Combine repeated unordered monomials, including reversed factors and mixed signs, BEFORE freezing the relaxation; drop zero coefficients. One independent lift w_e represents each remaining monomial. Integrality is relaxed for this contract; no integer-bound rounding is included.

R(B) contains the original affine rows, box B, and precisely the ordinary four direct-input McCormick inequalities per monomial. Optional `w_e>=0` for squares is fixed for the entire family. There are no other restrictions involving lifts except the objective cutoff `v=c0+c^Tx+sum q_e w_e<=U`. U may be absent; otherwise it remains exactly unchanged. Denote the cutoff family by R_U(B). All expressions, rows, variable identities and scope remain fixed. This is a semantic family, not a promise that a native factorable builder implements it.

For factors j,k and endpoints l,u, the fiber at x is [m,M], where

```
m = max(l_j*x_k+l_k*x_j-l_j*l_k,
        u_j*x_k+u_k*x_j-u_j*u_k),
M = min(u_j*x_k+l_k*x_j-u_j*l_k,
        l_j*x_k+u_k*x_j-l_j*u_k).
```

For squares j=k use these same formulas with both occurrences, and optionally replace m by max(m,0). Degenerate boxes require no division. Exact graph values lie in every fiber. At fixed x inside nested boxes, each lower plane increases and each upper plane decreases under inward endpoint movement: e.g. the l_j derivative of the first lower plane is `x_k-l_k>=0`, and the u_j derivative of the second is `x_k-u_k<=0`. This proves fiber nesting, including squares by adding the two occurrence derivatives. Thus `C subset B => R_U(C) subset R_U(B)` in the SAME semantic lifts. Fixed affine x rows and cutoff preserve nesting. All fibers are bounded on a finite box, so the polytopes are compact when nonempty.

The square fiber can have negative values without the optional nonnegative row. For x in [-1,1] at x=0 its lower endpoint is -1. A graph-only square range [0,1] must not silently replace this LP family. For residual certificates a safe lift enclosure is the minimum/maximum of the four products of factor endpoints, even for repeated factors; optional nonnegativity may then clip the lower end. Bounds inferred from a different relaxation cannot be used without proof.

## 2. Frozen support brackets

Freeze the nonempty R0=R_U(B0). All directional LPs in this ONE round use this same matrix, box, cutoff and source state. Let `s_i=-e_i`, `s_(n+i)=e_i`, `p=(-l0,u0)`, and `B(t)=product_i[-t_i,t_(n+i)]`. Define

```
h_d=max_{(x,w) in R0} s_d^T x,
a_d^0 <= h_d <= b_d <= p_d.
```

Each validated frozen primal point gives lower support values in every direction; their componentwise maximum gives a0. Validated outward directional dual bounds clipped by p give b. Unknown directions can retain b=p. The a0 numbers need not initially form a nonempty box. Every R0 projection belongs to B(h) and B(b). Only B(b) has search-bound authority; its bounds are ordinary already-certified OBBT outputs. Adding certified bounds redundant for every R0 point does not change the frozen polytope: R0 intersect B(b)=R0. This includes an in-sweep bound update only when its full frozen-support authority is proved; it does not permit replacing envelope rows, rounding integer bounds or adding nonredundant restrictions. Any update that actually changes the feasible set changes the comparator.

Write `v_b=min R(B(b)) v` and `v_h=min R(B(h)) v`, when nonempty. The exact comparator is completion of every signed ORIGINAL coordinate support over R0 followed by ONE faithful rebuild. Auxiliary-bound probing, sequential propagation, newly generated cuts and another OBBT round are outside this comparator. An actual baseline may do such work; then the claimed loss is only relative to the named restricted comparator, never its full baseline execution.

## 3. BT03-A: rebuilt-point certificate (AF1)

Supply a validated point `(xbar,wbar) in R_U(B(b))` and a validated lower bound `L<=v_b`. Exact optimality is unnecessary. Put `a_d=max(a_d^0,s_d^T xbar)`. Lifted nesting makes the supplied point belong to R0, hence `a<=h<=b`. A=B(a) contains xbar, is nonempty, and is contained in B(h).

At xbar choose w'_e=m_e(A,xbar) for q_e>0, M_e(A,xbar) for q_e<0. Put `V=c0+c^T xbar+sum q_e w'_e`. These independent fiber minima satisfy all product rows; original affine rows still hold. Check every row of the promised actual family and V<=U when a cutoff exists. Then

```
L <= v_b <= v_h <= V,
0 <= v_h-v_b <= v_h-L <= V-L.
```

Proof: `(xbar,w') in R_U(A) subset R_U(B(h)) subset R_U(B(b))`. This also proves downstream nonemptiness. Minimization yields the inequalities. The uncut and cutoff minima agree for each of these nonempty sets because an uncut minimum is at most the cutoff-feasible witness value. Therefore `V-L<=epsilon`, with epsilon>=0, bounds the objective floor lost by returning L and stopping the unfinished frozen round.

This does not make V an original feasible objective, nor the witness an incumbent. A may remove original feasible points and optima. It is a diagnostic object only. The only endpoint output is b. A large gap or failed cutoff gives UNKNOWN: continue ordinary OBBT. It does not prove infeasibility, benefit, uselessness of bounds, or inability to stop by another certificate.

## 4. BT03-F: frozen-point/floor variant without a new LP

This is a proved simplification of the witness-input requirement, within the same objective-only family. Supply ANY validated `z0=(x0,w0) in R0` and certified `L0<=min R0 v`. Set `a=max(a0,s^T x0)` and minimize the fibers on A at x0 as above. If the complete candidate and cutoff checks pass, then

```
L0 <= v_b <= v_h <= V.
```

Proof: z0 in R0 gives a<=h, and A contains x0. The rebuilt candidate is feasible in R_U(A); nesting proves the upper inequalities exactly as in BT03-A. Since R0=R_U(B0) is nonempty, an uncut minimizer on R(B0) has objective at most a cutoff-feasible point and therefore also satisfies the cutoff. Thus `min R0 v = min R(B0) v`; with no cutoff this equality is immediate. Now `R(B(b)) subset R(B0)` gives `L0<=v_b`. No assumption makes the old Lagrangian multipliers feasible in a new matrix. This uses a scalar old lower floor only through set inclusion, not BT01 certificate transport.

The old lift w0 need NOT survive the rebuild; it is never passed off as a rebuilt witness. All new lifts are recomputed on A. A stronger L already certified for R(B(b)) may replace L0. This variant avoids an objective LP and full outer-point recovery, but an old floor may be too weak. A frozen directional primal also qualifies if its full R0 feasibility is checked, not merely its objective/status. A current original feasible incumbent qualifies only after its complete graph lift and cutoff are checked.

An intermediate reuse option is BT03-A with a cached objective point that passes all rebuilt rows and a previously certified floor that remains valid by nesting. Do not accept its old feasibility flag or matching dimensions. Both variants still require proof that the actual downstream rebuild equals the declared family. They avoid a native LP call, not source admission or validation.

## 5. AF2 and sharper cheap evaluation

For B=B(b), A subset B containing xbar, let `W_i=u_i-l_i` and `eta_i=(l'_i-l_i)+(u_i-u'_i)`. Integrating the plane derivatives along the straight endpoint segment bounds each fiber endpoint change by `W_k eta_j+W_j eta_k`. Taking max/min of paired planes preserves this bound; optional clipping at zero is nonexpansive. A square contributes `2 W_i eta_i`. Put

```
beta_i=sum_e |q_e| sum_(occurrences of i in e) W_partner.
```

For BT03-A, `delta=v(xbar,wbar)-L>=0`. Independent outer-fiber minimization costs no more than the supplied lift, so `V-L<=delta+sum beta_i eta_i`. The weighted test is sufficient only; exact fiber evaluation is always at least as strong, costs the same O(n+m) arithmetic order, and is the preferred default. Weights are useful for a cheap rejection/pre-screen or conditional endpoint precision policy. They do not establish geometric gap refinement/work for a generic LP engine; P3's work theorem cannot be imported without those premises. Zero-width factors and empty objective support are covered directly. No division by a width or strict-interior assumption occurs.

A stronger cap follows without a new oracle: the exact graph lift is feasible on A, so `V<=f(xbar)`. Consequently the fiber increase is at most the signed outer-fiber graph deficit, as well as the AF2 width sum. Direct evaluation already realizes the stronger pointwise value; adding a separate deficit cache has no first-stage advantage.

## 6. Exact numerical authority and refusal

Treat finite IEEE input data as the exact rationals they encode, or explicitly bind an outward model enclosure to the intended problem. Proposed primal vectors must recover an actual feasible rational point or be verified with an enclosure that proves exact feasibility, including affine equalities; tolerance-only LP status is insufficient. An interval containing zero does not prove an equality. Coordinate support lower values require genuine R0 feasible points. Outer b values require valid signed upper support certificates. A single bad support value can reverse A subset B(h).

A simple lower-certificate reference is weak duality with finite residual support. For rows `Dz<=r, Fz=g`, finite enclosure Z, objective `c0+t^T z`, proposals lambda>=0 and arbitrary mu give

```
L=c0-lambda^T r-mu^T g
     + min_{z in Z} (t+D^T lambda+F^T mu)^T z.
```

For each residual coordinate use its coefficient times the appropriate finite endpoint. This expression is a lower bound because the added constraints are nonpositive or zero at every feasible z. Round L downward, support bounds b outward, and V and V-L upward. Check the cutoff against an upward enclosure of the actual candidate objective. If interval endpoint planes cannot select a certified feasible lift, recover it exactly or return UNKNOWN; arbitrary rounded fiber endpoints may violate a row. Include scaling and equality conversions in validation. This is an arithmetic specification, not a new implementation of existing NS evaluation.

Freeze scope, cutoff, affine rows, monomial coefficients/identities, square policy and comparator. Unsupported source, nonfinite boxes, interrupted/truncated build, ambiguous row/column mapping, invalid support point, infeasible candidate, unknown arithmetic, changed cutoff, rounding or new rows produce UNKNOWN with ordinary behavior. If independently validated bounds are contradictory, diagnose that upstream inconsistency; do not hide it behind a successful stopping result.

## 7. Finite examples and limits

The exact checker verifies the AF fixture `min -w`, x+y=1, unit B0, U=-1/4. Exact frozen box is [1/4,3/4]^2. At B(b)=[1/5,4/5]^2, xbar=ybar=1/2 and wbar=17/50 give L=-17/50. Old frozen points (.3,.7,.25) and its reflection define A=[.3,.7]^2. Refibering yields V=-29/100, exact first-round v_h=-5/16, loss 11/400, and allowance 1/20. Exact graph repair gives the weaker 9/100 allowance. AF2 gives 6/25. The SECOND exact frozen round yields box [3/8,5/8]^2 and value -17/64; cumulative gain 119/1600 exceeds 1/20. Thus one-round control does not imply all-future control even inside this grammar.

Cutoff failure can occur despite a valid original incumbent: in the same model on outer [1/4,3/4]^2, take xbar=(2/5,3/5), wbar=1/4. Its old objective is -1/4, but a singleton diagnostic box forces w'=6/25, so V=-6/25>U. A different input can pass. Return UNKNOWN, never infeasibility.

Separately, for a constant-objective model on [0,1], a pool and current point at 1/2 can make A={1/2}; installing A deletes the original optima 0 and 1. The square and repeated-monomial fixtures test family boundaries. Distinct copies of the same product with coefficients +1,-1 can exploit opposite fiber endpoints; merging them after freezing changes the LP. Coupled fixed product rows can reject a repair: with affine x=y=1/2 and w<=0 on unit boxes, w=0 is old LP feasible and graph repair violates the row. Such models are outside AF1, not evidence for ignoring the row.

## 8. Costs and scope of potential speed

After valid inputs are supplied, pooling original coordinate extrema costs O(n) per dense primal vector; retain only their extrema plus one candidate point, O(n+m) state rather than all witnesses. Full affine feasibility, source admission and lower-certificate validation cost at least reading their relevant data. With H affine nonzeros plus row overhead, one full attempt uses O(H+n+m) rational arithmetic operations and O(n+m) extra diagnostic state, beyond the native model. Exact rational products and sums have polynomial bit work in the explicit supplied data/certificate encoding; this is not constant-cost arithmetic or a bound on certificate discovery. Arbitrary-precision recovery may dominate small solves.

No sparse transport bank or incremental invalidation framework is needed. The simplest first policy checks once at an existing stage boundary, tries BT03-F/revalidated reuse first, and pays at most one extra rebuilt objective checkpoint per frozen round only if cheap attempts fail and enough directional work remains. Each rebuild starts a new frozen state. Changing x requires fresh dependent-fiber computation. Sparsity helps only with a valid same-x/same-family cache and charged incidence acquisition; the initial policy uses full checks.

Write `C_check=C_admit+C_capture+C_validate+C_fibers`, and `C_paid=C_build+C_objectiveLP+C_certify`. A successful stop can save remaining directional work only if its avoided cost exceeds C_check plus any C_paid and discarded warm-basis/rebuild costs. Failed attempts pay all overhead and save none. These are accounting conditions, not known timings or speed guarantees. Do not solve an objective LP after every direction. Fewer probes can worsen search by removing useful bounds or dual information. A certificate permits an objective-based policy decision; it does not prove that decision is faster.

SCIP's generalized bounds and LP-primal filtering are existing baselines. Its evolving live nonlinear LP is not automatically this family. Discopt's default owning call is a potential consumer, but quadratic syntax and an NL header do not prove its actual objective lift/rows obey the grammar. Separate source/cost evidence and per-solver contracts are supplied in this packet. No automatic SCIP parity port follows.

## 9. Contribution and extensions

AF1/AF2 and P1 are accepted local-note antecedents, not new publication claims. BT03-F is the explicitly proved cheap specialization above. Weak duality, McCormick nesting, primal filtering, signed error accounting and finite-box residual certificates are established tools. The prior adaptive-OBBT work saved LP calls without establishing total solver savings. Captured untracked note content, exact reviews and acceptance limits are in `antecedents/`; 68 packages do not imply 68 ready algorithms.

T1--T5's exact touched-product repair supports all-future tightening of a NAMED coordinate set with unchanged other state. Component-local and movable-block refinements have separately scoped witness/coupling/recourse premises. They are not automatic extensions of this frozen-round certificate. Their broader source acquisition and recourse costs remain deferred. The improvement table disposes of these and numerical scheduling alternatives explicitly; no claim rules out future improvements.
