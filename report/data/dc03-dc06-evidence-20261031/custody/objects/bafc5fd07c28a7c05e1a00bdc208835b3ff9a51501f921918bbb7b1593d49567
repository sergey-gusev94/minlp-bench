# A checked complexity improvement for finite optimal projections

2026-10-26. Two independent non-author agents checked the complete theorem
and proof in [the research note](../directions/degenerate-optima.md):
[review A](../reviews/graph-optima-convex-order-r2.md) and
[review B](../reviews/degenerate-convex-order-r1.md). Both reviewed identical
source bytes, SHA-256
`62787f17d5d2d6803f73c03a9f392045557f51134b5c638e0e8b2f41f6085bbe`.
They found no substantive proof or complexity gap. This is internal
mathematical review, not formal verification or a literature-priority claim.

## Result and scope

Consider an explicit rational quadratic

\[
 F(x)=\tfrac12x^THx+b^Tx+c
\]

on a nonempty bounded product of continuous intervals with rational endpoints
and integer intervals with integral endpoints, after fixed coordinates are
substituted. There are no further coupling constraints. A valid tree decomposition of all factor
scopes is supplied. Let `p` be its maximum bag size, `I` the full binary
input length, and `S` the optimal set. Define

\[
 a=\max_i|\pi_i S|<\infty,\qquad
 L=\max_i\max(H_{ii},0)>0.
\]

Suppose the global set-growth inequality holds for some `g_S>0`:

\[
 F(x)-F^*\ge g_S\operatorname{dist}(x,S)^2,
 \qquad \kappa_S=\max\{1,L/g_S\}.
\]

The checked theorem gives a deterministic algorithm, **not supplied with
`S`, `a`, or `g_S`**, that returns an original feasible rational point and
a replayable lower certificate with gap at most `2^-q`, for a nonnegative
integer accuracy parameter `q`, in

\[
 f(p,a,\lceil\kappa_S\rceil)(I+q+1)^{16}
\]

bit operations. An exact rational optimizer and value can instead be
returned in `f_0(p,a,ceil(kappa_S))(I+1)^16`. Certificate size and checking
have the same type of bound. The functions of the structural parameters
are computable; the exponent of input length is absolute. The `L=0` case
already has the predecessor's endpoint algorithm and is not the new result.

The inspected earlier uniform-union method put `sqrt(n)` inside each
coordinate's state count, yielding a factor `n^(p/2)` in bag work.
The new construction uses
`O((a+1)^2 sqrt(k) log(n+a+3))` states per coordinate for a valid guess
`k>=kappa_S`, with explicit conservative constants in the note. Raising
the logarithm to bag size can be absorbed into one absolute input power.
This addresses the repository's finite-projection gap on the stated
quadratic class.

## What changes in the argument

The existing proximal grid construction is strengthened to recover an
**exact nearby optimizer**, with a displacement bound. Finite optimal
projections make the stationary system on that optimizer's free continuous
face nonsingular. Rational height bounds then support exact recovery.

A large grid correction triggers that recovery. Each such event adds a
previously absent optimal coordinate value to the anchor sets. The total
number of these events is bounded by `n a`, over every accuracy level.
The proof does not try to pack noisy approximate anchors.

For filtering, the algorithm solves both `F-D` and the more strongly
corrected `F-2D`. The second solve bounds the correction at **every**
qualifying witness for the first solve. Set growth then localizes every
retained interval. Merging nearby intervals permits smaller subsequent
grids without losing any global optimum.

Incorrect parameter guesses can waste bounded work, but cannot make the
final gap certificate unsound. Replay checks the finite grid tables,
filtering, coverage, and feasible incumbents. It does not need to verify
the growth constant or optimality of the supplied grid anchors. This is
different from the separate shifted-inertia algorithm, whose lower
intervals rely on a trusted supplied growth promise.

## Practical limits and evidence

This is an asymptotic structural improvement. Constants are conservative;
no solver implementation, timing advantage, or application-scale benefit
has been shown. Small bag size alone is insufficient: `a` and `kappa_S`
must also be moderate. The theorem does not cheaply recognize those
parameters or describe all optimizers. It does not cover continuous
optimal sets, general polynomial objectives, or additional coupling
constraints.

The complete proof, predecessor comparison, example outside the earlier
endpoint/diagonal-certificate classes, and author diagnostics are in the
[source note](../directions/degenerate-optima.md). Each independent review
also reconstructs the proof and records its own targeted exact checks.
Finite computations support those arguments; they do not establish the
universal theorem or worldwide originality by themselves.
