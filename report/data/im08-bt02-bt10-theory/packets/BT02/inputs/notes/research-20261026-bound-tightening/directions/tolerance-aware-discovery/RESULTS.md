# Finite-precision discovery of a nearly strongest reservoir certificate

2026-10-26. **TD0--TD4, every helper, example, cost and interpretation have
two independent full mathematical passes for frozen r1 and parent version
reconciliation.** See `../../reviews/ACCEPTED.md` for exact coverage. No solver,
publication-priority or measured-savings claim is established. Only local
repository sources were used.

The candidate contract returns an actual cutoff-feasible protected box
whose remaining-movement ceiling is within a requested tolerance of the
best box certifiable from the supplied finite reservoir. It runs two
finite-precision face-first passes: a conservative positive pass and a
diagnostic outer pass. Unresolved cutoff events may remain unresolved
when their possible geometric effect is already below that tolerance.
There is no acceptance at a relaxed cutoff, and no inference that a
failed heuristic proves infeasibility.

The quantitative result depends on a **geometry-relevant cutoff margin**,
not the smallest scalar event gap. A positive such margin permits finite
refinement without exact objective optimality. If a large box appears only
at an exact cutoff equality, refinement of positive-width brackets alone
can fail forever. Side-slice feasibility/infeasibility discovery remains
an explicit charged obligation. These are substantive limitations.

## TD0. Exact model, objective brackets and requested decision

Use face-first FD's finite model. V is k>=1 distinct rational original
projections in a finite current box C in R^n, n>=1. For every reservoir
hull P and x in V intersect P, let F0(P,x) be the **uncut** fixed-input
lift slice, on a common set of bounded variables and fixed side rows.
It is compact or empty. Require actual lifted nesting:

```
P subset Q, x in P  ==>  F0(P,x) subset F0(Q,x).       (TD0.1)
```

The fixed objective v(x,w) is continuous and rational affine in the LP
case. The exact attained minimum is q(P,x), or +infinity for an empty
slice. At cutoff t a subpool S is self-consistent if every x in S has
a lift in F0(hull(S),x) of value <=t. Let S*(t) be the greatest such
subpool and B*(t)=hull(S*(t)) when nonempty. The union proof in FD0
establishes that greatest subpool; S*(t) and B*(t) grow with t. The empty
subpool gives no positive protected box.

For each requested rational gamma>0 an oracle must return either:

1. an exact certificate that F0(P,x) is empty; or
2. a full checked feasible lift w, its actual value u=v(x,w), and a
   certified lower bound ell<=q(P,x), with `u-ell<=gamma`.

Thus `ell<=q(P,x)<=u<=q(P,x)+gamma`. No optimizer is required. The
oracle cost includes obtaining and exactly validating the feasible lift,
all objective/lower-proof work and their actual encodings. An empty slice
does not have a finite feasible upper bracket: exact side-infeasibility
discovery has its actual cost. No uniform cheap phase-I procedure is
assumed. Failure to meet this oracle contract is UNRESOLVED ORACLE, never
a deletion or a positive certificate. All work bounds below are conditional
on completing the stated oracle calls at their charged costs.

The requested downstream output is a **remaining-movement certificate**.
For a nonempty protected P subset C define

```
c_i^-(P)=lower_i(P)-lower_i(C),
c_i^+(P)=upper_i(C)-upper_i(P),
M(P)=max_i {a_i^-*c_i^-(P), a_i^+*c_i^+(P)},            (TD0.2)
```

where the supplied weights a are finite nonnegative rationals. Positive
weights can normalize different coordinate units. The protected-box
theorem bounds every compatible future endpoint movement by the
corresponding c, so M is a genuine weighted movement cap. It is not the
actual movement, an objective improvement, or search time. The best
reservoir cap is `M*=M(B*(U))` at the actual fixed cutoff U.

Given epsilon>0, the target is a positive box P- with actual cutoff-U
face witnesses and `M(P-)<=M*+epsilon`, together with a sound outer bound
on B*(U). This targets the best **reservoir certificate**, not the unknown
strongest certificate over every original point. Original/candidate point
acquisition and a useful reservoir remain charged supplied premises.

Protectedness concerns relaxation-sound endpoint updates for this same
rebuilt family, with the other fixed rows, lift meanings and objective
unchanged and later cutoffs at least U. New cuts, branching, a changed
relaxation or original-valid deductions that remove nonphysical witnesses
need separate checks. Integer rounding requires the corresponding integral
protected face values. TD adds no new persistence or rounding principle.

## TD1. Two face-first passes at one finite precision

Both passes start at T=V and discard earlier successful face tests whenever
their box changes. Use the same face-attainer/tie conventions as FD.

```
PASS(kind,gamma):
    T=V
    while T is nonempty:
        P=hull(T)
        W=distinct chosen lower/upper face attainers of P
        for x in W, on this same P:
            query the TD0 oracle at precision gamma
            if side slice is certified empty: delete x; restart
            if kind=INNER and u>U: delete x; restart
            if kind=OUTER and ell>U: delete x; restart
        return (P,W,current face witnesses/brackets)
    return EMPTY
```

An INNER deletion based on u>U is **not a U-infeasibility conclusion**.
It merely removes a candidate from this conservative positive search.
OUTER deletions are valid U-exclusions. In particular they must not be
used interchangeably. Every empty-slice deletion is exact and charged.

**TD1, sandwich theorem.** If INNER returns P- and OUTER returns P+,

```
B*(U-gamma) subset P- subset B*(U) subset P+ subset B*(U+gamma). (TD1.1)
```

Containments involving an empty inner/greatest subpool mean containments
of the corresponding **point sets**, with hulls stated only when nonempty.
Every nonempty P- has genuine cutoff-U feasible face witnesses and is
protected for the original declared tightening procedure. P+ is diagnostic:
its own witnesses may have value up to U+gamma, and it is **never installed
or called protected at U**. OUTER EMPTY proves S*(U) empty. INNER EMPTY
alone proves only S*(U-gamma) empty; S*(U) may be large.

*Proof.* During INNER, every current T contains S*(U-gamma). If x in
that greatest subpool, its witness on B*(U-gamma) also exists on the
current larger P. Hence q(P,x)<=U-gamma, and u<=q+gamma<=U. Neither
deletion rule can remove x. At successful termination every chosen face
attainer has a genuine value <=U on P. Those face points form a
self-consistent subpool W with hull(W)=P, proving P subset B*(U) and
protectedness. Their containing T includes S*(U-gamma), proving the
other inner containment. The same argument covers the empty outcome.

During OUTER, every current T contains S*(U). Its points cannot have an
empty larger slice or a valid lower bound ell>U there. At termination
each current face has ell<=U and u<=ell+gamma<=U+gamma. Those witnesses
make W self-consistent at U+gamma, so P+ subset B*(U+gamma); containment
of S*(U) proves B*(U) subset P+. QED.

The retained active set T need not itself be the full greatest subpool;
only its box and the selected face witnesses have the stated contracts.
No current success survives a hull shrink without a new oracle query or
a separately charged valid transport check. This includes witnesses from
an earlier refinement level. Repeated/degenerate faces and ties do not
change the proof. All cutoff inequalities above are non-strict on the
feasible side, so equality is handled as written, not perturbed away.

Each pass makes at most 2nk complete oracle calls: at most k stages,
each testing at most 2n distinct faces. Consequently the pair takes at
most 4nk. Pre-sorted coordinate lists can be reused; each pass's pointers
and face work cost O(nk), apart from its oracle calls. Reinitializing a
pass costs O(k), not a full re-sort.

## TD2. An observed tolerance decision and a gap-dependent work bound

If OUTER is nonempty and INNER is nonempty, TD1 gives

```
M(P+) <= M* <= M(P-).                                  (TD2.1)
```

**Observed stopping rule.** Return the positive P- when

```
M(P-)-M(P+) <= epsilon.                                (TD2.2)
```

This proves the requested near-best reservoir cap from observable
certificates, without knowing any event margin. For a desired threshold
tau, `M(P-)<=tau` is a valid positive movement certificate. Conversely
`M(P+)>tau` proves that no subpool of this V can certify that cap at U.
It says nothing about a better reservoir, a different certificate class,
or actual worthwhile OBBT. A threshold inside the bracket remains
undecided; (TD2.2) permits returning an epsilon-wide indifference interval,
not a false exact threshold answer. Equality at tau is handled by the
non-strict positive test and strict negative test.

A coordinate-wise variant may instead require
`lower(P-)-lower(P+)<=epsilon^-` and
`upper(P+)-upper(P-)<=epsilon^+` componentwise. Then every returned
endpoint ceiling is within its own requested tolerance of the greatest
reservoir-box ceiling. No invalid inner domain is used for an OBBT update.

For the quantitative guarantee, start at gamma_0>0 and rerun the two passes
at `gamma_j=gamma_0*2^(-j)`, stopping by (TD2.2) or OUTER EMPTY.
Reset both passes to V; an INNER-deleted point may become usable at
finer precision and cannot remain silently deleted.

**Analytic margin condition.** Suppose some gamma_*>0 satisfies

```
B*(U-gamma_*) is nonempty,
M(B*(U-gamma_*))-M(B*(U+gamma_*)) <= epsilon.            (TD2.3)
```

This is a condition for analysis, **not supplied knowledge of its value,
a free oracle for B*, or a stopping test**. The algorithm only tests
(TD2.2). Monotonicity makes (TD2.3) hold at every smaller positive gamma.
It concerns the geometry of the filtration, allowing arbitrarily small
or zero scalar event gaps that have no material effect on M.

**TD2, refinement theorem.** Under (TD2.3), the algorithm stops with a
nonempty cutoff-U protected box no later than level

```
J=max(0,ceil(log_2(gamma_0/gamma_*))).                   (TD2.4)
```

Indeed the TD1 extreme boxes bound the observed bracket width by the
left side of (TD2.3). The strict core ensures that INNER is nonempty.
The positive witness is generated by the passes; no protected seed is
assumed free. Without the strict core, no such finite-positive-output
claim is made.

Let C_j bound the **complete actual oracle work** per call at gamma_j,
including feasible primal acquisition, lower proof, side-infeasibility,
input/output reading and exact validation on all queried hulls. Then
total work up to that level is bounded by

```
initial model/reservoir acquisition and validation
+ O(nk log(2+k)) comparisons
+ 4nk * sum_(j=0)^J C_j
+ O((J+1)nk) bookkeeping.                              (TD2.5)
```

The comparison bound may be substituted by the actual cost of rational
comparisons. No generic LP iteration or runtime bound follows from the
number of calls. For example, a conditional refinement cost
`C_j<=A+B*(j+1)^p`, A,B>=0 and p>=0, gives a bound
`O(nk[A(J+1)+B(J+1)^(p+1)])`; a conditional geometric bound
`C_j<=A*r^j`, r>1, gives at most `4nk*A*r^(J+1)/(r-1)` oracle work.
These follow by summation and are not new resource-allocation theorems.
They state exactly how an admitted precision/work contract enters the
geometry-specific result. If phase-I discovery already dominates C_j,
the sandwich need not save appreciable work.

The scalar J depends on a margin relevant to the requested box/cap
decision, rather than the minimum positive cutoff gap among all reservoir
events. TD3 supplies a family where gamma_* remains fixed as a fragile
outer face's scalar gap tends to zero, while the returned protected box
remains full-dimensional and almost as large as C.

## TD3. A genuine-cutoff, non-tiny geometric separation family

Take rational 0<eta<=1/4, put a=1+eta and beta=a^2<=2, and use C with
half-widths (a,1,1). Lift three squares by the aliased four McCormick
planes plus their fixed nonnegativity rows, and three cross products by
the usual four planes. The objective is

```
v=sum_i s_i + beta*(w12+w13+w23).
```

Its original graph objective is positive semidefinite: it equals
`(1-beta/2)*sum_i x_i^2 + (beta/2)*(sum_i x_i)^2`. Its original minimum
is zero, attained at zero. Set U=delta>=0. It is a valid cutoff; when
delta=t^2 with rational 0<=t<=1 it is also the objective value of the
explicit original feasible point (t,0,0).

Let V contain the eight points

```
+a e1, -a e1, +e1, -e1, +e2, -e2, +e3, -e3.
```

On C the two outer points +/-a e1 have minimum zero: their own square
is beta, both incident cross products are zero, and w23 can equal -1;
the other squares can be zero. Every other point has minimum <=0.
Thus B*(t)=C for every t>=0.

On Q=[-1,1]^3, each of the six inner face points +/-e_i has minimum
`1-beta=-(2eta+eta^2)`: its square is one, incident cross products zero,
and the opposite cross product -1. They certify Q for every
`t>=1-beta`. At any negative cutoff no self-consistent pool can contain
an outer point: it must be an x1 face, so its exact square is beta and
incident products zero, while the best w23 is at least -1 on any
reservoir hull. Its value is therefore at least zero. Consequently

```
B*(t)=Q  for 1-beta<=t<0,
B*(t)=C  for t>=0.                                    (TD3.1)
```

With unit weights M(C)=0 and M(Q)=eta. Choose epsilon=eta and any
fixed gamma_*<=beta-1. For all sufficiently small delta>=0,
`U-gamma_*` lies between 1-beta and zero, and `U+gamma_*>=0`, so
(TD2.3) holds with that fixed margin. The returned valid cap is at most
eta, even as the scalar gap delta to the outer-face event tends to zero.
The inner box has volume 8 and all three widths two; it is neither empty
nor a vanishing seed, and differs from C only by eta at its two x1 faces.

A permissible approximate oracle illustrates the precision distinction.
At a point with minimum q and exact graph value f>=q, return the feasible
convex interpolation with objective
`u=q+min(gamma/2,f-q)` and certified lower `ell=q-gamma/2`. Its width is
at most gamma. At an outer point, q=0 and f=beta, so u=gamma/2 for
gamma<=2beta. A bracket-only exact cutoff-U face decision cannot accept
that point from these outputs until gamma<=2delta; at delta=0 it needs
an exact feasibility/optimality witness outside those strictly positive
upper values. The tolerance sandwich may stop at a fixed coarse gamma.
If epsilon<eta, the geometric jump becomes decision-critical and the
fixed-margin argument no longer removes that scalar precision burden.

This is an **oracle-contract separation**, not a lower bound for LPs or
the strongest implementation on this easy family. Independent product
fibers give an exact linear-work oracle already covered by witness R2,
and the original PSD objective gives a stronger elementary global
baseline. The example establishes nonempty geometry and gap dependence;
it demonstrates no measured advantage. Exact FD4 can report this small
box transition and its exact cutoff, whereas TD deliberately answers one
declared tolerance question without resolving/reporting that transition.
If FD4's complete exact filtration has already been acquired, its stored
boxes answer this cutoff question without any new minimization; TD claims
no advantage over that cached query. The proposed saving concerns avoiding
unneeded precision in discovery/preprocessing when only the declared
tolerance output is requested, not replacing an existing exact cache.
Reading delta at its actual binary encoding length is still charged;
a fixed gamma does not imply bit work independent of that input length.

## TD4. Equality obstruction, side feasibility and fallback boundary

Remove +/-e1 from TD3's reservoir and set U=0. The remaining six outer
axis points certify C. At every negative cutoff a self-consistent pool
cannot contain +/-a e1 by the same zero lower bound. The remaining points
all have x1=0; on their hull, a point +/-e2 or +/-e3 has its exact square
one and no negative opposite cross product, so its value is at least
one. Hence S*(t) is empty for all t<0, although B*(0)=C.

For the approximate oracle above, every finite gamma>0 makes INNER
delete any tested +/-a e1, and its preservation/termination properties
cannot manufacture a cutoff-zero face witness from the remaining points.
OUTER can retain the full C indefinitely. There is no gamma_* satisfying
(TD2.3), for any positive-output tolerance: the strict core is empty.
Arbitrarily small brackets do not by themselves guarantee a positive
certificate at a cutoff equality. The known original point zero gives
only a singleton outside this V; quietly returning that tiny seed would
not meet a near-greatest-box request.

This is an obstruction to a **positive-width bracket-only guarantee**,
not computational hardness of reading/solving the explicit model. The
exact R2 oracle immediately repairs the boundary faces on this example.
More generally an exact FD fallback, when its complete oracle is available,
returns the true greatest box or EMPTY. A charged finite scouting budget
before that fallback bounds wasted work by that budget; the worst case
still pays the old FD exact work. This classical guard is not a new
scheduling result, and no uniform speedup is claimed.

Empty side slices likewise require actual certificates. A refinement
interface that only provides loose objective numbers or approximate
feasibility cannot implement TD0. A failed call must leave the result
unresolved, preserving the current valid positive certificate if one
already exists and preserving the outer set. Cached successes from a
larger hull are not substitutes for a new feasible witness after a
shrink. For example the square family on [0,2] has a zero-lift witness
at x=1 under cutoff zero; after deleting x=2 and rebuilding on [0,1],
the tangent forces its square lift to one. Both passes must restart.

For explicitly listed fixed affine rows plus direct one-layer McCormick
rows, each reservoir-hull LP has polynomial input encoding: its endpoints
come from V and row generation uses bounded-degree rational expressions.
The abstract TD0 family alone gives no such row-generation/encoding bound.
Neither statement bounds the bit lengths or work of unspecified approximate
oracles. If their complete outputs and C_j have polynomial bit bounds,
TD's rational comparisons/bookkeeping and retained witnesses inherit the
corresponding bound in model size, reservoir encoding and J. Store sorted points
in O(nk) records and at most 2n current positive full lifts, plus oracle
memory. Requested outer deletion-proof logs or all intermediate witness
arrays add their actual output size and retention/copy costs; (TD2.5)
counts oracle-produced outputs but not unrequested repeated copies.

The useful surviving result is the sandwich and its geometry-dependent
precision contract. It does not reduce every side-feasibility solve,
discover a useful reservoir for free, compute an exact all-cutoff
filtration, predict actual OBBT benefit, or justify solver-time savings.
