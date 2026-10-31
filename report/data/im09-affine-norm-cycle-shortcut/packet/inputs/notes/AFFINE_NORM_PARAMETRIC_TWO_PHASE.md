# Affine-norm parametric envelopes: monotone or two-phase count selection
Status 23October2026: NEW THEORETICAL DERIVATION ONLY. Not implemented, benchmarked, or subjected to independent code tests. No publication-novelty claim. Existing constant-norm envelope code remains unchanged and must not be used for this extension without a new implementation.

## Setting
Use the source-bound uniform-cycle class already derived for mixed objectives. Let g>0, reachable violation counts j, rational count optima h_j of the center objective, and the exact binary-cube identity N(b)=alpha+sigma*V(b)>=0. Every reachable count has N_j=alpha+sigma*j>=0. At budget beta>=g*j, the relaxed minimization value for count j is
F_j(beta)=h_j-sqrt((beta-g*j)*N_j).
The original optimum equals this envelope only under the existing free-fiber/source-attainment conditions. Extra original constraints still require attainment checks. For max, negate the per-count center maxima and minimize their negative support values.

## Pairwise derivative identity
For i<j and strictly inside their common domain,
d(F_j-F_i)/d beta
 = 1/2 [sqrt(N_i)/sqrt(beta-g*i)-sqrt(N_j)/sqrt(beta-g*j)].
Its sign is the sign of
N_i/(beta-g*i)-N_j/(beta-g*j),
whose numerator simplifies EXACTLY to
 -(j-i)*(sigma*beta+g*alpha).
The denominator is positive. Zero-norm cases and activation endpoints are handled by continuity or the directly constant zero-norm term, not by dividing0/0.

## Consequences
A. sigma>=0:
On beta>=g*j, sigma*beta+g*alpha = g*N_j+sigma*(beta-g*j)>=0. Therefore F_j-F_i is nonincreasing. A larger count can overtake a smaller count at most once and cannot subsequently lose to it. The chosen optimal count is nondecreasing with beta under a consistent tie rule. The constant-norm theorem is the sigma=0,N>0 special case.

B. sigma<0:
Define the common turning budget beta0=-g*alpha/sigma. Since N_j>=0, every reachable count activates by beta0: g*j<=beta0.
For beta<beta0, every pair difference F_j-F_i is nonincreasing; for beta>beta0, it is nondecreasing. Thus an optimal count can be chosen nondecreasing up to beta0 and nonincreasing afterward. It need NOT be globally monotone. The derivative sign change occurs at the SAME beta0 for every pair, not a pair-dependent turning point.

For m reachable counts, the envelope therefore has at most2m-1 count pieces (including a possible singleton tie at the common turn under a consistent larger-count tie rule), rather than arbitrary repeated returns. Each count appears at most once on each monotone phase; the count at the turn joins the two phase descriptions. Degenerate all-zero norms reduce to a separate prefix-optimum problem.

The sigma>=0 envelope has at most m pieces. These are structural bounds, not a currently measured construction algorithm.

## Pair crossings remain low-degree
Put A=N_j*(beta-g*j), B=N_i*(beta-g*i), a=h_j-h_i.
Equality F_j=F_i means sqrt(A)-sqrt(B)=a. Eliminating one root gives
(A-B-a^2)^2-4*a^2*B=0,
a polynomial of degree at most2 in beta. Every candidate root must satisfy the original unsquared equation and domain/sign conditions; squaring alone admits extraneous roots. For a=0 use A=B directly. Crossings need not be rational, unlike the previous constant-norm formula.

A prospective construction could build monotone envelopes separately on the two phases using guarded quadratic-algebraic crossing comparisons. Comparing and ordering algebraic breakpoints is new implementation work. A linear number of envelope pieces does not by itself establish a particular bit-complexity bound or a tested linear-time constructor.

## Explicit source-realizable switchback example
Take an inconsistent four-cycle. Set D_e=b_i-b_j for equality preferences and D_e=b_i+b_j-1 for the opposite preference. Use source energy
sum_e [ (5/4)*D_e^2 + y_e^2 + D_e*y_e ] <= beta,
with free continuous y. Completing squares gives g=1 and T_e=-D_e/2.

Choose complementary gradients c_e=1-b_i-b_j on equality edges and c_e=b_i-b_j on the opposite edge. Then c_e*D_e=0 and sum c_e^2=4-V, so alpha=4,sigma=-1,beta0=4.
Set q(b)=9/8-(9/8)*V(b) and objective q(b)+sum c_e*y_e.
Only counts1 and3 are reachable. Their center values are h_1=0,h_3=-9/4 and norms3,1.

At beta=3:
F_3-F_1=sqrt(6)-9/4>0, so count1 wins.
At beta=4:
F_3-F_1=2-9/4=-1/4, so count3 wins.
At beta=8:
F_3-F_1=sqrt(21)-sqrt(5)-9/4>0, so count1 wins again.
The final sign is exact: L=21-5-81/16=175/16>0 and
L^2=30625/256 > 4*(81/16)*5=25920/256.
These are analytic checks, not an executed source-model experiment.

This is a concrete reason not to extrapolate the implemented global-monotone constant-norm kernel to negative-slope norm classes. The two-phase theorem provides a narrower sound route instead.

## Research status and priority
Potentially extends reusable exact value solving from constant gradients to both count-increasing and count-decreasing gradient norms, including the earlier complementary-gradient class. Source binding, algebraic breakpoint handling, two-phase tie conventions, and independent exhaustive validation remain pending. Native integration, actual speed and no-regression behavior are entirely untested. The no-drawbacks objective is not achieved by this derivation.
