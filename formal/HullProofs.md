# Semidefinite lifts for paths and stars

These are proof notes for two results in Supplement B. Both proofs use the
[finite lift definition](Minlp/AllocationPath.lean). A lift describes a set as
the affine image of the solutions of finitely many affine equations and
positive semidefinite matrix constraints.

* [`AllocationPath.rank_four_nonliftable`](Minlp/ScaleHulls.lean) proves the
  [rank-four obstruction](../report/theory/resource-rank-product-hulls/method.tex)
  with and without the caps.
* [`SignedGraph.liftable_iff`](Minlp/SignedClassification.lean) proves the
  [classification](../report/theory/signed-star-hulls/method.tex) for any
  finite simple graph and disjoint sets of upward and downward square slacks.
  Every component induced by upward squares must have at most three vertices
  or be a star with three leaves. This condition also suffices.

The proofs below explain two steps where the formal arguments differ from
the appendices. [Supplement C](../report/chapters/arguments.tex) presents
the two arguments alongside the width and rational size bounds. Each ends in a theorem whose hypotheses describe the
mathematical objects in the statement.

## Why no finite lift can work

The [path](Minlp/ScaleFan.lean) and [four-leaf star](Minlp/ScaleStar.lean)
arguments use the same [obstruction theorem](Minlp/ScaleObstruction.lean).
Its starting point is a quadratic form

$$
h(y)=\sum_{i,j} A_{ij} y_i y_j
$$

that is nonnegative on the positive orthant and cannot be a finite sum
of squares of real linear combinations of monomials with rational exponents.
The [fan](Minlp/FanLaurent.lean) and [star](Minlp/FanLaurentStar.lean) proofs
give exactly this property. The next step converts it into a contradiction
for any proposed finite lift. We can do the separation over the reals
because each proposed lift needs only finitely many monomials.

### 1. Read a finite space of sequences from the lift

Choose feasible points $z_n$ and one lift witness for each point. Factor
each positive semidefinite matrix in the witness as a Gram matrix. Each
entry of a Gram factor, read over $n$, is a sequence. Let $V$ be the
finite-dimensional span of these sequences.

Suppose a real linear functional $F$ on sequences has $F(1)>0$ and
$F(v^2)\ge 0$ for every $v\in V$. Apply $F/F(1)$ coordinatewise to the
witnesses. It preserves affine equations. Every quadratic test of a Gram
matrix is a sum of squares from $V$, so the resulting matrices remain
positive semidefinite. Consequently every affine inequality $g\ge 0$
valid on the projection satisfies $F((g(z_n))_n)\ge 0$.
This is [`lift_preserves`](Minlp/ScaleGram.lean).

### 2. Choose point scales and distinguish the Gram entries

Choose a distinguished index $b$. For $i\ne b$ take
$x_i(n)=\exp(-(n+1)^{i+1})$ with indices starting at zero. For the fan set
$x_b=1$. For the star use $x_b=1-x_s$, so the two central arguments are
complementary. The point sequences and rows are chosen so that for every
positive vector $c$ there is a valid affine row satisfying

$$
g_c(z_n)=h\big((c_i x_i(n))_i\big).
$$

For the fan, fixing the middle argument leaves a path among the other
four arguments. For the star, the two complementary arguments leave a
single center and four leaves. The square coefficients in the rows are
nonnegative, so the rows are valid also with upward square slacks.

Work along a fixed free ultrafilter on the natural numbers. Ignore sequences
that vanish there. For a remaining sequence $v$, write $w(v)$ for the
class of $\log |v|$ modulo sequences bounded along that filter.
[Weights add under multiplication](Minlp/ScaleWeight.lean). Two sequences
of the same weight have a ratio tending to a finite nonzero real number.
For distinct weights one of the two ratios tends to zero.

In a finite span, take a dominant generator and extract the limiting ratio
to it as a linear coefficient. Its kernel has lower dimension. Repetition
gives a [basis](Minlp/ScaleBasis.lean) $v_1,\ldots,v_k$ of $V$ modulo
vanishing sequences with pairwise distinct weights.

The [coordinate weights](Minlp/ScaleInputs.lean) other than $w(x_b)=0$
are rationally independent, since any nontrivial rational combination of
their logarithms is an unbounded polynomial. A
[rational linear map](Minlp/ScaleProject.lean) $P$ can therefore send
$w(x_i)$ to $e_i-e_b$ while keeping the finitely many
$\alpha_j=P(w(v_j))$ distinct. One extra linear functional on the quotient
by the coordinate span separates any remaining pairs.

### 3. Separate sums of squares on a finite set of monomials

The function $h(y)/y_b^2$ cannot be a sum of squares of linear combinations
of $y^{\alpha_j}$ and $1$. Otherwise multiplying each summand by $y_b$
would give a forbidden representation of $h$. Use each distinct exponent
once. The corresponding monomials are [linearly independent](Minlp/ScaleChars.lean).

In the finite-dimensional span of their products and the target, take the
convex hull of the squares with unit coefficient norm and the negative
of the target. This is compact and omits zero. A combination yielding zero
would give either a sum of squares representation of the target or a
vanishing positive combination of nonzero squares. [Strict separation](Minlp/ScaleSeparation.lean)
therefore gives a linear functional $L$ positive on all those squares and
negative on the target. Write $M(\alpha)=L(y^\alpha)$, extending $L$
linearly if necessary. Thus $M(0)>0$ and
$[M(\alpha_i+\alpha_j)]_{ij}$ is
[positive definite](Minlp/ScaleFunctional.lean).

### 4. Transfer the finite test to the sequences

On the span of $1$, the products $v_i v_j$ and the products $x_i x_j$,
the [leading-coefficient construction](Minlp/ScaleAsymptotic.lean) gives
linear functionals $F_n$ on sequences. They kill sequences that vanish
along the ultrafilter. For every nonvanishing $f$ in this span,

$$
\frac{F_n(f)}{f(n)} \longrightarrow M(P(w(f))).
$$

The construction uses the same induction on dimension as the basis.
Multiply each dominant term by its prescribed value of $M$ and recurse
on the kernel. Lower-order terms give a ratio tending to zero.

Consequently $F_n(1)>0$ eventually. The matrices with entries
$F_n(v_i v_j)/(v_i(n)v_j(n))$ converge to the positive definite matrix
from step 3. [Eventual positivity](Minlp/ScalePositive.lean) and diagonal
rescaling give $F_n(v^2)\ge 0$ simultaneously for **all** $v\in V$.
For the row with $c_i=1/x_i(n)$ the value of $F_n$ on the row sequence
is instead

$$
\sum_{i,j} A_{ij}\frac{F_n(x_i x_j)}{x_i(n)x_j(n)}
\longrightarrow L(h(y)/y_b^2)<0.
$$

Here $n$ selects one row, and $F_n$ acts on that row's values at the
entire sequence of points. The same $n$ can satisfy all the strict tests.
This [contradicts step 1](Minlp/ScaleContradiction.lean). The proof needs
neither a field extension nor a transfer theorem for Hahn series.

## Why three leaves suffice for the positive case

[`Leaf.exact_hull`](Minlp/LeafConclusion.lean) works for **any finite
number of leaves**. It assumes that the full matrix of leaf moments comes
from a single law on the leaf cube. The [relaxation](Minlp/LeafMatrixDefs.lean)
adds the joint positive semidefinite moment matrix, diagonal caps and the
four product inequalities for the center and each leaf. A rank-one matrix
verifies [inclusion of every atom](Minlp/LeafInclusion.lean).

For the converse, suppose a feasible moment vector lies outside the
compact hull. [Separate it](Minlp/LeafSeparate.lean) by a polynomial

$$
p(t,y)=c+bt+at^2+\sum_i (l_i y_i+k_i t y_i+d_i y_i^2)
$$

nonnegative on the cube with negative evaluation at that vector. Normalize
by the sum of three center evaluations and three more evaluations per leaf.
These [determine all coefficients](Minlp/LeafGrid.lean). A separator
minimizing the normalized evaluation exists by compactness.

This minimizer cannot dominate a positive multiple of any
[elementary test](Minlp/LeafTests.lean) $t(1-t)$, $y_i(1-y_i)$ or product
of a center literal and a leaf literal. A literal is a variable or its
complement. Subtracting such a multiple preserves validity, decreases
the normalizing sum and cannot increase the negative evaluation.
In particular $d_i\ge 0$ by interpolating between the two endpoints
of that leaf.

### Extend from the center interval to the whole line

There is a [last zero](Minlp/LeafStation.lean) $(r,u)$ at which the
center derivative vanishes. Otherwise every zero is a nonstationary
endpoint zero. Near each such zero the polynomial bounds a positive
multiple of $t(1-t)$ from below. [Compactness](Minlp/LeafLocal.lean)
would give the excluded domination on the entire cube.

Fix $s>1$ and a leaf vector $y$ in the box. Freeze coordinate $i$ at $u_i$
whenever $k_i(y_i-u_i)\ge 0$. This can only decrease the value at $s$,
by the leaf gradient sign at the zero and $d_i\ge 0$. Call the resulting
vector $v$. Each leaf that moves has zero first derivative at $(r,u)$.
If $r=1$, each moving leaf also starts in the interior.

The key [boundary argument](Minlp/LeafBoundary.lean) is easiest to see for
$u_i=0$ and $k_i<0$. A strictly positive inward derivative at $r$ persists
for all earlier center values. At later zeros the center must be at the
upper endpoint with nonzero derivative. The two local bounds together
would make $p$ dominate a positive multiple of $(1-t)y_i$. When $r=1$,
the same bound follows directly from the slope $k_i<0$, even if the
inward derivative at $r$ vanishes. The other leaf endpoint uses $1-y_i$.

On the [line from $(r,u)$ to $(s,v)$](Minlp/LeafSegment.lean) the constant
and linear terms vanish. At a step of size $\lambda$ the value is exactly
$\lambda^2 p(s,v)$. A small positive step stays in the cube if $r<1$.
At $r=1$ a small negative step works because the moving leaves start in
the interior. This proves $p(s,y)\ge p(s,v)\ge0$. [Reflection](Minlp/LeafFlip.lean)
covers $s<0$.

Finally write $p=a t^2+B(y)t+C(y)$. For $A>a$ with $A>0$, the joint
matrix evaluates $(2At+B)^2$ nonnegatively and the leaf law evaluates
$4AC-B^2$ nonnegatively. Adding the two inequalities and taking $A$
down to $a$ proves [nonnegative evaluation](Minlp/LeafSquare.lean),
including $a=0$. This contradicts separation.

For three leaves, [the full leaf moment hull has a finite lift](Minlp/SignedSmall.lean).
This is where the leaf count matters. Combining the result with the
[component construction](Minlp/SignedComponentsLift.lean) and the
[forbidden subgraphs](Minlp/ScaleHulls.lean) gives the classification.
