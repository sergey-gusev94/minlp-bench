# Forest plus residual interval bound

This is a conditional lower-bound oracle for an exact rational binary
polynomial. It does not claim exact optimization of a dense polynomial.

Let

\[
 F(x)=\sum_{S\subseteq\{0,\ldots,n-1\}}c_S\prod_{i\in S}x_i,
 \qquad x\in D=\prod_i D_i,\quad
 D_i\in\{\{0\},\{1\},\{0,1\}\}.
\]

The empty product is one. Before any partition, reduce repeated binary indices
by idempotence and combine coefficients of identical supports exactly. Remove
only coefficients that become exactly zero. The polynomial is already in
minimization orientation; this construction neither negates coefficients nor
removes a constant.

Keep the constant and every unary term. On the graph of remaining nonzero
pairwise terms, use Kruskal's algorithm in decreasing absolute coefficient
order, breaking ties by the pair of variable indices. Keep its spanning forest.
Call the polynomial of kept terms \(T\), and call the set of remaining pairwise
and higher-order terms \(R\). Every normalized term has exactly one owner:

\[
 F(x)=T(x)+\sum_{S\in R}r_S(x),\qquad
 r_S(x)=c_S\prod_{i\in S}x_i.
\]

For each residual term, the attainable monomial values are exactly:

- \(\{0\}\) if any variable in its support is fixed to zero;
- \(\{1\}\) if all variables in its support are fixed to one;
- \(\{0,1\}\) otherwise.

Thus its exact interval minimum \(\ell_S(D)\) is respectively zero, \(c_S\),
or \(\min(0,c_S)\). In particular, a negative coefficient is not replaced by
zero merely because some of its variables are free.

The oracle returns

\[
 L(D)=\min_{x\in D}T(x)+\sum_{S\in R}\ell_S(D).
\]

For every \(x\in D\), \(T(x)\ge\min_D T\) and
\(r_S(x)\ge\ell_S(D)\). Summing proves \(F(x)\ge L(D)\). This is a bound
on the **entire** objective, even when bounded elimination of that objective
refuses. Adding arbitrary constraints only shrinks the feasible set, so the
bound remains valid there. A forest minimizer need not satisfy those constraints.

The forest has elimination width at most one. Width admission still follows
the exact kernel's declared caps; a cap below one can refuse a nontrivial tree,
and a state or arithmetic cap can also refuse. Residual terms never introduce
elimination tables. The wrapper still scans residual supports and evaluates the
full objective; this work is not free or independent of input size.

## Bound and point authority

Let \(z\) be the complete forest minimizer returned by `BinaryOracle`.
The wrapper evaluates the complete polynomial at \(z\) using exact arithmetic.
It returns `authority='lower_bound'`, `bound=L(D)`, and `full_value=F(z)`.
The point is a box candidate, with no assertion that \(F(z)=L(D)\).
Only exact equality proves `exact_optimum=True`, because then
\(L(D)\le\min_DF\le F(z)=L(D)\). This flag concerns the captured box
problem, not feasibility for additional original-model rows.

For a particular chosen forest minimizer, equality holds precisely when all
residual terms attain their individual minima there. A different forest
minimizer might attain the bound even if the returned one does not; therefore a
false flag does not prove that the lower bound is strict.

## A strict frustrated-cycle gap

On three free binary variables consider

\[
 F(x)=(x_0-x_1)^2+(x_1-x_2)^2+(x_0+x_2-1)^2
 =1+2x_1-2x_0x_1+2x_0x_2-2x_1x_2.
\]

The first two squares demand equal neighboring values; the last demands
opposite endpoint values. At least one demand fails, and assignments attaining
one failure exist, so \(\min F=1\). The deterministic forest keeps pairs
\((0,1)\) and \((0,2)\). Its polynomial
\(T=1+2x_1-2x_0x_1+2x_0x_2\) has minimum one: for \(x_0=0\) it is
\(1+2x_1\), and for \(x_0=1\) it is \(1+2x_2\).
The omitted term \(-2x_1x_2\) has minimum minus two. Consequently
\(L=-1<1=\min F\). Exact optimization of the forest and of each separate
residual term does not ensure compatible minimizers.

## A quantified near-forest family

Start with any forest polynomial \(T\), including arbitrary rational constants
and unaries, and add terms \(r_S\) with total conditional interval width

\[
 E(D)=\sum_{S\in R}(u_S(D)-\ell_S(D)),\qquad
 u_S(D)=\max_{x\in D}r_S(x).
\]

For a forest minimizer \(z\),

\[
 0\le\min_D F-L(D)\le F(z)-L(D)
   =\sum_{S\in R}(r_S(z)-\ell_S(D))\le E(D)
   \le\sum_{S\in R}|c_S|.
\]

This proves an additive guarantee for the partition actually selected by the
implementation. One explicit family is a path whose edge magnitudes are at
least one, plus chords and higher-order terms of magnitudes below one with
total magnitude at most \(\varepsilon\). Kruskal keeps the path, even if
arbitrarily many small chords make the full graph dense, and the gap is at most
\(\varepsilon\). A forest without residual terms is exact. Fixing all
variables also makes all residual intervals singletons and is exact.

Small **individual** coefficients alone do not bound the gap: their total
range can grow with the number of terms. Maximum absolute forest weight
minimizes omitted pairwise coefficient mass, but does not necessarily maximize
the lower bound; unaries, signs and compatibility also matter. No numerical
speed claim follows from the additive guarantee.

## Stronger relaxations, deferred

Partition residual terms into disjoint ownership blocks and compute each block
minimum jointly. For a block \(B\),
\(\min_D\sum_{S\in B}r_S\ge\sum_{S\in B}\ell_S\), so replacing individual
minima by exact small-block minima can only strengthen the bound. Blocks can
share variables while owning disjoint terms; independent minima remain a valid
relaxation. Block search and its complete dependency keys have a cost.

Alternatively enumerate all assignments \(a\) to a small core \(C\), compute
the present bound on \(D\cap\{x_C=a\}\), and take the minimum over **every**
allowed core assignment. Each conditional bound is valid, and conditioning
cannot lower the original forest or term minima, so this also strengthens the
bound. Omitting a core assignment could invalidate the global lower bound.
Conditioning enough variables can remove the conflicts entirely, at exponential
enumeration cost. Neither extension is implemented here.
