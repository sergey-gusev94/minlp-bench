# R146: replacement margins can preserve an entire near-optimal set

Status: derived only. No near-optimal-pool mode implemented.

Preserving every exact optimum does not preserve every epsilon-optimal point. A strict reduction may remove a suboptimal point whose objective is within a requested additive tolerance of the optimum.

Suppose a complete replacement certificate proves a uniform improvement of at least delta>0: for every source-feasible point x, there is a full-model feasible replacement x' with f(x')<=f(x)-delta. Since f(x')>=f*, every source point has f(x)>=f*+delta. Therefore, if delta>epsilon, the source contains no point in the closed additive epsilon-optimal set {x:f(x)<=f*+epsilon}. No knowledge of f* or incumbent is required for this implication.

For scalar affine comparisons, delta is the negative of the largest checked endpoint upper difference. For union coverage, use a conservative minimum improvement over all covering regions. A zero or too-small certified margin is insufficient, even when the actual difference might be larger.

For an acyclic replacement graph, lower bounds on improvement can compose: terminal alternatives have margin0; a source has a guaranteed total margin at least the minimum over its covering edges of (edge margin + target margin). State-dependent region coverage and target validity remain mandatory.

This is an additive objective-unit statement. A solver's relative gap, numerical feasibility tolerance or solution-pool setting cannot be substituted for epsilon without an explicit conversion and contract. Equality delta=epsilon does not exclude a boundary epsilon-optimal point, so a strict > test is needed.

Potential application: allow only reductions that preserve a requested near-optimal design set, rather than choosing between retaining one optimizer and all feasible solutions. The current weak/strong prototype does not yet implement this mode; it certifies only the exact-optimum classes described in R145.
