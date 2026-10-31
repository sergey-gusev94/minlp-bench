# Amortized transport of OBBT certificates through McCormick rebuilds

Date: 2026-10-26. Assigned direction: `amortized-dual`.
Status: revised package through two fresh independent mathematical reviews;
scoped clarifications and version coverage are in `../../reviews/ACCEPTED.md`.
All comparisons below use local repository sources. Publication priority is
unestablished. No solver integration or runtime claim is made.

The useful positive result is a stronger contract for an existing bound:
**fixed nonnegative multipliers give a monotone residual-corrected certificate
through nested, matched McCormick rebuilds.** Its improvement has an exact
nonnegative decomposition, including a cancellation term that can dominate
the endpoint-product terms. A sparse event evaluator transports a bank of
these bounds and fixed primal witnesses without scanning every stored
certificate after every change. Their gap-validity sets have explicit finite
quadratic certificate tests relative to the row-validity domain, without
basis nonsingularity or strict complementarity.

## Result status

| ID | Result | Status and contribution boundary |
|---|---|---|
| B0 | Residual-corrected dual bound and primal bracket | Existing; recalled to define the interface, not claimed new. |
| M1 | Exact endpoint-product and cancellation decomposition; necessary and sufficient strict-gain criterion | New candidate identity/contract relative to the checked local OBBT sources. Evaluates B0; it is not a stronger numerical bound than B0. |
| M2 | Monotonicity of the *fixed-multiplier* corrected bound over arbitrarily long nested matched McCormick updates | Shared supporting result with `../facet-migration/main.md`, not a separate new contribution. Allows simultaneous box and cutoff changes; no basis stability required. |
| M1a | Nonstationary-multiplier extension with an explicit initial-residual domain gain | New candidate extension of the same identity; accepts sign-checked approximate dual proposals without exact stationarity. |
| S1 | Exact event-based transport of many dual certificates and fixed primal witnesses, with counted incidence work | New candidate amortization contract/application of sparse incremental linear algebra. Classical ingredients; no general sublinear-in-input promise. |
| V1 | Finite quadratic certificate tests relative to the row-validity domain for an unchanged multiplier/witness pair to certify a prescribed gap | New candidate certificate-region description. Exact for that pair, not the LP's maximal optimal-basis region or all possible certificates. |
| N1 | A single endpoint change can have unbounded matrix-update rank | Proved obstruction to parameter-count-only Woodbury costs. |
| N2 | Monotonicity for arbitrary changing rows, permanent primal retention, and universal sparse-update savings | False; counterexamples below identify the required premises. |

## 1. Closest sources and the unresolved question

The following are actual comparison locators, not claims that the cited
literature lacks every possible analogue.

* `paper-adaptive-obbt/sections/constraints.tex:474`, Proposition
  `prop:corrected-dual-con`, already gives
  `lambda^T b + sum_j max(q_j l_j,q_j u_j)` after a matrix rebuild. Its
  preceding example at line 452 and discussion at lines 497–518 include a
  square-rebuild reuse iteration. Repeating that formula is insufficient.
* The same file, lines 99–255, gives fixed-matrix dual envelopes, cutoff
  multipliers and exact basis regions. Lines 303–398 give primal–dual
  brackets and witness persistence for a changed cutoff. Lines 523–590,
  Proposition `prop:rebuilt-basis-con`, already give parameter-dependent
  inverse-basis certificates, rational validity inequalities, and Lagrangian
  sensitivities. A Woodbury formula alone would repackage these results.
* `paper-adaptive-obbt/appendices/numerical-validation.tex`, Proposition
  `prop:dual-residual` and its proof, identify the residual-corrected formula
  as the ordinary LP dual function with box multipliers eliminated. Its
  directed-rounding machinery is also existing. The appendix
  `parametric-proofs.tex`, coverage proofs, distinguishes a verified region
  from a cover of all subsequent parameters.
* `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, §§2–4,
  Propositions C1–C3, gives the earlier cutoff/basis/witness contracts;
  §9 requires row and node scope. `theory/remaining-benefit.md`, R2–R5,
  already gives current-round filtering, rebuilt-hull protection, mixing,
  finite cutoff frontiers and residual tails. `theory/effort-allocation.md`,
  §§1–4, separates actual run costs from a baseline comparison. None of
  those conclusions is reasserted as new here.
* `research-20261003-adaptive-obbt/CLOSEOUT.md`, “Remaining research
  questions,” explicitly leaves cheap native certificate production with a
  net saving unresolved. Its experiment also shows that fewer directional
  LP calls need not save total enhancement time.
* `research-20260922/iterated-obbt/theory.md`, §§1–4b, and
  `proofs-12-11.md`, A.4/B.3, concern rebuilt-map monotonicity, local rates,
  boundary behavior and clipped composite constructions. **Monotonicity of
  the true support/map is distinct from M2's monotonicity of one fixed
  approximate certificate.** `literature.md`, §1.3, already credits
  Gleixner et al.'s Lagrangian variable bounds as an approximation of
  iterated OBBT; `literature-cluster.md` supplies the rate/prior-art boundary.
* `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution boundary”
  and the Gleixner, Neumaier and Borrelli entries, expressly credit dual
  reuse, safe residual bounds and parametric LP tools. This work preserves
  those attributions and its recorded source-access limitations.
* Pertinent later material:
  `research-20261009-broad/literature-dual-bound-survey.md`, §3, row
  “Dual-based tightening / Lagrangian bounds,” records learned root LVB
  propagation, including cost evidence from earlier literature. Its other
  node-strengthening rows emphasize that stronger bounds can cost more.
  `research-20261022-structural-oracles/theory/residual.md`, “A quantified
  near-forest family,” already develops a forest-plus-residual oracle and
  additive residual-mass guarantees. Replacing box support with a forest
  oracle is therefore not pursued as a generic new idea here; moreover,
  original-variable McCormick rebuilds leave residuals only on original
  columns, where the unrestricted box support is already exact.
* `results/mccormick-gap-degeneracy-bound.md`, “Theorem” and remarks 1–2,
  and `results/mccormick-hereditary-density-characterization.md`,
  “Statement” and “Scope for process systems engineering,” bound the
  vertical McCormick/hull gap using graph density. That is a different
  quantity from directional certificate error or certificate-update work.
  In particular a forest has bounded density and degeneracy but may have
  arbitrarily large maximum degree, as N1's star demonstrates. Their gap
  guarantees cannot substitute for the incidence premises in S1.

**Question left open by these comparisons.** Can the existing corrected
certificate be kept useful, certified, and cheap over many simultaneous
rebuilds without tracking an optimal basis, and can its gain and update work
be characterized exactly? M1–V1 answer this for an explicitly restricted
family. They do not give all-future support-error bounds.

## 2. Model, signs, and scope

Use maximization throughout. A signed OBBT direction is `c=+e_i` or `-e_i`
on the original variables, extended by zero on lifted variables. Write

```text
R(theta) = {z=(x,w): A(theta) z <= b(theta), x in B(theta)},
h_c(theta) = sup {c^T z: z in R(theta)},
q(theta) = c - A(theta)^T lambda,          lambda >= 0.       (1)
```

Box rows may also appear in `A`; their duplication in the known support box
does not change validity. A cutoff is `a^T z<=U`, with multiplier `eta>=0`.
All coefficients, stored multipliers and witnesses are exact rational data.
All statements about validity for the nonlinear model additionally require
the current rows to be valid on the current node's domain. Local cuts do not
become valid at siblings by matching coefficients or row names.

For M1/M2, the changing rows, other than box RHSs and the cutoff RHS, are
matched copies of these McCormick rows for `w_e=x_i x_j`:

```text
s_e ( beta_e x_i + alpha_e x_j - w_e ) <= s_e alpha_e beta_e.
```

Here `s_e=+1` for the lower LL and UU corners and `s_e=-1` for the upper
LU and UL corners. The corner label stays fixed when the box changes.
Repeated indices `i=j` are allowed; combine their contributions on column
`x_i`. The two upper square rows coincide and can be represented once or
with separately recorded multipliers. A coefficient change caused by a
different representation, row scaling, different factorization, or cut
replacement is not a matched rebuild without first transforming the record.

Initially assume exact stationarity `A_0^T lambda=c`. Auxiliary columns in
these rows and all other row coefficients except original-variable columns
are fixed, so every later `q` has only original-variable entries. In
particular no unspecified auxiliary bound is needed. Define

```text
D(B,U) = lambda^T b(B,U) + H_B(q_x),
H_B(v) = sum_i max(v_i l_i, v_i u_i).                        (2)
```

For every feasible `z`, `c^T z<=lambda^T b+q_x^T x<=D`. This is B0,
already proved in the paper. A nonempty relaxation makes `h_c<=D` a finite
upper bound. If a currently feasible witness `p` is present, then
`c^T p<=h_c<=D`. For `c=-e_i`, the valid lower endpoint is `-D`, not `D`.
For the general S1 theorem, `q` may include auxiliary coordinates, provided
finite valid support bounds are supplied for every nonzero residual entry.

## 3. M1: exact gain decomposition on nested boxes

Let `B'=[l',u'] subset B0=[l0,u0]`. For every selected corner row let

```text
delta_alpha_e = alpha'_e-alpha0_e,
delta_beta_e  = beta'_e-beta0_e,
g_e = |delta_alpha_e delta_beta_e|.
```

Split its residual change into **two incidences**, even for a square:

```text
t_e,i = -lambda_e s_e delta_beta_e,
t_e,j = -lambda_e s_e delta_alpha_e.                         (3)
```

Let `P_i` be the sum of positive incidences on variable `i`, and `N_i`
the sum of absolute values of negative incidences. Thus `q_i=P_i-N_i`.
Let the box-row multipliers be `mu_i^-` for `-x_i<=-l_i` and `mu_i^+`
for `x_i<=u_i`; absent rows have multiplier zero. Set `D0=lambda^T b0`.

**Theorem M1.** Under the matched-row and initial-stationarity premises,

```text
D(B',U') = D0 + eta (U'-U0)
  - sum_i [mu_i^- (l'_i-l0_i) + mu_i^+ (u0_i-u'_i)]
  - sum_e lambda_e g_e
  - sum_i (u'_i-l'_i) min(P_i,N_i).                          (4)
```

This holds for cutoff increases as well as decreases. If `U'<=U0`, every
subtracted term is nonnegative. Hence `D<=D0` for arbitrarily large box
contractions; no “small coefficient change” premise is needed for this
specific family. With `U'<=U0`, strict improvement `D<D0` occurs if and only
if at least one displayed nonnegative gain is positive. In particular a
positive cancellation gain requires positive current width and residual
incidences of both signs on that coordinate.

*Proof.* For a single unweighted corner row define its two unweighted
incidences `v_i=-s delta_beta`, `v_j=-s delta_alpha`. Direct substitution
gives

```text
s alpha' beta' + H_[l'_i,u'_i](v_i)
                  + H_[l'_j,u'_j](v_j)
       = s alpha0 beta0 - |delta_alpha delta_beta|.           (5)
```

For LL, both changes are nonnegative, both coefficients `v` are
nonpositive, and the selected support endpoints are `alpha',beta'`.
Expansion of the left side gives
`alpha' beta' - delta_beta alpha' - delta_alpha beta'
=alpha0 beta0-delta_alpha delta_beta`.
For UU both changes are nonpositive, and the same expansion uses the upper
endpoints. For LU, `s=-1`, `delta_alpha>=0`, `delta_beta<=0`, and the
selected endpoints are again `alpha',beta'`; expansion gives
`-alpha0 beta0+delta_alpha delta_beta`. UL is the exchanged case. These
four computations prove (5), including zero changes and endpoints of either
sign. With a repeated variable, (5) still sums two *separate* incidence
supports; their later aggregation accounts for any incompatibility.

For arbitrary scalar incidences with positive total `P` and negative
magnitude `N`,

```text
sum_incidence H_[l,u](v) - H_[l,u](sum_incidence v)
             = (u-l) min(P,N).                             (6)
```

Indeed the first term is `uP-lN`. If `P>=N`, the second is `u(P-N)`;
otherwise it is `l(P-N)`. Both cases give (6). Multiply (5) by each
`lambda_e>=0`, sum, and use (6) on each original coordinate. Unchanged
rows contribute their old RHS value; box rows contribute the negative
shrinks in (4); the cutoff contributes `eta(U'-U0)`. Initial stationarity
ensures that the sum of the incidences is exactly the residual in (2).
This proves (4). The strictness assertion follows because its nonnegative
summands cannot cancel. QED.

**Corollary M1a (nonstationary multipliers).** Exact stationarity can be
removed if finite nested support boxes `Z' subset Z0` for *all* nonzero
residual coordinates are supplied. Set `q0=c-A0^T lambda` and
`D0=lambda^T b0+H_Z0(q0)`. Add `q0_i` as one extra residual incidence
on each original variable before forming `P_i,N_i`; call the resulting
totals `P_i^0,N_i^0`. Auxiliary residuals are constant because their row
coefficients do not change. Then the exact identity is

```text
D' = D0 + eta(U'-U0) - box_gain - sum_e lambda_e g_e
          - [H_Z0(q0)-H_Z'(q0)]
          - sum_i (u'_i-l'_i) min(P_i^0,N_i^0).             (4a)
```

Here `box_gain` is as in (4); if explicit auxiliary box RHSs also change,
include their analogous multiplier gains. Every term subtracted in (4a)
is nonnegative on nested boxes and a nonincreasing cutoff. Thus both the
monotone-bound conclusion and its exact strict-gain test also apply to
arbitrary sign-checked nonnegative multiplier proposals. A floating-point
proposal is treated as its exact rational value; numerical stationarity
is not presumed.

*Proof.* Before applying (6), include the initial original residual among
the incidence supports. The sum of those initial support terms, together
with the unchanged auxiliary residual support, is `H_Z'(q0)`. Equations
(5)–(6) therefore give (4a) after adding and subtracting `H_Z0(q0)`.
Nested support boxes imply `H_Z'(q0)<=H_Z0(q0)`. This also proves the
sign and strictness assertions. QED.

**Meaning and limitations.** This identity explains when rebuild reuse
necessarily pays in bound strength. A row weighted by `lambda_e>0` gives
the endpoint-product gain only if both of its selected corner endpoints
move. Residual cancellation can give a first-order gain even when those
products are only second order. Opposite original endpoint signs are
irrelevant: it is the *residual-incidence* signs that determine cancellation.
The formula neither proves that `D` is close to the true support nor that
its computation is worth its cost. `D0` need not be the old exact support:
initial stationarity proves dual feasibility, not optimality. Even a strict
certificate decrease need not improve a current signed box endpoint if
the decreased certificate still lies above that endpoint.

**Examples.** The paper's square example has `u0=2`, `u'=5/4`, tangent
multiplier `1/4`, cutoff multiplier `1/4`, and unchanged cutoff `U=1`.
Equation (4) gives
`D=5/4-(1/4)(3/4)^2=71/64`, agreeing with the existing example; the new
content is the general identity, not this previously known number.

For a cancellation example on `[0,2]^2`, retain LL and UU lower product
rows with multipliers `1/2` each, and the fixed row `w-y<=0` with
multiplier one. Their sum has objective `c=e_x` and value `D0=2`; the
feasible point `(x,y,w)=(2,0,0)` attains it. Rebuild on
`[t,2-t]^2`, `0<=t<=1`. Each variable has `P_i=N_i=t/2`, giving total
cancellation `2t-2t^2`, while total endpoint-product gain is `t^2`.
Thus `D=2-2t+t^2`. At `t=1/2`, the two gains are `1/2` and `1/4`, and
the certificate is `5/4`. The original point `(1,1/2,1/2)` is feasible
there, so this is a nonempty OBBT example. No claim that the bound is exact
is needed.

## 4. M2: monotonicity along an entire reuse history

The same fixed-multiplier monotonicity is proved in
`../facet-migration/main.md`. It counts once as shared supporting mathematics.
M1/M1a's exact gain decomposition, including cancellation, is the additional
identity here; M2 is not another new duality or propagation principle.

The fact `D(B',U')<=D0` does not alone prove monotonicity between arbitrary
intermediate boxes, where the old multipliers need no longer be stationary.
The following argument supplies that missing step.

**Theorem M2.** Let `B_{k+1} subset B_k` and `U_{k+1}<=U_k`. Keep
nonnegative multipliers fixed on the same matched McCormick, fixed, box
and cutoff rows. Suppose the residual has only original coordinates, as
above. Then

```text
D_{k+1} <= D_k
  - eta (U_k-U_{k+1})
  - sum_i [mu_i^- (l_{k+1,i}-l_{k,i})
             + mu_i^+ (u_{k,i}-u_{k+1,i})]
  - sum_e lambda_e |delta_alpha_{k,e} delta_beta_{k,e}|.      (7)
```

There is no requirement that any stored primal point survive, that any
basis remain optimal, or that any inequality be strict. The conclusion
holds across an arbitrary finite number of updates and therefore for every
finite prefix of an infinite history.

*Proof.* Write the slack polynomial of a row as
`sigma_B(z)=s(alpha beta-beta x_i-alpha x_j+w_e)`.
For all `x in B' subset B`,

```text
sigma_B'(z)-sigma_B(z)
 = s[delta_alpha(beta-x_j)+delta_beta(alpha-x_i)
                                      +delta_alpha delta_beta]
 <= -|delta_alpha delta_beta|.                            (8)
```

For LL, `beta-x_j<=-delta_beta` and
`alpha-x_i<=-delta_alpha`; multiplying by their nonnegative changes proves
(8). For UU both changes are nonpositive and the reversed endpoint
inequalities give the same conclusion. For LU and UL, multiply the
corresponding endpoint inequalities with their signed changes and `s=-1`;
equivalently the maximum in (8) is exactly the single-row calculation
(5). A square still satisfies the inequality even if the separate maxima
are incompatible.

The Lagrangian `L_B(z)=c^T z+lambda^T(b(B,U)-A(B)z)` is independent of
`w` because its auxiliary residual vanishes. Hence `D(B,U)=max_{x in B} L_B`.
Sum (8) with the nonnegative multipliers and add the constant changes
in box and cutoff slacks. This gives the right side of (7) as a pointwise
upper bound for `L_{B'}(x)` on `B'`. Maximize over `B'`, then use
`max_{B'} L_B<=max_B L_B`. QED.

If nonzero auxiliary residuals are present, the same proof works with
nested finite auxiliary support boxes and the same matched-row structure;
it does not justify nonnested auxiliary bounds or arbitrary composite
relaxation changes. Adding rows with multiplier zero leaves M1/M2 unchanged
and can only restrict the primal feasible set. Deleting or invalidating a
positively weighted row requires dropping its multiplier and recomputing;
the fixed-multiplier monotonicity conclusion then does not follow.

Equation (7) is a guaranteed decrease of the *certificate*. It is not a
contraction estimate for the unknown gap `D-h_c`. Both ends of that gap can
move, and a previously sharp certificate can become loose.

## 5. S1: sparse amortized transport of a certificate bank

This theorem applies to general changing rational rows, not only McCormick
rows. Its validity comes from B0; its content is an exact update-work
contract, including work often hidden in a “no new LP” claim.

Store `K` dual records `(c_t,lambda_t)` with `lambda_t>=0`, and `W` fixed
primal points `p_v`. Records may serve different signed coordinate
objectives and need not share a basis. For every dual record cache

```text
s_t = lambda_t^T b,
q_t = c_t-A^T lambda_t,
f_tj = max(q_tj L_j,q_tj H_j),
D_t = s_t + sum_j f_tj.                                   (9)
```

Store nonzero multiplier incidences by row
`I_r={t:lambda_tr!=0}` and nonzero residual incidences by column
`J_j={t:q_tj!=0}`. These are indices, not assumptions of sparsity.
For each primal point store every row slack and every support-bound slack,
plus a count of negative slacks. A point is currently feasible exactly when
its count is zero. Row identities include their validity provenance.

For an update let `Delta a_r`, `Delta b_r` be row changes. Let `C` be
changed coefficient entries and `E` the changed support-bound coordinates.
Process coefficient/RHS changes using old finite support bounds first, and
process support-bound changes second. Old bounds must be available even for
coordinates whose residual was zero and becomes nonzero; alternatively
batch the changes and compute each final support term on its new finite
interval. For every touched dual record,

```text
s'_t = s_t + sum_r lambda_tr Delta b_r,
q'_tj = q_tj - sum_r lambda_tr Delta a_rj.                  (10)
```

Whenever `q_tj` changes, subtract the old `f_tj`, recompute it, add the
new value, and update membership in `J_j`. When `[L_j,H_j]` changes,
visit only its current `J_j`. Exact zero terms have zero support regardless
of endpoint changes. A row addition has new multipliers zero; a deletion
can be processed as replacement of the row by `0<=0`, which erases its
multiplier's contribution before the row record is removed.

Primal slacks obey

```text
sigma'_rv = sigma_rv + Delta b_r - Delta a_r^T p_v.         (11)
```

Update sign counts when these or the changed bound slacks cross zero.
A new row must be evaluated on every stored point unless a separate valid
bulk certificate is supplied. It may invalidate all witnesses even though
every old dual bound stays valid.

**Theorem S1.** Equations (9)–(11), with the stated indices and sign counts,
maintain exactly the same upper bounds and witness feasibility decisions
as full recomputation, including sign changes, row additions/deletions and
zero widths. No LP solve is required. Under an exact arithmetic RAM with
constant-time indexed list access, the dual arithmetic work over an update
sequence is

```text
O(initialization + sum_updates (1 + input_delta_size + T + Q + Z)), (12)
T = sum_changed_RHS_rows |I_r|
                       + sum_(r,j) in C |I_r|,
Q = sum_j in E |J_j|       (after coefficient changes),
Z = number of requested certificate outputs.
```

The number of support-term recalculations caused by coefficient changes
is at most the second part of `T`; batching equal `(t,j)` touches can
reduce it. Bound-output access is O(1) per requested record after updates.
Initialization costs at least reading the model and stored records;
a direct implementation uses
`O(model_size + S_lambda + sum_t sum_(r:lambda_tr!=0)nnz(a_r) + Kd)`
arithmetic, where `S_lambda` counts stored nonzero multiplier incidences.
Dual-bank storage is `O(model_size+S_lambda+Kd)`, including multipliers
and row reverse indexes, not just `Kd`. Witness storage adds `O(W(m+d))`
as below. Sparse representations replace dense zeros when useful. The
constant-time index assumption includes membership handles for deletions;
without them, searching lists or rebuilding indexes must be charged.

For witnesses the additional update arithmetic is

```text
O(W [input_delta_size + sum_changed_rows (1+nnz(Delta a_r))
          + sum_added_rows (1+nnz(a_r)) + |E|]),             (13)
```

with a potentially smaller cost if a separately counted witness-coordinate
index avoids zero products. This bound intentionally does not assert
sublinear work in `W`. If an envelope minimum or maximum over many records
is maintained, balanced trees add logarithmic update costs; (12) describes
individual cached bounds, not a free aggregate query.
Witness initialization requires `O(W(nnz(A)+m+d))` arithmetic and
`O(W(m+d))` storage for its coordinates, slacks and counts. The witnesses
are fixed: moving or mixing a witness requires separately charged slack
updates and is not free under (13).

*Proof.* Suppose (9) holds before an update. Linearity gives (10) exactly.
Changing a coefficient only affects records in its row's `I_r`; all other
weighted contributions are exactly zero. Replacing each affected support
term by its exact new value preserves `D_t=s_t+sum_j f_tj`.
For a bound change, a residual exactly zero contributes zero before and
after, and every nonzero residual is enumerated in `J_j`. The chosen
processing order ensures that both changes together use the new residual
and the new bounds, without omitting a newly nonzero residual. Each event
cost is charged to an incidence in `T` or `Q`. Reporting costs `Z`.
Induction proves both the maintained identities and (12).

Equation (11) is the exact expansion of `b'_r-a'_r p_v`. Sign counts
therefore detect feasibility even if a point leaves and later reenters the
relaxation; zero is feasible. Initialization has the separately stated cost.
Changed rows, added rows and changed bound slacks have the work counted in (13).
For deletions remove the deleted slack from the count. Induction proves
the claim. B0 and feasibility give the certified primal–dual brackets.
QED.

For matched McCormick rows, each row has at most three nonzero columns
(fewer after combining a square), so the changed-row arithmetic per
multiplier incidence is constant. **This does not bound how many rows or
multiplier records an endpoint change touches.** Cutoff RHS changes cost
the number of nonzero stored cutoff multipliers. Dense certificate banks
or common nonzero residual coordinates can make one update touch all `K`
records. There is no unconditional saving over a fresh sparse pass.

**Bit premises.** Counts (12)–(13) are arithmetic counts, not bit-time
bounds. If the model, current input parameters, stored multipliers and
witness coordinates have rational numerator/denominator bit length at most
`B`, the products here have a constant number of such factors. A sum of
`N` of them has a common-denominator representation of bit length
`O(NB+log N)` by multiplying denominators; reduction by gcd cannot increase
it. Thus every maintained scalar, as a function of current data, has a
polynomial-size reduced rational representation. Exact normalized
arithmetic gives a bit cost equal to the counted operations times a
polynomial in the largest such operand length. This is not constant time.
The bound requires bounded current input bit lengths; repeatedly generated
exact endpoints need not satisfy a uniform `B`. Storing an unreduced chain
of historical increments can also accumulate unnecessary history-dependent
bits. Normalize scalars, and rebuild from current data when needed; count
that rebuilding work. No bit advantage over solving an LP is established.

## 6. V1: a finite gap-validity region without a basis

Fix `lambda>=0`, a signed direction `c`, a rational witness `p`, and a
desired rational gap `epsilon>=0`. Keep one fixed row inventory and validity scope.
For this section coefficients are those of matched original-variable
McCormick rows, fixed rows, box rows and a fixed-coefficient cutoff; the
parameter is `theta=(l,u,U)`. Extra fixed rows are allowed.
Assume stationarity at the base parameter, so that `q_w=0` identically.
The residual `q_x(theta)` is affine in the endpoints. For each sign choice
`tau in {-,+}^n` define the closed cell

```text
C_tau = {theta: l<=u,
                 q_i(theta)>=0 if tau_i=+,
                 q_i(theta)<=0 if tau_i=- }.
```

On this cell use `v_i(theta)=u_i` for `+`, and `l_i` for `-`, and put

```text
G_tau(theta) = lambda^T b(theta)
                         + sum_i q_i(theta) v_i(theta) - c^T p.

V_tau = {theta in C_tau:
             p_x in [l,u], A(theta)p<=b(theta),
             G_tau(theta)<=epsilon}.                      (14)
```

Also intersect with the declared domain on which all local rows are valid.
For lifted known bounds beyond `A`, include the witness tests explicitly.
If nested reuse is desired add `l>=l0,u<=u0`; this is not needed for B0
validity at an individually valid parameter.

**Theorem V1.** The finite union `V=union_tau V_tau` is precisely the set
of in-scope parameters where this fixed witness is feasible and this fixed
multiplier/box certificate proves

```text
0 <= h_c(theta)-c^T p <= D(theta)-c^T p <= epsilon.          (15)
```

Every displayed algebraic inequality in (14) has degree at most two with
rational coefficients. This description is relative to the external row-
validity domain. The full region has a finite quadratic semialgebraic
description if the domain also has such a description. This is a sufficient
condition, not a necessary one; an arbitrary
external domain need not be semialgebraic or degree two. Each displayed cell is described by polynomial inequalities;
it need not be convex. There are at most `2^n` sign descriptions and only
`2^s` if the residual has `s` nonidentically-zero coordinates. Ties `q_i=0`
can appear in either cell, and cause no ambiguity.

*Proof.* Each coefficient of `A` is affine in the endpoints and each RHS
is at most quadratic; the cutoff is affine in `U`. Consequently `A p<=b`
has degree at most two. Each `q_i` is affine, and `q_i v_i` is a product
of affine functions, so `G_tau` is at most quadratic. On `C_tau` the
chosen endpoint gives exactly `max(q_i l_i,q_i u_i)`; hence
`G_tau=D-c^T p`. A feasible witness makes the support nonempty and bounds
it from below. B0 gives its upper bound, proving (15).
Conversely, if this witness is feasible and this fixed corrected bound
has gap at most `epsilon`, choose the actual residual signs. The parameter
then belongs to the corresponding `V_tau`. This proves the precise-set
statement, which concerns the selected pair's certification ability,
not whether the true gap happens to be small for other reasons. QED.

At `epsilon=0`, the fixed pair proves exact support optimality. Degenerate
LPs, tied optima, zero multipliers and zero-width original boxes are allowed;
no basis inverse occurs. For a finite witness pool and dual bank, use the
union over pairs with the same direction. This remains finite, although
enumeration can be exponential and is not recommended for online use.
Membership at one parameter uses S1's cached values; no sign-region
enumeration is required. New rows add witness tests and zero multipliers;
the old region must be intersected with their witness-feasibility sets.
If a new row has higher-degree parameter dependence, the degree-two claim
no longer applies. General composite-factor auxiliary bounds can likewise
raise degrees and require an extended analysis.

When (15) holds, using the certified endpoint `D` in place of an exact
directional LP loses at most `epsilon` of tightening for this support
problem. One may also cap `D` by the current signed endpoint. This is a
precise reason to omit that LP if the selected tolerance is acceptable;
it gives no bound on errors propagated through later rebuilt rounds.

This is a *current support* accuracy certificate. It has no automatic
all-future-round meaning. Certifying an entire proposed parameter set
requires verifying all of (14) throughout that set. Checking vertices is
not sufficient for arbitrary quadratics: `t(1-t)<=0` holds at `t=0,1`
and fails inside. Even an exactly described region need not have a
nonempty neighborhood about a degenerate base point.

**An explicit simultaneous-change region.** Use the square relaxation on
`[0,u]`, the direction `c=e_x`, and only the upper-endpoint tangent and
cutoff multipliers, each `1/4`, obtained at `u0=2` (any base cutoff).
Retain `p=(1,1)`. For `1<=u<=2` and `U>=1` this point satisfies every
square McCormick row and the cutoff. Here

```text
q_x=1-u/2 >= 0,
D(u,U)=u-u^2/4+U/4,
V_epsilon = {1<=u<=2, U>=1,
                         u-u^2/4+U/4-1<=epsilon}.          (16)
```

This is exactly V1 for this pair on that parameter domain. At
`u=5/4,U=1`, it certifies a gap of `7/64`; at `u=5/4,U=21/20`, it
certifies `39/320<1/8`. For a base cutoff `U0=5/4`, both points combine
a box shrink and a cutoff improvement. They require no optimal-basis
continuation. For `U<1`, this particular witness fails, irrespective of
what the dual bound or the true support does. A different witness could
still certify the new support.

## 7. Failed routes and sharp boundaries

### N1. One endpoint parameter does not imply a rank-one matrix update

Take the star products `w_j=x_0 x_j`, `j=1,...,m`, and their LL lower
rows. Change only `l_0` by `delta!=0`, leaving every `l_j` fixed. In row
`j` the coefficient of `x_j` changes by `delta`; coefficients on the
other leaves are unchanged. The submatrix of the row change on the leaf
columns is `delta I_m`, so its rank is `m`. This proves unbounded update
rank from a single moved endpoint. It does not depend on a numerical rank
threshold or ill-conditioning.

A valid Woodbury contract must count affected columns/rows or actual rank,
then still check primal feasibility and nonnegative transported duals.
The paper already supplies the resulting general basis-validity contract.
Deriving Woodbury alone would add classical matrix algebra, not resolve the
amortization issue. S1 instead counts touched multiplier incidences.

### N2. Arbitrary coefficient changes can destroy monotonicity

On the unchanged known box `0<=x<=1`, maximize `x`. At the base parameter
use the row `x<=1` with multiplier one. Replace it by `0*x<=1`.
Both feasible sets are exactly `[0,1]` once the known box is included,
so the true support stays one. The fixed-multiplier corrected bound goes
from `1` to `1+max_[0,1] x=2`. Thus monotonicity of feasible sets or true
supports does not imply monotonicity of a fixed certificate. Matched
McCormick slack domination (8) is substantive.

### Primal retention can fail after a single rebuilt row

For the square relaxation on `[0,u]`, the point `(x,w)=(5/4,1)` is
feasible at `u=2`: its upper tangent is `4x-w<=4`. At `u=5/4`, the new
tangent is `(5/2)x-w<=25/16`, whose left side at that point is `17/8`,
strictly larger than `25/16`. The point still lies in the new original
box and satisfies the same cutoff `w<=1`, but is no longer a witness.
M1/M2's dual guarantee does not protect primal feasibility.

### Row additions cannot be ignored in a gap certificate

Maximize `x` on `[0,1]` with stored primal/dual optimum one. Add `x<=0`.
The old upper bound one remains safe with zero new multiplier; the old
primal witness one becomes infeasible and the support is now zero.
Retaining the old zero-gap certificate would be false. Equations (11)
and (14) explicitly reject it. A row with invalid local provenance must
likewise be dropped from the dual before reuse, rather than treated as a
valid addition at the wrong node.

### A residual graph oracle does not strengthen the original-column case

If only original-variable coefficients change and old stationarity is
exact, `q_w=0`. The full termwise McCormick polytope projects onto the
entire original box: every `x in B` has its exact product lift. Its
support of `q_x^T x` is therefore exactly `H_B(q_x)`. Solving a forest
or even the complete McCormick-only residual LP gives no better correction.
Additional coupling rows or auxiliary-column residuals can change this
conclusion, but that is a different problem requiring counted work.

## 8. Strongest next direction

The best next step is to test whether the **gain certificate per touched
incidence** in M1 and S1 is useful on sparse native dual records. A
mathematical extension should seek a family where row-multiplier incidence
and residual support stay uniformly small while the certified gap region
V1 stays useful. That would be a structural theorem with a real amortized
advantage, rather than an unconditional “no new LP” claim.

The first concrete target is sparse bilinear models with a bounded-degree
product graph and stored duals of bounded row support. Here degree counts
incident represented product occurrences, with a uniformly bounded number
of facets and duplicate rows per occurrence and duplicate box rows per
coordinate. Equivalently, a simple-graph degree requires uniformly bounded
lifted copies per factor pair. If `d_max` is this represented degree,
changing `r` endpoints changes `O(r d_max)` McCormick rows. If each changed row
belongs to at most `kappa` stored multiplier supports, the row part of
(12), including box RHSs, is `O(r(1+d_max)kappa+|I_cutoff|)` when the
cutoff also changes, independently of the total number of stored
directions except through these incidence counts. The residual-bound part
`Q`, witness work, input reading, and
requested output must still be added. This follows by counting changed
incident products and then `I_r`; it does not follow from bounded graph
degree alone. Proving or verifying the certificate-support hypotheses is
the substantive remaining task.

The novelty assessment is deliberately narrow. M1/M1a expose information
hidden inside the existing residual formula; M2 is a consequence of
McCormick row domination rather than a new duality principle. S1 uses
incremental sparse algebra, and V1 uses a finite piecewise-polynomial
description. Their combination gives a stronger reuse contract than the
locally checked OBBT statements, but a substantial publication contribution
would need further structural leverage or cost evidence. Local source
comparison does not settle that question.

Independent proof/prior-art review is also outstanding. No reviewer was
spawned because this delegated assignment explicitly forbids spawning
agents. The exact checks below supplement the proofs and do not replace
that review.

## 9. Targeted verification

`check_transport.py` uses only Python's standard library and exact rational
arithmetic. It checks all four corner signs, signed boxes, square incidence
merging, the M1 identity, M2 along nested updates, and M1a with nonzero
original and auxiliary initial residuals. Sparse-event bounds and feasibility
decisions are compared with full recomputation, including residual sign
switches, row additions/deletions,
primal invalidation, the two worked examples and the rank obstruction.
It also checks the exact square gap region (16), including its witness
boundary under cutoff changes.
The exhaustive/randomized fixtures are arithmetic checks, not proofs of
the general statements.

Commands and actual results are recorded in `VERIFICATION.md`. No
project-wide tests, CI inspection, browsing, fetching, or solver calls were
performed for this assignment.
