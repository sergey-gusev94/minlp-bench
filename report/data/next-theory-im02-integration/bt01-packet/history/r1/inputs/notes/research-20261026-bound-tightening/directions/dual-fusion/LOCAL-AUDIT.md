# Local source comparison

Date: 2026-10-26. This is an author source comparison, not either of the
required independent mathematical reviews. Only repository files were read.
The locators below are repository-relative. Package years identify local
catalog entries; they do not establish which published version was read.

## Mandatory antecedents

1. `paper-adaptive-obbt/sections/constraints.tex`, lines 99--146,
   Proposition `prop:dual-envelope-con`: fully stationary dual records give
   affine bounds and their finite minimum. Convex mixing cannot beat this
   minimum with the same matrix. Lines 452--518, Example
   `ex:rebuilt-dual-con` and Proposition `prop:corrected-dual-con`, explicitly
   correct a reused multiplier after rebuilding and give an LP-free square
   iteration. DF-0 and the premise of DF-X1 are direct applications.
2. `paper-adaptive-obbt/appendices/numerical-validation.tex`, lines 50--81,
   Proposition `prop:dual-residual` and proof: the corrected expression is
   the ordinary LP dual function with bound multipliers eliminated. This
   already implies convexity in the maximization multiplier convention and
   identifies bank mixing as restricted dual optimization. No new duality
   claim is supportable here. Its subsequent directed-rounding discussion
   is antecedent certification machinery; this direction uses exact rationals.
3. `research-20261026-bound-tightening/directions/amortized-dual/RESULTS.md`,
   §§2--5, B0, M1/M1a, M2 and S1: current residual evaluation, within-record
   cancellation, matched-row monotonicity and sparse bank transport. DF-1
   instead separates cancellation between two already evaluated records;
   DF-2 adds pair-coordinate/root incidence and global pair selection.
   DF-5 is explicitly conditional on M2, not a competing discovery.
4. `research-20261003-adaptive-obbt/theory/constrained-obbt.md`, §§1--4,
   especially Proposition C1, plus §9: fixed row scope, signed support,
   dual envelopes, witnesses and basis contracts. A bound on the certificate
   family's improvement is distinct from a bound on true support improvement.
5. `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, opening
   distinctions and §§R1--R3: current feasible witnesses and protected-box
   guarantees. DF-3's box maximizer is neither kind of primal witness.
6. `research-20260922/iterated-obbt/theory.md`, §1, and
   `research-20260922/iterated-obbt/literature.md`, opening findings and §1.3:
   repeated domain reduction and true-map isotonicity are antecedents.
   Neither implies monotonicity for an arbitrary changed-row certificate.
7. `paper-adaptive-obbt/evidence/literature-audit.md`, Contribution boundary
   and source-access gaps: existing LVB, safe residual and parametric-LP
   attribution must be retained. An absent local match is not publication
   priority clearance.

8. **Direct local antecedent discovered during the audit:**
   `research-20261008-discopt/certificate-theory.md`, §§2, 3, 6 and 7,
   especially §6 "Scalar repair of a certificate." It explicitly optimizes
   general affine directions in multiplier space over sign-admissible
   intervals, with zero-residual knots, O(k log k) sorting or linear weighted
   selection, flat cases, endpoint cases and a coordinate-stall warning.
   A segment between two nonnegative records is just such a direction.
   Hence the parent's algorithm is already a specialization of existing
   repository theory, not merely plausibly classical outside this repository.
   Section 2 already gives sparse incremental residual evaluation. The
   extra bookkeeping in DF-2 concerns the changing distribution of segment
   roots for a BANK OF PAIRS and selecting its minimum. This distinction
   is narrow and does not settle novelty or importance.
9. `research-20261008-discopt/certificate-block-repair.md`, §§1--4:
   coordinate-wise stationary certificates can require a coupled move; a
   two-dimensional McCormick/linking block is optimized at kink/boundary
   intersections, including degeneracy and domain restrictions.
   `research-20261008-discopt/block-repair-implementation-blueprint.md`,
   §§1--4, applies this to actual emitted rows, auxiliary balance and rounded
   residual changes. DF-4's arrangement construction is an elementary
   simplex-family extension of that style of geometry, not an independent
   new small-block optimization principle. No prototype or solver code was
   run, and no implementation work is part of this assignment.

## Required primary local literature excerpts

**Gleixner et al. (2013).**
`literature/papers/gleixner2013-learning-and-propagating-lagrangian-variable/fulltext.md`,
§2, lines 84--138, Lemma 1, Remarks 1--2 and the three-step propagation
scheme. It derives a box-evaluated one-row bound from nonnegative row
aggregation, reuses it after bound/cutoff changes, and explicitly credits
earlier use of dual feasible solutions for one-row relaxations. Therefore
neither aggregation nor cached OBBT dual reuse is new in this direction.
The text extraction omits some displayed equations; the surrounding proof
and definitions suffice for this overlap claim. No claim that this source
excludes all pair selection variants is made.

**Gleixner et al. (2017).**
`literature/papers/gleixner2017-three-enhancements-for-optimization-based/fulltext.md`,
§§2.1--2.3, lines 159--321, Theorem 1, the one-row FBBT interpretation and
the LVB dependency graph/efficient propagation. This already explains how
record dependencies avoid irrelevant propagation. DF-2 cannot claim a new
dependency-scheduling principle. The narrow additional object is the exact
pair cancellation function and its changing roots. Section 4's results
also distinguish iteration, setup and total work; no speed estimate is
imported from them. Again some equations are absent from the extraction.

**Tawarmalani--Sahinidis (2004).**
`literature/papers/tawarmalani2004-global-optimization-of-mixed-integer/fulltext.md`,
§§4.1--4.2, lines 330--426, Algorithm SimpleReduce and its polyhedral
specialization. This is a general Lagrangian range-reduction framework,
including dual outer approximation and reusable information. It rules out
branding dual-function optimization or mixtures of useful dual information
as a new general range-reduction method. Some displays are missing from
the extraction, so the source is used for its explicit framework description,
not an uninspected equation-level comparison with (2).

## Breakpoint and reoptimization sources

**Kiwiel, local package keyed 2008.**
`literature/papers/kiwiel2008-breakpoint-searching-algorithms-for-the/fulltext.md`,
§1 lines 39--61, §7 lines 338--371, and the §9.1 heading. The actual
artifact identifies itself as report RB/77/2002 dated December 30, 2002;
this comparison does NOT claim to have read a 2008 journal version.
It explicitly describes sorting versus linear-time median breakpoint
search, and warns that superficially similar algorithms can fail. DF-1's
linear claim is justified by its own positive-jump selection proof. The
source's continuous quadratic knapsack objective differs from our sum of
hinges, but the sorting/median idea plainly predates this application.

**Frangioni--Gorgone, local package keyed 2013.**
`literature/papers/frangioni2013-a-library-for-continuous-convex/fulltext.md`,
§1 lines 21--45 and §2 lines 47--65. This source explicitly discusses
O(n log n) sorting, O(n) median search, independently changing data, avoiding
unnecessary resorting and reoptimization when only a few entries change.
Its scalar dual is not identical to (5). Even so, claiming incremental
breakpoint optimization in general as new would be indefensible. An
augmented balanced search tree is standard data-structure machinery.
The limited candidate contribution is the OBBT pair event and bit contract.

## Restricted dual/cut selection and bundle comparison

**Chen--Luedtke, local package keyed 2022.**
`literature/papers/chen2022-on-generating-lagrangian-cuts-for/fulltext.md`,
§3 discussion near lines 211--223 (convex separation and bundle methods),
§§4.1--4.2 near lines 249--305 (restricted coefficient sets, small selected
spans, cutting-plane/bundle solution and reused oracle information), and
§1 near lines 31--37 (related dual decomposition and proximal bundle work).
This is a direct warning that optimizing over a small family of chosen
dual coefficients is already an explicit design approach. The present
box oracle is separable and needs no new scenario MIP, which permits an
exact scalar formula; that is a narrower premise, not a new restricted
dual optimization principle. We do not claim equivalence to their full
algorithm or their stochastic problem setting.

**Fullner et al., local package keyed 2022.**
`literature/papers/fullner2022-non-convex-nested-benders-decomposition/fulltext.md`,
discussion near lines 722--726 and Appendix H near line 976: Lagrangian
duals solved by Kelley or Level Bundle, with cut selection controlling
subproblem size. This reinforces the need to count coefficient-bank size
and oracle work. It is not a proof of priority for the exact DF-2 contract.

**Pareto Benders access boundary.** A scoped search found the
Magnanti--Wong 1981 citation in
`literature/papers/zeng2020-a-practical-scheme-to-compute/fulltext.md:567`,
but no dedicated primary fulltext package was identified in the inspected
catalog. Reading a bibliography entry is not reading that theorem.
Accordingly, this direction makes no detailed negative claim about Pareto
Benders dual selection and no priority claim against it. DF-3 is explicitly
ordinary LP/minimax optimality; DF-4 is ordinary multiple-row geometry.

## Concurrent results inspected

- `directions/facet-migration/main.md`, §§1--4: monotone corrected bounds
  and sharper square secant gains. Keep DF-5 within this established local
  line and the M2 antecedent.
- `directions/scalar-cache-closure/revision2/theory.md`, §§1--3: rational
  fixed-multiplier bounds as a function of a moving endpoint and scalar
  closure, including auxiliary residuals. The parameter and operation differ
  from the simplex mixing problem. Scalar breakpoint analysis alone would
  not create a new direction relative to this concurrent work.
- `directions/witness-discovery/RESULTS.md`, opening result inventory and
  its convex-mixing boundary: mixing primal witnesses must not be confused
  with the nonnegative dual mixture here.

These last paths are relative to `research-20261026-bound-tightening/`.
Concurrent files may change after this read. This audit records only the
stated overlap, not approval of their mathematical claims.

## Assessment

No inspected source was found stating the exact opposite-residual skip
formula and the complete pair-event accounting together. That is a bounded
local observation, not evidence of publication priority. All central
ingredients are classical, and general exact scalar multiplier repair is
already explicit in the October 8 repository work. DF-1--DF-3 merit proof review as a precise
implementation-independent certificate interface; their importance and
novelty remain uncertain. DF-X2 supplies a reason to reject a superficially
strong positive family. No literature search outside the repository was
performed or is proposed under this assignment.
