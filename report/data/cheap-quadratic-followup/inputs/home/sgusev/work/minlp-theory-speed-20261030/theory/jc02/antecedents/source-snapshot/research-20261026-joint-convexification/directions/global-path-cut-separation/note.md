# Cubic separation of canonical fan cuts over every path embedding

Research author report, 27 October 2026. **PROVISIONAL. Two OTHER
independent whole-claim reviews must cover the entire report, including
the exact-arithmetic and distinct-embedding arguments, before acceptance.**
The root proposed the independent-endpoint and conjugate reduction. This
report supplies its proof, boundaries, arithmetic model, and a deterministic
distinct-embedding extension. It is an author report, not a review.

On checked edgewise PSD/RLT data, every canonical fan path embedding and
every nonnegative scale can be separated in cubic work up to three
logarithmic factors on a dense graph. With the additional exact-triple
promise, the logarithmic factor disappears. The algorithm uses
established line-envelope and univariate convex-envelope operations and
an elementary distinguishing-color construction. These are mathematical
oracle bounds; no production implementation or runtime improvement is
claimed. Only original variable slots are used, without rolewise box
complementations.

## 1. Family, input, and precise oracle bounds

Let G=(V,E) be an undirected simple graph on n labeled variables z_v in
[0,1]. A compact moment query supplies rational means m_v, squares Q_vv,
and edge moments Q_uv for {u,v} in E. Require

    [[1,m_v],[m_v,Q_vv]] PSD, Q_vv<=m_v       (all v),
    [[1,m_u,m_v],[m_u,Q_uu,Q_uv],[m_v,Q_uv,Q_vv]] PSD
                                                   (all {u,v} in E),
    Q_uv >= 0, m_u-Q_uv >= 0, m_v-Q_uv >= 0,
    1-m_u-m_v+Q_uv >= 0                   (all {u,v} in E). (1)

Thus 0<=m_v<=1. These LOCAL conditions are checked in O(n+|E|) rational
work by the constant-size principal minors and inequalities. Full shared
Shor/RLT is a sufficient special case. A dense PSD completion is not
required for the colored theorem. The uncolored theorem adds the
explicit triple-hull promise below; verifying that promise is outside
the separator's cost. Any supplied unused dense nonedge entries need
not be scanned. Storing a supplied dense matrix is not charged as extra
working memory.

For an ordered four-vertex path (i,b,d,j) in G and scales alpha,x,g,y,eta
all nonnegative, use the accepted fan polynomial

    h(a,b0,g,d0,e)
      = a²+b0²+g²+d0²+e²
        -2ab0-2b0g-2gd0-2d0e+2ag+2b0d0+2ge,

    q(z)=h(alpha*z_i,x*z_b,g,y*z_d,eta*z_j)>=0.          (2)

The letter b0 denotes a real fan argument; b denotes a graph vertex.
All four physical indices in a path embedding are distinct, and its
three path edges must belong to E. The row uses only their means,
squares, and the three path products; it introduces no nonedge moment.
All scales, including zero scales, belong to the family. The fan's
copositivity is an established ingredient. Its two explicit identities
in the accepted path note also prove (2) directly.

Put Delta_v=deg_G(v) and

    T(G)=n+sum_v Delta_v²+|E| log(n+1).                  (3)

**Theorem 1 (checked edgewise PSD/RLT oracle).** With only the checked
local conditions (1), the entire distinct-path family (2) has an exact
separation oracle with bound

    O(T(G) log³(n+1))                                  (4)

in arithmetic/comparison and fixed-degree algebraic operations,
O(n+|E|) additional words, and polynomial total bit work in the rational
input length. It returns a rational violated row when one exists. The
logarithmic factor is supplied by an elementary deterministic
distinguishing-color family. The constant from enumerating color roles
is substantial; (4) is not a performance prediction. A full shared
Shor/RLT query is a sufficient special case of its input contract.

**Theorem 2 (strong-baseline oracle).** In addition to (1), promise a
single shared full Q extending the supplied edges, with every triple of
physical variables in its exact compact full quadratic graph hull,
using the entries of this SAME m,Q. For n<3 require the corresponding
exact one- or two-variable law. The entire
canonical family (2), over all ordered distinct paths and all scales,
has an exact separation oracle using O(T(G)) arithmetic/comparison and
fixed-degree algebraic operations, O(n+|E|) additional words, polynomial
total bit work in the rational input length, and a rational violated row
when one exists. In a dense graph the operation bound is O(n³).

The bound is not O(n³) bit time. The arithmetic model, bounded algebraic
degrees, and polynomial bit guarantee are specified in Section 7. Both
theorems concern compact moment queries; they do not price arbitrary
epigraph queries with uncapped observed square coordinates.

## 2. Repeated endpoints and zero cases

First enlarge (2). Keep the middle edge {b,d} in E and choose

    i in A_b, j in D_d,

where A_b,D_d are nonempty permitted endpoint sets. For Theorem 2 take
both sets to be the closed neighborhoods {v} union N_G(v). Theorem 1
will instead restrict them to disjoint color classes of ordinary
neighbors. Endpoints may repeat other roles in the enlarged family.

Such substitutions are still valid at every box atom, by nonnegativity
of the five fan arguments. They also have nonnegative physical square
coefficients: the coefficient for any merged group of roles is the fan
form with g=0, restricted to that group of scales. The identity

    h(a,b0,0,d0,e)=(a-b0)²+(d0-e)²+2b0d0              (5)

makes this coefficient nonnegative. Thus repeated canonical slots remain
valid even after arbitrary upward slack is added to physical squares.
This observation does not license arbitrary rolewise complements.

Each square in (5) involves only an endpoint–middle edge block (or a
node block if its indices repeat); its last term uses Q_bd>=0.
Consequently (5) and (1) imply that g=0 can never yield a negative query
evaluation. Any violation has g>0, so homogeneity allows g=1. The
algorithm need only decide the sign in this normalization; it is not
optimizing violation under a row norm or simplex scale normalization.

If Q_vv=0, its node and incident edge PSD blocks give m_v=0 and Q_uv=0
for every neighbor u. A zero-square endpoint
therefore contributes zero for every endpoint scale; it is equivalent
to setting that scale to zero. Such candidates are omitted from division
formulas, but a legal endpoint identifier is retained for a zero-scale
choice. Endpoint sets must still be nonempty. A zero-square middle
vertex contributes nothing, and its middle product is zero. The other
half of the fan has minimum at least -1 by Lemma 1 below, so total
evaluation is nonnegative. Zero-square middle vertices can be skipped.

## 3. Endpoint elimination and a rational compact domain

Fix a positive-square middle vertex v, a nonempty allowed endpoint set
A, and a middle scale t>=0. For Q_ii>0 the endpoint-scale contribution is

    Q_ii alpha²+2(m_i-t Q_iv)alpha.

Its minimum over alpha>=0 is

    -(t Q_iv-m_i)_+²/Q_ii,

at the rational formula alpha=(t Q_iv-m_i)_+/Q_ii when t is rational.
Define

    E_v(t)=max(0,max_(i in A,Q_ii>0)(t Q_iv-m_i)/sqrt(Q_ii)),
    f_v(t)=Q_vv t²-2m_v t-E_v(t)².                    (6)

An empty positive-square candidate set gives E_v=0. The explicit zero
line represents scale alpha=0, with any legal endpoint identifier.

**Lemma 1 (bounds and finite rational minima).** Each f_v is continuous
piecewise quadratic, has O(|A|+1) pieces, satisfies f_v>=-1, and attains
its global minimum at a nonnegative rational t_v. Such t_v and its
rational minimum can be computed in O(|A|+1) rational operations after
the entries are supplied, without constructing E_v.

**Proof.** For a fixed endpoint i let

    g_i(t)=Q_vv t²-2m_v t-(t Q_iv-m_i)_+²/Q_ii.

The expression 1+g_i(t) is the minimum over alpha>=0 of the PSD square
evaluation L[(t z_v-1-alpha z_i)²] on its one incident-edge block,
hence is nonnegative. A self endpoint uses the node block. The same
bound holds for the zero branch g_0(t)=Q_vv t²-2m_v t. Their minimum
is f_v, giving f_v>=-1.

Every g_i has two rational clipping cells, separated at m_i/Q_iv if
Q_iv>0; if Q_iv=0 its second branch never matters. The first branch
has positive curvature Q_vv. The second has quadratic coefficient

    A_i=Q_vv-Q_iv²/Q_ii >=0,                          (7)

by the endpoint's edge PSD block. Its linear coefficient is

    B_i=-2m_v+2 Q_iv m_i/Q_ii.

If A_i=0, equality in that three-vector PSD Gram inequality makes the vectors for
z_v and z_i proportional, including their inner products with the
constant vector. Therefore m_v=Q_iv m_i/Q_ii and B_i=0. There is no
decreasing unbounded linear tail. Each branch's minimum is attained at
a rational cell endpoint or a rational quadratic vertex; a constant
tail is represented by its finite left endpoint. Enumerate these O(1)
candidates per endpoint, and the zero branch. Since

    min_(t>=0) f_v(t)=min_i min_(t>=0) g_i(t),

the best candidate is a rational attained minimizer t_v. This proof
works without self endpoints. The O(|A|+1) piece count follows because
E_v is an upper envelope of that many affine lines, and each surviving
line has one interval of activity. Squaring its active line gives a
rational quadratic. Continuity follows from the maximum formula. []

For middle edge (b,d), independent endpoint choices and scales reduce
the exact g=1 minimum to

    min_(x,y>=0) [1+f_b(x)+f_d(y)+c xy], c=2Q_bd>=0.    (8)

Here f_b uses A_b and f_d uses D_d. The assignments of the two endpoints
are genuinely independent: the fan has no product of its first and last
arguments, even when both physical indices coincide.

Let X_b,Y_d be the rational global minimizers from Lemma 1. For x>X_b,
replacing x by X_b cannot increase (8), for any y>=0: both f_b and
cxy weakly decrease. The corresponding statement holds for y>Y_d.
Thus the whole minimum is attained in the RATIONAL compact rectangle

    0<=x<=X_b, 0<=y<=Y_d.                            (9)

This step removes every unbounded-domain issue, including rank-deficient
tails. A minimizer can be chosen anywhere on a flat tail; it need not be
the smallest minimizer.

## 4. Preprocessing one conjugate per middle vertex

Construct E_v by sorting its lines by slope and using the standard
monotone upper-envelope stack. Discard dominated equal-slope lines;
use a fixed endpoint-index tie rule. Concurrent events are grouped,
and lines visible only at one point need not be retained. This takes
O((|A|+1) log(|A|+2)) operations and O(|A|+1) words.

On an active positive line i, f_v has the rational coefficients

    A_i=Q_vv-Q_iv²/Q_ii,
    B_i=-2m_v+2Q_iv m_i/Q_ii,
    C_i=-m_i²/Q_ii.                                  (10)

On the zero line its coefficients are (Q_vv,-2m_v,0). Every open cell
is convex, by (7). At a positive-envelope switch the envelope slope
increases, so

    f'_right-f'_left=-2 E_v (E'_right-E'_left) <=0.     (11)

A switch from the zero line has E_v=0, and is C1; its location is a
rational clipping threshold. Every genuine switch with E_v>0 has a
strictly downward derivative jump. Identical lines are already merged.

Restrict f_v to [0,t_v] and extend by +infinity outside it. Use the
established univariate continuous-PLQ convex-envelope algorithm of
Gardiner–Lucet (2010), `plq_coDirect`, Proposition 4.3, to compute its
closed lower convex envelope h_v. That algorithm has linear time and
space in the number of input pieces and handles bounded or unbounded
domains. Its Q-Q, Q-L, L-Q, L-L, and Q-L-Q cases are specified in the
stored primary PDF, printed pp.472–478; the Q-L-Q shortcut matters for
the linear bound. We use the bounded proper case guaranteed by (9).
This classical subroutine and its complexity are credited as prior work.

The output has O(|A|+1) pieces: original quadratic arcs and affine
bridges between contact points. Contact metadata retains the original
arc or point supporting each end of a bridge. Inverting the monotone
derivative of h_v, with its affine pieces represented as derivative
events, gives in another linear pass the concave PLQ function

    F_v(p)=min_(0<=t<=t_v)[f_v(t)+pt]
          =min_(0<=t<=t_v)[h_v(t)+pt], p>=0.           (12)

The equality is ordinary conjugacy: a function and its closed convex
envelope have the same affine support values. It can also be proved
directly by taking a convex combination of graph points representing
a point of h_v; a linear objective on the combination cannot beat the
smallest objective on its original points.

The minimum in (12) is attained for the original f_v. On an affine
bridge at price p equal to minus its slope, select either CONTACT
endpoint, not an arbitrary point in the bridge's interior. An interior
point need not be a graph contact. Retaining this endpoint rule gives an
actual endpoint assignment and actual inner scale at every queried p.

In fact the open pieces of F_v have rational polynomial coefficients.
On a strictly convex original arc A t²+B t+C the minimizing t equals
-(B+p)/(2A), giving

    F_v(p)=C-(B+p)²/(4A).                             (13)

On a domain endpoint t0 the branch is f_v(t0)+p t0. Domain endpoints
0,t_v are rational. A non-C1 interior switch of f_v cannot be a contact
with a supporting affine function: the necessary inequalities
f'_left<=s<=f'_right are inconsistent with (11). A C1 zero-envelope
switch is at a rational threshold. A linear original arc gives a
single derivative event, with endpoint branches on either side.
Consequently all open conjugate branches are of form (13) or an affine
polynomial with rational coefficients. Their price boundaries are
roots of rational equations of degree at most two.

## 5. Linear work per middle edge and exact recovery

For c=2Q_bd=0, (8) is just 1+min f_b+min f_d, a rational value.
Otherwise substitute p=cx in the precomputed F_d. Equation (8) becomes

    min_(0<=x<=X_b) [1+f_b(x)+F_d(cx)].                (14)

Merge the ordered O(|A_b|+1) pieces of f_b with the ordered
O(|D_d|+1) pieces of F_d under p=cx, clipping at [0,X_b]. Each merged
cell has a rational quadratic objective. Its minimum on the closed
cell is at an endpoint or, if its quadratic coefficient is positive,
at its rational stationary vertex when that vertex belongs to the cell.
Linear and constant cells need just endpoints. Compare all candidates
exactly, including isolated domain endpoints and concurrent events.
Continuity makes either adjacent polynomial valid at a tie.

There are O(|A_b|+|D_d|+1) merged cells and O(1) work per cell in the
algebraic model of Section 7. The supporting contact rule after (12)
recovers an actual minimizing y and its active endpoint. The envelope
of b supplies the first endpoint. If a zero line is active, use any
allowed endpoint with scale zero. Thus a negative value identifies a
legal repeated-role embedding and a negative algebraic scale vector.

Rational output does not require approximating that vector or proving
that these algebraic minimizers are rational. Freeze the four selected
indices and apply the accepted fixed-embedding fan separator: normalize
the five scales to the simplex and enumerate its 31 nonempty supports.
Each candidate solves one rational bordered stationary system of order
at most six, skipping singular systems using the minimal-support proof
in the accepted source. A negative scale vector is known to exist, so
that exact constant-size separator returns a rational negative one.
Equation (5) forces its g to remain positive on (1). Expanding it gives
a rational sparse violated row of (2). The constant-size repricing
cannot introduce an index outside the selected embedding.

For the closed-neighborhood case, preprocessing all f_v,F_v costs
O(n+|E| log(n+1)); their total description size is O(n+|E|). Scanning
both orientations of every middle edge costs

    O(sum_({b,d} in E)(Delta_b+Delta_d+2))
       = O(sum_v Delta_v²+|E|).                       (15)

Combined with preprocessing this is T(G). A second endpoint-set family
(for color-restricted roles) changes only a constant factor. One may stop
at the first negative middle pair; no row-normalized maximum violation
is claimed. If none is negative, (8) proves every enlarged-family row
nonnegative. Equations (5)–(9) include every possible scale boundary.

## 6. Distinct paths: a promise proof and a coloring proof

For Theorem 2 use closed neighborhoods and allow repetitions throughout
the kernel. Every resulting polynomial is box-nonnegative. If its four
role indices use at most three physical variables, its moment evaluation
is nonnegative on the promised exact triple hull. One- and two-variable
cases follow by restriction of a triple, or directly if n<3. Therefore
every negative row returned by the kernel uses four DISTINCT physical
vertices. Its three nontrivial edges belong to G; a self-neighbor choice
would have repeated a middle index. Rational fixed-embedding recovery
preserves the four chosen indices and cannot circumvent this conclusion.
Conversely every distinct path was already present in the enlarged
family. This proves Theorem 2. If n<4, no violation is possible on the
promised baseline.

The triple promise can be removed by distinguishing colors. Label
vertices by distinct binary strings of length L=ceil(log2(max(2,n))).
Any four distinct labels are separated by at most THREE bit positions:
start with no positions; while two labels are still in the same class,
choose a bit on which they differ. Each choice increases the number of
classes, so after at most three choices all four are distinct.

Enumerate every subset S of at most three positions and color each
vertex by its S-bit pattern. There are O(log³(n+1)) such colorings and
at most eight colors. For each coloring enumerate the constant number
of ordered four-DISTINCT color choices (ca,cb,cd,ce). Restrict middle
vertices b,d to colors cb,cd and endpoint sets to

    A_b=N_G(b) intersect color ca,
    D_d=N_G(d) intersect color ce.                    (16)

Skip a middle edge if either allowed set is empty. Apply the same
kernel, with separate preprocessing for its two endpoint roles. Its
nonempty sets, zero-line records, compact bounds and conjugates work
without self endpoints. Distinct colors force four distinct physical
indices even on queries without any triple laws. Conversely every
ordered distinct path is present in one enumerated coloring and its
ordered role-color choice. Scales may be zero; retaining an arbitrary
LEGAL endpoint for the zero line keeps the physical embedding valid.
All-zero-square endpoint sets cause no division or false embedding.

Run colorings and role-color choices sequentially, reusing working
storage. Each pass has endpoint and middle lists no larger than G's,
so (15) still bounds it. Isolated vertices can be ignored after the
initial graph scan. The fixed number of ordered color choices, at most
8*7*6*5, is included in the constant. This proves (4), its memory bound,
and Theorem 1. The elementary bit construction is a standard
distinguishing-color idea, not claimed as a new combinatorial principle.

## 7. Exact arithmetic and bit scope

The operation bounds count arithmetic on rational records, exact
comparisons, and extraction/comparison of roots of rational polynomials
whose degrees have a universal constant bound. They do not assume a
general oracle comparing sums of arbitrarily many square roots.

Line slopes and intercepts in (6) have one normalizing square root.
Their comparisons use signs followed by rational squared comparisons.
The intersection of two unequal slopes lies in
Q(sqrt(Q_ii Q_jj)): multiply numerator and denominator of their line
intersection by sqrt(Q_jj) and rationalize. Degenerate rational-square
cases are handled directly. Thus each ORIGINAL knot has a quadratic
algebraic record formed from two input endpoint lines. The arc
coefficients (10) are rational and contain no radicals.

For convex-envelope work, retain ORIGINAL primitive arc/point labels
on every supporting bridge. A common tangent between two rational
quadratic arcs solves a rational quadratic equation in its slope:
equate their conjugate quadratics

    C1-(B1-s)²/(4A1)=C2-(B2-s)²/(4A2).

A tangent from a quadratic to an original point solves a quadratic
equation over that point's at-most-quadratic field. A bridge between
two original points uses only those two fields. Linear degeneracies
reduce these degrees. The same descriptions cover temporary endpoint
contacts in the prefix hull algorithm. When a bridge is replaced,
recompute it from its surviving ORIGINAL supports; do not recursively
substitute the coefficients of a generated bridge into another radical.
The Q-L-Q deletion in the cited algorithm exactly removes a bypassed
bridge before computing the new Q-Q bridge. Unchanged bridges keep
their existing records. Therefore every contact/bridge record depends
on at most two original primitives, and has degree bounded independently
of n and of the number of stack operations. Stack push/pop counts remain
those of the established linear algorithm.

For the final envelope, the downward-kink exclusion in Section 4
removes algebraic interior point contacts; its conjugate's open
polynomials have rational coefficients, and price breaks solve degree
at most two equations. Hence every merged-cell endpoint and every
quadratic evaluation in (14) has bounded algebraic degree. At ties,
contact/endpoint metadata choose a genuine original minimizer.

For rational input length B, all primitive coefficients and original
knots use a fixed number of rational operations on input entries.
Every later record is recomputed from at most two original primitives,
or from a constant number of rational arc coefficients. Its defining
degree is bounded and its coefficient bit lengths are polynomial in B.
Exact fixed-degree real-root selection and comparison, for example by
signed polynomial-remainder sequences with isolating records, have
polynomial bit work in these coefficient lengths. There are polynomially
many operations by (3)–(4), so total bit work is polynomial. The 31-face
rational recovery uses bounded-dimensional rational linear algebra and
also has polynomial bit work and polynomial output length.

We deliberately do not claim a fixed O(T(G)) count of elementary
rational operations for a particular implementation of every root
comparison, or O(T(G)) bit time. The algebraic-operation theorem plus
the polynomial bit guarantee is the supported bound. A word here stores
a rational number or a constant-size algebraic record; bit memory is
polynomial, not asserted linear in the input bit length.

## 8. Prior work, verification, and limits

The fan form, its validity, and the exact 31-face fixed-embedding
separator are established in the accepted path package. Its source
explicitly leaves path selection separate. The accepted U=128 and new
modest-coefficient U=3 examples show strength against all exact triples;
the present theorem changes the pricing cost, not cut strength.

Gardiner–Lucet supplies the continuous univariate PLQ convex-envelope
algorithm and its linear complexity, including the required Q-L-Q
shortcut. The local near-linear book separator already uses independent
role elimination, radical line envelopes and rational fixed-embedding
recovery for a different copositive form. It does not have the coupled
two-middle-variable minimization (8), the conjugate reuse per middle
vertex, or the degree-squared path-graph accounting (15). Those earlier
ingredients retain attribution. No equivalent all-path theorem was
identified in the inspected local passages, which does not establish
external publication priority.

The targeted checker verifies the fan evaluation and g=0 identity,
endpoint elimination against independent exact assignment enumeration,
rational compact-bound formulas and zero-tail Gram identities, a true
moment fixture with a strict downward envelope switch and a quadratic
bitangent-price equation, exact recovery of a violated rational path row
at the frozen U=3 strong-baseline point, zero-square boundaries, and the
three-bit distinguishing construction on finite label sets. These
checks guard the formulas and delicate boundaries; they do not prove
the quantified complexity or replace the cited convex-envelope theorem.

Actual commands, checks, source hashes, and review handoff are recorded
beside this note. Writes are confined to this directory. No network,
installation, CI inspection, project-wide verification, solver integration,
or commits were performed. Every new theorem here remains provisional
until TWO OTHER reviewers pass the whole report.
