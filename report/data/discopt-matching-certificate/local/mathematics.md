# Sparse matching certificate: derivation and publication contract

This is a fresh implementation from frozen Discopt baseline
`8740242d1688072bd9b444cc106a5b2370ccad86`. The notes supplied ideas only.
The feature is a bounded Boolean proof and matching search. It does not optimize
continuous matrix entries, continuous joint hulls, Gram matrices, decomposition,
or the `research-20261026-*` developments.

## Source scope

There are exactly r² full-domain Boolean variables (binary or integer with
declared box [0,1]), r in {4,5,6}, and optionally one scalar continuous objective
carrier. There are 1–16 original scalar algebraic rows. Arrays, parameters,
builder-only objectives/rows, GDP and complementarity declarations decline.
Variables must belong to the exact original Model and have unique names.

An original row has uniform nonzero absolute coefficients on every Boolean
column, no carrier, and gives an upper bound on a signed full count. Its signs
define y_i=x_i or y_i=1-x_i. The normalized integral interval is l<=sum y<=K,
with 0<=K<=r+5. Integral lower and upper bounds use ceiling and floor of exact
binary64 source rationals. An equality with a nonintegral right side declines.
This row is the authority for K; a matrix proposal never supplies that authority.

The expression parser substitutes these literals at variable leaves before
expansion, then uses exact squarefree Boolean polynomials. All original source
operators must be valid even under zero coefficients and zero powers. Supported
operators are finite scalar constants, owned scalar variables, negation, sums,
addition, subtraction, multiplication, division by a nonzero constant and powers
with constant integer exponent in [0,6]. Variable denominators, negative powers,
unsupported functions and nonlinear carrier products decline. Memoization and
budget checks precede expression expansion. Additive trees are flattened with
bounded work to admit ordinary long permutation sums.

The oriented objective is either a Boolean polynomial f or an affine bare
carrier c0+beta*t. For a source row a*t+q(y)<=0 with beta*a<0, division proves
c0+beta*t >= c0-beta*q(y)/a. A >= row is first negated. An equality permits
either nonzero a. This polynomial is the candidate f. Every other original row
remains in the final feasibility check, including other carrier rows and bounds.

All nonconstant supports of f must be the complete set of r! permutation
monomials on one recovered r-by-r grid, with no missing term or lower-degree
residual. Each cell appears exactly once. Recovery uses the rook incompatibility
graph: two cells never share a permutation iff they share a row or column. A
first cell and one neighbor select one of the two possible orientations. The
recovered grid is only a hypothesis until every generated permutation support
and every source coefficient matches exactly. Variable names and file order do
not determine the grid.

## Universal sparse bounds

For any binary matrix A with at most K ones and no supported perfect matching,
det A=per A=0. Otherwise permute a supported matching onto the diagonal, obtaining
I+B with at most e=K-r off-diagonal ones. A contributing permutation is a disjoint
union of fixed points and directed cycles. Removing edges outside directed
cycles preserves all contributing permutations, their signs and their products.
Each vertex in a nontrivial strongly connected component has at least one
outgoing off-diagonal edge, so at most e<=5 vertices occur in these components.
The remaining diagonal factors are identity. Pad the cyclic kernel to order 5.

The committed independent test enumerates every subset of at most 5 of the 20
off-diagonal positions: 21,700 matrices. It computes determinants by fraction-free
elimination and permanents by subset dynamic programming. The cumulative maxima
are D_e=(1,1,1,2,2,3) for absolute determinants and P_e=(1,1,2,2,4,4) for permanents.
These are distinct bounds and must not be interchanged. For K<r both bounds0.
The finite exhaustive check plus the kernel reduction proves the tables for all
original orders in scope. This is not a claim of a new extremal theorem.

When coefficients have exact alternating signs w_pi=s*sign(pi), f=c+s*det A,
so L=c-|s|D_e is a valid global lower bound. Otherwise
f=c+sum_pi w_pi*indicator_pi. At most P_e indicators are active, and each is 0 or 1.
If negative coefficients in increasing order are w_(1),...,w_(m), then
L=c+sum_{j=1}^{min(P_e,m)}w_(j) is a global lower bound. This relaxes compatibility
between attractive whole permutation terms. No claim of bound attainability is
made until an original feasible point attains it exactly.

## Attainer construction and matching

For determinant D=1 the seed is identity; D=2 adds one directed3-cycle; D=3 adds
two directed3-cycles sharing one edge. A row swap selects the minimizing sign.
For permanent bounds the seeds contain one matching, one2-cycle giving two
matchings, or two disjoint2-cycles giving four. An additional weighted seed is
the union of the cheapest negative whole permutation terms. With no active
matching needed, a zero row supplies a zero-support seed.

The seed count is padded to the source lower count, when needed, by forward edges
between strongly connected components in topological order. Such edges create no
directed cycle and preserve the complete matching support and determinant.
Padding is a proposal only. An unavailable padding or an inadequate seed declines.

For each bounded row permutation rho, subset dynamic programming assigns source
columns pi(j) to target positions. State (M,p,t1,t2) retains the used columns,
inversion parity and up to two selected source-derived cardinality resources.
Appending column k adds one inversion for each prior used column greater than k.
Each resource's edge label is the sum of the appropriate seed bits, including
per-cell complements from that resource row. Unary constraints determine allowed
edges. Resources are integral literal counts after uniform-sign normalization;
unselected or unsupported rows remain mandatory final checks.

For a fixed row permutation, histories with the same state have exactly the same
available future columns, parity transitions and remaining resource obligations.
One predecessor per state therefore preserves existence of a completion of this
matching subproblem. Pruning totals above an upper resource bound is safe because
all remaining labels are nonnegative. For determinant seeds the column parity
must equal row parity, preserving the seed's determinant sign. For arbitrary
weighted terms there is no such restriction; the complete objective is reevaluated.

This is assignment matching, not enumeration of all2^(r²) Boolean assignments or
the Cartesian product of row and column permutations. Row permutations are still
bounded (at most720), and matching is exponential in the small column count and
resource sizes. The DP can miss original feasible witnesses because only one
history per resource state is kept and unselected rows are checked afterward.
That is safe: this method certifies only a verified attainer, never infeasibility,
absence of a better witness, or a partial-search bound.

## Publication and resources

Every proposal must attain L exactly and satisfy every original row, variable
bound and integrality requirement. The oriented original objective must also
equal L exactly. For a carrier its candidate is (L-c0)/beta. The complete original
source and metadata are recaptured and compared before returning a certificate.
This proves global optimality of that original feasible point by matching a
universal lower bound, independent of proposal-search completeness.

Public solve additionally requires every point coordinate to be exactly binary64
representable. The ordinary original-model numerical feasibility/objective
checker must agree. Incumbent and dual bound are transported outward in their
proper sense; sentinel values and a gap larger than the requested tolerance
decline. Successful results use bound_source=exact_search, zero search nodes,
and explicit matching_certificate/activated statistics. Custom NLP and sub-NLP backend choices and options, initial points and warm
starts, disabled presolve, callbacks and explicit solver routes retain their
existing owner; invalid selectors are validated before this hook.

The feature is default off under DISCOPT_MATCHING_CERTIFICATE=1. Disabled solves
do not import its module or inspect source expressions. A proof receives at most
two seconds within the remaining whole-solve clock and two million charged
operations. It caps sparse terms 4096, pairwise products 16384, expression memo and
additive expansion 8192, non-additive recursion depth 128, total monomial degree 6,
every exact coefficient/intermediate 256 bits and stored states per matching 50,000.
Bounds and carrier arithmetic are checked too. A deadline/work/representation
refusal falls back. Import and final numerical verification are charged to the
whole solve clock but are cooperative code, not a separately interruptible hard
two-second wall-clock promise.

## Verification scope and limitations

The test suite includes the 21,700-kernel proof,240 random parity/two-resource
matching comparisons against exhaustive column permutations, original Boolean
grid enumeration for a constrained determinant, all small D/P cases, complemented
literals, renamed variables, exact-count padding, finite carriers, max sense,
unsupported/lower-degree/missing-support/domain cases, shared DAGs, budgets,
public activation, off lazy import and explicit-route validation. Local tests and
activation establish these contracts; no local timing is used as solver-speed
evidence. Public MINLPLib application and any default decision require protocol
server evidence. No PR merge is authorized.


## Review corrections

Final candidate `1b79181049233acf46875e594eec0bf60dfce34c` narrows two admission contracts after independent review.
The integration gate preserves explicit NLP/sub-NLP backends and options, initial
solutions and warm starts, and disabled presolve; eight public-route regressions
check this behavior. Nonlinear carrier products now decline consistently in
every original row, including rows after the selected bound row. The universal
bound, grid recovery and matching algorithms are unchanged. All 43 tests pass.
