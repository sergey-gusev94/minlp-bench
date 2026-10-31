# Current reviewed status

FP0–FP6 and every supporting helper, schema, example, operator/cache,
composition and cost claim have two completed full independent reviews:
[A](../../reviews/retained-coupled-floor-projection-a-r1.md) and
[B](../../reviews/retained-coupled-floor-projection-b-r1.md). Both also
verified the sole live implementation-cost clarification. All nine frozen
files, eight other live files and 25 source pins remain unchanged.
RECONCILIATION.json preserves the exact live RESULTS diff and hashes.
Author-time 0/2 labels are historical; current coverage is 2/2.

If a compact convex uncut model has a uniform feasible same-q section
(q,0) of objective zero, adding f>=T to f<=U with T<=min(U,0) preserves
the ENTIRE joint q projection. The full retained sppb0pq model satisfies
this schema for all 174 q and every q-bound subbox, with other bounds and
rows fixed. Exact q supports and prescribed exact serial/parallel q-OBBT
maps are therefore unchanged by the lower floor at matched states.
The economic minimum can increase: its new value is max(ell,T).

Already certified nominal support values transfer without new support
LPs: embed old outer certificates with zero price on the added row and
scale validated feasible primals while keeping q. Arbitrary old-floor
priced vectors, approximate row feasibility, changed upper cutoffs,
solver policies, LVB information and mixed flow-bound updates are not
covered by that literal cache statement. Four existing points preserve
114 old raw-endpoint directions; no new filters are claimed.

At the actual T=Lcert+4 the joint non-q projection strictly shrinks,
while the joint q projection stays equal. No individual non-q interval
is thereby proved tighter. Combining FP with the reviewed CP core from
a P-containing start preserves P across valid floors and genuine cutoffs;
q85-only bounds add zero objective gain at any fixed floor T>=V. This
composition uses no CTR premise and inherits no CP optional bound mask.

The O(H+N) bound is the indexed schema-validation contract. The concrete
helper's per-q pool-path rescans, parsing, sorting, hashes and JSON are
charged separately, as both reviewers verified. Convex scaling and prior
cutoff/cache principles are antecedents. No net runtime advantage, broad
model prevalence, new convexity theorem or publication priority is claimed.
Changes need a fresh full pair. The separately reviewed
[envelope-rebuild example](../floor-after-envelope-rebuild/CURRENT.md)
shows why a positive partner-bound rebuild needs revalidation. Its generic
example is not a retained-model extension of FP. The separate
[reviewed endpoint screen](../retained-coupled-lower-image/CURRENT.md)
adds every non-q lower support and eligible upper-bound states; it has
its own fresh full pair.
