---
slug: "kiwiel2008-breakpoint-searching-algorithms-for-the"
title: "Breakpoint searching algorithms for the continuous quadratic knapsack problem"
authors: "Kiwiel, Krzysztof C."
year: "2008"
venue: "Mathematical Programming 112(2):473–491"
type: "article"
access: "open"
fulltext: "pymupdf4llm"
status: "read"
added: "2026-09-07"
candidate_id: "2026-09-07-minlp-theory-pse-dynamic-R4-N002"
relevance: "Direct algorithmic prior art for separable convex quadratic resource allocation, useful for delimiting novelty of continuous subproblem solvers."
doi: "10.1007/s10107-006-0050-z"
url: "https://doi.org/10.1007/s10107-006-0050-z"
source_url: "https://rcin.org.pl/Content/139441/PDF/RB-2002-77.pdf"
retrieved: "2026-09-07T09:08:44.925266Z"
source_sha256: "662608050bd9ebe0d677889f3e39a6e7db9e8cca39ee6c2a823a5e573631a341"
---

## Summary

Kiwiel develops and corrects linear-time breakpoint-search algorithms for the continuous strictly convex quadratic knapsack/resource-allocation problem with one equality and box bounds. The algorithms locate a Lagrange multiplier in a monotone piecewise-linear constraint function, with median-based updates and refined bookkeeping; the paper also supplies counterexamples to several earlier linear-time schemes.

## Findings and locators

- The problem has diagonal positive quadratic matrix D, one equality b'x=r, and bounds l<=x<=u. For multiplier t, the primal minimizer is the componentwise clipped affine function x_i(t)=clip((a_i-t b_i)/d_i,l_i,u_i); g(t)=b'x(t) is continuous, piecewise linear, nonincreasing, and has up to 2n breakpoints. Any t in the interval where g(t)=r is optimal. [[kiwiel2008-breakpoint-searching-algorithms-for-the]] p.3-5
- Algorithm 3.1 repeatedly evaluates g at a selected breakpoint, removes all breakpoints on the wrong side of r, and interpolates once the remaining interval is linear. Median selection halves the candidate set and yields O(n) work overall; random selection has expected O(n), while arbitrary selection can take O(n^2). Algorithm 4.1 refines the sums and Theorem 4.2 proves termination at an optimal multiplier. [[kiwiel2008-breakpoint-searching-algorithms-for-the]] p.5-10
- For quadratic resource allocation (l_i=0 and u_i=infinity), Algorithms 6.1 and 6.2 simplify to maintaining the active breakpoint set and two accumulated coefficient sums. The double-median procedure can update both bounds and still has O(n) complexity, removing at least a constant fraction of the active breakpoints per iteration. [[kiwiel2008-breakpoint-searching-algorithms-for-the]] p.11-13
- The paper documents failure modes of seemingly small update changes: examples cycle or return a wrong multiplier/solution, and the cited methods of Pardalos-Kovoor, Cosares-Hochbaum, Maculan-de Paula, Maculan-Minoux-Plateau, and Hochbaum-Hong fail on explicit low-dimensional instances. The recommended algorithms avoid these endpoint and repeated-breakpoint errors. [[kiwiel2008-breakpoint-searching-algorithms-for-the]] p.13-15
- For random bounded instances with n from 50,000 to 2,000,000, the exact-median implementation had overall average times from 0.21 s to 7.22 s; the paper reports near-linear growth across uncorrelated, weakly correlated, and strongly correlated classes. Approximate medians were slightly slower overall at the largest size (7.30 s average, 14.88 s maximum). [[kiwiel2008-breakpoint-searching-algorithms-for-the]] p.17
