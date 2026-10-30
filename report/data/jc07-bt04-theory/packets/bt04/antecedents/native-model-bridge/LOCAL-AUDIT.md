# Current review status

The full A/B r1 tasks are terminal with no pending child runs, and their
positive scoped mathematical reports are reconciled in
../../reviews/ACCEPTED.md. NB4(b)'s feasible-input assumption is now explicit;
no formula or checker changed. The author record below is historical,
including its original 0/2 labels. Mathematical review does not establish
publication novelty or practical superiority over the stronger baselines.

# Bounded local source and value audit

2026-10-26. Author comparison only. **Every proposed result and comparison
remains at 0 / 2 mathematical reviews.** This is additional source evidence,
not an independent mathematical review or publication-priority clearance.
No network, search service, download, dependency installation, or solver
execution was used. Paths below are repository-relative.

## Search scope and handling of local artifacts

Read root AGENTS.md and this study's AGENTS.md, PROGRAM.md, ASSESSMENT.md.
All writes are in directions/native-model-bridge. No children were spawned.
The first filename listing was too broad: a root-level `rg --files` with
filename globs traversed archived review trees and its output was truncated.
This was a discovery mistake; no listed generated solver/source file was
read. Subsequent discovery used explicit source roots and bounded output,
followed by focused `sed` reads. No broad content scan or generated solver
directory inspection followed. In particular, no CI status/logs or project
verification was inspected or run.

The focused searches were limited to the requested study directions,
paper-adaptive-obbt, research-20261003-adaptive-obbt,
research-20260922/iterated-obbt, results, notes, research-20260925, and
literature/papers. Primary files were discovered by filename before focused
reads. External URLs inside those files were not followed.

Artifact identity matters: the file named
`literature/papers/dey2015-analysis-of-milp-techniques-for/fulltext.md`
is a presentation, not the journal article. The selected
`haugland2014-the-hardness-of-the-pooling/fulltext.md` artifact opens as a
conference-program/abstract collection. Neither is used as a full primary
proof of a hardness theorem. Our general complexity boundary instead cites
the repository's explicitly proved pooling result, with its restrictions
retained. The proposed oracle and example proofs do not depend on hardness.

## Mandatory adaptive-OBBT comparison

- `paper-adaptive-obbt/sections/certificates.tex`, definition of protected
  box, `thm:protected`, `prop:fixed-box`, `cor:objective-ceiling`, and
  `sec:cert-cost`: persistence, objective ceilings, finite face witnesses,
  and the distinction between finding and checking are already present.
  NB3 applies those principles with a native exact repair algorithm. It
  does not introduce protection or finite certificate checking.
- Same file, `prop:round-check`, and
  `paper-adaptive-obbt/sections/algorithms.tex`: completed-round reuse
  already exists. NB1 discards old lifts and repairs the fixed projection;
  it is not a claim that old complete witnesses survive a rebuild.
- `paper-adaptive-obbt/sections/related.tex`, paragraphs on optimality-based
  range reduction and iterated domain reduction: feasible-point filtering,
  LVBs, greatest fixed points and repeated propagation are old.
- `paper-adaptive-obbt/sections/discussion.tex`, final scope paragraphs:
  a whole convex quadratic can defeat termwise-relaxation examples;
  formulation identity and whole-family nesting are essential. NB4/NB5
  therefore test actual whole local block hulls rather than compare only
  weak termwise errors. They do not claim robustness to a coupled full
  model hull, different PQ variables, or arbitrary new valid cuts.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R4,
  especially R3a/R3b and R4a/R4b: all-future objective witnesses,
  original-feasible sublevel points, and cutoff-dependent witness pools
  predate this direction. NB5's explicitly supplied physical face points
  are a stronger existing protection mechanism for that example. They
  undermine any claim of selective screening advantage there.
- `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, C1--C4
  and feasible-repair section: general dual/sensitivity/repair contracts
  predate NB1. Native bounded circulation discharges a different concrete
  feasibility premise, without assumed active bases or repair constants.
- `research-20261003-adaptive-obbt/literature/source-ledger.md` and
  `CLOSEOUT.md`, as mapped in objective-benefit/main.md: fewer LP calls
  are not solver speedup; directional solves may produce valuable duals.
- `research-20260922/iterated-obbt/theory.md`, monotone box reduction,
  tangent McCormick geometry and quadratic rate/stall examples;
  `literature.md`, Findings and Sections 1--3; `proofs-12-11.md`, as mapped
  by the current objective-benefit note: repeated tightening, elementary
  pointwise envelope identities, and limits are antecedents. NB1 is a
  finite native slice feasibility statement, not a convergence-rate or
  new general OBBT-limit theorem. Historical negative literature searches
  in that study do not establish priority for this note.

## Current-study comparison

- `directions/objective-benefit/main.md`, T1--T5: partial exactification,
  affine recourse, positive-part budgets and strongest fixed-input slice
  LP already exist. NB3 is T5 specialized to native P-form pooling. It
  can alter untouched products, which T1's simplest touched-only recipe
  need not permit. The coordinate-dependent persistence principle is not new.
- `directions/witness-discovery/RESULTS.md`, R1--R4: greatest repairable
  subpool, compatible-sign selector, forest feasibility and counted repair
  already exist. NB1 identifies the actual native row pattern and its
  circulation interpretation; NB2 is classical network/interval algebra.
  Unlike a generic forest promise, native circulation also handles cycles.
- `directions/forest-cutoff/RESULTS.md`, FC0--FC4: exact convex PL minimum,
  attaining lift, dense-cutoff elimination and full-subpool filtration
  already exist. For ordinary pooling economics no such minimization is
  needed at fixed x: q is v(x) or infinity. This is a useful specialization
  and an oracle-choice correction, not a faster generic FC algorithm.
- `directions/face-first-discovery/main.md`, FD0--FD4 and final boundaries:
  the 2nk bound, greatest-box output, optional membership scan, exact
  deletion obligation, tie handling and all-cutoff records are existing.
  NB3(b) supplies a native O(H) oracle and counts its outputs. No new
  generic peeling theorem or completeness over unknown projections is claimed.
- `directions/fast-forest-messages/RESULTS.md`, input contract, FM4--FM6:
  persistent convex messages, exact reconstruction and near-linear
  arithmetic are pending paired review. NB1--NB6 do not rely on them;
  constant-on-slice economics makes them unnecessary for the standard
  native family. No pending theorem is promoted by this application.

## Relevant retained primary texts

- `literature/papers/audet2004-the-pooling-problem-alternate-formulations/
  fulltext.md`, Section 2.1, especially the paragraph following Figure 1:
  the flow/concentration formulation has linear economics and bilinear
  pool/output attribute rows. Fixing concentrations already gives an LP,
  and physical flows determine positive-throughput concentration. Those
  facts are not new. NB1 fixes both concentration and flows to repair the
  *relaxation's lifts*, allowing residual nonphysical products. This is not
  physical flow optimization at a chosen concentration.
- `literature/papers/luedtke2020-strong-convex-nonlinear-relaxations-of/
  fulltext.md`, Introduction, Section 2 formulation and Section 3
  aggregated one-pool/one-terminal/one-attribute set: standard PQ has
  redundant-but-strengthening links, and useful full convex local hulls
  extend beyond bare McCormick. Our P-form oracle does not silently cover
  those PQ links. NB5's terminal support mixtures are feasible in the full
  explicitly defined terminal set; every cut valid for that set accepts
  the mixtures. We do not identify P and PQ relaxations or claim direct
  equivalence to every auxiliary coordinate in that paper.
- `literature/papers/jalilian2026-improved-rank-one-based-relaxations/
  fulltext.md`, Sections 2.1--2.3 and 3.2--3.3: whole nonnegative rank-one
  row/column/total-bound convexifications and RLT strengthening are strong
  baselines; some exact hull representations have exponential size.
  NB4(b)'s two exact pool states establish membership directly in the
  stated whole-pool set, without deriving a new rank-one hull or assuming
  that a forest oracle can check cross-attribute/source-based lift rows.
- `literature/papers/faltings1994-arc-consistency-for-continuous-variables/
  fulltext.md`, Introduction, Section 2 and tree discussion: continuous
  consistency and tree reconstruction are classical. Its binary-constraint
  presentation is not a new arbitrary-arity row-sum result in this note.
  NB2 uses independent child intervals for scalar affine sum factors,
  exactly the current study's forest specialization.
- `literature/papers/gleixner2017-three-enhancements-for-optimization-based/
  fulltext.md`, Section 3.2, especially feasible cached primal points and
  aggressive bound filtering: primal reuse and avoiding needless OBBT LPs
  are prior art. NB3 gives an all-future restricted objective ceiling,
  rather than a novel principle of feasible-point filtering. The lower
  objective ceiling does not capture future value of generated LVBs.
- `literature/papers/caprara2010-global-optimization-problems-and-domain/
  fulltext.md`, fixed-selected-variable removal and iterative reduction:
  conditional values and variable fixation are old. NB3's slice retains
  the entire supplied original projection and only repairs lift variables;
  generic conditional optimization is not claimed as new.

The max-flow, cut, and convex-combination arguments are explicitly attributed
as classical. No separate local primary network-flow monograph was located
or needed: the reductions/proofs used here are written out. Their inclusion
does not justify a novelty claim.

## Related local pooling results and stronger baselines

- `results/pooling-two-source-qualities-convex-feasibility.md`, Sections
  1--4 and 6: polynomial exact *physical feasibility* for a one-pool,
  two-source-vector class, exact demands and exact terminal qualities,
  arbitrary source supply intervals and restricted capacity semantics.
  Use this stronger native convex reduction when its premises hold.
  It does not assert unrestricted economic optimization; NB5 also has
  quality inequalities and variable easy-terminal demands. The example
  is nonetheless solved directly by its simpler one-dimensional algebra.
- `results/pooling-quality-scaled-path-flow.md`, Sections 2--9: quality
  scaling, bounded incidence flow, cut inequalities and boundary flows
  already have a pooling application. Those statements concern exact
  contracted physical feasibility with a scalar parameter, whereas NB1
  concerns fixed-input relaxation lift repair with no division by quality
  differences. Merely rediscovering flow cuts would not be a contribution.
- `results/pooling-fixed-product-contracts-algorithm.md`, Sections 1--3:
  exact product contracts, fixed outlet boundary and conservation can
  already solve standard economic optimization under declared structure.
  NB1 does not displace that stronger exact-optimization baseline.
- `results/pooling-triviality-polynomial.md`, Model and introduction:
  conic/homogeneous profitable-flow detection may be easy despite pooling
  nonconvexity. No nonzero-demand or nontrivial optimization conclusion
  follows merely from writing native products.
- `research-20260925/pooling-hull-literature.md`, strongest-prior and
  significance sections: edge reduction/fractional convexification and
  generic hull tools are established; richer fixed-variable wording is
  not enough to establish an important new result. This warning applies
  directly to NB4's deliberately narrow construction.
- `results/pooling-one-pool-upper-bounds-np-completeness.md`, theorem and
  Sections 0--1: a standard one-pool, one-attribute economic threshold
  problem with sparse bypasses is already locally proved NP-complete.
  The pool has only two outlets, so its pool--terminal graph is a star.
  This is enough to show why a forest *fixed-input lift oracle* does not
  make the entire native model simple. We do not infer a new hardness
  theorem from it, erase its bypass/cost/encoding restrictions, or use
  hardness as evidence that our screening checks have practical value.

## Contribution judgment and objections for the paired reviews

NB1--NB3 are a concrete native model contract built from existing theorems,
with a useful correction to oracle choice: network structure is stronger
than generic row forests, and standard economics removes the dense cost
problem altogether. NB4(b) gives an O(H) two-state producer for selected
outlet actions even under a whole-pool hull; its algebra is elementary.
NB5 provides exact non-affine-input evidence and survives strong separate
local hulls, but fails the strongest small-instance value comparison:
one-dimensional normalization solves it and original-feasible face points
protect all nonlinear input intervals. It is supporting mathematics only.

Unresolved objections: Are these native specializations already standard
in the bound-tightening literature? Does the specified P-form occur in a
target solver without stronger non-network rows? Are useful supplied LP
projections and selected actions common after the solver's full native
propagation? Do constant-support pool checks pass often enough to justify
their acquisition and exact arithmetic? Can common source/PQ links defeat
the proposed native structure? No answer is inferred from local source
absence, toy examples, LP-call counts, or the existence of a hard subclass.

Review NB1--NB6 separately, including lower-bound shift signs, tree range
traceback, rational/output accounting, common-witness quantifiers, local
versus global hull scope, selected support coordinates, all degenerate
and integer cases, and the example's explicitly unfavorable value boundary.
