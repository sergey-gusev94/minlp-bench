# Checked small-scenario objective certificates

2026-10-26. The [source grouping results](../directions/scenario-grouping.md)
and [arbitrary-probability extension](../directions/weighted-two-channel-groups.md)
have two independent full mathematical reviews:
[first weighted review](../reviews/weighted-groups-r1.md) and
[second scenario/interface review](../reviews/scenarios-interface-r2.md).
The earlier [scenario/interface review](../reviews/scenario-interface-r1.md)
also covers the unweighted predecessor. Both weighted reviews explicitly
check the direct-solve claims below. Their finite-supported envelope
qualification has been applied separately; the direct-solve argument uses
native feasible first-stage points.

The useful conclusion is a globally certified reduction in the number of
scenario models in each optimization subproblem, on a specified response
class. No practical speedup or worldwide novelty has been established.

## Native assumptions

The first-stage domain `X subset R^n` is nonempty and compact, and may be
nonconvex or contain integer restrictions. All complete scenario costs are
finite, bounded, and lower semicontinuous on the **same** `X`. Let

\[
 F(x)=\sum_{s=1}^S p_s f_s(x),\qquad P=\min_XF,
 \qquad p_s>0,\quad\sum_s p_s=1.
\]

The required response structure is

\[
 f_s(x)=a_s(x)+h(x)+q_1(x,\theta_{s1})+q_2(x,\theta_{s2}),
\]

where `a_s` is explicitly known affine data, and each ordered descriptor
response `q_j(x,.)` has certified total variation at most `V_j`, uniformly
over `x`. The source uses one-sided continuity to state the BV contract.
The common function `h` can be nonconvex; the theorem does not assume a
nearly convex expected objective.

Low-dimensional scenario input alone does not imply this additive response
representation. Native feasibility, correct descriptor periods, bounded
variation, and global group optimization remain real assumptions.

## One small group

For any integer budget `k>=1`, probability-rank splitting and bipartite
matching construct a distribution `w_g` on at most `k` **original**
scenarios. Its two marginal CDF discrepancies satisfy `d_gj<=1/k`, even
with unequal probabilities, heavy atoms, correlated descriptors, and ties.
Put

\[
 Q_g=\sum_s w_{gs} f_s+\bar a-\sum_s w_{gs}a_s,
 \qquad \bar a=\sum_sp_sa_s,
 \qquad\delta_g=V_1d_{g1}+V_2d_{g2}.
\]

Then `|Q_g(x)-F(x)|<=delta_g<=(V_1+V_2)/k` for every native `x`.
The explicit affine correction is essential.

Suppose a certified global solve of this group returns a native point
`x_g` and `ell_g<=min Q_g<=Q_g(x_g)<=u_g`, with
`u_g-ell_g<=tau_g`. It follows that

\[
 \ell_g-\delta_g\le P\le F(x_g)\le u_g+\delta_g,
 \qquad \text{certified gap}\le\tau_g+2\delta_g.
\]

This requires one small-group global solve and no nonanticipativity
consensus master. The group solve can still be hard in the common
first-stage decisions and its retained recourse.

## Independent group solves with a smaller allowance

The same construction gives an exact weighted cover
`sum_g alpha_g w_gs=p_s`, with `alpha_g>0` and `sum_g alpha_g=1`.
It uses at most `S+2(k-1)` groups, each with at most `k` scenarios.
For certified independent solves define

\[
 B=\sum_g\alpha_g\ell_g,\qquad
 \bar\tau=\sum_g\alpha_g\tau_g,\qquad
 E=\sum_g\alpha_g\delta_g.
\]

Choose a returned point with the smallest known cap `u_g+delta_g`.
Exact cover preservation gives `sum_g alpha_g Q_g=F`, so

\[
 B\le P\le F(x_{g^*})\le u_{g^*}+\delta_{g^*},
 \qquad F(x_{g^*})-B\le\bar\tau+E
                  \le\bar\tau+(V_1+V_2)/k.
\]

The proof uses uniform closeness, pointwise cancellation, and averaging.
No successful multiplier search or agreement among group minimizers is
needed. Repeated scenario incidences across this overlapping cover must
be charged; their total can be as large as
`k(S+2(k-1))` under the stated construction bound.

## Feasibility, interpretation, and limits

For a full original MINLP solution, compute feasible recourse in **every
original scenario at the one selected common first-stage point**. Attained
finite value functions establish existence; an executable completion
oracle and its work are additional. Feasible completion errors `eta_s`
add `sum_s p_s eta_s` to the incumbent and gap.

There is no theorem here for dropped feasibility constraints, incomplete
recourse, joint descriptor discrepancy, or arbitrary coupled response
functions. Shared expected-resource constraints need separate feasibility
evidence; [the constrained-group investigation](../STATUS.md)
is new unreviewed work. The [several-channel extension](../directions/multichannel-weighted-groups.md)
is also under its own two independent reviews.

The strongest practical use would have very many original scenarios,
moderate certified variation, globally manageable small groups, and
affordable final scenario completion. The present evidence proves the
conditional certificates and exact finite construction, not that those
conditions prevail in a particular industrial application.
