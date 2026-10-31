# Local antecedents and unresolved value

2026-10-26. Source comparison, not mathematical review or publication priority.
No network or source acquisition. The parent read these local passages:

- `paper-adaptive-obbt/sections/certificates.tex`, `eq:mccormick-gap`,
  `lem:reference-family`, `thm:protected`: graph-exact inclusion, nesting,
  persistent primal witnesses and value ceilings are antecedents.
- `research-20261026-bound-tightening/directions/objective-benefit/main.md`,
  T1 and especially T5: a fixed complete input point has an exact LP
  characterization of common lifted witnesses. MB1 permits the selected
  input coordinates themselves to vary while fixing their complement.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R2--R5:
  current filtering, protected boxes, constrained sensitivity/repair and
  residual accounting remain antecedents, not displaced by this construction.
- `literature/papers/foulds1992-a-bilinear-approach-to-the/fulltext.md`,
  Sections 3--5: bilinear LP envelope models, primal feasible-point search,
  successive linear programming and bookkeeping of LP burden are old.
  The parent directly inspected the model/method and the closing Section 5
  feasible-solution discussion. No claim that fixing a block makes a
  biconvex model linear is new.
- `literature/papers/khayyal1983-jointly-constrained-biconvex-programming/paper.md`
  is only an **unread metadata record**: access none, no retained full text.
  Its title is relevant but cannot substantiate a theorem-level comparison.
  No attempt was made to retrieve it.

A bounded search for independent-set/block-fixing terminology in the named
adaptive OBBT sources did not find the full MB1 output contract. That search
does not establish absence from the repository or published literature.
The recognizable ingredients are elementary block fixing, affine
substitution, LP optimization and the earlier witness-persistence induction.
The candidate increment is a useful larger certificate class: one block LP
optimizes the selected inputs themselves and certifies their entire future
OBBT objective ceiling, while allowing untouched lifts to stay relaxed.
Here larger means relative to T5 at one fixed original supplied input.
T5 already accepts a different input proposal, so every movable witness is
also an ordinary T5 witness at its chosen point. The increment is a block LP
producer/optimizer, not a stronger general protection theorem. Both first
review reports correctly retain this strong baseline and the unresolved
contribution objection.

There is no solver evidence. MB-X1 removes the affine-fixed-input feature
of earlier fixtures, but its repair is still an elementary ratio after
fixing the complement. It establishes strict class inclusion, not advantage
over strong cheap native repair. Whether the generic block LP repays its
cost, and how to find a good block/complement without many failed solves,
remain material open objections. If reviewers find a direct prior, record
it and narrow the contribution instead of relabeling old block optimization.

## Parent source reconciliation after the r2 pair

The parent read the retained primary passages below directly; no links were
followed. Both comparisons were requested in the r1 reports and repeated
by r2 B. They strengthen the baseline comparison, without changing MB.

- `literature/papers/caprara2010-global-optimization-problems-and-domain/fulltext.md`,
  §4, pp.128--130, fixes the selected variable to define its restricted
  relaxation/value function and remove its nonlinearities. Section 5's
  ISDR/NRDR equivalence requires its explicit hypotheses. MB instead fixes
  the complement, optimizes the selected inputs and recourse in one lifted
  LP, and produces a common future witness. It proves no iterative-limit
  equivalence. Fixed-variable substitution and restricted value functions
  are established antecedents.
- `literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
  §3.2, permits any cutoff-feasible relaxation point for primal filtering
  and produces filtering points by LP optimization, beyond the original
  relaxation solution. Remark 5 separately explains that an OBBT call
  without an endpoint improvement can still yield a useful Lagrangian
  variable bound; its simplex filtering policy accounts for that tradeoff.
  MB must therefore be compared with arbitrary native proposals and their
  T5 verification, and with the dual information forgone by skipping calls.
  Neither source establishes that MB's generic LP producer pays for itself.

The complete r2 mathematics now has two terminal independent passes. The
unchanged ratio-repair baseline and unresolved practical-value objections
remain in force; see `../../reviews/ACCEPTED.md`.
