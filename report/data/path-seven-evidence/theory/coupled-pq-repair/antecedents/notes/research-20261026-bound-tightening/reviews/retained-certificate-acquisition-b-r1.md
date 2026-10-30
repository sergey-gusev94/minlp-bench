# Retained certificate acquisition: independent full review B, round 1

2026-10-26. Reviewer `/root/pb_review_b`, independent of the RC author.
I did not read another current RC review or its scratch, edit producer or
central files, use external sources or solvers, or create child agents.

**Verdict: scoped mathematical and factual pass for RC0--RC6 and every
supporting claim. No required correction found.** This is one independent
full review; the parent owns paired-review reconciliation. It establishes
neither publication priority nor solver savings, general acquisition
complexity, useful frequency on other models, or equivalence with a stronger
historical SCIP root relaxation.

## Frozen target and identity

The target is the complete eight-file package
`inputs/retained-certificate-acquisition-r1/`. RESULTS.md SHA-256 is
`f31e65bef58dcf04e533d99c03f2fc354b29959bf1705ac0948e8c77f16eed32`.
All eight frozen files, all seven live producer counterparts, the exact
parser dependency and all 28 recorded source identities matched initially
and finally. Evidence is in
`../checks/retained-certificate-acquisition-b-r1/{initial,final}-identities.json`.
I read every text/code file; the complete acquisition and matrix JSON files
were inspected and verified programmatically. The two regenerated artifacts
are byte-identical to their frozen versions.

The model's raw OSiL hash is
`f56e0798ae4f647edb84702cf6abfc1dd84cda514bcf81a693ae21d6c0acb9ed`.
My independently written XML decoder does not import the producer or its
parser. It reconstructs exact decimal coefficients, compressed affine
arrays, quadratic terms, constraint constants, objective and variable
boxes, then checks every declared matrix row. Only this report and
`checks/retained-certificate-acquisition-b-r1/` were written. Root/topic
AGENTS.md and PROGRAM.md apply. No project-wide verification or CI
status/log inspection was performed.

## Complete coverage

| Unit | Verdict and independent obligations checked |
| --- | --- |
| RC0 | Pass. Exactly eight matching retained records, four full and four root, with 33 numerical coordinates each; raw/case/manifest/run hashes; field inventories; numerical scalar bounds and explicit status qualification; separate exact binary64 interpretations; all eight fail true original polynomial/box checks and five have negative bound violations. No approximate point is adopted as an exact witness. |
| RC1 | Pass. All 33 coordinates and 20 direct product identities, complete 2x4/3x4 tables, 37 affine rows, 80 planes, eight column equalities and five capacity RLT rows. Independently rebuilt all 130 rows. Added-row original validity follows from graph equalities, simplex, nonnegativity and the checked raw pool capacity. The displayed nonnegative raw-row multipliers reproduce every residual coefficient and the exact lower value. A/C zero-throughput claims follow from their strictly negative cost coefficients and separate nonnegative identities. |
| RC2 | Pass. Constructed and checked all 33 fields independently, all boxes/130 rows/cutoff, each q interval, simplex and nonzero product residuals. Value is exactly -13220/23. The same point attains the raw 117-row LP and the declared strengthened 130-row LP, so both exact optima follow without solver output. |
| RC3 | Pass. Exact chosen q values, one-dimensional quality intervals, endpoint choices, outlet fractions, all 33 original fields and every original polynomial row. Full strengthened-row replay also passes. Objective equals the displayed rational U. Historical values only guide a new proposal; no rounding-validity or original optimality claim is made. |
| RC4 | Pass. Positive prices force all listed slacks and residual coordinates to zero at L. Independently computed complete B/D inverses by cofactor determinants, checked nonsingularity and every entry, then derived the weighted inverse error bounds. Positive lower factors and the strict rational product separation contradict the original pool-Q rank-one minor whenever epsilon<=6. This proves a physical gap, rather than relying on rank intuition or numerical objective differences. |
| RC5 | Pass. Both actual PB proposals and all five ER first-basis mass-only defaults are independently reconstructed and checked on all declared rows and boxes. P changes only q0/q1 to 0/1, remains at value L and repairs its previously inexact products; Q has the stated positive row20/29 violations. All five ER defaults fail exactly their supplied class. Optimal-path uniqueness proves the old-input obstruction. Restricted persistence and stronger original-primal comparators are correctly qualified. |
| RC6 | Pass. Bounded instance-specific discovery, fixed-size elimination, exact identity/row verification, actual retained/proposal input, arithmetic versus bit work, output and historical acquisition costs are distinguished. No scalable generic discovery guarantee or solver-time inference is supplied. |
| Supporting source, script and artifact claims | Pass within stated roles. Enumeration counts are 330 normalized bases per terminal plus 144/208 quality-certificate trials for A/C. Both full artifacts regenerate exactly. Script decimal displays are explanatory; certificate assertions use exact rationals. The pinned parser is not a generic frontend certificate. Local source comparisons do not establish priority. |

## Independent lower and original-gap reasoning

The displayed 12 nonzero multipliers are all attached to actual raw upper
inequalities. My coefficient scan gives `r=c+A^T lambda>=0`, zero residual
on q/y, and `L=-lambda^T b=-13220/23`. Because every coordinate has lower
bound zero,

```
v(z)-L = r^T z + lambda^T(b-Az) >= 0.
```

This identity uses neither the generated McCormick rows nor the added
column/RLT rows. It is consequently valid for both declared LPs and for
the original model. For terminals A and C the individual right-hand
constant is zero; all five actual cost coefficients are negative. Their
nonnegative identity and nonnegative path variables therefore force the
whole terminal path vector to zero. Under original products and simplex,
its outlet flows also vanish. The distinction for unlinked bare-LP outlet
variables is correctly retained in the text.

For B and D, positive capacity/quality prices and positive residual prices
fix five independent equations at objective L. The matrices are built from
actual raw rows, with the two residual-zero source coordinates included.
Their nonsingularity gives the unique path vectors in RC2. Pool P then has
positive source-1 B/D paths but zero source-0 paths, incompatible with its
old positive source-0 proportion in any graph-exact full-pool-P witness at
L. The statement is about that old complete input, not all T5 proposals.

The quantitative argument is stronger than unattainability of L. Write
epsilon=v-L. Each nonnegative terminal contribution to the identity is at
most epsilon. For a coordinate recovered by an inverse row, its absolute
deviation is bounded by the maximum absolute inverse coefficient divided
by its positive price, times epsilon. This is a weighted one-norm bound;
it does not require independent attainability of the priced slacks.
Independent cofactor inversion yields precisely 25/49 for source 3 at B
and 3/7 for source 4 at D. The two small coordinates have the direct
residual-price bounds (6/37)epsilon and (230/599)epsilon.

For epsilon<=6 the lower factors are positive. Their product is at least
20800/7889; the opposite product is at most 49680/22163. Their difference
is exactly 69064880/174843907>0. Both lower factors decrease over this
epsilon interval and the upper bound increases, so evaluating at six is
conservative throughout it. Original pool-Q products require the two
products to be equal. This proves `v>L+6` for every original feasible
point. The exact feasible incumbent makes the original feasible set
nonempty; its bounded closed formulation also avoids an unattained-limit
loophole. No claimed original optimum is needed.

## Acquisition, proposals and provenance limits

The raw pool rows are sums of their paths bounded by 75. With original
graph identities and the pool simplex this is a physical throughput bound;
multiplication by nonnegative q gives the added RLT rows. Column equalities
are similarly valid original identities. They need not be present in the
raw file to be valid strengthenings, but their exact inclusion here does
not identify this LP with a solver's full generated relaxation.

The original incumbent is checked by direct polynomial evaluation, not by
its resemblance to a historical point. At its selected q, each terminal's
six quality rows bounds one outlet variable after substituting the fixed
total capacity. I recomputed both feasible intervals and the objective's
preferred endpoints; the displayed fractions match. All remaining source,
pool and variable bounds are separately checked, so the interval derivation
does not silently discard their coupling.

At the LP point, PB's P proposal is elementary single-positive-source
recovery. It is nevertheless a changed-input common witness: qP=(0,1)
repairs all P graphs without changing any W or objective, while Q remains
nonphysical. Fixed raw/column/RLT rows and unchanged Q bounds survive;
graph-exact P products survive containing rebuilt P q/y boxes. Sound
restricted endpoint updates therefore retain the point inductively and
the lower identity keeps value L. New cuts, strengthened hulls, branching,
changed Q/W bounds or other operations are not covered.

For Q the canonical proposal violates raw quality rows 20 and 29 by the
stated activities. The five ER proposals use the explicitly declared
first-source basis/default donor choice. Their failure does not quantify
the best old-input slice, exclude other donors or prove profitable OBBT.
The RC3 incumbent is an original feasible witness at U, so it has broader
coordinate protection but gives only its larger value ceiling, not P's
zero ceiling at L. These different comparator scopes remain clear.

All eight retained binary64 vectors also fail my independent *true
original* polynomial/box checks. This is checked separately from the
author's augmented-row-plus-product failure counts, which also reproduce.
The actual original failure counts are 11,39,11,11,42,39,42,42 in the frozen
record order. Five records contain negative bound values. The other three
still have exact original identity violations. The historical tolerance
passes and explicit numerical-bound status are compatible with these
facts. Their scalar bounds and added-cut support records are not global
exact dual certificates, and their serialized binary64 model hash is not
the raw OSiL hash. No statement here audits historical solver internals or
declares the historical experiments invalid.

## Targeted commands and evidence

From the repository root:

```sh
python3 -B research-20261026-bound-tightening/checks/retained-certificate-acquisition-b-r1/identities.py initial
python3 -B research-20261026-bound-tightening/reviews/inputs/retained-certificate-acquisition-r1/derive.py --output research-20261026-bound-tightening/checks/retained-certificate-acquisition-b-r1/acquisition-replay.json --matrix-output research-20261026-bound-tightening/checks/retained-certificate-acquisition-b-r1/matrix-replay.json > research-20261026-bound-tightening/checks/retained-certificate-acquisition-b-r1/author-replay.txt
python3 -B research-20261026-bound-tightening/checks/retained-certificate-acquisition-b-r1/independent.py
python3 -B research-20261026-bound-tightening/checks/retained-certificate-acquisition-b-r1/identities.py final
```

Final runs exit zero. Independent results are stored in
`independent-results.json`: all 130 reconstructed LP rows, 33 residual
coefficient identities, both zero-terminal certificates, both 33-field
points, 50 independently recomputed inverse entries, the strict minor
contradiction, two PB/five ER proposals, all eight numerical records, and
both byte-identical artifact replays. These are finite exact checks and
proof replay, not solver experiments or CI results.

The initial reviewer script incorrectly assumed every path objective
coefficient was nonzero; raw coordinate 28 has coefficient zero. After
relaxing that assumption, one direct sparse cost lookup also needed its
zero default. Both reviewer-only issues were corrected before the final
successful run. The research formulas and producer were unchanged.

## Local antecedents and remaining value objections

Direct source checks include the stored-dual residual proposition in
`paper-adaptive-obbt/sections/constraints.tex`, the minimization residual
formula in `appendices/numerical-validation.tex`, and the objective-ceiling
and finding-versus-checking passages in `sections/certificates.tex`.
The October 3 remaining-benefit/constrained notes and September 22 iterated
OBBT setting already supply the protection, fixed-row, box nesting and
acquisition distinctions. RC does not introduce a new duality, error-bound
or persistence principle.

I checked the frozen PB producer and ER singleton-circuit definitions
directly. RC independently supplies and validates their application data;
their earlier reviews do not approve these new coefficient identities or
the gap proof. The retained `indep_bound.py` column/RLT construction and
Gupte's PQ/formulation-relaxation discussion confirm those strengthenings
are antecedents. Jalilian's rank-one matrix/margin discussion supplies the
existing rank-one setting; the 2x2 minor is elementary. The physical exact
pooling results have their own restricted model classes and remain stronger
applicable baselines. These sources were read locally without solver
imports or external retrieval.

The package materially improves the evidence beyond structural feature
fit: one retained instance now has an exact supplied LP primal/lower pair,
an actually passing changed-input pool, a failing second pool and a proved
positive physical gap. Its decomposition and single-source successful
patch are simple, however. Generic low-gap certified acquisition, useful
pass frequency, competition with physical/LP repair and warm starts, lost
dual information and actual search benefit remain open. The fixed-size
basis search and linear verification statements cannot be converted into
a general cheap solver policy or publication-priority claim. No unresolved
mathematical objection remains for the frozen RC contract.
