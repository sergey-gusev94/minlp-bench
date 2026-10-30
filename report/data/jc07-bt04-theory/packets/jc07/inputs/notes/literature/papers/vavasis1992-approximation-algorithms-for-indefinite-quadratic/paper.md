---
slug: "vavasis1992-approximation-algorithms-for-indefinite-quadratic"
title: "Approximation algorithms for indefinite quadratic programming"
authors: "Vavasis, Stephen A."
year: "1992"
venue: "Mathematical Programming 57(2):279-311"
type: "article"
access: "user-supplied"
fulltext: "pymupdf4llm"
status: "read"
added: "2026-09-05"
candidate_id: "I5-P012"
relevance: "Promote the existing metadata-only package using the user-supplied DOI/title-matched full text."
doi: "10.1007/bf01581085"
url: "https://doi.org/10.1007/BF01581085"
source_sha256: "bdf84a0b9159ed037fea880cdde3216a04ade123cae8f33d9184e22afcc5b902"
---

## Summary

Vavasis studies the minimization of an indefinite quadratic (f(x)=\tfrac12x^THx+h^Tx) over a compact polyhedron and defines an (epsilon)-approximation by requiring the returned objective to be within an (epsilon) fraction of the full feasible objective range.  If (t) is the number of negative eigenvalues of (H), Theorem 2 gives an algorithm with running time (O([n(n+1)/\sqrt{\epsilon}]^t\,\ell)), where (ell) is the time for a same-size convex quadratic program [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.1-3.  Thus the scheme is polynomial in (1/\epsilon) for fixed (t), but exponential in the negative curvature dimension.

For the separable quadratic-knapsack special case, the paper develops exact and approximate dynamic programs.  The exact value function is a continuous piecewise-concave-quadratic lower envelope; linearizing it on geometrically chosen breakpoints yields an approximation whose error is bounded by (s_k=144kn\delta) times the remaining objective range (Theorem 9), with (delta\le\epsilon/(144n^2)) sufficient for the target guarantee [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.8-13, p.25-30.  The indefinite knapsack extension combines the approximate concave part with an exactly computable convex part and has a running time polynomial in (n), (1/\epsilon), and the input bit size, but only weakly polynomial [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.30-31.

## Findings and locators

- **Approximation model and general algorithm.** The feasible polyhedron is assumed compact.  An (epsilon)-approximate point has objective value in the interval from the feasible minimum up to an (epsilon) fraction of the feasible objective range; any feasible point is a 1-approximation and an optimum is a 0-approximation.  After a full-dimensionality reduction, a weak Löwner–John pair and a simultaneous diagonalization transform the problem so that the quadratic is diagonal, with (t) negative entries.  The algorithm partitions the projected (t)-dimensional region into subcubes, linearly interpolates the concave part on each, and solves one convex QP per subcube [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.2-7.
- **Theorem 2.** For compact (P=\{x:Wx\ge b\}), the algorithm returns an (epsilon)-approximate solution in (O([n(n+1)/\sqrt{\epsilon}]^t\ell)) steps.  The dependence on (t) comes from enumerating the (t)-dimensional grid; the convex QP oracle is the only optimization subroutine [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.2, p.6-7.
- **Concave quadratic knapsack DP.** With one equality (\sum_i x_i=\gamma), bounds (l_i\le x_i\le u_i), and separable concave quadratics (q_i(x_i)), the exact DP value (mu^{(k)}(\zeta)) minimizes the first (k) terms at sum (zeta) and obeys the one-variable minimization recursion (9).  Theorem 4 shows every (mu^{(k)}) is continuous piecewise quadratic and concave, with pieces generated from prior breakpoints or endpoint choices [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.8-11.
- **Approximation and indefinite knapsack.** Approx DP replaces sufficiently short pieces of the exact envelope by linear interpolation.  Theorem 9 gives (\lvert\pi^{(k)}(\zeta)-\mu^{(k)}(\zeta)\rvert\le s_k(\rho^{(k)}(\zeta)-\mu^{(k)}(\zeta))), (s_k=144kn\delta), when (144kn\delta\le1); choosing (delta\le\epsilon/(144n^2)) gives the desired (epsilon)-range guarantee.  The indefinite version splits variables into convex and concave diagonal blocks, computes the convex value function exactly (piecewise quadratic and globally convex with (O(n_1)) breakpoints), and scans the approximate concave breakpoints.  Theorem 10 gives (O(n_1\log n_1+n_2\alpha(r)\log r)) time with the paper's (r), and the authors classify it as weakly polynomial [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.25-31.
- **Complexity barrier and outlook.** The paper argues that substantially better dependence on (\log(1/\epsilon)) would contradict known NP-hardness, and that a general algorithm polynomial in (t) and (1/\epsilon) would imply (P=NP).  It explicitly identifies nonconvex discrete-time optimal control as a possible area where the knapsack decomposition might extend [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.32.

## Method and assumptions

The general theorem requires a compact linear-inequality feasible region and uses arithmetic operations plus a convex-QP solver; basis changes preserve (or reduce) the negative-eigenvalue count.  The knapsack results additionally assume separable diagonal quadratic terms, one resource equality, and finite variable bounds; the DP implementation tracks piecewise quadratic envelopes and their breakpoints.  Bit complexity is included only in a weakly polynomial sense, and the approximation is objective-range based rather than an absolute error bound [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.3-8, p.28-31.

## Relevance and limitations

- The fixed-negative-eigenspace result is a useful tractability template for nonconvex QP subproblems in MINLP: convex optimization remains available while only the low-dimensional concave projection is enumerated.  The knapsack DP is a concrete example of exploiting separability to replace exponential dependence on (t) by polynomial dependence on dimension and (1/\epsilon).
- The general method becomes impractical as (t) grows or (epsilon) becomes small, and compactness is essential; detecting unboundedness is itself hard for indefinite QP.  The knapsack algorithm is specialized and weakly polynomial, and the paper leaves extension to broader nonconvex control/optimization problems open [[vavasis1992-approximation-algorithms-for-indefinite-quadratic]] p.3-4, p.30-32.
