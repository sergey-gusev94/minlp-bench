# Independent original-input context review: ball_mk4_15

Reviewer: `/root/scip_boolean/math_design`, independent of the integer-energy implementation and of the literal-pattern audit author. Scope: read-only original-input and existing-document review for decision run `40581615311`. No solver, tests, qualification, source edits, remote actions, or outcome recommendation were performed.

**Confirmed.** The exact identity and integer contradiction in `original-input-context.{py,json}` agree with the retained original input. I independently parsed the NL expression recursively into a coefficient dictionary using the sum, product, negation and square operators; I did not use the author's fixed 90-term token-pattern loop.

Input: `/home/sgusev/minlp-bench-data/minlplib/nl/ball_mk4_15.nl`.

SHA-256: `6eb378b0a6dd50fc97705ca0bcb03ce7d7fa10e163d504e35eb9c1c40c0ce193`.

- The NL header declares 30 variables, one constraint and one objective; one nonlinear constraint and no nonlinear objective; all 30 variables occur nonlinearly only in constraints. The discrete counts are `0 0 0 30 0`, making these 30 variables explicit nonlinear-constraint integer variables. There are no binary or continuous variables.
- The 30 bound records are all `2 -100`: lower-only bounds `x_i>=-100`. No finite upper bound is present. These bounds are unnecessary for the contradiction.
- The row-side record is `1 -1`, giving the finite upper row `q(x)<=-1`. The Jacobian's 30 linear additions are exactly zero.
- The nonlinear row has 30 diagonal coefficients `100`, 30 linear coefficients `-98`, and 15 distinct cross coefficients `-4`. Each cross coefficient occurs as two negated `2*x_i*x_j` source terms. After combining duplicates, there are 75 nonzero polynomial monomials.
- Its matching is exactly `(0,29),(1,2),(3,4),...,(27,28)` in zero-based NL indices. These 15 disjoint pairs partition indices 0 through 29, each once.

Thus the literal row polynomial is exactly

`q(x)=98*sum_(i=0)^29 x_i*(x_i-1)+2*sum_((i,j) in matching)(x_i-x_j)^2`.

Expanding the matching squares contributes `2*x_i^2` once to every diagonal and `-4*x_i*x_j` to every matching pair. Adding the first sum yields precisely the parsed diagonal `100` and linear `-98` coefficients. For every integer `x_i`, the product `x_i*(x_i-1)` is nonnegative; every real square is nonnegative. Hence `q(x)>=0` on all integer assignments, and the upper-row residual `q(x)-(-1)=q(x)+1` is at least exactly `1`. The stored row `q(x)<=-1` is therefore impossible over its declared integer variables.

The objective record is a minimizing linear objective: zero nonlinear constant with gradient coefficients `29,28,...,1,30` on indices `0,1,...,28,29`. Its value does not enter the row contradiction. The metadata CSV's `ball_mk4_15` row has empty `primalbound` and finite `dualbound=58.828859`, matching the existing review's context. A finite reference lower bound does not contradict mathematical infeasibility. The original-input argument supplies an independent row proof; it does not supply missing external reference confirmation. The harness's retained `unverified` classification is therefore left unchanged.

I also read both existing `integer-energy/{scip,discopt}/review-independent.md` receipts. Their row-polynomial coefficient convention and exact residual lower bound `1` for `ball_mk4_15` agree with this independent source calculation. Their solver-integration approvals and all broader qualification claims remain outside this focused context review.
