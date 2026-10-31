# Exact-feasible approximation for formal minimum-lot inventory

2026-10-28. **COMPLETE AUTHOR CANDIDATE0/2 independent ENTIRE reviews.**
Root and the supporting author are coauthors, zero independent votes.
This separate main is authorized from the frozen248-line mapping scout.
The ENTIRE878-line mixed-flow producer is a used mathematical dependency,
including all its proofs, bit/output/replay and source qualifications;
it is not an unpaid oracle or a transferred acceptance vote. Both fresh
NONAUTHOR ENTIRE reviews must cover this main and that full dependency.
All older files and their historical headers remain unchanged.

The result is a formal application for single-item production with a common
minimum batch, varying period caps and inventory. It invokes the full paid
mixed-flow producer after an exact original-model reduction. The precise
common-minimum/nonnegative-cost/zero-end-stock restrictions are stated
below. This is not a new inventory-network principle, authenticated native
benchmark, priority or practical-speed claim. Strong exact lot-sizing
algorithms on their own restricted models remain relevant baselines.

## 1. Exact original specialization and source boundary

Let integer n>=1 index periods. Rational binary data are ell>0, finite
C_i>=0, demands d_i>=0 and f_i,p_i,g_i>=0. Original variables are REAL
production x_i, binary production/setup gates y_i, and REAL stocks s_i:

    s_0=s_n=0, s_i>=0 for1<=i<n,
    s_(i-1)+x_i=d_i+s_i for1<=i<=n,
    ell*y_i<=x_i<=C_i*y_i, y_i in{0,1},
    F=sum_(i=1)^n(f_i*y_i+p_i*x_i)
                       +sum_(i=1)^(n-1)g_i*s_i.          (LI1)

There is no backlog, transition cost/row, shared production resource,
multi-item coupling, salvage, negative term or disposal. End stocks are
fixed ZERO, not optimized away by assuming favorable costs. Zero demands,
zero fees/costs, singleton C_i=ell and OFF-only C_i<ell are included.
The positive ON minimum is the SAME original ell in every period; no
rounding or grouping of arbitrary L_i is used. All numbers and rational
0<epsilon<=1 are included in the full input length I_L.

One OPTIONAL formal extension adds nonnegative separable coefficients
alpha_i*x_i^2 and eta_i*s_i^2 to the same objective. It is covered by the
quadratic terms of the mixed-flow model, but is not attributed to the
linear primary model. All arguments below retain these terms if present;
set alpha=eta=0 for LI1. Fixed-zero endpoint holding terms, if written,
evaluate exactly to0, so no objective constant is subtracted.

**Theorem LI (formal application, candidate).** On LI1, a deterministic
producer certifies original infeasibility, returns a rational original-feasible
point of exact cost0, or returns rational original-feasible
(xhat,yhat,shat), beta,uhat with

    0<beta<=OPT_L<=uhat=F(xhat,yhat,shat)<=(1+epsilon)*beta.

Let m=2n-1, tau=epsilon/8 and C_budget=ceil((1+2tau)*m/tau).
For one absolute polynomial P, production, explicit output and replay have
safe work J*m^4*(C_budget+1)^2*P(I+log(C_budget+1)), where I=poly(I_L)
and J=poly(I); J=1 on infeasible/zero branches. Thus this is a full-binary
relative FPTAS under the stated restrictions. The separate nonnegative
separable quadratic extension has the SAME guarantee as a formal corollary
of MM's quadratic cost model. No stock/flow/production is required integral.

Review scope is the ENTIRE main: LI1–LI6 and every unnumbered statement,
all original model/source distinctions; redundant finite stocks; all-point
extension/projection and objective equality, including raw auxiliary gates;
literal actual-terminal TREE/pointers and K; all zero/n1/OFF-only cases;
bit/output/replay/work and baseline/evidence limits. ENTIRE MM878, including
both alphabet routes/dispatch, zero/positive scale, every-probe lower and
all arithmetic/replay, is explicitly included. Source141/95 bodies and the
actual bounded primary pages have their stated comparison roles, zero votes.

Actual [Van Vyve--Wolsey2006](../../literature/papers/vyve2006-approximate-extended-formulations/original.pdf)
PDF10, Section2.4, displays the generic rows
L_t*y_t<=x_t<=C_t*y_t, stock/backlog balance and transition variables.
PDF22's Appendix lists B(backlogging) and SC(startup/switch-off) as OPTIONAL
variant flags. Thus LI1 is a FORMAL restriction: choose no backlog or SC
variant, fixed end stocks0, common L_t=ell and nonnegative costs. It is not
the whole displayed generic model, all its variants or the paper's tested
multi-item instances. If one instead starts from the generic display,
fix r=0 explicitly; do not silently delete original backlog decisions.
With no SC fees or further restrictions, its binary transition equations
can be projected out: given y, set z_t=max(y_t-y_(t-1),0) and
w_t=max(y_(t-1)-y_t,0). Conversely those equations add no restriction on
y. No costed or side-constrained transition system is removed by this map.

## 2. Redundant finite stocks and the exact network

Put D=sum_i d_i and M_i=sum_(j=i+1)^n d_j for1<=i<n. Summing ORIGINAL
balances over future periods gives

    s_i+sum_(j=i+1)^n x_j=sum_(j=i+1)^n d_j+s_n,
    0<=s_i=M_i-sum_(j=i+1)^n x_j<=M_i.                  (LI2)

This uses only s_n=0 and x>=0, not integrality, costs or demand alignment.
Thus adding s_i<=M_i removes NO original feasible point. If M_i=0 it
correctly forces s_i=0. Keep these zero-capacity graph arcs structurally.

Create actual source S, distinct vertices v_1,...,v_n, and actual sink
T=v_n. Add production arc P_i:S->v_i with flow x_i, gate y_i, minimum
ell and cap C_i. Add carry arc H_i:v_i->v_(i+1) for1<=i<n with flow s_i,
minimum0, cap M_i and an AUXILIARY binary gate z_i. Its row is
0<=s_i<=M_i*z_i. Set all auxiliary gate fees to0. Choose native balances

    h_S=D, h_(v_i)=-d_i for1<=i<n, h_T=-d_n.              (LI3)

With outgoing-minus-incoming incidence, v_i's row is exactly
s_i-x_i-s_(i-1)=-d_i, with absent initial/final carries interpreted as
s_0=s_n=0. The source row is sum_i x_i=D. Summing all LI1 balances and
using the TWO fixed endpoints derives that source row, so it is redundant,
not an extra physical restriction. Also
-D-sum_(i<n)(-d_i)=-d_n, as required by the mixed-flow root contract.
Every original period row is retained in the network, including period n.

From ANY original feasible point set carry gates canonically to
z_i=1 if s_i>0 and0 otherwise. LI2 proves all network gates/caps; LI3
and the derived source row hold. Conversely ANY network feasible point
projects by copying x,y and carry flows s, restoring the fixed endpoints0.
Its native rows give EVERY LI1 balance and its production bounds give
the native minimum-lot gates. Projecting auxiliary gates discards no row
or physical restriction; LI2 was already redundant. This is exact
projection equivalence, not a bijection between the raw extended gate sets:
an auxiliary zero-flow gate can be ON at zero fee. Canonical closure
resolves that harmless nonuniqueness without changing any physical flow.

Copy each original objective term without a shift. Production P_i gets
fee f_i, linear p_i and optional quadratic alpha_i. Carry H_i gets fee0,
linear g_i and optional quadratic eta_i. Thus for EVERY extended feasible
point, network G equals original F EXACTLY, independently of unused
auxiliary gates. Original production gates remain y_i; no setup fee is
discarded. Exact feasible value sets and optima coincide, including0.

## 3. Literal actual-terminal TREE and structural parameter

Let G_1 be the one original production arc S->v_1. For i=2,...,n define

    G_i=PARALLEL(P_i,
                 SERIES(G_(i-1),H_(i-1))).               (LI4)

SERIES shares only original glue v_(i-1); its children meet nowhere else.
The new parallel production arc meets that series child only at poles
S,v_i. By induction G_i has exactly production1..i, carry1..i-1, vertices
S,v_1..v_i and actual poles S,v_i. Root G_n is the ENTIRE network at its
actual source and sink. Leaves are the m=2n-1 original distinct arcs,
each once; there are2n-2 internal binary cells. No unary cell, shared
subtree, hidden vertex, reversed arc or alternative source is used.
Every graph vertex/arc is on a structural forward S-to-T path, even if
its capacity is0. This grammar can be produced and checked in polynomial
explicit graph/set work, with original period/arc backpointers.

All exceptional INTERNAL native balances are among -d_i at v_i,i<n.
They lie on the one actual structural path

    S->v_1->v_2->...->v_n,                               (LI5)

using P_1 followed by all carries. Its graph existence ignores caps,
positive flow and y. Therefore mixed-flow K<=1, with K=0 iff all internal
d_i/ell are integers; d_n is a ROOT balance, not an exception. Equivalently
every parallel cell in LI4 has a clean direct-production child, so no
parallel node has two dirty strict interiors. Balances can be mutually
different nonaligned rationals in arbitrarily many periods. Physical
production may occur in ANY periods and need not follow LI5 as a routed
support. A structural path certificate is not an actual positive-flow path.

## 4. Paid dependency, original certificate, edge cases and costs

The exact frozen [MM878 source](mixed-minimum-balance-flow-fptas.md) allows ORIGINAL arc minima in{0,ell}, signed
internal RHS, actual-terminal TTSP and nonnegative fee/linear/quadratic
costs, with all real flows/binary gates. Its theorem's computed-K branch
has work J*m^(2K+2)*(C+1)^2*P(I+log(C+1)), C=O(m/epsilon), J=poly(I).
The ONE algorithm chooses a paid bound before producing an alphabet, so
the minimum of its three bounds is in particular no larger than this
K<=1 bound. Production, explicit output and replay are polynomial in
I_L and numerical1/epsilon, by LI2–LI5 and the bit bounds below.
Explicitly a safe bound is J*(2n-1)^4*(C_budget+1)^2*P(I+log(C_budget+1)),
where C_budget=O((2n-1)/epsilon), J=poly(I) and I=poly(I_L).
The ALL-positive-minimum theorem alone does NOT cover zero-minimum carries.

This corollary uses that full paid mixed engine, rather than reproving its
878 lines here or inheriting an acceptance vote. The author read ENTIRE878, including
canonical zero-flow gate closure, ALL-RHS original-support grid/TU/linear-
face positive-scale proof, both alphabet routes and pre-generation choice,
rational inverse/reserve on EVERY leaf, all budget/label pairs, all-real
coverage, every wrong-probe original lower, final ratio and all arithmetic/
output/replay. Both future ENTIRE reviews must cover this whole mapping
AND every used mixed-engine proof; no old/source/helper
vote is transferred. That engine never treats an old support optimizer as
a free oracle; neither does this map.

MM returns an original network-infeasible certificate iff LI1 is infeasible,
by the two-way mapping. A zero network witness projects to exact original
zero. Otherwise its rational network point/certificate projects to

    0<beta<=OPT_L=OPT_network<=F(xhat,yhat,shat)
                        =uhat<=(1+epsilon)*beta.          (LI6)

The network lower is a lower for EVERY original lot-sizing point, since
each such point has an equal-cost extension; it is not merely valid on
an inward production mesh. Projected physical rows and costs are checked
exactly. Carry-gate closure cannot affect original y or any fee/holding term.

For n=1 there is one production arc, no internal balance/carry and K=0.
The original equation fixes x_1=d_1. For d_1>0 feasibility is precisely
ell<=d_1<=C_1 with y_1=1; for d_1=0 the lower gate forces y_1=0.
For any n, D=0 and d>=0 imply EVERY d_i=0; summing balances gives
sum x_i=0, hence all x,s,y=0, with zero cost and canonical auxiliary gates0.
This direct optimum is valid here because demands are nonnegative and both
end stocks0; it is not the false general mixed-flow shortcut D0=>zero.
Production C_i<ell simply forces y_i=x_i=0. Carry M_i=0 is retained,
including its auxiliary gate's nonunique raw0 state. Zero fees or running
coefficients need no positive-cost assumption: MM's full/FREE and complete
missing-set positive-scale branches handle exact zero and positive optima.

Each D,M_i is an exact sum of at most n original rational demands. A
product of their ORIGINAL denominators gives all these sums polynomial
height; their magnitudes are <=D. No loop enumerates D,M,ell denominators
or a cost range. Costs/ell/C remain original rationals, and copying the
O(n) graph/tree/gate/coefficient data gives polynomial I=poly(I_L).
Reference ell is input, even if production arcs are unusable. MM pays
Q0 using ALL generated native RHS/bounds and its produced-point/common-
denominator/probe heights. No coefficient or capacity condition is hidden.

Store the original period-to-production/carry IDs and recursive TREE
pointers, exact demand sums/M, source-row derivation, objective coefficient
map and inverse projection. Replay checks LI2–LI5 construction, the complete
MM certificate, every final original balance/minimum/cap/nonnegativity,
restored s0=sn=0, and unshifted F=uhat/LI6. Original infeasibility uses
the exact two-way reduction plus MM's full table, not a failed cost probe.
The output x,y,s has polynomial binary length by MM's exact rational
recovery; projecting pointers adds only polynomial work and no rounding.

## 5. Strong exact baselines and evidence limits

The ENTIRE141-line frozen [native applicability audit](../checks/mixed_minimum_native_fit/scout.md) is an input with
zero votes. It found no authenticated full native instance and neither
proved nor rejected this fan reduction. This formal specialization does
NOT overturn that factual limit or authenticate any benchmark or dataset.
Only its bounded negative/source-scope conclusion is used; its other
primary bodies are not new mathematical inputs to this main.
The ENTIRE95-line frozen [formal minimum-lot SOURCE gate](../checks/minimum_lot_inventory_prior/scout.md) was also read.
It found no inspected whole-class exact-polynomial/FPTAS contract, while
retaining strong WW-U/WW-CC/LS-U, common-UPPER, discrete-stock and mixing
baselines. Its lower-lot/batch/thesis missing bodies prevent a priority
claim. This main uses that bounded comparison as attributed source-gate
evidence; no personal read of all its additional primary pages is claimed.

Actual Van Vyve--Wolsey PDF2–3 states polynomially solvable constant-capacity,
uncapacitated and Wagner--Whitin variants and known tight extended
formulations. PDF10–11 Section2.4 starts from an ASSUMED known tight
polynomial formulation for a chosen LS class and builds smaller interval
RELAXATIONS. It does not itself prove a tight polynomial formulation for
every displayed arbitrary-C_t/L_t input. PDF21 distinguishes approximation
of LP formulations from FPTAS questions. No claim says the whole paper or
all lot-sizing literature lacks an exact algorithm for LI1; the inspected
passages do not supply that whole arbitrary-cap/common-positive-minimum
contract. The bounded corpus and missing-primary limits remain material.
In particular nonnegative production/holding costs alone do NOT imply the
Wagner--Whitin inequalities p_i+g_i>=p_(i+1), printed on actual PDF3.

Classical inventory-to-flow reformulations and exact special cases receive
full credit. MM's named comparisons include exact discrete fixed-active-
amount lot sizing, constant/structured capacities and all-bound warehouse
lattice/value restrictions. Those can be stronger than an FPTAS on their
own native scopes. This map proves no solver advantage. In particular a
constant/large-cap or exact discrete subcase should use its strong exact
baseline when applicable; arbitrary original C_i and common lower ell do
not by themselves impose those hypotheses. No startup/backlog/shared-
resource benchmark is covered merely by taking a projection of its rows.

Only the exact named sources and bounded primary page receipts are
captured, with personal read scopes. No numerical optimizer/experiment,
old saved program/checker/validator, network, CI or project-wide check was
run. A filename discovery search included names under review directories;
no such body was opened, used or captured. No current review/status/root-
binding body was read. Finite metadata identity checks prove no mathematics.
The exact immutable main, full dependency, source copies, bounded read
scopes and literal scout-to-main diff are in the finite author packet.
Whole-file preservation does not assert whole-primary reading. All new
mapping/bit/output/source claims remain coauthored candidate0/2 pending
both ENTIRE reviews. This packet authorizes no automatic follow-on.
