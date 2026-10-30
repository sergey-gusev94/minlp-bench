# Certified augmented-Lagrangian exclusion regions (revision 3)

Status: revision 3, 10 October 2026. Revision 3 applies the Corollary 6
clarifications of the second review ([review-sol-r2.md](review-sol-r2.md)),
which found every other statement of revision 2 correct.

Previous status: revision 2, 9 October 2026. It incorporates the adversarial review
[review-sol-r1.md](review-sol-r1.md) by GPT-6-Sol at maximum reasoning. That
review found Theorem 5 (uniform neighbourhood in ρ) and Proposition 7 (loss
`1/(2ρ)·‖Δ‖²`) of revision 1 false, and identified three further gaps: tangent
anchors, floating-point certification and factorable chains. This revision
states corrected results. Novelty is limited and stated in §8.

## 1. Lifted node problems

The native spatial kernel solves

$$
P(B):\ \min_z c^\top z\ \ \text{s.t.}\ \ a_r^\top z\le b_r\ (r\in R),\quad
h_t(z):=w_t-f_t(z)=0\ (t\in T),\quad z\in B=[l,u]\subseteq X .
$$

Here $z$ contains original and auxiliary columns. Each term function $f_t$
depends on its operand columns. These may include *other* auxiliary columns,
since factorable chains are allowed, but never $w_t$ itself. All derivatives
below are taken in the full lifted vector $z$. We assume $f_t$ is $C^2$ on an
open set containing the region in question. Atoms at the edge of their domain,
for example `sqrt` with an argument reaching $0$, are excluded. $v(B)$ denotes
the optimal value, with $v(B)=+\infty$ if $P(B)$ is infeasible.

For $\rho>0$, multipliers $\theta=(\lambda,\mu,\nu^\pm)$ with
$\lambda,\nu^\pm\ge0$, and the PHR penalty
$\psi_\rho(s;\lambda)=[\max(0,\lambda+\rho s)^2-\lambda^2]/(2\rho)$, define

$$
\Phi_\theta(z)=c^\top z+\sum_r\psi_\rho(a_r^\top z-b_r;\lambda_r)+\sum_t\big(\mu_th_t(z)+\tfrac\rho2h_t(z)^2\big)
+\sum_k\big[\psi_\rho(L_k-z_k;\nu^-_k)+\psi_\rho(z_k-U_k;\nu^+_k)\big],
$$

with $[L,U]=X$ the root box.

## 2. Validity

**Lemma 1.** $\psi_\rho(\cdot;\lambda)$ is $C^1$, convex and nondecreasing, with
derivative $(\lambda+\rho s)_+$, and $\psi_\rho(s;\lambda)\le0$ for $s\le0$.
*(Review: correct.)*

**Corollary 2.** $\Phi_\theta(z)\le c^\top z$ at every feasible point of $P(B)$,
for every $B\subseteq X$. Hence $\inf_{z\in B}\Phi_\theta\le v(B)$.
*(Review: correct.)*

**Lemma 3 (tangent bound).** Let $\Phi_\theta$ be convex on a box $N$, let
$\tilde z\in N$ and $g=\nabla\Phi_\theta(\tilde z)$. Then, for every box
$B\subseteq N$,

$$
E(B):=\Phi_\theta(\tilde z)+\sum_k\min\big(g_k(l_k-\tilde z_k),\,g_k(u_k-\tilde z_k)\big)\ \le\ \inf_B\Phi_\theta\ \le\ v(B).
$$

*Proof.* Convexity on $N\supseteq B$ gives
$\Phi_\theta(z)\ge\Phi_\theta(\tilde z)+g^\top(z-\tilde z)$ for $z\in B$. The
linear part is separable over the box $B$, and $\tilde z$ need not lie in $B$.
$\square$

**Consequence: exclusion regions.** Certify convexity once on a region $N$ and
store $(\tilde z,\Phi_\theta(\tilde z),g)$. Every later node box $B\subseteq N$
then gets the valid bound $E(B)$ at $O(n)$ cost, with no new certification. If
$\tilde z$ minimizes $\Phi_\theta$ over $N$ and lies in its interior, then $g=0$
and $E(B)=\min_N\Phi_\theta$ for all $B\subseteq N$.

Two cautions from the review:

- A tangent at an arbitrary anchor need not be tight. For $\Phi=x^2$ on
  $[-a,a]$ with anchor $a$, $E=-3a^2$.
- Moving the anchor towards the minimizer does not monotonically tighten $E$.

Tightness requires a minimizer, or a near-minimizer, of $\Phi$ over the
certified region.

## 3. Certifying convexity

**Lemma 4.** A $C^1$ function with locally Lipschitz gradient on an open convex
set is convex if its Hessian is positive semidefinite wherever it exists. The
review notes that a line segment may lie inside a PHR switching hyperplane, so
the proof uses mollification rather than Rademacher's theorem along the segment.
The mollified Hessians are positive semidefinite, the mollifications are convex,
and their uniform limit is convex.

**Certificate.** Where it exists, the Hessian is

$$
\nabla^2\Phi_\theta=\sum_r\rho\,\mathbb 1[q_r>0]a_ra_r^\top+\sum_t\big[(\mu_t+\rho h_t)\nabla^2h_t+\rho\nabla h_t\nabla h_t^\top\big]+(\text{bound terms}),
$$

with $q_r=\lambda_r+\rho(a_r^\top z-b_r)$. Let $H_0$ be this matrix with every
row and bound term omitted except those proved active ($q_r>0$) on the whole
region. Then $H_0\preceq\nabla^2\Phi_\theta$, because each omitted term is
positive semidefinite where present. Enclose $H_0(z)=H_c+E(z)$, with
$|E_{ij}(z)|\le R_{ij}$ for all $z\in N$, using outward-rounded interval
arithmetic in the full lifted space. Since $E$ is symmetric,

$$
\lambda_{\min}(\nabla^2\Phi_\theta(z))\ \ge\ \lambda_{\min}(H_c)-\max_i\sum_jR_{ij}.
$$

$\lambda_{\min}(H_c)\ge\alpha$ must be established rigorously. A floating-point
Cholesky factorization that succeeds is only evidence. One rigorous route:

1. Factor $H_c-\tau I\approx LL^\top$.
2. Bound the residual $F=H_c-\tau I-LL^\top$ by directed rounding.
3. Accept $\alpha=\tau$ if $\sigma_{\min}(L)^2>\|F\|_\infty$ rigorously.

Convexity on $N$ follows when $\alpha\ge\max_i\sum_jR_{ij}$, with that upper
bound also rounded outward. The final value $E(B)$ must be rounded downward.

## 4. Local exactness (fixed ρ)

**Theorem 5 (corrected).** Let $z^*$ be a local minimizer of $P(X)$. Suppose
LICQ holds for the active rows, all $h_t$ and the active root bounds; the
multipliers $\theta^*$ are strictly complementary; and SOSC holds. Then there
is $\bar\rho>0$ such that for every fixed $\rho\ge\bar\rho$:

1. there is $r_\rho>0$ such that on $N_\rho=\{\|z-z^*\|_\infty\le r_\rho\}$ every
   PHR term keeps a constant regime and $\nabla^2\Phi_{\theta^*}\succ0$;
2. $\nabla\Phi_{\theta^*}(z^*)=0$ and $\Phi_{\theta^*}(z^*)=c^\top z^*$;
3. with anchor $\tilde z=z^*$, Lemma 3 gives $E(B)=c^\top z^*$ for **every** box
   $B\subseteq N_\rho$, including boxes that do not contain $z^*$.

Moreover, a single radius $r>0$ serves the *value* statement for all
$\rho\ge\bar\rho$: $\Phi_\rho(z)>c^\top z^*$ for $z\in N\setminus\{z^*\}$.
This follows because each PHR and equality penalty is nondecreasing in $\rho$
at fixed $z$ and $\theta^*$. Convexity on a $\rho$-uniform neighbourhood is
**false**. The review's counterexamples are $\min x$ subject to $-x\le0$, whose
switch at $x=1/\rho$ enters every fixed cube, and $\min w$ subject to $w=x^2$,
where $H_{xx}=2-2\rho w$.

*Proof.* At $z^*$, strict complementarity reduces the critical cone to
$\ker J$, where $J$ stacks the active gradients. SOSC and Finsler's lemma give
$\nabla^2L+\rho J^\top J\succ0$ for $\rho\ge\bar\rho$. For fixed $\rho$, the
regimes are constant near $z^*$, and continuity of the Hessian gives (1).
Stationarity, $\psi'(0;\lambda^*)=\lambda^*$, $\psi'(s;0)=0$ for $s<0$ and
$h(z^*)=0$ give (2). (3) follows from Lemma 3 with $g=0$. $\square$

## 5. Bounded endgame

**Corollary 6.** Assume the following:

- $X$ is compact.
- $z^*$ is the unique global minimizer and satisfies Theorem 5.
- The incumbent is the exact value $U=c^\top z^*$.
- The exclusion region $(N_\rho,\tilde z=z^*,\theta^*)$ is computed exactly.
- Branching has finite fan-out and drives box widths to zero along every
  infinite path. Each node gets the same children and the same lower-bound
  evaluation for every $\varepsilon$; only the pruning threshold changes.
- Each processed node takes finite work.
- The LP relaxation is sequentially consistent: shrinking boxes with LP bounds
  below $U$ cannot converge to an infeasible point, or to a feasible point with
  value above $U$.

Then B&B that prunes at $U-\varepsilon$, using
$\max(\text{LP bound},E(B))$ for $B\subseteq N_\rho$, processes a number of
nodes bounded independently of $\varepsilon\ge0$.

*Proof.* Consider an infinite unpruned path. Its boxes shrink to a point
$\bar z$. If $\bar z=z^*$, the boxes eventually lie in $N_\rho$, where
$E(B)=U$, and are pruned. If $\bar z\ne z^*$, uniqueness and consistency push
the LP bound above $U$, or prove infeasibility. Either case is a contradiction.
König's lemma then gives a finite tree, and a larger $\varepsilon$ only prunes
more. $\square$

*Limits.* The result needs exact arithmetic, exact multipliers and an exact
incumbent. If $U>c^\top z^*$, nodes containing $z^*$ cannot be pruned for
$\varepsilon<U-c^\top z^*$. Several global minimizers each need their own
region. Optima created only by integrality are outside the smooth theory.
Cluster growth is a worst-case phenomenon; Wechsung et al. and Kannan et al.
give conditions under which ordinary bounds avoid it too.

## 6. Inexact multipliers

**Proposition 7 (corrected; review).** Fix $\rho$ and a closed convex
neighbourhood $N$ of $z^*$ on which the following hold:

- $\Phi_\rho(\cdot;\theta^*)$ is $m$-strongly convex and stationary at $z^*$;
- the PHR regimes are constant for all multipliers in a neighbourhood $\Theta$
  of $\theta^*$.

Split a perturbed $\theta\in\Theta$ into two groups:

- $\theta_A$: the active-row, equality and active-bound multipliers, with
  residual map $G$ and $M=\sup_N\|DG\|_2$;
- $\lambda_I$: the multipliers of constraints inactive at $z^*$.

Then

$$
\min_N\Phi_\rho(\cdot;\theta)\ \ge\ c^\top z^*-\frac{M^2}{2m}\|\theta_A-\theta_A^*\|^2-\frac1{2\rho}\|\lambda_I\|^2 .
$$

*Proof.* Fixed regimes give
$\Phi(z;\theta)=\Phi(z;\theta^*)+(\theta_A-\theta^*_A)^\top G(z)-\|\lambda_I\|^2/(2\rho)$.
Combine this with $\Phi(z;\theta^*)\ge c^\top z^*+\frac m2\|z-z^*\|^2$ and
$\|G(z)\|\le M\|z-z^*\|$, then minimize over $\|z-z^*\|$. $\square$

The revision 1 coefficient $1/(2\rho)$ is false. The review's counterexample is
$\min x-w$ subject to $-x\le0$ and $w=x^2$, at $\rho=4$, where the loss is
$\Delta^2/[2(\rho-2)]$. The coefficient does hold under the extra condition that
the *ordinary* Lagrangian is convex on $N$. The loss stays quadratic in the
multiplier error, so moderately inexact multipliers still give nearly exact
bounds. Its size depends on the conditioning ratio $M^2/m$.

## 7. Multipliers from the node LP

Any $\theta$ with $\lambda,\nu\ge0$ gives a valid bound once convexity is
certified. Node-LP duals are therefore admissible candidates:

- $\lambda_r=\max(0,-y_r)$ under the kernel's $[A\ I](z,s)=b$, $s\ge0$
  convention;
- $\mu_t$ aggregated from the envelope rows *owned by term $t$*;
- reduced costs for $\nu$.

They need not converge to the KKT multipliers, even when node LPs are exact,
because of dual degeneracy. For example, in $\min x$ subject to $-x\le0$ on
nodes $[0,\delta]$, the row multiplier can stay at $0$ while the node bound
carries the price. A least-squares KKT refinement at the incumbent, with sign
constraints on the active set, is a second candidate. Both are evaluated by
measurement.

## 8. Novelty

The ingredients are established. Rockafellar (1974) gives the PHR augmented
Lagrangian and its local saddle-point properties. Neumaier (2004, Theorem 15.1)
verifies a KKT point as the unique minimizer on a box, using an augmented
Lagrangian certified convex by interval arithmetic, and discusses this as a way
to avoid clustering. Birgin, Floudas and Martínez (2010) solve AL subproblems by
αBB. What this work adds is the following:

1. **Within LP-based spatial B&B:** a rigorously rounded node bound from a
   certified PHR exclusion region over the lifted factorable problem, with
   multipliers taken from node LPs or a KKT refinement, reused across all nodes
   inside the region.
2. **The corrected local statements:** fixed-ρ exactness on all boxes in the
   region, the quadratic multiplier-loss bound, and the bounded endgame under
   explicit assumptions.
3. **A broad measurement** of the effect on MINLPLib.

The theorems are modest extensions of known local theory. The practical
mechanism and its evaluation are the contribution.
