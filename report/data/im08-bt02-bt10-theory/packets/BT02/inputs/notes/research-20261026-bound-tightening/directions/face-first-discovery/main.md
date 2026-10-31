# Face-first discovery from a large projection reservoir

Status: FD0--FD4 and their supporting claims/examples have completed two
independent mathematical reviews, with agreed numerical-summary, tie and
cost clarifications applied. See `../../reviews/ACCEPTED.md` for coverage.
Only local sources were used. Practical impact and publication novelty are
unestablished; no solver implementation or runtime benefit is claimed.

The practical target is a large reservoir of projections from already solved
LPs. Whole-pool peeling can repeatedly test points that do not determine any
box face. To find the greatest certifiable box, it is enough to test current
face candidates and delete a candidate only after exact infeasibility. This
reduces the general oracle-call bound from quadratic in reservoir size to
the product of dimension and reservoir size. A final scan recovers the same
greatest repairable subpool as whole-pool peeling.

## 1. Antecedents and the proposed increment

The complete self-consistent reservoir problem and greatest-subpool principle
are already concurrent candidates in `../witness-discovery/RESULTS.md`, R1.
Its R4 charges `O(k^2 H)` work for whole-pool discovery using linear-work
repair. `../forest-cutoff/RESULTS.md`, FC3, gives another exact repair oracle
and FC4 addresses all cutoffs. They have their own project review records,
not publication-priority clearance; the proof below is self-contained and
does not rely on their review verdicts.

The final `paper-adaptive-obbt/sections/certificates.tex`, `thm:protected`,
`prop:round-check`, and `sec:cert-cost`, already uses one lifted witness per
box face and separates discovery from verification. The earlier
`research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R4a/R4b,
and `theory/certificates.py`, `discover_protected_box`, are antecedents for
testing proposed hulls and recognizing face coverage. Local Gleixner 2017
Section 3.2 already uses primal filtering. Greatest-fixed-point and monotone
deletion arguments are classical. No claim is made for those principles.

The proposed increment is a face-first deletion algorithm that provably
recovers the exact greatest **box** with at most `2nk` exact repair calls,
rather than repeatedly scanning all `k` points. An optional all-V scan
recovers the full greatest subpool with at most k additional calls.
Local absence of this exact contract does not
establish publication novelty. Its value is limited when `k=O(n)` or
when an existing full-pool method succeeds after one scan.

## 2. Model and exact oracle

Let `n>=1`, and let V be `k>=1` distinct rational projections in a finite
current box C. Deduplicate coincident projections first: product values are
repaired freely, so duplicate original projections add no information here.
Keep a fixed cutoff U and fixed side rows. For every contained box P let
`R_U(P)` be the rebuilt lifted relaxation, with

```
P subset Q  implies  R_U(P) subset R_U(Q).                 (FD1)
```

The same variables, row scope and meanings are used in (FD1). Define

```
F(P,x)={w:(x,w) in R_U(P)}  for x in P.
```

An exact oracle either returns a checked member of F(P,x), or certifies that
F(P,x) is empty. A failed repair heuristic cannot support deletion. Structured
compatible-sign or forest repair are possible implementations; the result
only needs this oracle contract and (FD1). If a fixed row already excludes x,
the oracle must report failure. There is no assumption that every projection
in V currently has a feasible lift.

For nonempty S subset V, `hull(S)` is its coordinatewise box hull. Call S
self-consistent if F(hull(S),x) is nonempty for every x in S. The empty set
is allowed as a trivial subpool, but gives no nonempty protected box.

**Supporting lemma FD0.** There is a greatest self-consistent subpool S*.
Indeed the union of any finite collection of self-consistent subpools is
self-consistent: every constituent witness is feasible on the larger union
hull by (FD1). Thus the union of all such subpools is itself the greatest
one. If none is nonempty, S* is empty.

This is the old greatest-subpool fact, recalled and proved for completeness.

## 3. FD1: exact greatest-box discovery

The algorithm keeps an active set T, initialized as V. No oracle success is
reused across a change in its box unless it is revalidated.

```
while T is nonempty:
    P = hull(T)
    choose one active attainer of each lower and upper face of P
    W = the distinct chosen points                       # |W|<=2n
    test the points of W on this same P, in any order
    if a test certifies F(P,x) empty:
        delete x from T
        restart the loop                               # discard old successes
    otherwise return (P,W,their checked lifted witnesses,T)
return EMPTY
```

Coincident lower and upper faces, ties, and duplicate choices use any
attainer; remove repeated point IDs from W. Returning T does not certify
that all of T is feasible. Only W and its witnesses are certified at this
stage.

**Theorem FD1.** The algorithm terminates after at most k deletions and at
most `2nk` exact repair calls. It returns EMPTY exactly when S* is empty.
Otherwise its output box is exactly

```
P = hull(S*),                                           (FD2)
```

the greatest box hull of any self-consistent subpool of V. Its at most 2n
witnesses certify this box. The box is independent of tie choices, test
ordering and which failed face candidate is removed.

**Proof.** Maintain `S* subset T`. It holds initially. If x is deleted and
were in S*, the inclusion `hull(S*) subset hull(T)=P` and (FD1) would
transport its self-consistent lift to F(P,x), contradicting certified
emptiness. Thus no member of S* is ever deleted.

Each restart deletes one active point. Therefore there are at most k
nonempty iterations, and each makes at most 2n calls. If T becomes empty,
S* is empty by the invariant. Conversely, suppose the algorithm returns.
Its W attains every face, so `hull(W)=hull(T)=P`. All W lifts have been
checked on this same P; hence W is self-consistent and `W subset S*`.
Consequently `P=hull(W) subset hull(S*)`. The invariant gives the reverse
inclusion. This proves (FD2) and also that a nonempty return is impossible
when S* is empty. Uniqueness of hull(S*) proves order independence. QED.

The algorithm computes the greatest box attainable from this fixed finite
reservoir. It does not compute the largest protected box obtainable using
new projections, convex combinations or arbitrary feasible points.

**Protection consequence.** Suppose future updates tighten bounds while
retaining every feasible relaxation point, and retain the same rebuilt
family/side rows and a cutoff at least U. From any in-scope box containing P, all
returned lifts remain feasible by (FD1). Every update must retain their
projections, hence every face of P. Induction preserves P through all those
updates. This is the existing protected-box argument, not a new theorem
about convergence. It bounds remaining endpoint movement by distances to P;
P is not a valid replacement search domain. Integer rounding, new cuts,
branching and changed rows need separate checks.

## 4. FD2: recover the entire greatest subpool

**Theorem FD2.** After a nonempty FD1 return, define

```
S_out={x in V : x in P and F(P,x) is nonempty}.            (FD3)
```

Then `S_out=S*`. Thus at most k further oracle calls recover exactly the
same full subpool as complete whole-pool peeling. Containment tests skip
points outside P. Every returned lift is checked on P; obtaining all lifts
requires charging their output/storage or streaming them.

**Proof.** The inclusion `S* subset S_out` follows from (FD2) and
self-consistency of S*. Conversely W is contained in S_out, so
`hull(S_out)=P`. Every member of S_out has a feasible lift on this same P;
thus S_out is self-consistent and is contained in S*. QED.

One may scan only the active T. A deleted point failed on an earlier box
containing P and therefore cannot be feasible on P by (FD1). Scanning all V
with the explicit containment test avoids needing that optimization.

## 5. FD3: costs and applicability

Pre-sort V by each coordinate, storing point IDs and active flags. Keep
lower and upper pointers in each sorted list. A deleted point is skipped
when a pointer reaches it. Each pointer moves at most k positions over
the whole algorithm. Reading all current extremal coordinates and choosing
attainers costs O(n) per iteration. Deduplicate the selected point IDs
using a k-entry marking array and iteration stamps, in O(n) work per stage
without pairwise comparisons of all selected faces. Thus preprocessing uses
`O(nk log(2+k))` rational comparisons; pointer and box maintenance uses
`O(nk)` additional work, apart from oracle calls. The point-ID tie order is
arbitrary. The proof algorithm restarts even when deletion leaves the box
unchanged; detecting that case may save work but is not required for FD1.

If a repair call costs at most H arithmetic operations uniformly over the
queried boxes, discovery costs

```
O(nk H + nk log(2+k))                                    (FD4)
```

including preprocessing, and optionally O(kH+nk) further work for FD2.
With the linear-work compatible-sign/forest oracles, H includes the model,
constant rows and all relevant nonzeros. With forest dense-cutoff minimization
of cost `O(H^2 log(2+H))`, substitute that expression for the per-call cost.
These oracle costs remain conditional on their complete structure premises
and independent review; FD1 itself is an oracle-call result.

Sorted lists and projections use O(nk) storage. Retaining at most 2n final
lifts adds O(nq) rationals for q auxiliary variables, plus the oracle's
working memory and model. A per-point cached slack bank is not needed.
FD2's full witness output may instead require O(kq) storage; it can be
streamed. Sorting need not be charged again for reuse on the same reservoir,
but changed rows or cutoffs do not permit unchecked reuse of oracle verdicts.

For bit complexity, all queried box endpoints are entries of the original
finite rational reservoir. Sorting/comparisons and bookkeeping have polynomial
bit cost. If the oracle has polynomial bit time and polynomial-size output
uniformly for these inputs, so does FD1/FD2. An arithmetic-call count alone
does not establish those oracle premises. No exact recursively generated
endpoint sequence is hidden in (FD4).

The query upper bound improves the whole-pool `O(k^2)` bound when k is
large relative to n. This is not a universal runtime comparison: full-pool
peeling can succeed after k calls, while FD1 can revisit successful face
points after deletions. When k is already about 2n, there is no asymptotic
worst-case improvement. No matching lower bound or optimality claim is made.

## 6. FD4: all-cutoff greatest-box filtration with face queries

The same geometry also reduces preprocessing work for the full history of
greatest certified boxes across incumbent cutoffs. This requires a stronger
oracle than Boolean repair. Fix the side-row family and the objective, and
remove the scalar objective cutoff from the lift fibers. Let `F0(P,x)` be
those side-row fibers, nested as in (FD1), and assume they are compact.
An exact oracle returns the attained minimum and a minimizing lift

```
q(P,x)=min_{w in F0(P,x)} v(x,w),
q(P,x)=+infinity if F0(P,x) is empty.                       (FD5)
```

All finite values are rational in the linear-relaxation model. They are
not stored old objective values or approximate feasible objectives.
Smaller boxes can only increase q at a retained point. For cutoff U,
`F(P,x)` in the earlier sections is exactly
`{w in F0(P,x):v(x,w)<=U}`. Denote the greatest subpool for this U by S*(U).
The forest-minimization oracle in the concurrent FC1 is one implementation;
the following proof only uses the exact contract (FD5).

```
T = V; level = +infinity; records = []
while T is nonempty:
    P = hull(T)
    choose distinct face attainers W as in FD1
    compute q(P,x) for every x in W, with a minimizing lift when finite
    choose p in argmax_{x in W} q(P,x)
    m = q(P,p)
    if m < level:
        level = m
        store (level, P, W, all their minimizing lifts)
    delete p from T
```

An all-infinite stage creates no record and removes an infeasible candidate.
Finite record levels are strictly decreasing, so a cutoff U can be answered
by the first stored record with `level<=U`, or EMPTY if there is none.

**Theorem FD4.** For every finite cutoff U, the query returns EMPTY exactly
when S*(U) is empty, and otherwise returns exactly `hull(S*(U))`, together
with at most 2n feasible face witnesses at cutoff U. Box queries are correct
for arbitrary cutoff ordering, not just a decreasing incumbent stream.
The returned box for every cutoff, including equality at its actual
transition levels, is independent of tie choices. Redundant raw record
levels, counts and witnesses can depend on those choices; they need not
be a canonical description of the unique cutoff-to-box map.

Preprocessing makes at most `2nk` calls to (FD5), independent of the number
of later cutoffs queried. There are at most k stored records. With the
sorted lists from FD3, the extra non-oracle work is
`O(nk log(2+k))`. Storing all records uses
`O(nk+n k q)` rationals for boxes, points and q-dimensional face witnesses,
in addition to model/oracle working storage. This non-oracle work count
retains ownership of oracle-produced witness arrays, or immutable references; producing
and checking their entries is part of the oracle cost. An implementation
that copies every saved lift additionally charges O(nkq) copy work.
Face points are stored by IDs
referring to the original reservoir, not copied coordinate vectors. Binary search takes
`O(log(2+k))` comparisons. Materializing a box and its face witnesses costs
their output size; no new oracle call is needed. An arbitrary query's entire
greatest subpool can be recovered by FD2 with at most k further exact
cost/repair calls. Without that scan, the surviving active set is not
certified as the full subpool.

**Proof.** Index the pre-deletion sets by `T_j`, the chosen face sets by
`W_j`, their maxima by `m_j`, and running minima by
`lambda_j=min_{i<=j}m_i`. They are nonincreasing. Fix U. If a first index j
with `lambda_j<=U` exists, every earlier deletion p_i has
`q(hull(T_i),p_i)=m_i>=lambda_i>U`. Therefore it cannot belong to any
self-consistent subpool at cutoff U: a feasible witness on a smaller
subpool hull would also be feasible on `hull(T_i)` and have objective at
most U. Induction shows `S*(U) subset T_j`.

At the first crossing, `lambda_(j-1)>U` (initially infinity), so
`m_j=lambda_j<=U`. Every chosen face point in W_j has a minimizing lift
of value at most m_j; thus W_j is self-consistent on its hull
`hull(W_j)=hull(T_j)`. Hence `W_j subset S*(U)`. These two inclusions
give equality of box hulls as in FD1. This j is a new strict running
minimum and its record was stored. If no crossing exists, every deletion
is valid at cutoff U, so S*(U) is empty. The argument proves the query
rule for every U, including equality at a finite level. Uniqueness of the
greatest box gives tie-independent answers.

There are k nonempty stages and at most 2n distinct face calls per stage.
The storage and search counts follow by counting each saved box and its
at most 2n minimizing lifts. Querying a cutoff between levels does not
change those lifts. As in FD3, all queried boxes have endpoints in V;
polynomial oracle bit complexity and output size therefore transfer to the
whole preprocessing and query contract. QED.

**Difference from full-subpool FC4.** The earlier forest candidate labels
every point's exact survival threshold using maxima over all active points,
with `O(k^2)` minimizations. FD4 instead computes the exact **box** history
using only face points, with `O(nk)` minimizations. Its deletion levels are
not point-survival labels. In particular an untested interior point may be
infeasible at every cutoff while its containing box is certified. Do not
return a deletion suffix as S*(U). The optional FD2 scan is necessary for
that full-set claim. This tradeoff is useful when the intended output is
a protected box, which needs face coverage rather than every cached point.

This is an improvement of a specified preprocessing upper bound when the
reservoir is large relative to dimension, not a matching lower bound or
a solver speedup. On one favorable cutoff, whole-pool peeling can finish
with fewer calls. Changing projections, side rows, objective coefficients,
or the relaxation family requires new preprocessing or a separate valid
transport argument.

## 7. Boundaries and targeted verification

**Unchecked interior points need not survive.** Let
`V={(0,0),(1,1),(1/4,3/4)}` and let the fixed affine row be `x1=x2`,
with no nonlinear products. Face choices `(0,0),(1,1)` certify the full
unit square as a protected bound box. The interior point violates the
fixed equality and has no lift. FD1 may return T=V, although
`S*={(0,0),(1,1)}`. FD2 removes the interior point. This is an actual
linear relaxation, showing why active T itself is not the certified subpool.
The box has a diagonal feasible set; protection concerns bound faces, not
the feasibility of every point in that box.

**Failures must be exact.** Treating an unsuccessful repair heuristic as an
emptiness certificate can remove a member of S* and invalidate the invariant.
Any cheaply checked feasible lift is enough for success. The exactness
obligation is on deletion and, if FD2 completeness is claimed, its final
classification.

**Old successes cannot be retained unchecked.** A point may have a feasible
McCormick lift on a larger box and none on a smaller one under fixed product
links or a cutoff. The algorithm explicitly checks all final face witnesses
on its returned P and discards successes when restarting. Nestedness transports
feasibility to larger boxes, not smaller ones.

`check_exact.py` compares the face-first result with exhaustive enumeration
of self-consistent subpools on finite monotone oracle families and actual
two-square McCormick lift systems. It covers ties, repeated face choices,
empty/singleton and degenerate boxes, full-subpool recovery, the call bound
and the affine interior counterexample. It also checks FD4's complete box
filtration against exhaustive full-subpool enumeration at every tested
threshold, including equality and infeasible points. These finite checks are not proofs,
and do not replace the two independent reviews.
