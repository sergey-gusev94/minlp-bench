# PQ repair bridge: independent full review A, round 1

2026-10-26. Reviewer `/root/pb_review_a`, independent of the author.
**Verdict: scoped mathematical and factual pass for PB0--PB6, PB1Q,
PB-X0--PB-X2, and every supporting claim in the frozen package. No required
mathematical correction found.** This is one full review; the parent must
reconcile a distinct second independent review before promotion. A pass
establishes neither publication priority nor useful flag frequency, an
advantage over the strongest primal-repair baseline, or solver savings.

## Target, identity and independence

The target is the complete eight-file package
`inputs/pq-repair-bridge-r1/`, including its manifested `dependencies.json`.
`RESULTS.md` SHA-256 is
`0793d4e3fdaab6f57b32e2c98670067aa5c4b6787a3cdee25f6407c19f696fe4`.
Every frozen hash matched the manifest; all seven producer counterparts
matched their frozen files. The read-only parser dependency matched
`b7c330f25dbfaffbad37bc059cac54f5a4c4165c01cdc3502634dfcc56d844b9`.
All 24 consulted-source identities also matched. The 39 deduplicated
frozen/live/source records are in
`../checks/pq-repair-bridge-a-r1/{initial,final}-identities.json`.

I read all eight files. The large `feature-fit.json` was parsed and every
record checked against independently decoded XML, rather than printed.
I read root/topic AGENTS.md and PROGRAM, the relevant predecessor proofs,
and retained primary passages listed below. I did not read another
same-round PB review or its scratch, edit producer/frozen/central-ledger
files, or spawn agents. Only this report and
`checks/pq-repair-bridge-a-r1/` were written. No external access, dependency
installation, solver invocation, project-wide verification or CI inspection
was used.

## Complete unit coverage

| Unit | Verdict and independently checked scope |
| --- | --- |
| PB0 | Pass: declared complete rectangular products; exact alias/projection roles; nonnegative bounded simplex inputs; all fixed affine rows and cutoff; supplied feasible baseline; disjoint pool patches and fixed recourse; excluded products/frontends; future-operation and integrality limits. |
| PB1 | Pass: canonical column bounds without old column consistency; unit simplex q; explicit narrowed-q validation; graph exactness at new q and y; both margins; positive-total uniqueness in the stated class; zero total and the explicit narrowed-q rejection. |
| PB1Q | Pass: checked old column consistency fixes y; arbitrary tightened-q boxes are then automatic from the other McCormick bounds; zero-throughput convention. |
| PB2 | Pass: exact margin-functional and additive-economic invariance; all-pool sums; direct-q/y exceptions; complete-rectangle coefficient characterization including one-row/one-column cases; actual objective drift when additivity fails. |
| PB3 | Pass: necessary and sufficient validation of each prescribed canonical point; immutable W bounds; graph envelopes at changed inputs; all coupled affine/RLT/quality rows; sparse row--pool accumulation and total O(H) work/storage. |
| PB4 | Pass: chosen joint-set validation; exact all-subset row/cutoff extremes for this disjoint family; equalities; absent sides; singleton noncomposition; no maximum-selection or general-repair claim. |
| PB5 | Pass: complete selected q+y block witness; smaller containing boxes; endpoint-retention induction; same-relaxation lower certificate; objective ceiling and cutoff/integrality restrictions; stronger all-pool original-primal conclusion. |
| PB6 | Pass: explicit raw and expanded-incidence accounting; literal representation/ID premises; acquisition and certificate validation; full output costs; polynomial rational bits; all five static file conclusions and their limited interpretation. |
| PB-X0/X1/X2 | Pass: every displayed baseline/patch, four-plane boundary, margin/cost calculation, row acceptance/rejection, LP lower certificate and stronger original feasible point. |
| Scripts, JSON and source comparisons | Pass within their finite and bounded roles. Author checks do not implement a production frontend or prove asymptotic complexity; structural features do not supply a current rational point, useful flag, full adapter or solver-time result. |

## Independent mathematical assessment

For PB1, the key bounds are stronger than mere nonnegativity. For any
baseline path, McCormick gives `W>=c*q` and `W<=d*q`, using the nonnegative
q lower bound and `c<=y<=d`. Summing over the checked simplex gives
`c<=sum_i W_i<=d`. Thus the new outlet is in its box even when its value
changes. Nonnegative row margins yield simplex proportions when the total
is positive. Their outer product with the column margins preserves both
margins. At zero total all paths and columns vanish, and the same column
bound proves that zero outlets are allowed; retaining old q handles every
division boundary. The separate narrowed-q check in the main construction
is necessary: the stated example gives ratio `1/9<3/20` despite valid old
fibers. With old column consistency, summing `a_i*y_j<=W_ij<=b_i*y_j`
instead gives the PB1Q in-box result. These arguments do not assume
positive outlet lower bounds or positive entries in every row/column.

PB2's economic conclusion follows from preserved margins, not from zero
path prices. Conversely, a 2x2 transportation perturbation has zero row
and column sums; invariance against every such perturbation forces the
displayed cross-difference to vanish. The strictly positive starting
matrix permits both perturbation signs. The resulting additive
characterization is unrestricted over common-margin nonnegative matrices;
it is not claimed necessary on a particular smaller feasible model.
Direct q/y coefficients, quality rows and individual W bounds still need
the explicit checks, as the package states.

For PB3, every changed q, y and W coordinate belongs to one declared pool
patch. A raw affine entry therefore contributes once to one row--pool
delta. A touched pair has at least one input entry, so the number of
such pairs is bounded by the raw coefficient count, even for dense shared
quality rows. Dense IDs, row-local touched lists and reset of only touched
entries give the stated linear arithmetic/storage algorithm. Duplicate,
zero and canceling entries retain their reading charge. The graph point
handles changed product planes, while explicit local tests retain every
independent W restriction. This proves exactness only for the prescribed
point; another repair can succeed after its rejection.

PB4 is an exact universal statement about subsets of disjoint patches.
Each individual row is maximized by selecting precisely its positive
deltas and minimized by its negative deltas. Different rows may have
different maximizing subsets: this is legitimate for the universal
quantifier, not a common-subset optimization argument. The empty subset
is the checked baseline. Equality rows require every included delta to
vanish; the objective cutoff is one more upper row. A one-set check may
accept cancellation that the all-subset test rejects.

PB5 also permits both factors of a product to be selected. The proof
uses an explicitly supplied graph-exact point; it does not use MB1's
one-selected-factor LP reduction. Every selected-product graph equality
survives shrinking either factor box while retaining the new inputs.
Unselected pool bounds and input values stay unchanged, so their old
fibers remain valid. Fixed affine rows/objective and the cutoff retain
the same complete witness. Sound endpoint updates retain its input, so
induction and lifted nesting give the two value inequalities. This is a
certificate for the stated restricted future operator, not a full-round
stopping result. If all pools jointly pass, all declared products are
physical already; the original-primal/optimality conclusion is correctly
stronger, subject to any separately required integrality.

The rational algorithm has bounded construction depth: explicit sums,
one nonzero-total division per proportion, products, and raw coefficient
times patch sums. Products of the finitely many primitive denominators
give polynomial intermediate encodings in H and full input length.
This supports polynomial bit time/storage, not linear bit time. A tiny
positive total has its actual denominator bits. Actual baseline/lower-proof
acquisition, external-name indexing and expanded outputs remain charged.

## Exact examples and retained data

PB-X0 changes outlet sum by `-2/5` while leaving W fixed and making all
products exact. Its demand and direct-y objective examples therefore
distinguish rows/economics that margin preservation does not cancel.
PB-X1's patch has target `27/100>1/5`, and the other first-outlet target
`63/100<7/10`; both belong to the new graph point. Its displayed source
and outlet addends give cost `9/2`, and all three stated affine rows pass.
This sole-pool patch is already original feasible.

In PB-X2, the terminal-A high mass falls from `4/5` to `31/40` under one
pool patch, and to `3/4` under both. Total path mass is two and high mass
is `3/2`, giving objective `7/2`. The baseline attains the same-current-LP
lower combination, and the alternative displayed original point has
terminal-A high mass `11/20+9/40=31/40`. Thus the noncomposition and zero
restricted ceiling are valid, while the stronger easy original optimum
prevents a practical-gap claim from this fixture.

My independent XML decoder imports neither author checker nor retained
parser. It verifies each source hash, every product definition, raw
simplex row, complete q-by-y rectangle, disjoint q/y/W ownership, q boxes,
nonnegative finite outlet bounds, all objective coefficients and every
saved alpha/beta entry. It finds 69 pools, 5,296 paths and 497 outlet
columns across the five selected files, with the reported per-file
counts. Every raw affine row has zero outlet-y support. This proves
absence of a raw column equality even under arbitrary nonzero rescaling;
it does not depend on the author's direct +/- equality matcher. All row
constants are zero on these pinned inputs. Neither this decoder nor the
reused author parser is claimed to certify arbitrary future OSiL inputs.

## Targeted commands actually run

From the repository root, all exited zero:

```sh
python3 -B research-20261026-bound-tightening/checks/pq-repair-bridge-a-r1/check_exact.py > research-20261026-bound-tightening/checks/pq-repair-bridge-a-r1/author-replay.txt
python3 -B research-20261026-bound-tightening/checks/pq-repair-bridge-a-r1/check_retained.py --output research-20261026-bound-tightening/checks/pq-repair-bridge-a-r1/retained-replay.json > research-20261026-bound-tightening/checks/pq-repair-bridge-a-r1/retained-replay.txt
python3 -B research-20261026-bound-tightening/checks/pq-repair-bridge-a-r1/independent_checks.py
```

The first two scripts are byte-identical review copies. The static replay
JSON exactly equals frozen `feature-fit.json`. The independent checker
passes 480 general/narrowed-box cases, 1,425 containing-box rebuilds,
480 signed additive-cost checks and five genuine narrowed-q rejections.
It also compares 1,512 direct joint points and 252 singleton flags across
72 disjoint-patch families against cached row deltas and all-subset
extremes, including large canceling raw fractions and explicit zeros.
The five-file XML checks independently reproduce all feature facts.
An additional inline invocation of `independent_xml()` rechecked explicit
cross-pool q/y disjointness after adding that assertion; its result is
`static-disjoint-recheck.json`. Initial/final inline SHA-256 commands
verified all 39 identity records and the byte-identical replay table.
These are finite exact checks, not proof by enumeration of arbitrary
models, production integration, asymptotic benchmarks or CI checks.

## Sources and remaining contribution objections

I directly checked objective-benefit T3/T4/T5 and MB1/MB2: recourse,
positive-part budgets, smallest-box persistence and proposed-point
optimization are antecedents. NR1 supplies the related native ratio
baseline, under a different product projection. The final adaptive-OBBT
manuscript's Protection theorem, Objective ceiling corollary and
certificate-cost section already prove persistence and distinguish
acquisition from verification. The October-3 R2/R3a/R3b and the
September-22 iterated-OBBT setting retain the same current-round,
original-feasibility and rebuilding distinctions.

Direct retained primary passages support the audit's attribution:
Gupte et al. Section 2.2.2 states the old PQ/RLT links, while Proposition
2.2 concerns original formulation equivalence. Luedtke et al. Section 2
states source proportions, path variables, standard economics and the
McCormick relaxation; its stronger local constraints remain material
baselines. Jalilian et al. Section 2.2 explicitly uses row/column-total
ratios of rank-one matrices. Gleixner et al. Section 3.2 permits arbitrary
cutoff-feasible filtering points; Remark 5 warns about lost LVBs. The
retained `indep_bound.py` description/build code adds column identities
and capacity RLT rather than presuming their presence in raw files.
The one-pool physical algorithms cited in LOCAL-AUDIT have stronger outputs
under their different fixed-contract, topology or quality assumptions.

The surviving possible increment is concrete PQ proposal acquisition and
shared sparse validation with all actual affine rows retained. Normalized
outer products, transportation potentials, positive-part tests and
protected witnesses are old. The selected static feature fit does not
provide a good point, useful passing flag, solver-generated representation
adapter, robust stronger-hull certificate or net saving. Conventional
rank-one recovery, full fixed-input/block repair, stronger primal reservoirs,
PQ/RRLT inference and warm-started optimization remain serious baselines.
No bounded source search establishes priority. No unresolved mathematical
objection remains in this frozen scope; substantive later changes need
fresh review.

## Additional concurrent local overlap

At the parent's explicit closeout request I directly compared
`directions/pq-native-repair/RESULTS.md`, PR0--PR4 and PR6, without reading
another current review. Its q-only block proposal requires explicit column
identities and preserves old outlets. On the shared complete-rectangle
domain its ratio/margin construction is the same as PB1Q; economic
cancellation and the row--pool delta scan are also the same principles.
PB's main q+y proposal instead removes old pointwise column consistency,
with explicit changed-y row/objective accounting and narrowed-q rejection.
This is a distinction of contracts, not two independent normalization or
shared-validation discoveries. PR also permits some different unchanged
product structure and empty outlet lists; no blanket model-class dominance
is asserted here. Its independently authored mathematics is not approved
by this PB review and still requires its own pair. The exact file identity
read is recorded separately in `concurrent-overlap-source.json` in my
review scratch.
