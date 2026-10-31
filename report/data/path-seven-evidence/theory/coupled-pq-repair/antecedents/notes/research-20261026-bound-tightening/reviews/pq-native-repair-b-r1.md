# Native PQ margin repair: independent full review B, round 1

2026-10-26. Reviewer `/root/cost_review_b_new`, independent of the PR author
and the other current PR reviewer. I read no other same-round PR report or
scratch, edited no producer or central ledger, and created no agents. Only
repository sources were used.

**Verdict: the continuous prescribed-patch algorithm, exact shared tests,
persistent ceilings and complete cost bounds pass. PR4's final
original-feasibility corollary needs an explicit qualification for
unchanged original integrality.** Without it, that sentence is false for
the LP-relaxed activation interpretation permitted in PR0. The correction
does not change PR1's proposal or any continuous test/value bound. The
complete package should not receive an unqualified mathematical pass until
that scope correction is applied and reconciled with the required pair.

This report supplies one full independent review. Publication priority,
useful model coverage, pass frequency, numerical robustness, net savings
and a solver-time benefit remain unestablished.

## Target and identity

I read all seven outer-manifested files in
`inputs/pq-native-repair-r1/`, including the full exact checker and saved
output. The producer's own manifest is correctly named
`author-manifest.json` in the frozen package; its six entries also match.

| File | SHA-256 |
| --- | --- |
| RESULTS.md | `3df1036e654b774919dbc947fc1c1248b6eb75dfba4cd54663a53e399c2c48d2` |
| LOCAL-AUDIT.md | `a2ca15a919311418a7f9c2cc66cc50baf18466d2a42d4977e42a3b81270515be` |
| VERIFICATION.md | `8fe21a0004b54d53e1984bf5af00247d9e7ef6d6c2fb60064a0feedc83a28fe9` |
| check_exact.py | `5bf40baf08a848ca8efd207a079c108c198ea392afea32d7900cf11fe1f8ac5c` |
| exact-checks.json | `45e73769c985f07e03246291de3f975a1f0100ccadccb2a78c8ed65cf6715fd9` |
| source-state.json | `e03884aea7e9f1428b07296687c2e26c853d47349ebcbd06c01222f6f98634e9` |
| author-manifest.json | `02209731c0e0d28783b238aa48e35ffa5ee16e093f6923f112739d6cb526f1d4` |

All frozen and corresponding live hashes, sizes and all 14 recorded source
identities matched at initial and final checks. The two complete identity
records themselves compare equal. I additionally bound the contemporaneous
PB comparison to these live identities:

- `pq-repair-bridge/RESULTS.md`:
  `727b67976b0c06692957e45409f00dadf07f3e3aba119863096b14eef739c7ff`.
- `pq-repair-bridge/LOCAL-AUDIT.md`:
  `456638d8d63ede09b7ca05c4afb207c6bbdc5c940711972fc0de3e07940bda13`.

The record and all review-owned evidence are in
`../checks/pq-native-repair-b-r1/`. Root/topic AGENTS.md, PROGRAM.md, the
topic assessment, relevant T5/MB statements/proofs and the local source
passages identified below were read. Earlier review context does not
approve new PR claims.

## Complete claim coverage

| Unit | Verdict | Independently checked scope |
| --- | --- | --- |
| PR0 | Pass with the PR4 clarification below | Explicit rectangular product map, checked simplex/column identities, current boxes and lower proof, all fixed affine/unary/RLT/objective rows, extra untouched direct products, unsupported formulations, activation interpretation and actual acquisition costs. |
| PR1 | Pass | Positive-throughput ratio, zero/empty-outlet convention, nonnegativity, simplex, narrowed-q-box membership, margin preservation, uniqueness only within the prescribed class, new-input graph planes/natural bounds and retained unary restrictions. |
| PR2 | Pass | Row/column marginal invariance, capacity RLT condition, additive path economics and its exact recognition, arbitrary q/path costs and terminal-quality deltas. |
| PR3 | Pass | Exact prescribed-point singleton flags, timestamped sparse raw-row/pool accumulation, repeated/canceling terms, all row types, bounds, cutoff and zero-throughput flags. |
| PR4 | Continuous and joint contracts pass; original-feasibility corollary needs qualification | Disjoint patch superposition, exact binary delta system, separate joint check, output and coordinate lookup, common-witness persistence, lower-proof/cutoff/update scope, integrality and stronger primal interpretation. |
| PR5 / PR-X1--X4 | Pass | Exact old-fiber boundary, fixed-old-q obstruction, immutable-bound/quality/economic rejection, joint failure, empty outlets, zero throughput, narrowed boxes and tiny positive throughput. |
| PR6 | Pass | Complete raw input and rectangle validation, every pool/coordinate/output, linear rational/index work and records, sparse deltas, actual certificate costs, polynomial rational encoding and small-throughput limits. |

### Ratio construction and numerical domains

For a product with `q in [a,b] subset [0,1]` and `y in [c,d]`, `c>=0`,
the two displayed lower/upper planes imply
`a*ybar <= Wbar <= b*ybar`. In particular every old path is nonnegative.
The checked column identities give total path mass `F=sum ybar` and
`sum_i m_i=F`. At positive F, dividing the summed two-sided inequality
gives `a_i<=m_i/F<=b_i` even in tightened, unequal proportion boxes.
The new proportions sum to one, preserve each row margin, and preserve
each column through the simplex identity. Every exact graph matrix with
these fixed outlets and old row margins must have `q'_i F=m_i`, proving
the stated uniqueness. It is not uniqueness among all movable-block
repairs or among points with different margins.

At F=0, nonnegative outlets are all zero and the same planes force all
paths zero. Retaining the old simplex proportions is valid and creates no
undefined ratio. An empty outlet list has exactly this convention. A
positive outlet lower bound would exclude a zero-flow baseline rather
than invalidate that branch. Product graph values lie in all rebuilt
four-plane and natural-range bounds on every containing selected-q box.
An extra unary path restriction can still reject them. Old-input fibers
must not be treated as immutable bounds after q changes.

The complete rectangle and owner requirements are substantive: q products
outside the declared block, STP's second product description, unidentified
aliases and recursive products are outside the contract. The proof supplies
no recognition or relaxation-equivalence theorem for arbitrary raw files.

### Economics and all fixed rows

Row/column margins preserve exactly the affine functions claimed in PR2.
They do not preserve terminal source composition. For the special
pool-capacity RLT row, the new left side is `F*r_i`; `F<=C` and `r_i>=0`
give `F*r_i<=C*r_i`. Generic RLT and q-dependent rows remain in the test.
An additive coefficient matrix gives precisely
`sum alpha_i*m_i+sum beta_j*y_j`; direct q costs do not disappear.
The selected-base-row/column coefficient identity is sufficient and
necessary for that additive representation, including one-source or
one-outlet rectangles. An empty rectangle contributes no path cost.
For arbitrary coefficients the actual objective delta and its cutoff
row must be tested.

For each fixed row, linearity gives activity `t_r+D_rl` at a singleton
patch. All potential changed conditions except product planes/natural
bounds are included as fixed affine or one-entry bound rows. The baseline
already certifies every untouched condition. Thus PR3 is necessary and
sufficient for this complete proposed point, including a finite value
above cutoff being rejected as a cutoff witness. It is not completeness
for a general repair search. Timestamped dense-owner accumulation charges
each touched row/pool pair to at least one raw occurrence and combines
repeated terms before checking. It avoids a row-by-P scan. Cancellations
can remove numerical deltas but not raw reading work.

### Joint sets, persistence and output

Pool-owned q/path supports are disjoint, so their deltas superpose exactly.
The sparse binary system describes every subset of this prescribed family;
it supplies no inexpensive optimization over pool subsets and no license
to unite passing singletons. For one chosen set, scanning its mask and
the stored row/pool table costs `O(H+P)`. A coordinate owner and the
membership mask give the stated constant rational/index coordinate lookup
because every patched coordinate value is already known. This differs
from a lazy optimizer requiring later reconstruction. Full witnesses still
have their actual `N`-coordinate output, and P expanded vectors cost `PN`
scalars.

For a passing joint point, every product touched by a selected q is graph
exact at the new original input. Other products have unchanged factors,
inputs, lifts and bound data. Fixed rows and unary restrictions keep their
checked activity. The witness therefore survives all containing nested
selected-q boxes; sound cutoff updates retain its projection, and induction
gives PR4.2. This is the existing T5/MB argument. `Lcert` must bound the same
current relaxation before cutoff, not merely the nonlinear optimum.
Witness feasibility makes the cutoff and no-cutoff minima agree. New cuts,
regenerated bound-dependent RLT, changed complement/path bounds, branching,
changed cutoff and different integrality routines require their own check.
Equality at a pruning threshold is not a strict nonpruning certificate.

### Required scope correction: unchanged integrality

PR4 currently states that if every pool patch passes and there are no
other relaxed products, the result is original feasible. PR0 allows an
affine-only activation coordinate with its LP-relaxed interpretation, and
does not require the supplied point to respect the original binary domain.
The selected-q integrality paragraph does not ensure integrality of that
unchanged activation. Therefore the final original-feasibility sentence
needs an explicit proviso.

An exact counterexample extends PR-X1 with one activation `b in [0,1]`,
binary in the original model, and adds the fixed rows

```
y1+y2=1,
y1+y2<=2*b.
```

Use the displayed PR-X1 current point and set `b=1/2`, objective `min b`,
cutoff `U=1`. All relaxation conditions pass. The two added rows give the
same-current-relaxation lower proof `b>=1/2`, so even a certified optimal
baseline is available. The whole-pool ratio changes q to `(3/10,7/10)`
and W to the displayed rank-one matrix, leaving y and b unchanged. All
rows, current bounds, product planes and cutoff still pass; there are no
other products. But b remains `1/2` and is not original binary feasible.
Taking b=1 at the same repaired physical point is feasible, so the
original optimum is 1 while the current relaxation value is `1/2`.

A sufficient correction is:

> If all pools jointly pass and there are no other relaxed products, the
> point is original feasible provided every separately enforced original
> integrality requirement is also satisfied.

The continuous relaxation algorithm and PR4.2 remain valid in this
counterexample; the error is confined to interpreting full graph recovery
as full original feasibility. The correction agrees with PB5's explicit
qualification. Any stronger primal/node-optimality conclusion needs the
same proviso. This report gives one independent check of this objection;
the parent should obtain the other reviewer's coverage and reconcile the
corrected statement rather than silently promoting this frozen sentence.

### Complete arithmetic and bit costs

All old q/y/path fields, raw rows, product declarations, occurrence lists,
objective entries and certificate acquisition/validation costs are counted
at their actual size. A full rectangle can be checked using local dense
indices and one slot per actually required path, after comparing required
size against the actual list length. This comparison precedes allocation
for malformed declarations. Empty-outlet pools still require their q,
simplex and output records. Native expression-tree parsing, foreign names
and expansion are not free consequences of the linear theorem.

Margins and all explicit patches require one linear scan, and the total
stored nonzero-or-touched row/pool table has at most the raw occurrence
count. Baseline validation is separate from a pool-specific test but is
included or charged at its actual cost. No optimization engine is hidden
inside a patch. Full-output costs and binary index lengths are separate
from the arithmetic convention.

The conservative polynomial bit bound is sound. With a common raw
denominator D of `O(Lraw)` bits, each throughput and margin is an integer
numerator over D with polynomial numerator length. The ratio reduces to a
quotient of such numerators. Products, differences and coefficient-weighted
deltas have only a fixed power of D and pool throughput numerators in
their denominators. Multiplying the at-most-P throughput numerators gives
a common denominator of `O(H(Lraw+log(2+H)))` bits, up to fixed constants.
Subset queries add subsets of immutable deltas rather than feeding query
answers back as new data. Reduced exact arithmetic therefore remains
polynomial in input length. No linear bit-time or floating-point
conditioning conclusion follows for small positive F.

### Boundary claims

PR-X1's old W satisfies both column sums and the four planes. Its two row
margins are `3/10,7/10`; the unique rank-one proposal has first entry
`27/100`, beyond the old upper fiber endpoint `1/5`. Fixing the old q
would force the first row total to `1/5`, contradicting the stated
`3/10` source-total row. The new q proposal solves that distinct problem.
PR-X2's immutable upper bound and its quality row both have activity cap
`1/5` at the old y, so the target violates them. Direct path objective
increase is exactly `7/100` and cutoff `1/5` rejects it. In PR-X3, the
shared-row activities are exactly `2/5`, `47/100`, and `54/100`; the
terminal interpretation gives `(9/5)*(5/18)=1/2`. PR-X4's zero/empty
conventions and tiny positive-throughput encoding are valid. These
fixtures do not prove useful pass frequency, hardness or solver savings.

## Local sources, overlap and practical value

The mandatory earlier comparisons were checked against their actual local
statements: final `paper-adaptive-obbt/sections/certificates.tex`, current
round/Protection/Objective ceiling/`sec:cert-cost`;
`research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R4;
and `research-20260922/iterated-obbt/theory.md`, setting/operator and
monotonicity. They already supply primal filtering, persistent witnesses,
same-relaxation lower bounds, discovery versus checking and nested
relaxation scope. T5 supplies the fixed-input common-witness slice;
MB1--MB3 supply the larger q-only movable-block LP. PR is a cheap
sufficient point producer, not a larger witness class or better optimum.

PB1Q in the contemporaneous `pq-repair-bridge/RESULTS.md` gives the same
q-only ratio under pointwise column consistency, including the same
tightened-box inequality. PB2/PB3 give the same margin/economic/sparse-delta
core, and PB5 supplies the same persistent interpretation. PR's empty
outlet and fixed-extra-product bookkeeping are useful scope details but
do not make that overlapping mathematics a second contribution. The
broader PB producer can also change outlets when column consistency is
absent; PR is not proved applicable to those points. Neither package's
unreviewed status is used as a proof premise for the other here.

I independently read `instance.py:build_pq`, lines 71--107. It explicitly
adds the simplex, columns, capacity RLT, source/terminal/quality rows and
an additive default path objective; the `cpath` override can be arbitrary.
This verifies a construction template, not all retained data or finite
solver-generated domains. `gen_points.py`'s opening and `lp_step` already
use alternating LPs to produce original-feasible points with numerical
tolerances. Neither solver-importing module was executed.

Retained Alfaki--Haugland, Section 4.1, pp. 903--904, already defines
source proportions by throughput ratios and interprets the path columns
and pool-capacity RLT strengthening. Its STP section adds a second product
description, outside PR0. Retained Audet et al., Section 2.2 and the
alternating-method discussion, already describe polyhedral fixed-group
subproblems. Retained Dey--Kocuk--Santana's abstract/introduction supplies
rank-one sets with side rows and pooling applications; formula-image gaps
do not establish absence of any matching algorithm. Retained
Jalilian--Kocuk's introduction/Section 2 explicitly identifies row/column
margins with incoming/outgoing flows, rank-one pooling structure and
bound-tightening antecedents. The retained file is dated June 21, 2023,
despite its directory name. No external reference was followed.

The useful candidate contract is graph-free linear-work proposal
acquisition and shared exact checking at an actually validated strengthened
PQ point. Ratios, rank-one normalization, additive transport economics,
sparse row deltas and T5 persistence are antecedents. A native implementation
using the same ratios and sparse patch replay is the strongest identical-
information baseline; PR's comparison is not a speedup over that method.
The MB/alternating LP can change margins and find points PR rejects.
The actual model rows/point must satisfy PR0; missing column rows in
named raw files do not prove this premise at a generated relaxation point.
No useful point, adapter, pass frequency or certified gap is supplied for
those files by this mathematical package.

Under continuous original semantics, all-pool graph recovery at a matching
certified relaxation value already solves that node's original objective
problem. That stronger primal baseline should precede a mere zero-ceiling
interpretation. For partially passing pools, terminal quality/path bounds
may reject most proposals and a large baseline gap remains a large ceiling.
None of the finite checks establishes net practical impact or priority.

## Targeted checks actually run

All writes are confined to this report and
`checks/pq-native-repair-b-r1/`. Commands from the repository root:

```sh
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r1/check_identities.py initial
python3 -B research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r1/check_exact.py > research-20261026-bound-tightening/checks/pq-native-repair-b-r1/author-replay.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r1/check_review.py > research-20261026-bound-tightening/checks/pq-native-repair-b-r1/review-checks.json
cmp research-20261026-bound-tightening/reviews/inputs/pq-native-repair-r1/exact-checks.json research-20261026-bound-tightening/checks/pq-native-repair-b-r1/author-replay.json
python3 -B research-20261026-bound-tightening/checks/pq-native-repair-b-r1/check_identities.py final
cmp research-20261026-bound-tightening/checks/pq-native-repair-b-r1/initial-identities.json research-20261026-bound-tightening/checks/pq-native-repair-b-r1/final-identities.json
```

All exited zero. The review checker was run three times, strengthening
the integrality counterexample to include a changed q proposal, an
activation gating row and explicit old/new four-plane checks. A small
read-only `python3 -B` snippet printed the two extra PB source hashes from
the final record. The report was published from the scratch draft using
exclusive file creation to avoid overwriting a concurrent report. A
closeout `check_identities.py closeout` again verified all frozen/live and
source identities, and `sha256sum` recorded this report's then-current hash.

The author replay matches its saved JSON byte-for-byte: 160 fixtures,
403 singleton patches, 1,232 subset replays, 605 passing subsets replayed
on smaller q boxes, 2,190 margin identities, 3,157 rank minors, 403 economic
identities and nine boundary groups. Its full-point replay is independent
of its row-delta cache but shares the same proposal routine; it is finite
evidence, not an asymptotic parser or utility proof.

The review-owned checker imports no author code. It independently checks
969 feasible rational two-source/two-outlet current points in unit and
tightened unequal q boxes, with positive, zero and fixed outlet bounds.
504 have changed proportion vectors and nine have zero throughput. Every
proposal satisfies q boxes, margins, graph rank, additive economics and
four planes on asymmetric smaller containing q boxes. It also compares
2,560 raw signed/repeated/canceling five-pool row decisions against direct
full-point evaluation, with q costs, equality ranges and absent sides.
The fractional-activation counterexample is checked separately.

No solver, installation, external/network source, project-wide check or
CI status/log inspection was used. These exact finite probes supplement
the mathematical review and do not prove asymptotic allocation/bit cost,
adapter completeness, numerical safety, pass frequency or runtime savings.
