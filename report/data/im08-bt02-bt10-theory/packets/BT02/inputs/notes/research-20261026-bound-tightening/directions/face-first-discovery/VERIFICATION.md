# Targeted checks for FD0--FD4

Candidate version: main.md plus check_exact.py, 2026-10-26. Author checks
only; two independent mathematical reviews are still required.

Command actually run after adding FD4:

```
python3 -B research-20261026-bound-tightening/directions/face-first-discovery/check_exact.py
```

Exit status 0. Results:

- 300 finite monotone-oracle families, with 206 successful subpools enumerated:
  face-first greatest box, full-subpool recovery, tie ordering and call bound
  passed.
- 90 actual two-square McCormick systems with arbitrary-sign linked rows and
  a dense cutoff, with 184 successful subpools enumerated: passed. Feasibility
  uses an independent tiny two-dimensional vertex test, not a solver.
- Affine-infeasible interior point, tied faces, empty/singleton and zero-width
  fixtures: passed.
- 90 monotone-cost families at 268 exact threshold and between-threshold
  comparisons: FD4 box history agrees with exhaustive full-subpool enumeration.
- 24 actual two-square McCormick systems at 82 threshold comparisons: passed.
- Box-history versus infeasible interior-point boundary: passed.

Finite numbers use Fraction arithmetic. Infinity is a comparison sentinel
for infeasibility, not a floating-point approximation to a finite value.
The checker implements the simple proof algorithm with set scans, not the
sorted-list complexity implementation. It therefore does not benchmark or
empirically verify FD3's data-structure complexity. The source proof counts
pointer advances explicitly. General correctness rests on proofs and review,
not these finite fixtures.

Local source check: read the existing `discover_protected_box` implementation
in research-20261003-adaptive-obbt/theory/certificates.py, lines 270 onward.
It proposes endpoint points and checks their joint hull; it is not the
face-first deletion algorithm on an arbitrary retained reservoir. Targeted
text searches of the earlier adaptive-OBBT theory/manuscript and structural-
oracle theory found no exact matching face-first peeling contract. This is
limited local comparison, not a literature-completeness or priority claim.

An initial broad local text search included generated solver snapshots and
was terminated; its truncated output is not evidence of novelty. The source
comparison uses the scoped primary files just identified. No external source,
project-wide verification or CI inspection was used.
