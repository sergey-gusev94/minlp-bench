# Current reviewed status

FER0–FER4 and every supporting proof, helper, example and cost claim
have two completed fresh full independent reviews:
[A](../../reviews/floor-after-envelope-rebuild-a-r1.md) and
[B](../../reviews/floor-after-envelope-rebuild-b-r1.md). Both verified the
sole live cost-wording correction. All 11 frozen files, ten other live
files and 15 source pins match. RECONCILIATION.json records the complete
diff and hashes. Author-time 0/2 labels are historical; coverage is 2/2.

This is a generic three-variable example, not a retained PQ instance.
The original model has w=q*y, 2w=y, 5y<=6q and unit boxes, with objective
f=-y. Its exact minimum is -3/5. An original incumbent supplies U=-1/2,
and the original-valid floor f>=-5/8 is deliberately nonsharp.

With nominal McCormick planes, the entire q projection is [5/12,3/4]
with or without that floor. Installing the already-implied y>=1/2 box
alone changes no cutoff-feasible point. Rebuilding all four planes at
that lower endpoint changes the no-floor projection to [5/11,2/3].
Adding the same floor then changes it to [5/11,5/8]: upper support
improves by exactly 1/24. The floor already improves the nominal LP
objective by 1/8; the new effect is on q support. The rebuilt-floor
original objective gap remains exactly 1/40.

Scaling the rebuilt upper witness toward its old zero origin gives
(2/3,5/8,5/16). It satisfies the positive y lower bound and every other
row, but violates the new LL plane by 1/48. The companion zero-section
preservation statement covers q-only restrictions and zero-admitting
upper bounds, with distinct-product and fixed-side-row premises.

The example requires revalidation after changing partner envelopes.
It does not contradict FP at its fixed state or show installation-order
dependence for identical final constraints. Implied-bound propagation,
envelope rebuilding and fixed-family warnings are established antecedents,
including the reviewed EC example. No solver savings, publication priority
or effective partner bound on sppb0pq is established. Substantive changes
need a fresh full pair. The separate
[reviewed lower-support screen](../retained-coupled-lower-image/CURRENT.md)
retains its own zero-section and matched-state premises.
