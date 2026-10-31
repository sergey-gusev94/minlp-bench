Current parent status, 2026-10-26: the complete corrected r2 package has
two terminal independent mathematical passes. See
[ACCEPTED.md](../../reviews/ACCEPTED.md) for frozen hashes, scope and
remaining value objections. The author/development records below are
historical; their 0/2 labels describe snapshot-time status.

# Verification and review status

2026-10-26. All MB1--MB4, MB-X1/MB-X2 and every supporting claim are parent
candidates with **0/2 independent mathematical reviews** at snapshot creation.
Two distinct reviewers must examine the whole package, including costs and
examples, before promotion. Source comparisons are additional. No full
solver implementation, project-wide check or CI inspection was performed.

Actual parent command from repository root:

```
python3 -B research-20261026-bound-tightening/directions/movable-block-ceilings/check_exact.py
```

Exit 0. Checks: exact two-variable LP enumeration for MB-X1 and its
infeasible old fixed-input slice; eight replication value/count identities;
60 randomly seeded rational reduced-LP versus fixed-slice comparisons;
1,500 nested McCormick-fiber checks, including point collapse; selected
square/internal-edge nonconvexity identity; zero/singleton partner;
infeasible constant row; and the forest-to-cycle substitution example.
The random checks enumerate every vertex of their small bounded polytopes;
they do not constitute a general LP algorithm or a complexity proof.
Neither graph checking nor vertex enumeration is a solver integration.

The original-model optimum and old LP lower bound in MB-X1 have explicit
analytical proofs in RESULTS.md. The checker verifies the displayed fibers
and the reduced LP, not a six-variable general original optimization solve.
The r-fold checks are value/count identities, not enumerated r-block LPs.

Bounded local reads used rg and sed on the final adaptive manuscript,
the October 3 and September 22 theory directories, the current T5 note and
the named retained primary text. The Al-Khayyal--Falk record was confirmed
to be unread metadata without local full text. No missing source was fetched.

Unresolved: direct prior work for the output contract; strong practical
baselines; finding a useful selected set/complement; generic LP production
cost; and all independent mathematical review findings. The example's cheap
ratio repair is explicitly disclosed, so no LP runtime advantage is inferred.

## Parent response to the first full review reports

Both reports pass MB1--MB4 and the single-block examples within scope, while
finding the same omitted replicated cutoff. The live r-fold paragraph now
states U_r=r/2-1/4 and Lcert_r=r/2-5/16, as both independently prescribe.
The old unchanged cutoff 1/4 would make the r>=2 cutoff relaxation empty.
The live checker now verifies both corrected feasibility and that failure.
The parent reran the same targeted command after the correction, exit 0,
with the original counts and the added cutoff assertions passing. The r1
snapshot remains unchanged. This live correction and new assertion coverage
still need explicit review/version reconciliation before promotion; no blanket
acceptance is inferred from the review files alone.
The live quantifiers also explicitly require p and xbar in B and a finite
rational cutoff. This removes outside-domain vacuity rather than extending
the theorem. The source/value response now compares with T5 at any proposed
input, not only the original LP input; MB is a block producer for that class.
