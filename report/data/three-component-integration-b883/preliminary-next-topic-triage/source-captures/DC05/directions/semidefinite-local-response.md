# Restarted local responses on original affine/LMI mode blocks

2026-10-27 UTC. **AUTHOR CANDIDATE THROUGHOUT: 0/2 later independent
non-author FULL reviews.** Root and the author are coauthors; supporting
scouts and diagnostics supply no review vote. Only repository sources
were used. Accepted sources, earlier packages and shared ledgers remain
unchanged.

The accepted rational semidefinite query primitive supplies the precise
feasible-response and whole-original-domain lower interface needed for
classical restarted local responses. This note proves that composition,
including fixed native repair centers, input-only lattice heights,
adaptive local query work, final tangent lowers and complete mode DP.
It introduces no new restart or SDP primitive and makes no application,
priority, optimality or practical-speed claim.

## 1. Exact accepted imports and the changed interface

[SF](semidefinite-feasible-queries.md), unchanged SHA256
`f6822f67c2fca8c95ceb70fb1aea5b0704541ab7282ebe37f36e61869300100a`,
has two complete main/support accepts with no repair; see its
[binding](../checks/continuation_parent/semidefinite-query-bindings.json).
We import SF1–SF6, SF10–SF11, SF19–SF21 and its deterministic polynomial
producer: an original-feasible rational artificial-QP response, an exact
native-cut outer-QP lower, distance error and chart reset. Its rounded
ellipsoid/threshold proof is accepted separately and is not re-proved.

[RL](restarted-local-response.md), current SHA256
`5243bbca33d1d68f4380e6ad2b098c730d86a429960f42cdedaff3ba5d1b38ae`,
has two full reviews plus the exact attribution repair; see its
[binding](../checks/continuation_parent/restarted-response-bindings.json).
Its RL9–RL14 restart/error/tangent proof is used only through the abstract
product-domain/error premises established below. Its complete SOC domain
or SOC-specific RL6 repair inequality is NOT imported. SF repairs a
threshold PASS point, whereas its final outer-QP optimizer can be another
point without shifted native feasibility. SF19, not proximity to that
outer optimizer, proves the returned gap.

The [frozen interface scout](../checks/semidefinite_response_frontier/scout.md)
was author support while SF was pending; it remains historical. The
current imports above supersede that scout's pending-status checkpoint.
Accepted [AC](accelerated-local-response.md) and RL already give feasible
acceleration, expanded local tables and exact finite mode optimization.
Classical restart, acceleration, inverse-decay and SDP approximation are
credited in those sources and Section 8. This is a changed-domain
production/certificate composition, not a new convergence principle.

## 2. Complete original model and checked input

Let n>=1 be an integer. Physical blocks y_i in R^(d_i) have positive
integer dimensions and nonempty explicit finite menus Z_i, size at most K.
Every record a supplies exactly the compact original convex set

\[
 P_i(a)=\{y=c_i(a)+S_i(a)u:\ A_i(a)y\le b_i(a),\quad
     M_{ij}(y)=M_{ij0}+\sum_h y_hM_{ijh}\succeq0\ \forall j\}. \tag{SR1}
\]

All data are rational, matrices symmetric, and complete finite physical
bounds l_i(a)<=y<=U_i(a) are original affine rows. S_i has independent
columns and describes the entire native equality solution space, checked
by rational elimination if original equations are supplied. It is not a
selected numerical face. For each nonsingleton record c_i is a supplied
rational strict relative center: every nonconstant affine row has positive
checked slack, and EVERY positive-order original LMI, including a constant
one, has `M_ij(c_i)>=s_ij I` for supplied rational s_ij>0. Zero-order LMIs
are vacuous. Constant affine rows may be removed only by checking their
chart identity and validity. An identically singular positive-order LMI
on a nonsingleton fails this contract even if redundant. No LMI removal,
minimal-face discovery, feasibility or strict-center oracle is assumed.

A zero-column chart is a rational singleton, checked against every native
equality, row, bound and LMI by exact rational arithmetic; no strictness
is required there. Empty/invalid records are outside the successful input
contract, not silently replaced or discarded. All records are nonempty
by these explicit tests. Charts contain continuous coordinates only;
there is no native physical integer or cross-block physical feasibility
row. Chart norms and S_i^T S_i preserve the actual physical metric.

Complete explicit sparse rational polynomial records define physical
factors, complete rational tables define signed mode costs c, and complete
Boolean tables define Z_P. Write

\[
 Y_z=\prod_iP_i(z_i),\quad F(y,z)=c(z)+\sum_b\phi_b(y_{C_b},z_{E_b}),
 \quad Q(z)=\min_{Y_z}F(y,z),\quad f^*=\min_{z\in Z_P}Q(z). \tag{SR2}
\]

Physical C_b is nonempty; pure-mode factors belong to c. A graph G on
block/mode indices makes every full factor scope C_b union E_b, cost
scope and predicate scope a clique. A checked tree decomposition has N
bags of size at most p and covers all scopes and vertices. All keys and
record-completeness counts are checked. Every complete tuple, including
predicate-invalid tuples, has all physical records and factors defined.
Exact Boolean bag DP first certifies Z_P empty or permits continuation.

Input length I>=2 counts every coefficient, monomial, numerical degree D,
mode record, physical/chart dimension, matrix order and entry, strictness
certificate, row, graph, bag and verifier datum. Uncharged succinct matrix
orders, arithmetic circuits and binary-encoded huge degrees are excluded;
for example unary exponents give D<=I. Original polynomials are evaluated
in physical coordinates without dense high-degree chart expansion.
A specified sound fixed polynomial-time verifier accepts rational
0<mu<=L and evidence proving, for EVERY complete z and throughout its
ENTIRE original product, even when its predicates fail,

\[
                    \mu I\preceq\nabla_y^2F(y,z)\preceq LI. \tag{SR3}
\]

Sampled Hessians or an unknown all-mode spectral oracle do not suffice.
Native LMI PSD tests do not solve this separate polynomial-curvature
verification problem. Individual factors need not be convex. No Hessian
condition outside the original products is required. The concrete
fixed-quartic PSD-summand verifier in AC Section 2 also suffices when it
certifies SR3 after subtracting a mu ridge; other certificates require
their specified sound fixed polynomial verifier and charged data.

An absolute coefficient/coordinate-hull scan over the explicit incident
records computes rational G_i>=sup ||gradient_i F|| on all products.
A sum of coordinatewise absolute bounds suffices. Set

\[
 \begin{gathered}
 W_i=\max_{a\in Z_i}\sum_h(U_{ih}(a)-l_{ih}(a)),\quad W_0=\max_iW_i,
 \quad B=1+\sum_iW_i,\\
 g=\sum_iG_i,\quad G_0=\max_iG_i,\quad C=L^2/(2\mu),\quad\kappa=L/\mu.
                                                               \tag{SR4}
\end{gathered}
\]

B>=1 bounds every product diameter in original Euclidean distance.
All numerical magnitudes remain charged. All-singleton records reduce to
original-scope mode DP after substitution. An optional n=0 convention
evaluates its unique empty tuple's constants/predicates directly.

**Candidate theorem SR.** For every nonnegative integer q, with epsilon=2^-q,
the construction returns either a certified empty allowed mode set or an
original feasible rational (zhat,v), rational beta and the ACTUAL original
upper U=F(v,zhat), satisfying `beta<=f*<=U` and `U-beta<=epsilon`.
The nontrivial lower tables have radius T+1, with the fixed integers below.
Section 7 charges every call, bit, expanded mode row, output and replay.
No exact original SDP optimizer, value/projection oracle or optimal
projection union is assumed.

## 3. Exact artificial queries, constants and fixed request families

For a native record, accepted SF3/SF4 produces deterministic rational w,
a finite original-containing bounded native-cut polytope O and exact QP
lower ell for `H(t)=(lambda/2)||t-q0||²+k`, lambda>0, such that

\[
 \ell=\min_OH\le\min_PH\le H(w),\qquad H(w)-\ell\le e,
 \qquad\|w-p_H\|^2\le2e/\lambda.                       \tag{SR5}
\]

Here p_H is the unique ORIGINAL artificial minimizer, used only in
analysis. SF strips signed k during threshold search and restores it to
ell. Its actual encoding is charged. Original feasibility is exact,
including affine equations and all native LMIs; projection boundaries,
singular optimal matrices and nonunique multipliers cause no exception.
The native strict center used for repair stays fixed.

Define nonnegative integers J,m and integer T by exact rational comparisons:

\[
 \begin{gathered}
 a=\min\{1,\varepsilon/[4(g+C+1)]\},\quad
 J=\min\{k\ge0\text{ integer}:B2^{-k}\le a\},\\
 \alpha_j=(j+1)/2,\quad A_j=(j+1)(j+2)/4,\quad
 m=\min\{k\ge0\text{ integer}:A_k\ge8\kappa\},\quad T=J(m+1),\\
 \tau=\mu B^2 4^{-J},\quad e_y=\tau/[32(m+1)],\quad
 \delta_z=\min\{1,\tau/[64(m+1)(LB+1)]\},\\
 e_z=\min\{L\delta_z^2/2,\tau/64\},\qquad\eta=\varepsilon/(4n),\\
 Q_A=1+W_0+(A_m+1)G_0/L,\qquad Q_H=1+W_0+G_0/\mu.       \tag{SR6}
\end{gathered}
\]

All are input-only and common across modes. Binary search selects horizons
without a linear search through them; executing their numerical values is
still paid. For each complete z, start w^0=c(z). At epoch r=0,...,J-1
anchor at the feasible reset w=w^r, set x_0=w and, for j=0,...,m, form

\[
 M_j(t)=\nabla F(x_j)^T(t-x_j)+(L/2)\|t-x_j\|^2,\qquad
 \psi_j(t)=(L/2)\|t-w\|^2+
       \sum_{l=0}^j\alpha_l[F(x_l)+\nabla F(x_l)^T(t-x_l)]. \tag{SR7}
\]

Call SR5 blockwise as follows. If g_i^j=gradient_i F(x_j), the PG model
uses lambda=L, q0=x_i-g_i^j/L, k=-||g_i^j||²/(2L), Q=Q_A, e=e_y/n.
For the prox model write its i-th summand as
`(L/2)||t-w_i||²+h_i^T t+b_i`, where
`h_i=sum_(l<=j) alpha_l gradient_iF(x_l)`. Then use lambda=L,
q0=w_i-h_i/L, k=b_i+h_i^T w_i-||h_i||²/(2L), Q=Q_A, e=e_z/n.
For the actual optimizer-only prox calls take b_i=0. The omitted total
`sum_(l<=j) alpha_l[F(x_l)-gradient F(x_l)^T x_l]` is constant in t,
so the summed error is still the full psi_j error. If full psi_j values
are reported, restore that total ONCE, including A_j c(z); it does not
enter the local optimizer query. The displayed completing-square k is
retained even when b_i=0. Restore every constant in any reported value.

These calls give original-feasible resets yhat_j, zhat_j with global
model objective errors at most e_y,e_z. Summing SR5's artificial distance
bound gives `||zhat_j-z_j*||<=delta_z` for the original minimizer z_j* of
psi_j. For j<m set `x_(j+1)=(A_j yhat_j+alpha_(j+1) zhat_j)/A_(j+1)`;
set w^(r+1)=yhat_m and discard history. The combination is feasible and
has second weight 2/(j+3). A boundary epoch anchor is never substituted
for the native strict repair center. No objective-based restart occurs.

The bounds Q_A,Q_H meet SF2's exact coordinate-endpoint squared-distance
test: every anchor/query lies in its native box, any other box point has
distance at most W_0, and ||h_i||<=A_mG_i. Use these fixed supplied Q values,
verifying the rational SF2 test for each actual q0. No selected remote-mode
or query-denominator-dependent Q choice is needed.

## 4. Imported restart proof with every replaced premise checked

RL9's proof requires precisely original convex feasible segments, diameter
B, smoothness L, artificial L-strong convexity, model errors e_y and prox
distance delta_z. SR1/SR3/SR5/SR7 supply each. It therefore yields

\[
 A_jF(\hat y_j)\le\min_{Y_z}\psi_j+E_j,\quad
 E_0=A_0e_y,\quad E_{j+1}=E_j+LB\delta_z+A_{j+1}e_y,
 \qquad E_m/A_m\le\tau/16.                              \tag{SR8}
\]

No step of that proof uses SOC residuals, the final outer optimizer,
original multipliers or the strictness of the moving anchor. Its shifted
quadratic bound uses only `||v-zhat_j||<=B`; all original gradient queries
are feasible convex combinations. Thus SF's adaptive query mechanism does
not change the invariant. Evaluating psi_m at the original optimizer y*
only in analysis and using constrained mu-strong growth gives

\[
 F(w^{r+1})-Q\le L\|w^r-y^*\|^2/(2A_m)+\tau/16,
 \quad \|w^{r+1}-y^*\|^2\le(\kappa/A_m)R_r^2+\tau/(8\mu)
                                      \le R_r^2/4,       \tag{SR9}
\]

where R_r=B2^-r and the last implication assumes ||w^r-y*||<=R_r, r<J.
It uses A_m>=8kappa and tau=mu R_J². Initial distance is at most B, so
v=w^J obeys ||v-y*||<=a. These are exactly RL10–RL11 with their supplied
premises, not a transplantation of RL's complete SOC theorem.

## 5. Final lower for every original physical point

At v form, for each block, `H_i(t)=gradient_iF(v)^T(t-v_i)+(mu/2)||t-v_i||²`.
Use SR5 with lambda=mu, q0=v_i-gradient_iF(v)/mu,
`k=-||gradient_iF(v)||²/(2mu)`, Q=Q_H and e=eta. Its lower ell_i satisfies
`0<=min_(P_i)H_i-ell_i<=eta`. Omitting the negative completing-square
constant would invalidate this assertion. For EVERY original y in Y_z,
strong Taylor on its feasible segment yields

\[
 F(y,z)\ge\mathcal L(z):=F(v,z)+\sum_i\ell_i.             \tag{SR10}
\]

RL13's original-segment residual proof applies: with e=||v-y*||,
`-sum_i min H_i<=g e+C e²`. It uses constrained optimality
`gradient F(y*)^T(t-y*)>=0`, not a vanishing boundary normal, and
`||gradient F(v)-gradient F(y*)||<=L e`. Thus

\[
 0\le F(v,z)-\mathcal L(z)\le g a+C a^2+n\eta
                                      \le\varepsilon/2. \tag{SR11}
\]

The final native-cut polytope contains ALL original points. Objective
threshold cuts and ellipsoid regions never occur in it. An SF PASS point
need not equal its final outer optimizer; SR10 uses only the verified
containing-polytope lower, and SR11 uses the proved SF objective gap.

## 6. Deterministic adaptive calls and complete finite mode optimization

SF fixes scanning, congruence pivots, equal-value choices and exact floor
rounding. Its entire adaptive threshold/cut/stopping transcript is a
function only of its local record, actual rational query and fixed
lambda,Q,e. It supplies no global selected-mode incumbent or shared
stopping test. Finish each block call independently before the fixed
synchronous next outer level. Variable internal work changes neither the
function's selected-mode arguments nor its charged uniform work cap.

If an epoch anchor coordinate has selected-mode radius R, its query x_j
has radius R+j; gradients, both reset responses and accumulated h_i have
radius R+j+1, because every full incident scope is a clique. Earlier
modes remain in the moving anchor. Hence v_i has radius T and the final
ell_i radius T+1. Assign each physical factor a home in C_b. Its final
evaluation has radius T+1 as well. Produce complete local rows on those
balls by any fixed full extension of each key; locality makes their
values extension-independent. Predicate-invalid extensions are legitimate
because all native records, polynomial data and SR3 exist there.

Compile `Lcal=c+sum_i[sum_(b home i) phi_b(v,z)+ell_i]`, retaining original
signed c exactly once. Enlarge each original bag to the union of radius
T+1 balls of its vertices. These bags have size
`p_T<=min(n,p b_(T+1))`, b_s=max_i|N_s[i]|. Running intersection follows
because the occurrence bags for a vertex are a union of original
occurrence subtrees indexed by a connected graph ball, with adjacent
subtrees intersecting. Exact rational bag DP minimizes Lcal over all Z_P,
gives beta and an attained zhat; recover v(zhat) from its local rows.
SR10 gives beta<=f*, original feasibility gives f*<=U=F(v,zhat), and
SR11 gives U-beta<=epsilon/2. Costs and predicates are neither filtered
by response histories nor replaced by a physical relaxation.

## 7. Common reset height, actual bits and unconditional replay

For each nonsingleton record and the THREE input-only call types
`(L,Q_A,e_y/n)`, `(L,Q_A,e_z/n)`, `(mu,Q_H,eta)`, compute SF5–SF6's h
using that native s,C_geom,K_geom and the given lambda,Q,e. Let H be their
maximum, a nonnegative integer. Run UNMODIFIED SF at its own h. Nested
dyadic lattices imply every reset coordinate denominator divides Delta2^H,
where Delta is a fixed product of original center/chart/singleton
denominators. SF may return its initial c incumbent, which also satisfies
this bound. Thus no wrapper rounding change is assumed, and H is fixed
before inspecting selected mode trajectories or temporary q0 denominators.
The SF6 formulas give `H<=poly(I+q+log(m+2)+J)`, including every numerical
margin, matrix/chart norm, field, width, inverse mu and request precision.

Within an epoch j>=1 the query mixes fresh reset points with coefficient
2/(j+2), so its denominators additionally divide j+2. Polynomial gradients
have height polynomial in I+D(H+log(m+2)); at most m+1 rational history
terms have at most the sum of their denominator bit lengths. Hence actual
q0,k and all artificial inputs have height poly(I+q+H+m+J). Each epoch
starts from a reset and discards its history. Raw SF iterates/cuts never
become the next physical response. This closes the finite-bit induction.

SF's INTERNAL work and lower/cut output still pay those actual query bits:
its PSD decomposition, thresholds, normals, ellipsoid floors and final
exact QP have the polynomial query-cost bound SF21. Numerical cut bounds
are not geometry-only cut-denominator bounds. Common physical reset does
not make those temporary values free. The resulting safe bound for
production, all output/certificates, optional full histories and replay is

\[
 \left[1+\sum_i\prod_{j\in N_{T+1}[i]}|Z_j|+NK^{p_T}\right]
                 \operatorname{poly}(I+q+H+m+J+T+1).     \tag{SR12}
\]

The exponent is fixed by the chosen verifier and accepted query routines.
Physical/chart dimensions and LMI orders enter ordinary polynomial query
work, but can increase numerical geometry/conditioning and therefore T
and the mode exponent. m=O(sqrt(L/mu)) and J=O(1+log(B/a)) remain numerical
costs. Paths retain K^O(T) states; large balls can force full enumeration.
There is no generic accuracy-bit or dimension-polynomial mixed-mode claim.
DP messages sum only the selected original factor/tangent rows, whose
actual denominator heights are paid; no denominator product over every
possible native-cut catalog is assumed.

A final checker verifies original charts/equalities/strict centers/rows/
LMIs, complete data and the SR3 certificate; original feasible responses
and exact original gradients/factors; every final saved nonzero xi and
native-cut identity SF8; the redundant cube implication; SF20 QP/KKT and
objective INCLUDING k; and original predicates, exact DP, U and actual
gap. Chart stationarity is sufficient because the complete native chart
is checked. These data alone prove the final whole-original-domain lower.
Neither the SF progress transcript nor restart progress is needed for
soundness replay; they justify the finite production/error bound. To check
any claimed intermediate SF query success, also check its returned native
feasible point and actual H(w)-ell<=e. No numerical SDP tolerance is trusted.

All-singleton, mixed-menu, zero-order/constant rows and empty Z_P cases
follow Section 2. Singleton calls are exact and need no margin. A zero
chart dimension never enters SF ellipsoid formulas. The mu=L and J=0
branches use the same formulas (no division by 1-mu/L); J=0 skips epochs
and still performs final tangent recovery. An optional n=0 branch avoids
every per-block division. No new physical coupling or face discovery is
introduced in any branch.

## 8. Stronger baselines, evidence and review boundary

[Gärtner–Magron–Vallentin](../../literature/papers/gartner2026-sums-of-squares-in-polynomial/fulltext.md),
Theorem 2.2, physical p.5, already gives paid rational original-feasible
strict-SDP approximation and, from its guarantee, a value enclosure.
SF credits GLS, rational shifted-PSD separation, rigorous SDP bounds,
polyhedral value/tangent certificates and exact convex QP. Ordinary global
fixed-slice convex optimization, including SDP/quadratic-SDP where its
actual rational formulation and geometry are paid, affordable full mode
enumeration, separable physical value tables and eligible exact
indicator/SFM formulations remain stronger simple baselines. This note proves neither an authentic useful
native sparse-model fit nor superiority to those methods. Classical
restart/acceleration and SPD inverse decay already explain the conditioning
scale; the changed original-LMI local certificate interface is the claim.

[Owned evidence](../checks/semidefinite_local_response/README.md) binds this
complete source, exact accepted imports and bounded interface diagnostics.
Finite computations are author evidence, not a generic SDP implementation
or proof review. Two fresh independent non-author FULL reviewers must
each cover SR1–SR12, the theorem, every changed import/call/constant/error/
precision/locality/DP/output/replay/branch and source/baseline statement,
including every owned diagnostic example.
All new claims remain CANDIDATE until that process and required repairs
finish. No network, prior-artifact edit, project-wide verification or CI
inspection was used. The complete source and explicit package freeze at
handoff; historical evidence is never relabeled after a later repair.
