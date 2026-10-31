# Integer events across incumbent cutoffs

Research draft, 26 October 2026. Local sources only. IE1--IE6 and their
supporting claims/examples have completed two independent mathematical
reviews, with the agreed scope and cost clarifications applied. See
`../../reviews/ACCEPTED.md` for exact version coverage. Publication novelty
and practical savings remain unestablished. REVIEW.md preserves the original
handoff, not a new mathematical approval.

The strongest candidate is a shared, finite representation of **the entire
integer OBBT closure as the cutoff decreases**, including cascading fixings.
For initial integer width sum `W`, it has at most `W+1` transitions, counting
the final empty state. An exact face-minimization procedure constructs it with
at most `2n(W+1)` LP queries. It never chooses a numerical epsilon. The bound
is polynomial for binary variables and pseudopolynomial for general integers.
The individual face threshold used by the procedure is already in the local
paper; the candidate contribution is the full discrete path, its construction,
compact representation, and amortized query bound.

## Result status

| ID | Statement | Status and boundary |
|---|---|---|
| IE-1 | Face-objective threshold and primal/dual interval for the next integer event | Explicit specialization of existing results; not a new theorem claim |
| IE-2 | Strict face deletion computes the greatest box supported below a cutoff, without epsilon | Supporting construction for IE-3; no novelty claimed for probing or finite-lattice iteration; unreviewed |
| IE-3 | Complete cutoff closure path: at most `W+1` transitions and `2n(W+1)` face LPs, shared by all coordinates | Main new candidate; full proof below; unreviewed |
| IE-4 | Event word uses `O(n+W)` scalar/index entries; monotone incumbent replay uses no LPs and `O(J+n+W)` work | Conditional consequence of IE-3; bit and output costs stated below; unreviewed |
| IE-5 | Sharpness, a cascade missed by independent coordinate events, and false original-feasibility interpretations | Supporting examples/counterexamples; unreviewed |
| IE-6 | Cached old primal/dual data do not determine the next event; exact event decisions contain bounded LP feasibility | Information boundary, not a new complexity lower bound; unreviewed |

Exact checks are in [check_events.py](check_events.py); commands and results
are in [CHECKS.md](CHECKS.md). They check finite examples, not the general
proofs.

## 1. Scope and closest sources

All coordinates whose bounds this operator changes are integer constrained.
Continuous original variables and lifted variables may occur in the LPs, but
their external bounds are held fixed. The LPs themselves relax integrality.
The family can rebuild its rows when the integer box changes, provided it is
lifted monotone. This includes the usual common-row/McCormick family under its
stated monotonicity premises. Continuous bound tightening, new cuts, branching,
or another model family requires a new path or a new validity argument.

Relevant local antecedents, with exact section or theorem locators:

* `paper-adaptive-obbt/sections/cutoff.tex`, labels
  `prop:box-threshold`, `prop:face-threshold`, `prop:frontier`, and
  `prop:cutoff-response`: exact full-relaxation and finite-pool face thresholds,
  convex mixing, and piecewise-affine pooled screening. In particular the full
  face threshold costs up to `2n` objective minimizations. IE-1 reuses this.
* `paper-adaptive-obbt/sections/constraints.tex`, labels
  `prop:dual-envelope-con`, `cor:cutoff-multiplier-con`,
  `prop:bracket-con`, `prop:threshold-con`, and
  `prop:corrected-dual-con`: finite dual envelopes, Lagrangian bounds,
  primal/dual brackets, exact old-support expiry, and coefficient-change
  corrections. Its `prop:basis-region-con` and
  `appendices/parametric-proofs.tex` already address parametric regions and
  coverage. IE-3 is not a new parametric-LP region theorem.
* `paper-adaptive-obbt/sections/foundations.tex`, labels
  `lem:fixed-persist` and `lem:greatest-fixed`; and
  `sections/certificates.tex`, `prop:integer-rounding`: fixed-box persistence,
  greatest fixed boxes, and preservation under integer rounding when protected
  endpoints are integral. Finite-lattice reasoning is classical. The new
  candidate must be evaluated as a particular exact path algorithm, not as
  priority for these principles.
* `paper-adaptive-obbt/evidence/literature-audit.md`, “Contribution boundary”
  and entries for Gleixner 2017, Borrelli 2003, Belotti 2012, Caprara 2010/2016,
  and pinned SCIP: filtering, dual reuse, fixed points, and cutoff-responsive
  propagation are established. Only this existing local audit was consulted;
  no new external search was performed.
* Direct local primary-source check:
  `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
  §3.1 (printed p. 9; paragraph beginning “Binary variables should be
  excluded”), explicitly replaces binary OBBT by tentative fixing to zero
  and one and solving the resulting relaxation. It identifies this with
  strong branching. Its §2.3 already propagates LVB consequences along a
  dependency graph and adds candidates after cutoff improvement. Neither
  face probing, binary fixing, nor dependency-driven propagation is new here.
  `literature/papers/belotti2012-on-feasibility-based-bounds-tightening/fulltext.md`,
  §1.1.4, explicitly notes finite convergence for integer range reduction
  and discusses earlier pseudopolynomial results. Thus the `W` counting
  argument is an elementary finite-domain specialization, not a new general
  finite-termination result. The inspected local text of Caprara 2010,
  §§4 and 7, supplies restricted-variable value functions and iterated
  multiple-variable reduction. IE-3's narrower candidate is the exact
  all-cutoff path with cascading rebuilt relaxations and one global query
  count, rather than any of these ingredients in isolation.
* `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1–R5;
  `theory/constrained-obbt.md`, §§2–4, 8–9; and `CLOSEOUT.md`, “Remaining
  research questions”: current-round versus all-future validity, pooled cutoff
  reuse, active-set cells, and the unresolved cost of acquiring certificates.
  `theory/effort-allocation.md` already separates enhancement work from total
  solver runtime.
* `research-20260922/iterated-obbt/theory.md`, §§1–2, 5–6;
  `proofs-12-11.md`, A.1–A.4 and B.1–B.3; `literature.md`, §§1 and 3:
  monotone iteration, growth/contraction arguments, cutoff motivation, and
  existing finite-termination/stopping antecedents. They do not provide the
  strict-cutoff deletion algorithm proved here in the sections inspected.
  This is a bounded source comparison, not an exhaustive absence claim.
* `research-20260922/iterated-obbt/experiment-report.md`, §0 and §5;
  `paper-adaptive-obbt/sections/discussion.tex`, “Starting”; and the October 3
  closeout: substantial time can be spent on integer instances without bound
  changes; narrower boxes and fewer LPs did not establish a total speedup.
  The September report's §0 corrections govern its older headline numbers.
* Later comparison: `research-20261008-discopt/rank-one/lagrangian-sublevel-cap-policy.md`,
  “Grouped event selection” and “The open-sublevel conclusion at the rejected
  event”, already groups integer events and handles a strict sublevel without
  an arbitrary epsilon. Those events come from a fixed positive definite
  quadratic minorant and coordinate projections. IE-2/IE-3 instead rebuild a
  general monotone relaxation after each endpoint deletion and compute its
  greatest integer OBBT fixed box. Merely calling a strict boundary an event
  would not be new. `conditional-quadratic-bound-candidate.md`, §§1–2,
  supplies earlier cheap quadratic row certificates, not this closure path.
* `results/cluster-free-branch-and-bound-constrained-minima.md`, §3b,
  Theorem 3 and “When is (WT) available?”, derives a search counting result
  from a verified width-tight reduction under additional growth and local
  regularity assumptions. IE-3 has no such premises and supplies no analogous
  search-time or cluster-free conclusion. A finite integer event path does
  not replace the hypotheses of that theorem.
* Software antecedent: the pinned
  `solver_improvements/consolidated/scip/upstream/scip-10.1.0/src/scip/prop_obbt.c`,
  `createGenVBound` (comment beginning at line 523), constructs generalized
  variable bounds from dual LP solutions. Existing dual-bound propagation
  must be the comparison baseline for any implementation; generating an
  integer bound by dividing a cutoff multiplier is not a contribution here.

## 2. The discrete operator

Let `B0=[l0,u0]` have finite integer endpoints in `n>=1` tracked coordinates.
The remaining variables are continuous auxiliaries `w`, including any original
continuous variables whose bounds are fixed. For every nonempty integer-endpoint
subbox `P` of `B0`, assume:

1. `R(P)` is a compact, possibly empty set of complete points `z=(x,w)`, and
   its projection on tracked coordinates lies in `P`.
2. `Q subset P` implies `R(Q) subset R(P)` in the same lifted variables.
3. A common continuous objective `v(z)` defines the closed cutoff
   `R_U(P)={z in R(P):v(z)<=U}`.

Convexity is unnecessary for the order proofs. The computational statements
add that these are explicit bounded rational LPs and `v=c^T z+c0` is affine.
Validity for original feasible points is a separate premise needed to use
the resulting bounds in a MINLP solver.

Define `D_U(P)` by taking each coordinate's minimum and maximum over
`R_U(P)`, rounding the minimum up and the maximum down. Return empty if
`R_U(P)` is empty or any rounded interval is empty. Extend `D_U(empty)=empty`.
This operator makes no continuous bound changes. Write `C(U)` for its terminal
box starting from `B0`, and put `W(P)=sum_i(u_i-l_i)`.

**Inherited order facts, used by IE-2/IE-3.** `D_U` is monotone in both its
box and its cutoff, and `D_U(P) subset P`. Every strict nonempty change
reduces `W(P)` by at least one. Thus iteration terminates after at most
`W(B0)+1` strict changes, including a possible final empty change. Its terminal
box is the greatest fixed integer-endpoint box in `B0`: every fixed `Q` is
contained in every iterate by monotonicity, while the terminal nonempty box
is itself fixed. This also proves monotonicity of `C(U)` in `U`. No asymptotic
closed-family assumption is needed because the lattice is finite.

For completeness, monotonicity follows because minimization over a subset
cannot decrease its minimum and maximization cannot increase its maximum;
ceiling and floor preserve these inequalities. A nonempty integer interval
that strictly shrinks loses at least one unit of width. If the initial width
is zero, only the possible empty change remains. These arguments also cover
degenerate coordinates.

## 3. IE-1: the exact next-event threshold is inherited

For each of the `2n` faces `F` of `P`, define

```
mu_F(P) = min {v(z): z in R(P), x(z) in F},
tau(P)  = max_F mu_F(P),
```

with an infeasible face assigned `+infinity`. Compactness attains every finite
minimum. Then

```
D_U(P)=P  iff  mu_F(P)<=U for every face F  iff  tau(P)<=U.    (1)
```

Indeed, a rounded upper support equals the integer endpoint `u_i` exactly
when the unrounded maximum equals `u_i`, since it is at most `u_i`.
Compactness makes this equivalent to a cutoff-feasible point on that face.
The lower face is identical with minimum/ceiling in place of maximum/floor.
For a singleton coordinate the two faces coincide; duplication is harmless.
Empty cutoff relaxations or empty rounded intervals cannot be fixed nonempty
boxes. This proves (1), which specializes the existing box-threshold result.

If `P=C(U0)` is nonempty, then **for all `tau(P)<=U<=U0`, `C(U)=P`**.
The smaller-cutoff closure lies in `P` by cutoff monotonicity; `P` itself is
fixed by (1) and so lies in that closure. Below `tau(P)`, it must change or
become empty. Equality belongs to the old box. For an upper integer endpoint
`p`, excluding its face removes the value `p` and allows the bound `p-1`;
an arbitrarily small strict continuous support change is therefore enough.

### Certified intervals and dual envelopes

Suppose each face has a feasible point of value `a_F`, and a certified lower
bound `d_F<=mu_F`. Then

```
max_F d_F <= tau(P) <= max_F a_F.                            (2)
```

At `U>=max a_F`, skip the entire operator on `P`, including future rounds.
At `U<max d_F`, at least one integer event is certain. Between these bounds,
the cache is unresolved. At equality `U=d_F`, a lower certificate alone
does not exclude the face. An absent primal face witness proves nothing.

For a rational LP `Az<=b` and signed face `q^Tz=p`, every exact pair

```
lambda>=0,  eta unrestricted,  eta*q-A^T lambda=c
```

gives `mu_F >= c0-b^T lambda+eta*p`: for a feasible face point,
`c^Tz=eta*p-lambda^TAz >= eta*p-lambda^Tb`. The maximum of any finite
pool of these constants is valid. A verified infeasibility certificate
can instead establish `mu_F=+infinity`. For a frozen matrix, the usual
support upper bound `h_q(U)<=alpha+beta*U`, `beta>0`, supplies the same
event certificate when `U<(p-alpha)/beta`. This is existing Lagrangian
variable-bound reasoning. Taking more certificates improves its lower
envelope; it does not prove completeness of an incomplete pool.

On a nonempty bounded face LP, LP duality supplies an attaining dual solution,
so complete face primal/dual data make (2) exact. Finding those data can cost
as much as a face LP per direction. If rebuilt coefficients change, certify
the dual equations again; this note does not bypass the prior paper's
coefficient-change warning. The finite envelope is a validity mechanism,
not the main new candidate.

## 4. IE-2: strict face deletion without an epsilon

Call a nonempty integer box `Q` **strictly supported at t** if every one of
its faces has a point in `R(Q)` with `v<t`. The points may differ between
faces and may have fractional values on other integer coordinates.

On a current integer box `P`, calculate every `mu_F(P)`. Delete exactly one
integer layer at every face satisfying `mu_F(P)>=t`: increase that lower
endpoint by one or decrease that upper endpoint by one, simultaneously.
If an interval becomes empty, stop with empty. Otherwise rebuild on the new
box and repeat until no face qualifies. Call the terminal result `H_t(P)`.

**IE-2.** `H_t(P)` is the greatest strictly supported integer box contained
in `P`, or empty when there is none. It is computed finitely. Replacing the
test `mu_F>=t` by `mu_F>U` computes the greatest closed-cutoff fixed integer
box contained in `P`.

**Proof.** Consider any strictly supported `Q subset P`. If a deleted upper
face of `P` also met `Q` at its upper endpoint, that face's strict witness in
`R(Q) subset R(P)` would have objective below `t`, contrary to
`mu_F(P)>=t`. Thus the upper endpoint of `Q`, being integer, is at most
`u_i(P)-1`. The lower face has the same argument. Hence each simultaneous
deletion preserves every strictly supported `Q`. Induction preserves all
such boxes throughout the procedure. Every strict nonempty deletion reduces
integer width, so the procedure terminates. Its nonempty terminal box has
`mu_F<t` on every face. Each finite minimum is attained, so it is itself
strictly supported and contains every other such box. If it is empty, the
preservation argument proves none existed. For the closed-cutoff variant,
replace strict witnesses `v<t` by `v<=U` and the deletion condition by
`mu_F>U`. The same argument and (1) finish the proof. QED.

The procedure is intentionally one-layer-at-a-time. It can be much slower
than a support LP that jumps across a long integer interval. Its value here
is the exact one-sided boundary treatment and the amortized bound across
all cutoffs, not a claim that peeling is always a good numerical algorithm.

## 5. IE-3: a shared exact path for all decreasing cutoffs

Fix any finite starting cutoff `U0`. First apply the closed-cutoff variant
of IE-2 to `B0` to obtain `P0=C(U0)`. If empty, all smaller cutoffs are
empty. Otherwise reuse the exact face values already calculated on `P0` and set

```
t1=tau(P0),  P1=H_t1(P0).
```

If `P1` is nonempty, repeat with `t2=tau(P1)` and `P2=H_t2(P1)`, and so on.

**IE-3.** This algorithm constructs all values of `C(U)` for `U<=U0`.
Successive nonempty output boxes are strict nested subboxes, the event
cutoffs strictly decrease, and the intervals are

```
C(U)=P0      for t1<=U<=U0,
C(U)=Pj      for t_(j+1)<=U<t_j  (j>=1),
C(U)=empty   for U below the final event.
```

There are at most `W(P0)+1` transitions, including the final empty one.
Computing every face minimum only once per visited box, including the
initialization from `B0`, requires at most `2n(W(B0)+1)` face LP queries.
No coordinate-support LP query or numerical epsilon is needed. The face LPs
are still full optimization problems.

**Proof.** A strictly supported integer box `Q` at `t` has finitely many
strict face witnesses. The largest of their objective values is some
`s<t`; these witnesses make `Q` fixed at every cutoff `U>=s`. Conversely,
any fixed integer box at `U<t` is strictly supported at `t`. Therefore the
greatest strictly supported box is exactly the eventual value of `C(U)`
as `U` approaches `t` from below. This eventual value exists without a
continuity assumption: the finite family of integer boxes, ordered by the
monotone cutoff response, has only finitely many different values.

More explicitly, when `P=C(V)` and `t=tau(P)<=V`, every strictly supported
box in `B0` at `t` is fixed at some `s<t<=V`, hence is contained in `C(V)=P`.
IE-2 consequently computes the greatest such box globally, not merely inside
an incorrectly restricted search domain. Write it `Q=H_t(P)`. At least one
face of `P` has `mu_F=t`, so `P` is not strictly supported and `Q` is a strict
subbox or empty. If `Q` is nonempty, IE-2 gives `tau(Q)<t`. For any
`tau(Q)<=U<t`, `Q` is fixed and thus lies in `C(U)`. Conversely, `C(U)` is
fixed at `U<t`, so it is strictly supported at `t` and is contained in `Q`.
Thus `C(U)=Q` on precisely the claimed next interval. At `U=t`, (1) keeps
`P` fixed and cutoff monotonicity gives `C(t)=P`.

If `Q` is empty, any nonempty `C(U)` for `U<t` would supply a strictly
supported box, contradicting IE-2. Thus emptiness persists for all smaller
cutoffs. A strict nonempty inclusion consumes at least one integer width
unit, so at most `W(P0)` such transitions can precede the one empty event.
Eventually the process must reach empty: a nonempty terminal box has a
finite attained `tau`, and is not strictly supported at that value.

For the query bound, maintain all computed face values on the current box.
Initialization deletes endpoints at faces with `mu_F>U0`. On an accepted
closed-cutoff box, those same stored values define its next `t=tau(P)`.
At that event delete faces with `mu_F>=t`, recompute on each new nonempty
box, and continue until all face values are below `t`. These newly stored
values immediately define the following event. No box is queried twice.
Across initialization and the whole path, every visited nonempty box after
the first strictly reduces width, so there are at most `W(B0)+1` such
boxes, each with `2n` face queries. Infeasible face LPs return `+infinity`
and require no change to the argument. QED.

This can also be seen as a minimax description of the final integer-closure
nonemptiness threshold:

```
theta = min { tau(Q): nonempty integer-endpoint Q subset B0 }.
```

If all `tau(Q)=+infinity`, every finite-cutoff closure is empty. Otherwise
`C(U)` is nonempty exactly for `U>=theta`: the finite minimum is attained;
(1) supplies a fixed box above it; and every nonempty closure itself supplies
a box in the minimization. This is a characterization, not a recommended
enumeration algorithm. It says nothing about original integer feasibility.
An empty closure can result from rounding even when the initial continuous
cutoff relaxation is feasible.

## 6. IE-4: compact storage, cost, and replay

Store `P0`, the event thresholds, and the endpoint changes between successive
output boxes. Each nonempty changed endpoint consumes at least one unit of
width; encode the size of a jump as an integer, rather than writing its
individual deleted values. There are at most `W(P0)` such changed-endpoint
records and one terminal empty marker. The event word therefore uses
`O(n+W(P0))` scalar/index entries. This is a representation of the answer;
retaining all proof certificates can require much more storage.

For an explicit `m`-row, `d`-variable LP, a finite face value can be checked
with one primal face point and one matching dual point from §3. An infeasible
face has a Farkas certificate `lambda>=0`, `eta` free, with
`A^T lambda+eta*q=0` and `b^T lambda+eta*p<0`: multiplying the inequalities
and face equality would give `0<0`. Thus retaining certificates for every
query can use `O(n(W+1)(m+d))` rational entries when `m,d` are uniform bounds.
Exact dot products, signs, feasibility, and equal primal/dual values verify
the finite answers; Farkas identities verify infeasible ones. The small
event word is not a claim of equally small proof storage. The query bound
assumes an exact LP oracle returns its primal/dual or infeasibility evidence;
constructing and checking that evidence is charged to the query's bit cost.

For `J` decreasing incumbent cutoffs, start with the word's current box and
advance past an event **only when `U<t_event`**. A single new cutoff can cross
several events. Every event is consumed at most once, and each cutoff needs
one additional comparison to learn that no further event is crossed. Replaying
the word and reporting changed endpoints costs `O(J+n+W(P0))` scalar
operations/comparisons and performs no LP solves. Materializing a full
`n`-coordinate output at every call adds `O(Jn)` output work. It reproduces
the specified exact closure, including cascades, not merely independent
coordinate projections on the initial box.

Computational premises and limits:

* Let `N_*` bound the explicit binary encoding length of any LP `R(P)` and
  of a face equality, and include the starting cutoff `U0` in this bound.
  Suppose each `R(P)` can be generated and its scope
  verified with charged work. An exact rational LP algorithm gives a bound
  of `2n(W+1)` times its worst query cost, plus generation, certificate
  verification, and bookkeeping on at most `W+1` boxes. If LP generation,
  any required scope validation, exact LP solution/certificate production,
  and certificate verification all cost `poly(N_*)`, this is
  `O(n(W+1) poly(N_*))` bit work. A uniform polynomial bound on `N_*` in
  the original input size is an extra premise, not automatic for an arbitrary
  relaxation generator.
* Rational LP optimum values have polynomial encoding length in their
  explicit input size, for example by a basic optimal solution and Cramer's
  rule after clearing denominators. Thus exact comparisons do not conceal a
  real-number oracle. Evaluating `J` incoming rational cutoffs also costs
  at least their input bit length; the scalar replay bound is not a unit-cost
  bit bound for arbitrarily long incoming numbers.
* `W=sum(u-l)` may be exponential in the binary input length. For binary
  variables `W<=n`, giving at most `n+1` events and `2n(n+1)` face queries.
  For a huge general-integer domain, full construction is inappropriate;
  use a lazy, budgeted prefix and report the remainder as unresolved.
* Identifying one exact next event can cost `2n` face LPs, comparable to a
  round. The common path avoids repeated solves on unchanged cutoff intervals;
  it does not make its certificates free. A new endpoint solve can produce
  useful duals even when the immediate box is unchanged.
* Comparisons with `J` fresh complete rounds concern LP **counts** under an
  explicitly chosen baseline. They do not compare face-LP and endpoint-LP
  effort, warm starts, or native Lagrangian propagation. No net time saving,
  search-node reduction, or solver speedup follows.
* A changed family, added row, branch domain, or changed continuous bounds
  invalidates exact replay unless separately justified. For a restricted
  branch or strengthened family with compatible lifted coordinates, the
  same objective/cutoff, and `R_new(Q) subset R_old(Q)` on every common
  subbox, the old closure is an outer box for the new closure by monotonicity;
  it need not be fixed for the new operator. Intersect with a branch domain
  when applicable. Other family/domain changes require a separate containment
  or original-point validity argument. Purely continuous bound updates can have a continuum of answers
  (`R=[0,1]`, `v=x`, upper bound `min(U,1)`), so the finite-path theorem
  does not extend to those updates.

## 7. IE-5: boundaries and examples

**Sharp event count and bit limitation.** Take one tracked integer variable,
`R([l,u])=[l,u] subset [0,N]`, and `v=x`. Then `C(U)=[0,min(N,floor U)]`
for `U>=0`, and empty for `U<0`. Starting at `U0=N`, the distinct events
are `N,N-1,...,0`, exactly `W+1`. At event `k`, value `k` remains; it
disappears strictly below `k`. Encoding `N=2^b` uses only `O(b)` bits but
requires exponentially many explicitly listed events. This rules out a
bit-polynomial bound for the general explicit event word, not a succinct
formula for specially structured instances such as this one.

For binary sharpness, use `[0,1]^n` and
`v=sum_i 2^(i-1) x_i`. Its successive events are
`2^(n-1),...,2,1,0`; one coordinate fixes at each positive event and the
last event is empty. Every upper face is cheapest with all other variables
zero, and every lower face has value zero, which proves the claim.

**A cascade that independent initial frontiers miss.** Let both `x,y` be
binary, relax them to `[0,1]^2`, impose `x<=2y`, and minimize `v=y`.
On the initial box the upper-face minima are `1/2` for `x` and `1` for
`y`. Nevertheless the complete integer closure is

```
[0,1]^2   for U>=1,
{(0,0)}   for 0<=U<1,
empty     for U<0.
```

For `U<1`, the rounded maximum of `y` is zero; rebuilding then forces
`x=0`. At `t=1`, strict peeling first deletes `y=1`, then deletes `x=1`.
The local `x` frontier at `1/2` never becomes an event of the full closure.
Thus a shared path must account for cascades, not simply collect initial
coordinate thresholds. At `U=1` both upper faces remain feasible.

**Nonempty closure is not original feasibility.** On binary `[0,1]^3`,
impose `x1+x2+x3=3/2` and let `v=0`. Each upper face has a witness with
the other two values `1/4,1/4`; each lower face has a witness with the other
two values `3/4,3/4`. Hence `tau=0` and `C(U)=[0,1]^3` for `U>=0`,
although no binary point satisfies the equality. Below zero the relaxation
itself is empty. Every statement here is about this OBBT/rounding closure.

**A rebuilt family is permitted.** For integer `x in [0,4]`, use the square
lift `s` with `0<=s<=16`, endpoint tangents
`s>=2l*x-l^2`, `s>=2u*x-u^2`, and secant
`s<=(l+u)x-lu`; minimize `s`. Endpoint faces force `s=l^2,u^2`.
The exact path from cutoff `16` has events `16,9,4,1,0`. All intermediate
face calculations use their rebuilt rows. This is an illustration of IE-3,
not a new McCormick or contraction example.

## 8. IE-6: what a cache or endpoint-free method cannot claim

**Same cache, different events.** For `a in {1/4,3/4}`, consider
`R_a={(x,y) in [0,1]^2:y>=a*x}`, tracked binary `x`, objective `y`.
At `U0=1`, both have the same old upper-support primal witness `(1,1)`,
same exact old support `1`, same dual certificate from `x<=1` with zero
cutoff multiplier, and same objective-optimal witness `(0,0)` with value
zero. Store the common pool `{(0,0),(1,1)}` and these dual certificates.
The exact next upper event is nonetheless `a`. At `U=1/2`, one model
retains `x=1` and the other fixes `x=0`, since the upper-face objective
minimum is `a`. Thus this cache, even with exact old optimality, cannot
determine the event. The full row data differ and expose `a`; this is an
information limit on the named cache, not indistinguishability of the full
inputs or a computational hardness result.

**Exact endpoint exclusion contains bounded LP feasibility.** Given an
arbitrary rational bounded LP feasibility problem
`z in [L,H], A z<=b` with a nonempty rational box, choose any rational box
point `z0`, and set `M_j=max(0,A_j z0-b_j)`. Build the compact relaxation

```
0<=x<=1,  z in [L,H],  A_j z<=b_j+M_j(1-x) for every row j,
v=0, U=0,
```

with tracked binary `x`. It is nonempty at `(0,z0)`. The face `x=1` is
feasible exactly when the original bounded LP is feasible. Consequently,
at this cutoff the rounded upper bound on x is zero exactly when that LP
is infeasible. The exclusion can occur during initialization; this is not
a lower bound for finding a later finite cutoff event. All
new data have polynomial encoding length; row generation is polynomial
rational arithmetic. This is an exact reduction, not a claim that LP is
NP-hard or that every method must literally call an LP solver. It shows
that a generally complete event oracle must be capable of resolving such
feasibility questions. Our face minimizations move the objective, not the
underlying difficulty, and only reuse makes their acquisition plausible.

## 9. Failed routes and strongest next direction

1. **Rename the finite-pool cutoff frontier.** Rejected: already proved in
   the paper. Inverting its coordinate response at an integer endpoint is a
   specialization, and when the target is a face, convex mixing does not
   lower the minimum stored face-objective value.
2. **Use a finite stored dual envelope as an exact frontier.** Rejected
   without coverage or a matching primal certificate. A valid lower event
   threshold can be strictly below the true threshold. A zero old cutoff
   multiplier gives no no-event guarantee; this already has a local example.
3. **Track each coordinate's first event once.** Rejected by the `x<=2y`
   cascade. New integer bounds change the relevant face problems even when
   every original linear row is unchanged.
4. **Infer feasibility or speed from the event word.** Rejected: the parity
   example gives a nonempty closure with no integer feasible point, and the
   prior experiment/closeout already refutes the inference from LP counts to
   solver performance.
5. **Claim polynomial preprocessing for general integers.** Rejected by
   the explicit `[0,2^b]` path. Symbolic compression may help special classes;
   the present event word does not guarantee it.

The strongest next direction is **lazy exact event acquisition on binary or
small-width integer blocks**, using native primal points for the upper side
of (2), native Lagrangian certificates for its lower side, and an exact face
solve only for an unresolved bottleneck. The full-path theorem supplies an
answer-size and total-query target; it does not yet show that the path is
cheap to discover from native data. A useful follow-up would prove a sparse
dependency condition under which changing one integer endpoint requires
rechecking only a small set of face certificates. Dependency must follow
from valid row/certificate supports, not merely observed numerical activity.
That structural locality claim is **not proved here**. It is a more promising
cost question than adding an undifferentiated pool of dual vectors.

Before implementation or promotion of any candidate, obtain the required two
independent mathematical reviews, including the strict boundary proof,
initialization/query count, rebuilt-family premises, certificate bit lengths,
and all counterexamples. Then compare against native Lagrangian propagation
with acquisition and replay overhead charged. No integration was performed.
