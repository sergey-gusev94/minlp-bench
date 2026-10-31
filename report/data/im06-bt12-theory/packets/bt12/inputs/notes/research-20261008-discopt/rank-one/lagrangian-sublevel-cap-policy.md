# Choosing a quadratic sublevel from the enumeration cap

Status: optional source-and-algebra proposal, 8 October 2026. No numerical
execution, new example calculation, implementation, or solver call was run.
This extends the threshold discussion in
[the Lagrangian minorant note](lagrangian-integer-sublevel-candidate.md).
It does not change that note's proposed first seed-based entry. No novelty
claim is made: event ordering and ellipsoid enumeration have substantial
precedent, and a separate literature audit is in progress.

**Decision to investigate:** a finite integer box and a fixed positive
definite minorant permit exact threshold selection using coordinate-entry
events. The last affordable rectangle is well-defined. There need not be a
largest affordable closed rational threshold. An open-sublevel argument at
the next event resolves that distinction without an arbitrary epsilon.

## Events and the first nonempty rectangle

Assume the complete rational proof

\[
G(x)=\gamma+(x-c)^TQ(x-c)\le F(x)\quad(x\in S),
\quad Q\succ0,\quad S\subseteq B\subset\mathbb Z^n
\]

from the base note, with nonempty finite interval box
\(B=\prod_i\{\ell_i,\ldots,u_i\}\) and
\(h_i=(Q^{-1})_{ii}>0\). Define, for each integer coordinate in its box,

\[
a_i(k)=\gamma+\frac{(k-c_i)^2}{h_i},\qquad
D(T)=\prod_i\{k\in[\ell_i,u_i]\cap\mathbb Z:a_i(k)\le T\}.
\tag{1}
\]

These are exact rational event values. The coordinate inequality proves
that \(D(T)\) contains every original-feasible point with \(F\le T\).
Each coordinate set is an interval, and \(|D(T)|\) is nondecreasing in
\(T\). An event is a coordinate entering its interval, not necessarily a
lattice point on the actual ellipsoid boundary.

Let \(k_i\) be any nearest box integer to \(c_i\), obtained by exact
rounding and clipping, and put

\[
T_0=\max_i a_i(k_i).
\tag{2}
\]

This is the first event value at which all coordinate intervals are
nonempty. Include all ties, including two equally near integers in one
coordinate. Earlier coordinate events can already have expanded other
intervals substantially, so \(D(T_0)\) need not fit the cap. Also
\(G(x)\ge T_0\) for every box integer: each coordinate lower bound on
\(G\) is at least its nearest-integer event value. Thus \(F\ge T_0\) on
\(S\), even without enumeration. Equality is possible; this is a
non-strict floor.

## Grouped event selection

Fix the prospective Cartesian point cap \(C\ge1\). Compute the exact
intervals at \(T_0\) and their product cardinality before walking points.
If it exceeds \(C\), no nonempty closed rectangle \(D(T)\) is affordable.
Record that outcome; the completed floor \(T_0\) remains valid. No partial
choice among tied entering coordinates represents the rectangle in (1).

Otherwise retain the current intervals. The next possible event for each
coordinate is at its immediate left or right integer neighbor still inside
the finite box. Take the least of these at most \(2n\) exact values, group
**all** equal values across both sides and coordinates, and form the
prospective new widths. Convexity of squared distance ensures these neighbor
events expose the full next layer; no distant integer enters earlier.
Accept the whole group only if the new Cartesian product is at most \(C\).
Use exact division-based cap checks rather than an overflowing machine
product. Decline the group as a whole otherwise.

Every accepted group after initialization increases the positive integer
Cartesian count by at least one. Thus at most \(C\) groups, including the
first rejected group, need inspection after a nonempty affordable start.
Simple scans give \(O(nC)\) rational comparisons and scalar operations,
besides setup and the initial exact endpoint computation. This bounds
operation count, not wall time: centers, inverse diagonals, squared
differences and event comparisons still require explicit bit/work limits.
There is no traversal of every integer in a huge declared box.

If a group first exceeds the cap at event \(E\), the retained rectangle is
exactly

\[
D^-_E=\prod_i\{k\in[\ell_i,u_i]\cap\mathbb Z:a_i(k)<E\}.
\tag{3}
\]

It has at most \(C\) points. The same description applies to a failure at
the initial event \(E=T_0\), when \(D^-_E\) is empty. If \(\tau<E\) is the
last accepted event, then \(D(T)=D^-_E\) for every
\(T\in[\tau,E)\). This interval has no largest rational threshold.
Calling \(E\) the largest accepted closed threshold would incorrectly add
the rejected boundary points.

If all box coordinates are included before any cap rejection, the domain
is the entire finite box and there is no next event. Record this case
separately; do not invent an infinite rational threshold. Complete original
classification of the whole box can determine its exact feasible minimum,
or prove infeasibility if every box point is conclusively rejected. That
last conclusion uses complete original-box coverage and is not the
empty-sublevel inference from the base theorem.

## The open-sublevel conclusion at the rejected event

For every \(x\in S\setminus D^-_E\), some coordinate has
\(a_i(x_i)\ge E\). Therefore

\[
F(x)\ge G(x)\ge a_i(x_i)\ge E.
\tag{4}
\]

Consequently every feasible point with \(F<E\) lies in \(D^-_E\).
After complete original-objective and original-membership classification
there, including domains/types and all rows:

* A verified feasible minimum \(V\le E\) in \(D^-_E\) is an exact global
  optimum. Outside points cannot improve it by (4). Equality \(V=E\) is
  allowed even though some outside feasible points may also attain \(E\).
* If no enumerated feasible point has \(F<E\), the non-strict floor
  \(F\ge E\) holds. A separately verified feasible point at exactly
  \(E\) also proves attainment. Without a witness, do not assert
  infeasibility or the strict inequality \(F>E\).
* An enumerated feasible point with \(F>E\) is only a primal witness.
  Empty or fully rejected \(D^-_E\) has the same floor conclusion, because
  the original feasible set can have points at or above \(E\) outside it.

The useful strict/non-strict distinction is deliberate. Closed sublevel
classification at \(T\) with no feasible \(F\le T\) proves \(F>T\).
Open localization before a rejected event proves only \(F\ge E\).
Publishing an epsilon-shifted threshold is unnecessary and can lose the
stronger exact non-strict endpoint.

The base note's complete-objective/possibly-feasible rule also applies with
\(E\) in place of \(T\) and \(D^-_E\) in place of \(D\); retain unresolved
points as possible. For a first implementation, complete exact classification
is simpler. A partial Cartesian walk never licenses its best seen objective
as a lower bound. A partial event search does not establish the first rejected
event. It may retain only already completed floors and a separately proved
coverage result; the smallest policy may simply decline the unfinished part.

## What is and is not optimized

For this fixed minorant and coordinate-rectangle representation, the policy
finds the largest affordable nested rectangle and its next exact event.
It does not maximize an objective bound over multipliers, choose the best
ellipsoid orientation, minimize runtime, or promise an optimizer inside the
cap. A larger rectangle costs more row/objective evaluations and can still
produce only a weak floor. A unit point cap can fail at a simultaneous first
event. Different surrogates need separate fixed proposal accounting, with
their valid floors combined by maximum rather than addition.

A prospective entry must freeze whether it compares this event policy with
the base seed policy; it must not replace a disappointing completed arm
after observing outcomes. Distinct controls should cover clipped box ends,
two-sided and cross-coordinate ties, a first-event cap jump, exact event
attainment by an unenumerated boundary point, full-box termination, and
resource refusal before the rejected-event proof is complete. No such
controls have been executed for this note.
