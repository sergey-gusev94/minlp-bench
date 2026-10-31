# Retained acquisition: local source and value boundary

2026-10-26. Author source comparison; **not independent review**. All RC
claims remain 0/2. Only existing repository files were used. No browser,
remote source, solver, installation or CI status/log inspection was used.

The exact model is one previously selected retained PQ file. It is not
a generated toy, a new MINLPLib formulation or a generic parsing campaign.
The earlier native-structure-fit audit already maps its direct products,
simplexes, physical terminal groups and two pools. That map is reused and
checked against exact raw coefficients; the current program separately
reconstructs a complete 130-row specified rational relaxation and tests
every bound, row and graph equation on its new points.

The campaign's `cases/pooling_adhya2pq.json`, source manifest and exactly
eight matching `runs/*_pooling_adhya2pq__*.json` are provenance, numerical
point proposals and limits of the old certificate fields. Their printed
SCIP dual numbers do not supply the global row multipliers, complete
generated LP, current box or exact coefficient binding needed for a new
dual proof. We do not convert a reported scalar to a certificate. The
numerical vectors are not exact original feasible as binary64 rationals;
that finding is compatible with their explicit tolerance-based validation.

The new lower proof is the standard nonnegative-row-multiplier/residual-box
identity. Closest mandatory local antecedents are:

- `paper-adaptive-obbt/sections/constraints.tex`, residual-corrected dual
  proposition, and `appendices/numerical-validation.tex`, dual-residual
  proposition: safe lower bounds from exact/sign-correct row multipliers
  and bounded primal residuals already exist. RC1 is one explicit raw-row
  instance, not a new duality theorem.
- `paper-adaptive-obbt/sections/certificates.tex`, protection/objective
  ceiling and finding-versus-checking sections: verifying a witness is
  different from finding it. RC5 applies the existing all-future witness
  argument; finite exact acquisition work is charged rather than ignored.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R2--R4b,
  and `theory/constrained-obbt.md`, C1--C5: supplied primal/dual pairs,
  protected-box witnesses, new point proposals and feasibility repair are
  already central. The current artifact closes one concrete evidence gap,
  not the generic discovery problem left by those results.
- `research-20260922/iterated-obbt/theory.md`, repeated tightening and
  nested McCormick sections: validity through a rebuilt box is old. A
  selected-block zero ceiling does not imply no bound changes or no useful
  directional dual information, much less solver-time savings.

Closest current-study comparisons:

- `directions/pq-repair-bridge/RESULTS.md`, PB0--PB6/PB1Q: canonical
  margin ratios, preserving standard additive economics, sparse all-pool
  validation and selected-block persistence are the candidate engine under
  separate full review. RC supplies an actual exact input and lower proof,
  one passing changed-proportion pool, one failing pool, and a separate
  quantitative residual original gap. RC does not add a new PB algorithm
  or claim the PB package's review coverage transfers to this application.
- `directions/economic-repair/RESULTS.md`, ER0--ER5: ER uses old-input
  singleton-q donor circuits. We evaluate exactly its mass-only first-basis
  default proposals, retaining all rows and cutoff. Five failed proposals
  do not rule out different donors, richer/slack-aware circuits or a full
  LP. Complete-signature coloop counts are antecedent static observations,
  not a new discovery or prerequisite to these finite mass-only checks.
- `directions/objective-benefit/main.md`, T5, and
  `directions/movable-block-ceilings/RESULTS.md`, MB1--MB4: all repaired
  points lie in the existing witness class. Changing P's q proposal avoids
  the obstruction at that **one** old complete input; arbitrary proposal
  T5 already allows the new point. The whole q+y pool block has two
  selected factors per product and is not MB1's independent-block LP case.

Strong pooling baselines are retained:

- `research-20260922/pooling-multiattribute/code/indep_bound.py`, module
  description and `build`: ordinary column identities and pool RLT rows
  are established strengthenings. We explicitly add exactly these rows
  and give both their rational coefficients and original validity proof.
  This solver-bearing source was read, not executed. No claim is made
  that this limited model matches all SCIP presolve/RRLT or local hulls.
- `literature/papers/gupte2017-relaxations-and-discretizations-for-the/fulltext.md`,
  Sections 2.2.2 and 3.2.1: source-fraction/rank-one pooling formulations,
  column links, RLT and stronger relaxation comparisons are old. Original
  formulation equivalence does not establish equivalence of our declared
  rational LP with historical solver relaxations.
- `literature/papers/jalilian2026-improved-rank-one-based-relaxations/fulltext.md`,
  rank-one row/column bounds and pooling/OBBT sections: source matrix
  factorization, proportional recovery and 2x2 minor identities are old.
  RC4 uses a minor as a finite raw-model gap certificate, not a new
  rank-one inequality, hull result or global optimization method.
- `results/pooling-fixed-product-contracts-algorithm.md` and
  `results/pooling-quality-scaled-path-flow.md`: stronger exact physical
  algorithms exist for their explicit one-pool/contract/graph classes.
  No runtime comparison is made to those algorithms, a direct physical
  optimizer, existing original-feasible reservoirs or the full T5 LP.

The practical evidence is stronger than feature fit: the selected LP
certificate has zero primal/lower gap, a changed-proportion persistent
pool witness, and an independently checkable positive original gap greater than 6.
The practical conclusion remains narrow. This is one easy-to-decompose
retained model and an intentionally constructed point on an optimal LP
face. Its passing pool has only one positive source row, so direct
proportional reconstruction is elementary; the sophisticated donor and
forest machinery is unnecessary. No actual screening/repair timing,
presolve comparison, observed pass frequency, search benefit, model
prevalence or publication priority is established. Generic certified point
acquisition remains unresolved.
