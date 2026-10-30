# R139: strict replacement certificates can preserve every optimum

Status: derived only. No strict-only mode or enumeration integration implemented.

The current non-strict replacement rules preserve at least one optimum, not every tied optimum. A stricter sufficient rule can certify that an entire source alternative contains no globally optimal point.

For every source state, require a feasible replacement with STRICTLY smaller objective. With one affine comparison on a compact interval, a conservative upper difference strictly below zero at both endpoints proves a uniform positive improvement margin. With interval-union replacement, each closed covering region must have a strictly negative checked maximum difference. Then every point represented by the removed alternative is strictly dominated and hence cannot be globally optimal.

This allows objective-based elimination without discarding any original optimal point. It still removes nonoptimal feasible points and therefore is not suitable for enumerating all feasible solutions. It also does not preserve arbitrary solution pools or later changed objectives.

Ties matter. A nonpositive comparison is insufficient for the all-optima guarantee; exact zero at even one covered endpoint must prevent a strict-only whole-alternative deletion unless that point has a separate strictly improving replacement. Conservative power enclosures may fail to prove strictness even when it is true. Retain the alternative or refine the enclosure, never use a floating-point epsilon as invented evidence.

A simple initial mode could require a rational margin delta>0 on every stored region and keep every unresolved alternative. No search for a maximal margin is needed. The complete original-domain, cost-binding and coverage checks remain unchanged.

This is the classical distinction between preserving one optimizer and deleting only nonoptimal points, specialized to the proposed certificates. It could support a stricter solver contract, but it is derived-only and does not establish zero overhead or native-mode compatibility.
