# Native structural fit: independent full review A, round 1

2026-10-26. **Scoped pass for SF1–SF7. No required mathematical correction.**
This is one independent, nonauthor review of the complete frozen audit,
including its supporting mappings, numerical counts, scripts, conclusions
and recommendations. It is not the required second review and establishes
neither publication priority nor solver performance.

## Target and independence

The target is the six-file package in
`inputs/native-structure-fit-r1/`, bound by its `manifest.json`.
The reviewed `RESULTS.md` SHA-256 is
`38fd725c27bcb80fc8440c2e073eb6a820a94537a6154d87361f958020d57a60`.
All six frozen hashes and all 39 entries in the supplied `sources.sha256`
matched at intake. The complete initial and final identity records are in
`../checks/native-structure-fit-a-r1/`. Source drift is reported there,
rather than silently replacing a source identity.

I read the complete frozen report, verification record and both scripts,
the recorded maps in `structure.json`, all seven original OSiL files through
exact decimal parsing, and the relevant local contract and source modules.
I did not read the other current full review, alter the producer package,
start subagents, use external sources, or execute an optimization model.

The independent checker uses the separately retained
`research-20260922/benchmark-observations/code/osil_eval.py` reader, converting
its decimal strings to `Fraction`. Its model parser imports only standard
library modules. No evaluation backend or solver is invoked. The checker
rederives the residual graphs and action deletions from those source rows;
it does not call the author's graph or mapping functions. It verifies the
declared physical maps against the source coefficients, and independently
tests connectedness after deleting every physical vertex to establish the
reported single biconnected block. These are checks of the seven declared
inputs, not a new general parser or graph-recognition theorem.

## Complete coverage

| Group | Independent evidence and reasoning | Disposition |
|---|---|---|
| SF1 | Seven source hashes, declared sizes, types and finite bounds; exact campaign manifest reproduction; seven distinct byte identities and six named groups; explicit Adhya2 index-offset comparison; selection and non-equivalence caveats | Pass |
| SF2 | Every PQ simplex, path-product and terminal map checked against source rows; all quality rows assigned once and terminal capacity supports verified; physical graph counts recomputed; connectivity survives each vertex deletion, confirming one cyclic block containing every edge | Pass within the expressly support-based interpretation |
| SF3 | All Lee2 mass and nonlinear coefficients, terminal opposite-row pairs, remaining affine row classification, concentration-free objective, nine binary activation types and costs; raw and normalized graphs; all 24 action deletions | Pass with the report's whole-model/integer caveats |
| SF4 | Both distinct projections reconstructed from source polynomials; every path definition and objective coefficient counted; every reported cycle rank, star shape and affected-component deletion rank checked; smallest-box explanation of the unary residual test independently verified | Pass for A and B as declared |
| SF5 | Shared recourse and surviving cycles inspected; absence of a supplied independent private-block decomposition distinguished from impossibility; full interface and unsupported-versus-infeasible boundary checked | Pass as a bounded non-coverage conclusion |
| SF6 | Recommendations checked against the preceding evidence and T5, NB, NS, SA, CL and prior OBBT contracts; stronger flow/LP/primal-filtering baselines retained; no unsupported cost or breadth inference | Pass as research guidance, not a new theorem or performance result |
| SF7 | All 28 historical records' model grouping, vector-length and atom metadata reproduced; historical generator/solver imports inspected without execution; numerical vectors correctly excluded from exact current-certificate evidence | Pass |

This covers every result unit and the supporting table. No unresolved
mathematical objection remains for the frozen bounded audit. The following
explanations specify what the pass means.

## Substantive checks

### The two projections are materially different

In A, all OSiL variables, including each path variable W, are fixed.
Every PQ definition leaves one new monomial lift with equality `u=Wbar`.
STP retains two distinct such definitions per path. At an eligible action,
forcing `u` to its graph value is feasible exactly when that value equals
the already fixed Wbar, assuming the whole baseline point is checked.
Untouched equalities and all original-only rows stay unchanged. A direct
incident-residual mask therefore gives the same decision in this declared
class. No flexible path redistribution or new general repair principle
follows from this forest observation.

In B, the PQ path variables become their unique product lifts, while STP
keeps W as recourse connected to two distinct product lifts. Removing the
definition identity in PQ does not remove the source capacity and quality
rows. In STP, each extra equality/product branch is a tree attached at W;
it does not remove any cycle in the shared W side system. These facts
explain why the Adhya2 B cycle rank is 116 in both formulations, without
identifying their relaxation strengths or domains.

The six B ranks independently reproduce as
`8151, 24762, 40720, 116954, 116, 116`; the nonzero residual objective counts
are `325, 943, 1108, 2766, 19, 19`. All reported affected-component ranks
remain positive for every product-bearing singleton. I checked the entire
rank dictionaries, not only the zero-pass counts. A syntactically nonzero
objective could conceivably be constant by another exact identity, but
none is supplied; the report correctly leaves that possibility open.

### Lee2 normalization and activation treatment are sound

The source has 53 variables and 92 rows. Its 36 different concentration
products occur in 12 pool quality balances and 18 terminal inequalities.
Each lower/upper terminal pair consists of exact opposite complete
polynomials with opposite one-sided interpretations. Replacing that pair
by one equality is therefore valid. All other 62 rows are affine in the
declared original coordinates, and all original row constants are zero.

Before pairing, the shared-lift incidence graph has cycle rank 45. After
pairing it has three attribute components, each a subdivision of `K(4,3)`
and rank 6. An outlet action removes one product in each attribute and
leaves affected rank `3*5=15`. A concentration action removes the three
products at one pool in one attribute, leaving an isolated pool factor
and the subdivided `K(3,3)` core, whose rank is 4. All 24 computed action
values agree with these direct calculations. Their star shapes do not
satisfy the missing forest premise.

All nine activation coordinates are binary and have nonzero objective
coefficients. They remain fixed during quality-lift repair, so their costs
are constant in that slice. This makes the stated continuous/fixed-input
network core valid without converting the full source into an ordinary
continuous pooling instance. The report correctly requires a declared
integer or LP-relaxed interpretation, full original-row checking, and any
needed integral witness conditions. It does not certify any supplied point.

### Topology counts and source limits

The physical counts reproduce as `(L,J,E; beta)`:
`(10,15,54;30)`, `(10,15,86;62)`, `(17,21,115;78)`,
`(30,40,234;165)`, `(2,4,8;3)`, and Lee2 `(4,3,12;6)`.
The quality-row group sizes in the four SPP files are respectively
24, 24, 34 and 40 per terminal. These are specification counts; they
do not establish independent conserved-attribute counts. Adhya2 STP is
properly grouped by problem name, not counted as a seventh physical model.

The three cited immediate directories have no README file. I inspected
the retained module descriptions and the stronger PQ construction:
`instance.py:build_pq` contains reduction/RLT rows such as
`sum_i v[i,l,j]=y[l,j]`, and `indep_bound.py` documents its additional
rows and tighter construction. Importing `spp.py` imports `instance.py`,
which creates a Gurobi environment. `verify_spp.py` and `gen_points.py`
call optimization routines. None was run. These sources support the
report's distinction between the bare declared projection and historical
stronger relaxations and point-generation procedures.

The 28 campaign records split 8/12/8. Available atom metadata is 20/40/36,
but some discovery fields and Lee2 vectors are absent. The frozen metadata
preserves those absences. These numerical original-model records are not
exact primal/lower-bound pairs bound to the present relaxation, box and
cutoff. No point quality or passing rate follows from them.

## Cost, prior work and limits

There is no new general running-time theorem in SF1–SF7. The low structural
cost of the A residual mask is elementary: after validating the point and
model, test each explicit monomial residual and mark its incident labels.
Reading and validating the full model, acquiring the point and lower bound,
and producing outputs remain separate costs. The audit scripts themselves
use repeated graph traversals and do not establish a production batch cost.

T5 already permits fixed-input affine LP repair; NB already gives the
cyclic bounded-circulation baseline; NS/SA require their actual forest and
objective conditions; CL permits local LPs but does not make a cyclic
affected slice a forest. Earlier remaining-benefit and protected-box notes
already distinguish certificate acquisition, verification, frozen-round
filtering and persistent protection. The frozen audit makes those
attributions and does not claim a new theorem from their restatement.

No full PQ-to-P equivalence, frontend binding, alternate elimination or
hub-separator search, broad model prevalence, useful objective gaps,
measured savings or publication priority is established. In particular,
the statement that no additional cheap contract is evidenced for most
named examples is a statement about this bounded audit, not a proof that
none exists. The recommendation to seek a verified map and bounded repair
block before extending practical claims is supported at that scope.

The parser is suitable for these pinned linear/quadratic files, not a
generic fail-closed OSiL implementation. For example, I separately checked
that every source row constant is zero, because the author reader does
not retain a constraint's `constant` attribute. This causes no error on
the seven frozen inputs and requires no correction to their results.
Do not reuse the script on arbitrary modified files as a semantic
certificate without extending its schema checks. The existing report
already excludes a general frontend and semantic-completeness claim.

## Targeted commands and outcomes

All commands ran from `/home/sgusev/repo/minlp-notes` using copies in the
reviewer's owned directory. The copied scripts are byte-identical to the
frozen source; their directory depth preserves the repository-root lookup.

```text
python3 -B research-20261026-bound-tightening/checks/native-structure-fit-a-r1/check_structure.py --check
python3 -B research-20261026-bound-tightening/checks/native-structure-fit-a-r1/crosscheck.py
python3 -B research-20261026-bound-tightening/checks/native-structure-fit-a-r1/independent_checks.py > research-20261026-bound-tightening/checks/native-structure-fit-a-r1/independent-checks.log
```

All three exited 0. The first reproduced the 1,588,664-byte frozen table
exactly. The second passed the retained-reader and DSU checks on all seven
files. The independent checker passed seven exact model/mapping checks,
2,520 action/projection comparisons, every physical vertex-deletion
connectivity check, and 28 metadata records. Its retained output is
`independent-results.json`; finite checks supplement the direct semantic
arguments above and are not evidence of optimizer runtime improvement.

Initial/final identity and report-whitespace checks are separately retained
in the same directory. No project-wide tests, CI inspection or solver
run occurred. The frozen package and producer remain unchanged by this
review. This report is complete and frozen for parent reconciliation.
