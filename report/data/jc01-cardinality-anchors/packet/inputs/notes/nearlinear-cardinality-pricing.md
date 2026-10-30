# Exact near-linear pricing of the fixed-size-filler anchor family

Research author, 26 October 2026. **PROVISIONAL AUTHOR RESULT.** This is a
new authored consequence, not an independent review. Two OTHER whole-claim
reviewers must pass the frozen package before acceptance. No parallel new
author or audit was consulted. All source files were read-only.

The parent's hypothesis is correct for the two anchors specified below.
The algorithm uses `O(n log n)` exact rational operations and comparisons,
`O(n)` rational-word storage, and one final `O(K)` row extraction. It does
not isolate parameter roots or enumerate all pairs of input lines. The
constant in the linear candidate sweep is substantial. This changes the
pricing cost of an existing family; it supplies no stronger inequality.

## 1. Domain, family and precise theorem

Let `n>=3`, `2<=K<=n-1`, and `r=K-2`. The source is

    P_K={z in [0,1]^n: sum_l z_l<=K},
    G_h={(s,z,y,t): 0<=s<=1, z in P_K, y_l=s*z_l, t>=h(s)}.

Retain exactly `(m,q,v,t)`, with `m=E S`, `q=E Z`, `v=E(SZ)` and
`t=E h(S)+xi`, `xi>=0`. The capacity holds pointwise, not merely in
expectation. The theorem applies to `h(s)=s^2` and `h(s)=1/(1+s)` on
`[0,1]`. Neither anchor is affine, and no arbitrary weighted-cover
assumption is added. The query `(m,q,v)` may be any rational vector,
including signed or infeasible values. A rational query `t` is needed
only to test whether the returned bound is violated.

For ordered distinct indices `i,j,k`, a set `F` of exactly `r` other
indices, and `rho in [0,1]`, define

    h0=h(0), p0=h'(0), p1=h'(1), p=h'(rho),
    c=h(rho)-rho*p, alpha=h(1)-p1, beta=c-alpha,
    R_i=(h0-alpha)*q_i+(p0-p1)*v_i, H_k=q_k-v_k,
    L_F=r-sum_{l in F}q_l,
    A=-1+m+q_j+H_k,
    D=R_i+alpha*(2-m-q_j-H_k)+p1*(m-v_j),
    A'=A-L_F, D'=D+alpha*L_F.

The SAME fixed-size-filler family as the parent's frozen note is

    t >= f_{i,j,k,F}(rho)
       :=D+A*c+v_j*p-beta*L_F
        =D'+A'*c+v_j*p.                                  (1)

The source note is
`../general-cardinality-anchor/note.md`, SHA-256
`00b1b2d75294050925efcea9e19ef6cd95efbc6bacdd39c53a2e755e16519924`.
All roles, fillers and `rho` are constants when a row is issued.

**Theorem.** Every row (1) is valid on the ordinary, closed epigraph
hull of `G_h`. Binary and continuous uniform-matroid leaves give the
same hull in the stated retained coordinates. For either stated anchor,
the maximum of the right side over all legal roles, fillers and
`rho in [0,1]` is attained and can be computed in `O(n log n)` rational
arithmetic operations and comparisons and `O(n)` rational words. The
algorithm returns a maximizing rational `rho`, legal roles and `F`, and
the exact sparse row. Recovering the winning fillers and row costs `O(K)`
and is done once. For total rational input length `L`, including `n,K`,
all work has polynomial bit complexity. This is not an `O(n log n)`
bit-time claim. There is no generic C1 near-linear claim without an
additional parameter-event comparison mechanism.

## 2. Validity, binary leaves and closure

The following argument also identifies precisely which prior family is
being priced. Write the supporting lines as

    L0(s)=h0+p0*s, Lrho(s)=c+p*s, L1(s)=alpha+p1*s.

Convexity gives `p<=p1`, `beta>=0`, and
`e:=c+p-h(1)<=0`, the last inequality by evaluating the support at `1`.
At a binary source point, the unpenalized core `D+A*c+v_j*p` has this
complete table after substituting `m=s,q=z,v=sz`:

| `(z_i,z_j,z_k)` | Core |
| --- | --- |
| 000 | `L1(s)-beta*(1-s)` |
| 001 | `L1(s)` |
| 010 | `L1(s)+e*s` |
| 011 | `Lrho(s)` |
| 100 | `L0(s)-beta*(1-s)` |
| 101 | `L0(s)` |
| 110 | `L0(s)+e*s` |
| 111 | `L0(s)+Lrho(s)-L1(s)` |

The first seven entries are at most `h(s)`. For the last,

    core-h(s) <= Lrho(s)-L1(s)=beta+(p-p1)*s<=beta.

If the triple is on, it and `F` contain `K+1` distinct indices. For
`K>=3`, the capacity forces an inactive filler, so `L_F>=1` and the
penalty in (1) removes this defect. For `K=2`, `F` is empty and the
all-on triple is infeasible. In all other patterns `L_F>=0` on binary
points and the subtracted penalty preserves validity. This argument uses
failure counts only for binary `z`.

Every vertex of `P_K` is binary: with a slack total, any fractional
coordinate admits a small two-sided perturbation; with a tight total,
two fractional coordinates admit opposite perturbations, while exactly
one fractional coordinate contradicts the integer total `K`. Binary
points are vertices by their coordinate bounds. The bounded polytope is
the convex hull of its vertices. At FIXED `s`, decompose any continuous
`z` into binary vertices. This preserves `s,z,sz,h(s)`, so the binary
and continuous sources have the same retained hull and (1) extends by
linearity. Added constraints before taking a hull can change this fact.

The graph with `t=h(s)` is compact. Its finite-dimensional convex hull
is compact, and adding the nonnegative `t` ray gives a closed set: along
any convergent sequence, take a convergent subsequence of the compact
summands and subtract to get a limit on the closed ray. This sum is
exactly the ordinary epigraph hull. Thus ordinary and closed hulls agree;
the probability notation adds no closure or joint-law restriction.

## 3. The three boundary indices determine every best filler

Sort all indices by decreasing `q_l`, then increasing index. Let `B`
be the first `K+1` indices, `C` its LAST THREE indices in this order,
`Aset=B\C` (size `r`), and `O=N\B`. Here `Aset` is an index set,
distinct from the scalar `A` in (1). Ties use this order throughout.

For any roles let `t_out` be their number in `O`. Because `beta>=0`,
the first `r` eligible indices in the global order give a best filler
set, even for signed `q` and at `beta=0`. There are

    |B\{i,j,k}|=K+1-(3-t_out)=r+t_out

eligible indices in `B`, enough to take all fillers there. Remove the
last `t_out` eligible indices from this set to obtain its first `r`.
At most `3-t_out` boundary indices are roles, so at least `t_out`
boundary indices remain. Every index of `Aset` precedes every index
of `C`. Consequently all removed indices are in `C`, and explicitly

    M = the last t_out entries of C not occupied by a role,
    F = B \ ({i,j,k} union M).                            (2)

In particular `M` depends only on which EXACT boundary indices occupy
roles and the count `t_out`, never on the selected `Aset/O` indices.
The tie rule makes (2) the exact first-eligible filler set, not merely
one with the same sum. The argument covers `K=2`, when `Aset` is empty,
and `K=n-1`, when `O` is empty.

There are at most `5^3=125` category cases: each role is in `Aset`, in
`O`, or equals one of three distinct named boundary indices. Discard
repeated boundary roles and cases requesting more indices from a group
than it contains. Each remaining case has a fixed `M` of size at most
three. All later choices are within these disjoint categories, so they
cannot change `M`.

## 4. Score decomposition and distinct-role replacement

Put `delta=p1-p` and for `rho<1` put `tau=beta/delta`. Both anchors
have `beta>0,delta>0` for `rho<1`; both vanish at `rho=1`. For a fixed
case, substitute (2) into (1). Direct collection gives

    base=alpha*(2-m)+p1*m+(m-1)*c
         +beta*(sum_B q-r-sum_M q),

    role i: R_i-beta*q_i if i in B; R_i otherwise,
    role j: -delta*v_j if j in B;
            delta*(tau*q_j-v_j) otherwise,
    role k: -beta*v_k if k in B; beta*(q_k-v_k) otherwise.

The right side is `base` plus these three scores. Boundary scores use
their exact indices. Thus the only moving top-three lists required are

    i in Aset: lines R_l-beta*q_l, parameter beta;
    j in O:    lines tau*q_l-v_l, parameter tau.          (3)

The four fixed lists are top three by `R` on `O`, by `-v` on `Aset`
for each of `j,k`, and by `H=q-v` on `O` for `k`. A list stores distinct
indices, ordered by decreasing score and then increasing index. Lists
shorter than three are retained in full. Nonnegative multipliers
`delta,beta` justify using the normalized scores for `j,k`.

**Replacement lemma.** Fix a case and a parameter. For each nonboundary
role, a top-three list for its category's scalar score suffices to
contain some maximizing distinct-role assignment. To prove this, start
with a maximizing legal assignment. Replace role `i` by an available
index in its list with score at least its current score. If its group
has at least three indices, at most two list indices are occupied by
the other roles, so an available one exists; if the old index is outside
the list, every list score is at least its score. If its group has fewer
than three indices, its old index is itself in the list. Leave a boundary
role fixed. Repeat for `j`, then `k`, excluding the current other two
roles each time. Later replacements preserve the earlier roles' list
membership and distinctness. Every replacement remains in its category,
so `M` and `base` remain fixed. The value cannot decrease; from a maximum
it stays maximal. At most `3^3=27` assignments per case must therefore
be inspected. Ties never require choosing a specified maximizing index.

The same lemma holds for a ONE-SIDED LIMIT of the lists at an event:
the finitely many selected scores remain at least all unselected scores
by continuity. This statement concerns score values, not the exact index
tie order at the isolated event. At `rho=1`, use limiting normalized
scores and nonnegative, possibly zero, multipliers. This observation is
used explicitly in Section 7.

## 5. Elementary top-three diagram theorem and deterministic construction

Consider `a_l*x+b_l`, one rational affine function for each distinct
index, on a nondegenerate closed rational interval `[u,w]`. A diagram
is a sequence of open-interval pieces with rational endpoints and their
ordered top `min(3,d)` indices, where `d` is the number of lines. Adjacent
identical ordered lists are coalesced. At an internal endpoint either
adjacent list has the limiting top-three VALUES there; an isolated index
tie order is not encoded. Empty input gives one piece with an empty list.

**Linear complexity, including degeneracies.** Let `P` be the finite set
of distinct geometric intersection points of NONPARALLEL input functions
at which at most TWO input indices have a STRICTLY larger value. Count
points rather than intersecting pairs: a concurrent crossing is one point.
Fix any two nonparallel indexed lines meeting at each point of `P`.
Independently retain each input index with probability `1/2`. For any
fixed point, with probability at least `1/16`, its chosen two lines
survive and all its at most two strictly higher lines are omitted. Then
this point is a genuine upper-envelope vertex of the sample. Indeed all
strictly lower functions remain lower in a sufficiently small neighborhood;
the surviving tied functions include two different slopes. The envelope
has left slope equal to their minimum surviving tied slope and right
slope equal to their maximum, so it has a corner there. Extra surviving
ties and identical copies do not destroy the corner.

The upper envelope of any `d` lines has at most `d-1` genuine finite
vertices when `d>0`. One elementary proof is that it is convex, and its
slope strictly increases at each corner; its successive slopes are
distinct input slopes. Between corners the maximum is affine. Equivalently
the set where any line is maximal is an interval, since it is an
intersection of half-lines. Identical copies and parallel losers add
no corner. The empty envelope has zero vertices. Linearity of expectation
therefore gives

    |P|/16 <= E[number of sample envelope vertices] <= d,
    |P| <= 16d.                                         (4)

This is a deterministic bound, using probability only in its proof.
If a top-three ordered list changes at an interior coordinate `x`, some
two nonparallel lines tied at `x` change their order or membership at a
visible rank. At least one is in the top three arbitrarily close to
`x`, so their common height has at most two strictly higher indices at
`x`. Identical functions have a fixed index order and cannot cause a
change by themselves. Thus every genuine diagram breakpoint is the
abscissa of a point in `P`. There are at most `16d+1` pieces. Repeated
slopes, any number of concurrent lines, and identical indexed copies
are all included in this argument. No general-position perturbation or
random construction is assumed.

**Merge algorithm.** Divide the indexed lines into two nearly equal
halves; recursively build their coalesced diagrams. Walk the two lists
of rational endpoints simultaneously. On each open interval of their
union partition, take the union of the two child top-three lists, hence
at most six indices. A line omitted from its child's top three has at
least three lines of that child ahead of it, so cannot enter the parent's
top three away from crossings. Compute the at most 15 intersections of
NONPARALLEL candidate pairs, retain those strictly inside this interval,
deduplicate their rational abscissae, and sort this constant-size set
together with the endpoints. On each resulting subinterval, evaluate at
its rational midpoint, select the ordered top three among the at most
six candidates, and append it. Coalesce immediately if it equals the
preceding ordered list. No zero-length subinterval is emitted. An event
at a child endpoint is handled by the lists on the two adjacent intervals;
no transposition order at a concurrent event is used.

This produces the true diagram on every open regular interval. The
limiting-value convention at boundaries follows by continuity. Every
output boundary is a rational original-line intersection or a domain
endpoint. Equal functions are handled with their indexed tie order;
there is no need to collapse multiplicities, although keeping the three
smallest indices of an identical function would also suffice.

Each child has `O(d)` pieces by (4); their union partition has `O(d)`
intervals. Each takes constant rational work and space besides its output.
After coalescing, the output is again `O(d)` by (4). Thus

    T(d)<=T(floor(d/2))+T(ceil(d/2))+O(d)=O(d log(d+1)).

Keeping irrelevant inherited boundaries would not justify this recurrence;
coalescing is part of the algorithm. At any recursion node the two child
diagrams and the accumulating parent diagram occupy `O(d)` words.
Across the active recursion stack these sizes form a geometric sum,
giving `O(d)` peak storage. This is a fully deterministic construction.
All-pairs generation over the original `d` lines is absent.

## 6. Merging the two parameter paths without roots

The two parameter diagrams in (3) are built only on these intervals:

| Anchor | `beta(rho)` | `delta(rho)` | `tau(rho)` | Diagram domains |
| --- | --- | --- | --- | --- |
| Square | `1-rho^2` | `2(1-rho)` | `(1+rho)/2` | `beta:[0,1]`, `tau:[1/2,1]` |
| Reciprocal | `(1-rho)(1+3rho)/(4(1+rho)^2)` | `(1-rho)(3+rho)/(4(1+rho)^2)` | `(1+3rho)/(3+rho)` | `beta:[0,1/4]`, `tau:[1/3,1]` |

At `rho=1` the displayed `tau` is the continuous extension of the ratio.
As `rho` increases from `0` to `1`, `beta` strictly decreases and `tau`
strictly increases. A zero derivative of `beta` at `0` causes no plateau.
Solve only the tau relation:

    rho=2*theta-1                         (square),
    rho=(3*theta-1)/(3-theta)              (reciprocal).

Substitution gives a rational beta value at a rational tau event:

    Bfun(theta)=4*theta*(1-theta)                    (square),
    Bfun(theta)=2*theta*(1-theta)/(1+theta)^2         (reciprocal).

These are strictly decreasing on the interiors of the respective tau
domains. Their derivatives are `4-8theta` and
`(2-6theta)/(1+theta)^3`, respectively. All denominators are positive.

Initialize the beta diagram at its LAST piece and the tau diagram at its
FIRST piece. Emit the current pair of lists. Let `b` be the beta piece's
lower endpoint if a previous beta piece exists, and `theta` the tau
piece's upper endpoint if a next tau piece exists. If only one event
exists, advance that stream. Otherwise compare `b` with `Bfun(theta)`:

* `b>Bfun(theta)`: the beta event occurs first; advance beta backward.
* `b<Bfun(theta)`: the tau event occurs first; advance tau forward.
* Equality: advance both, and emit no intervening empty cell.

Repeat until both streams are exhausted. Each event comparison has fixed
rational depth. No inverse beta parameter, square root, root enclosure,
or algebraic endpoint evaluation is represented. For example a square
beta event `b=1/2` has irrational inverse `rho`, but its order relative
to any rational tau event is decided by this same rational comparison.

If the two diagrams have `s_beta,s_tau` pieces, there are at most
`s_beta+s_tau-1` emitted cells, fewer for simultaneous events. Since
their input groups have sizes `r` and `n-K-1`, their sum is `n-3`,
(4) gives at most `16(n-3)+1` merged cells (a deliberately loose bound).
Empty groups contribute one empty-list piece and remain covered. A cell
is an open interval of `rho` with constant lists, but the algorithm need
not calculate its endpoints or sample it.

## 7. Whole-interval row optimization proves completeness at every event

For every emitted pair of lists, every category case, and every distinct
role assignment in their shortlists, compute the scalar loss implicitly:

    L_F=r-sum_B q+sum_{roles in B}q_l+sum_M q_l.          (5)

This uses one precomputed sum and at most six query entries. Do not
materialize `F`. Construct `A',b=v_j,D'` and maximize
`D'+A'*c(rho)+b*p(rho)` on the ENTIRE `[0,1]`, regardless of its cell.

Here is the complete parameter rule for both anchors. Their second
derivatives are `2` and `2/(1+rho)^3`, so

    f'(rho)=(b-A'*rho)*h''(rho).

If `A'>0`, the derivative changes from positive to negative at `b/A'`;
a maximum is at `clip(b/A',0,1)`, including the monotone cases. If
`A'<0`, its sign can change only from negative to positive, so a maximum
is at an endpoint. If `A'=0`, it has constant sign, or the objective is
constant; endpoints suffice. The rule covers all signed `b,D'` without
moment feasibility. Evaluate both endpoints in every branch and the
clipped ratio when `A'>0`, choosing the largest value. Each candidate
and value is rational, requiring only constant work.

**Why optimizing outside a cell is exact.** There are finitely many
legal role/filler assignments, each with a continuous parameter function
on a compact interval. A global maximum `V` is therefore attained at some
`rho*`. At this parameter, replace its fillers by (2), which cannot
decrease value. Choose an adjacent open merged cell: either side at an
interior event, the right side at `0`, or the left side at `1`. Its lists
have limiting top-three values at `rho*`, even at simultaneous or
concurrent events. Apply the replacement lemma at `rho*` to obtain a
distinct maximizing assignment in that cell's case lists. The case's
`M` is unchanged. This exact fixed assignment is enumerated for the cell.
Its unrestricted parameter maximum is at least `V`; since it is a legal
member of the global family it is at most `V`. Equality follows.

Conversely every evaluated assignment and its selected parameter belong
to (1), even if its fillers cease to be pointwise best outside its cell.
Thus no candidate value can exceed `V`. This proves exactness without
testing an algebraic event parameter or pretending sampled regular
parameters settle ties. At `rho=1`, `beta=delta=0` and all `j` scores
vanish, but the limiting lists still supply a maximizing assignment by
the same argument. All-zero data, repeated `q`, parallel or identical
score lines, short lists, `K=2` and `K=n-1` require no exception.

## 8. Implementable procedure, output and accounting

The standalone standard-library rational prototype is `algorithm.py`.
Its public `price(kind,m,q,v,K,counts=None)` returns the maximum right
side, `(roles,fillers,rho)`, and a sparse affine row. Inputs are exact
`Fraction` values or integers; floating-point inputs are outside the
encoding contract. The procedure is:

1. Sort by `(-q_l,l)`, form `B,Aset,C,O`, sum `q` on `B`, compute `R,H`.
   Scan the four fixed top-three lists, inserting into lists of size at
   most four. Enumerate the constant category cases and their `M` once.
2. Build the beta and tau diagrams with the coalescing divide-and-conquer
   merge of Section 5. Sweep their cells with Section 6.
3. Within each cell enumerate cases and at most 27 role triples each,
   rejecting repeated indices. Compute (5), optimize the FULL parameter
   interval, and maintain the best value and a constant-size descriptor
   `(i,j,k,M,rho)` (the prototype also keeps the scalar loss).
4. Once, scan `B` and omit the three roles and at most three members of
   `M` to construct the winning `F`. Emit these exact coefficients:

       constant: 2*alpha-c-r*beta
       m:        p1-alpha+c
       q_i:      h0-alpha        v_i: p0-p1
       q_j:      beta            v_j: p-p1
       q_k:      beta            v_k: -beta
       q_l, l in F: beta         v_l, l in F: 0.

The row uses at most `K+1` indicator coefficients and three product
coefficients; some can be zero. It is a member of the same affine
family, with coefficient one on `t`, so maximizing its right side also
maximizes violation at a fixed query `t`. No normalized efficacy claim
is made. A final `O(K)` output scan is necessary if the sparse row is
explicitly returned; scanning a fixed-size exclusion list costs constant
work per index. No `nK` dynamic program or `O(K)` scan occurs per candidate.

Sorting and the two diagrams cost `O(n log n)` rational operations and
comparisons. The fixed-list scans cost `O(n)`. The cell count is `O(n)`;
at most `125*27=3375` row optimizations occur per cell, each constant
work. Cases using boundary roles often have fewer candidates, and
distinctness removes more, but the conservative constant is intentionally
not suppressed as a practical promise. Repeated candidates across cells
may be recomputed; no large set of all assignments is stored. The two
diagrams, sorting data, scores, recursion storage, and output occupy
`O(n)` rational words in total.

The operation model counts exact rational addition, subtraction,
multiplication, division by a checked nonzero rational, and comparison as
unit operations. It also counts each ordinary array/list/index operation
on `O(log n)`-bit indices as unit work. Sorting uses comparisons; selecting
among at most six entries is constant work. No geometry library, parameter
root oracle, real-number encoding oracle, or amortized all-pairs event
generator is included in that count. The following bit accounting replaces
these unit costs by standard finite integer arithmetic.

**Bits.** Let `L` be the sum of binary lengths of all rational numerators
and positive denominators and the encodings of `n,K`. The sum on `B`
may have a denominator containing factors from ALL its entries. A product
of input denominators is a common denominator with at most their SUM of
bit lengths. Numerators add at most the input magnitude bounds and
`O(log n)` extra bits. Thus its length is polynomial in total `L`, not
bounded by one coordinate's bit length. Every diagram intersection is
a bounded-depth rational expression in two original lines; surviving
breakpoints are never recursively interpolated roots. Rational midpoints
used inside merges have bounded depth in such intersections. Parameter
event comparisons have fixed rational depth. Each loss, optimized
parameter, value and output coefficient has bounded-depth dependence on
the global sum and constantly many input entries. Reduced exact rational
arithmetic therefore keeps polynomial bit length throughout. Standard
integer arithmetic and gcd reduction on these operands give polynomial
total bit work. Memory in BITS is `O(n*poly(L))`, not merely `O(n)` bits.
No claim about conditioning or floating-point implementation follows.

## 9. Exact comparisons and limits of the consequence

The exhaustive baseline has

    n(n-1)(n-2) * binomial(n-3,K-2)

role/filler families, each with the same constant-cost exact parameter
rule for these anchors. The parent's Section 4--5 algorithm has at most
`2n(n-1)` parameter optimizations after `O(n log n)` preprocessing, using
two `k` representatives for each ordered pair `(i,j)`. It runs in
`O(n^2+n log n)` and `O(n)` storage for variable `K` with one final
output scan. The new result improves this upper bound to `O(n log n)`
rational work for the two specified anchors. It does not supersede the
parent's generic C1/oracle result: this proof needs the two monotone
parameter charts and their rational event comparison. Generic C1 beta
and tau paths are not asserted to have this property.

For `K=2`, the older shared core in
`../three-role-packing-transfer/note.md`, Section 3, already has an `O(n)`
pricing algorithm using two fixed top-three lists and a scan of the third
role. Its cap-two core is the same family with empty fillers. Sorting
here gives a weaker upper bound at that boundary. No new cap-two
asymptotic consequence is claimed. The older
`research-20261008-discopt/rank-one/cardinality-extension.md` concerns a
different parametric cardinality oracle. Its operation-count and
simultaneous-event cautions do not supply the present top-three diagram
argument; that algorithm explicitly disclaims a near-linear kinetic bound.

The SAME row family means the same prior strength comparisons, fixed-role
SOCs, and lifting penalties. We claim no new baseline gap or cone
formulation. For example, the parent's attained padded fiber has maximum
`7/16` for the square and `29/40` for the reciprocal; its stronger separate
aggregate and square rank-one comparator certificates are proved there.
Our checker rechecks those two FAMILY VALUES for several `K`; it does
not independently reprove the baseline certificates or treat them as
new results. Any previously valid baseline relaxation remains a baseline
of exactly the same strength after this algorithmic change.

A stronger, expensive benchmark is the exact all-subset disjunctive
epigraph hull. For each `T subset N`, `|T|<=K`, introduce `lambda_T>=0`
and `0<=x_T<=lambda_T`, with

    sum_T lambda_T=1, sum_T x_T=m,
    q_l=sum_{T contains l}lambda_T,
    v_l=sum_{T contains l}x_T,
    t>=sum_T lambda_T*h(x_T/lambda_T).                 (6)

The closed-perspective value at `(lambda_T,x_T)=(0,0)` is zero (there
are no other feasible points with zero lambda). Group any finite source
law by its binary subset `T` and apply conditional Jensen to get (6).
Conversely each positive group realizes the deterministic scalar
`x_T/lambda_T` on subset `T`; epigraph slack supplies any excess `t`.
Thus (6) is exact, including the zero-mass convention, and dominates
our cuts. There are exponentially many subsets in general. Pricing
one restricted affine family is not pricing every normal of this hull.

Classical ingredients are uniform-matroid integrality, supporting lines,
finite top-rank diagrams, the elementary sampling bound, and deterministic
divide-and-conquer merging. This note proves the needed statements rather
than relying on an uninspected computational-geometry library. The useful
new local consequence is their combination with the three-boundary filler
identity and full-interval candidate optimization, avoiding both quadratic
role enumeration and parameter root isolation for this precise family.
External priority is unresolved; repository-only work cannot clear it.
Actual speed, crossover dimensions, numerical reliability, and solver
utility remain unknown. No new general lifting principle, weighted-capacity
oracle, full-hull characterization, or additional model prevalence claim
is made.

## 10. Targeted evidence and frozen handoff

`check.py` is a separate author diagnostic using exact standard-library
rational arithmetic. Exhaustive pair intersections occur only in its
diagram oracle, and exhaustive role/filler enumeration occurs only in its
small-instance baseline. Neither occurs in `algorithm.py`. It checks
regular diagram intervals against all-line ordering, both one-sided
event lists after every set of up to two exclusions, all-zero and
concurrent/parallel/identical lines, an irrational inverse-beta event,
simultaneous stream events, the precise filler ordering, and exact output
rows. All-role/filler/parameter maxima are compared with both the new
algorithm and an independently implemented earlier quadratic selector.
The tests include signed infeasible queries, distinct prime denominators,
all capacity boundaries, parameter endpoints, interior optimizers, and all
signs of the winning `A'`.

Deterministic merge-work counters on growing nontrivial diagrams check the
claimed construction rather than a production all-pairs workaround.
Pricing counters on moderate examples expose constants: asymptotic
improvement need not reduce the number of row optimizations at small `n`.
They are not benchmarks or proofs of universal complexity. The actual
commands and results are in `commands.md` and `checks.txt`; `sources.json`
records the bounded repository reads, and `SHA256SUMS` freezes this package.
Author checks are not either required independent whole-claim review.
