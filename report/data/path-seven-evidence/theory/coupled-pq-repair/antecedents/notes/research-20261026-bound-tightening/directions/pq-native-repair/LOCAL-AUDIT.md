# Local antecedents and contribution boundary

2026-10-26. Author comparison, not an independent mathematical review or
publication-priority clearance. All PR claims remain 0/2. Only sources
already in this repository were consulted; no external link was followed.

The strongest surviving research increment is a concrete, fully checked
producer-and-batch interface for a useful native PQ representation. Its
mathematical ingredients are elementary. It should not be promoted as a
new general rank-one, sparse-update, repair, or OBBT-protection theorem.

## Existing study results

- `paper-adaptive-obbt/sections/certificates.tex`, current-round ceilings
  (lines 129ff), Protection (213ff), Objective ceiling (364ff), and Finding
  a certificate versus checking it (538ff), already establish feasible
  witness ceilings, their persistence under the appropriate protected
  family, and the distinction between acquisition and checking. PR4 uses
  the same order/feasibility argument. PR1 supplies an explicit candidate
  point; it does not change the fundamental certificate principle.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R3,
  fixes lifted isotonicity, frozen versus later-round protection, and exact
  current-round primal filtering. A current feasible point alone does not
  survive rebuilding. The changed PQ products are made graph-exact here;
  the unchanged ones keep their old inputs and envelopes.
- `research-20260922/iterated-obbt/theory.md`, setting and operator, concerns
  isotone tightening, limits and rates. PR supplies no new rate, fixed-box
  computation, endpoint closure or all-coordinate result.
- `directions/objective-benefit/main.md`, T1 and T3--T5, already gives
  partial-lift persistence, signed affine repair scores and simultaneous
  row budgets. PR3/PR4 are sparse affine replay for a different, explicitly
  generated point family whose original q values also move. Their binary
  delta test is ordinary superposition, not a new selection algorithm.
- `directions/movable-block-ceilings/RESULTS.md`, MB1--MB4, already solves
  the optimal common-witness LP when the selected coordinates form an
  independent set of the product graph. All q coordinates of any collection
  of the declared PQ pools form such a set. Therefore fixing outlet flows
  and solving a q/path LP is already covered. PR selects the much narrower
  margin-preserving proposal and checks it without that LP. No dominance
  over MB witness quality is claimed.
- `directions/native-model-bridge/RESULTS.md`, NB1--NB3 and restrictions,
  concerns concentration-P quality flows and their bounded circulation.
  This does not imply equivalence with PQ fibers, path-source bounds,
  objective coefficients or RLT. PR does not call this P oracle or change
  formulation. `native-ratio-screening` offers another ratio producer in
  the concentration-P setting; its current candidate status is not used as
  a premise. PR rederives its own fiber-containment calculation directly.
- `audit/native-structure-fit/RESULTS.md` is an unreviewed lead. Its
  warning about fixing versus repairing path coordinates motivated PR0.
  No numerical graph count, model coverage number or equivalence assertion
  from it is imported as an established fact. The literal `build_pq`
  source below was independently inspected.

## Retained pooling sources

1. `research-20260922/pooling-multiattribute/code/instance.py`, `build_pq`,
   lines 71--107: this explicitly defines q, y, path lifts v and bypass z;
   the three nontrivial nonnegative-box McCormick inequalities plus v>=0;
   q simplex; path column sums; source, pool and terminal capacity rows;
   quality rows; and `sum_j v_ijl<=C_l q_il`. Its default path cost is
   `source price - terminal price + source-pool cost + pool-terminal cost`.
   This is PR2's additive structure. The `cpath` override may be arbitrary,
   so objective invariance must be checked, not assumed from the filename.
   This inspection checks a construction template, not numerical instances
   or whether every bound returned by `ybound` is finite. The module was
   not imported because it creates a Gurobi environment on import.
2. `research-20260922/pooling-multiattribute/code/gen_points.py`, opening
   documentation and `lp_step`: fixing q or y and solving the remaining
   affine problem is already implemented as an alternating LP heuristic
   for original-feasible points. Its reported tolerance results do not
   supply exact inputs for PR, and the code was not run. This is a stronger
   point producer than a single fixed-margin proposal in witness quality,
   with an actual LP cost. No runtime comparison was performed.
3. Alfaki--Haugland, retained
   `literature/papers/alfaki2013-strong-formulations-for-the-pooling/fulltext.md`,
   Section 4.1, pp. 903--904: source proportions are already ratios of
   source-to-pool flow to total throughput; path flows and column-sum and
   pool-capacity RLT identities are standard PQ ingredients. Sections 5
   and the STP discussion establish that source/terminal proportion
   formulations are distinct and combine additional product descriptions.
   PR's ratio is not a new physical identity, and no STP coverage follows.
4. Audet et al., retained
   `literature/papers/audet2004-the-pooling-problem-alternate-formulations/fulltext.md`,
   Section 2.2 and the alternating-method discussion: with one bilinear
   variable group fixed, the other group has a polyhedral feasible region.
   Generalized pooling introduces additional proportion products. PR0
   explicitly excludes these and claims no new alternating LP principle.
5. Dey--Kocuk--Santana, retained
   `literature/papers/dey2020-convexifications-of-rank-one-based/fulltext.md`,
   abstract/introduction: rank-one sets with linear side constraints and
   rank-one pooling formulations are established. The retained file has
   substantial formula-image gaps; no absence conclusion relies on those
   gaps. This source does not justify automatic feasibility of a projected
   rank-one matrix under arbitrary side rows.
6. Jalilian--Kocuk, retained
   `literature/papers/jalilian2026-improved-rank-one-based-relaxations/fulltext.md`,
   introduction, Section 2 and Section 4 opening: nonnegative rank-one path
   matrices, bounds on row sums, column sums and totals, RLT and pooling
   OBBT are directly relevant existing work. Section 2 identifies row sums
   with incoming arcs and column sums with outgoing arcs. PR's matrix
   construction and invariance are basic consequences of this old model.
   This source studies relaxations/strengthening; PR's application is a
   restrictive common-witness ceiling, not a replacement for its hulls or
   bound-tightening algorithms. No claim that the exact PR batching contract
   is absent from the literature follows from this local comparison.

## Practical assessment and open work

PR removes a real supplied premise: a repaired q/path point is produced
directly from a validated current point. It also avoids relying on a forest,
and preserves arbitrary fixed rows through exact checking. Under standard
separable economics, a passing patch inherits the existing primal-dual gap
without objective increase. That makes a near-optimal current LP point a
potentially useful input, rather than requiring a separately optimized
repair witness.

The restrictions remain substantial. An entire q vector must be protected;
terminal qualities, explicit path bounds and cuts may reject most proposals.
An existing baseline with a large certified primal-dual gap supplies a large
ceiling even when the repair is free. A native solver could already generate
the same ratios and sparse checks. The cost saving is not over that strongest
identical-information baseline. Acquisition/certification, data binding,
floating-point robustness and downstream solver savings are not measured.
The synthetic fixtures illustrate validity boundaries only.

The useful next empirical question, if separately authorized, is passing
frequency and ceiling size at exactly bound current PQ points. No broad
benchmarking or solver integration is part of this package. The theoretical
next question is whether source-margin changes can be allowed cheaply while
retaining the fixed-row/cutoff guarantee; the ordinary MB LP already answers
the general fixed-complement version and is the required comparator.
