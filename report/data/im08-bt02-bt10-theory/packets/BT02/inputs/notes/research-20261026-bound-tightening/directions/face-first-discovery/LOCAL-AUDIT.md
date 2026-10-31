# Additional local comparison with consistency algorithms

This is a source-comparison note written after freezing the r1 mathematical
package. It does not change the frozen proof statements and is not a new
independent mathematical review. The current reviewer pair covers the frozen
package. Publication novelty remains unresolved.

The idea of checking supports at bounds is established constraint programming.
FD1 should not be described as a new general bound-consistency principle.
The following retained primary sources make that boundary more explicit than
the first candidate note did.

- `literature/papers/bordeaux2011-the-complexity-of-integer-bound/fulltext.md`,
  Section 2, Definitions 2--4: bound consistency requires supports at each
  lower and upper endpoint; the common fixed point is a greatest Cartesian
  product preserved by the propagators. Section 1 distinguishes explicitly
  listed finite domains from integer intervals whose width can be huge.
  FD's k is the number of explicitly supplied projection records, not a
  binary-encoded integer width. Its polynomial-in-k result must not be
  advertised as resolving that paper's integer-propagation complexity issue.
- `literature/papers/benhamou1999-revising-hull-and-box-consistency/fulltext.md`,
  Sections 3.2 and 4.1--4.2, Algorithms 1 and 5, Propositions 2 and 5:
  narrowing, reinvocation after relevant domain changes, confluence and
  extremal quasi-zero searches are classical. Approximating a relation by
  a box and computing an order-independent narrowing result are antecedents.
  The retained text has missing displayed formulas in a few definitions;
  the algorithm prose and stated propositions were read, rather than
  reconstructing absent equations as if the source supplied them.
- `literature/papers/faltings1994-arc-consistency-for-continuous-variables/fulltext.md`,
  Section 3, Theorem 3.2: exact continuous tree consistency is achieved by
  upward and downward refinements, with `2(n-1)` REFINE applications for
  the stated binary total-constraint model. This is important prior context
  for witness/forest oracles. It is not a new tree-propagation principle
  supplied by this research program.
- `literature/papers/lebbah2005-a-rigorous-global-filtering-algorithm/fulltext.md`,
  Introduction and the Quad filtering algorithm: iteratively solving
  coordinate LPs, rebuilding quadratic linearizations using new bounds,
  and safely correcting floating-point filtering are established. No
  novelty is claimed here for iterative rebuilt OBBT or rigorous residual
  correction.

The proposed FD specialization has a different declared input and output:
the records are correlated full original projections; their auxiliary
coordinates may be repaired in a relaxation whose coefficients depend on
the common box. The target is the greatest **certifiable box obtainable
from that fixed reservoir**, with explicit finite repair/minimum-oracle
counts and an all-cutoff box history. It is not the greatest continuous
constraint-consistency closure over arbitrary values. These distinctions
state what must be compared; they do not prove that the specialization is
absent from all earlier consistency work.

The all-cutoff history and the distinction between a box certificate and
the full surviving subpool are currently the most promising parts to assess.
The finite deletion and face-support proof alone may be a straightforward
application of old bounds-consistency ideas. A substantial contribution
claim must survive that comparison and retain the exact-oracle setup and
large-reservoir qualification. There is no measured runtime evidence here.

All sources above were already in the repository. No external links,
downloads, dependency installs, project-wide checks or CI were used.
