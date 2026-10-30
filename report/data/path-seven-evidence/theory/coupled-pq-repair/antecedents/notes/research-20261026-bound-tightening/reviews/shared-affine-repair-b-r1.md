# Shared affine repair: independent full review B, round 1

2026-10-27. Reviewer `/root/cost_review_b_new`, independent nonauthor review.
I read no other current SR review or scratch, created no agents and edited
no producer, frozen input or central ledger. Only repository sources were
used.

**Verdict: scoped mathematical/factual pass for SR0--SR6 and all supporting
claims, subject to one minor local cost-accounting clarification in SR1.**
The explicit dense cache requires `O((M+nnz(A))*N)` work including zero
initialization; `O(nnz(A)*N)` alone does not pay for retained zero rows.
The complete SR4 bound already includes that work. No proposal, proof of
minimum norm, final cost formula or retained factual result needs changing.
The clarification is detailed below and should be applied before promotion.

This supplies one full independent review, not the required pair. The
compiler remains supporting incomplete proposal theory. It establishes no
new projection principle, useful retained ceiling, publication priority,
model prevalence, numerical robustness or solver savings.

## Exact target and integrity

I read all eight manifested frozen files in
`inputs/shared-affine-repair-r1/`: RESULTS, LOCAL-AUDIT, VERIFICATION, both
complete scripts, retained-evaluation.json, sources.sha256 and
dependencies.json. The complete retained JSON was checked programmatically,
including all five full points/patches/targets/multipliers, values,
violations, compiled-violation fields and source-moment signatures.

RESULTS.md SHA-256:
`d5fec02b85739b2eee0ee4ec236919d9ebd3c08a7f4beecb89d4ec588be3fbaa`.
LOCAL-AUDIT.md SHA-256:
`da653cc6221f0a91c2c5e3fe0c13d3dcf1f09950ae9b64607e684bce78120ec3`.
Retained JSON SHA-256:
`5b34ecb1f3118189b70140a9a73eff36ac96f454aa33cf4abbcc291568abf62a`.
dependencies.json SHA-256:
`46cf95b66d31a78d70daa91fd13f68e1f0cecb58cedc34ef29edce2b95be0adc`.

All eight frozen hashes/sizes, seven corresponding live files, eighteen
source identities and three explicit dependencies match initially and
finally. The explicit dependencies bind the exact decoder, RC acquisition
JSON and RC relaxation JSON. Review-owned records and tests are in
`../checks/shared-affine-repair-b-r1/`. Root/topic AGENTS.md, PROGRAM.md
and the topic assessment govern scope. A combined large RC JSON display
was truncated; relevant RC proof/source passages were reread directly and
the numerical artifacts were subsequently validated programmatically.
No absence conclusion rests on truncated output.

## Whole-package coverage

| Unit | Verdict | Independent review coverage |
| --- | --- | --- |
| SR0 | Pass | Complete fixed-input projection, all original-only checks, product/square targets and zero-error support entries, continuous recourse, actual equalities versus one-sided inequalities, finite bounds, baseline/lower-proof acquisition and unsupported bindings. |
| SR1 | Pass with local accounting clarification | Sparse `E^T E` construction, equality row-space recovery, exact rational orthogonal projector, zero/full rank, dense P/T/g/slack preprocessing and actual zero-row initialization work. |
| SR2 | Pass | Singular support Grams, range/consistency equivalence, any particular rational multiplier, correction independence, unique minimum norm, explicit inconsistency certificate and narrow T5 emptiness interpretation. |
| SR3 | Pass | Cached versus direct row/objective activity, all inequality/bound/cutoff checks, UNCLASSIFIED failures, persistent selected-action ceiling, changed-row/cutoff/integer limits and both active-inequality examples. |
| SR4 | Pass | Full raw/evaluation/index work, tall equality handling, dense preprocessing/query/storage, empty/no-recourse cases, all output/copy/translation costs, immutable cache scope and polynomial bit accounting. |
| SR5 | Pass | Exact RC/source binding, 33 coordinates and 130 declared rows, fixed first 13 originals/all 20 W residuals, 10 equality rows/rank 8/160 inequality sides, complete supports, all five patches/objectives/failure lists, source-signature ranks, strict-gap dependency and stronger-baseline caveats. |
| SR6 | Pass | Supporting rather than new projection status, failed retained acquisition, incomplete inequality repair, no generic T5 failure inference and the stated next obstacle. |
| Sources/code/evidence | Pass within stated limits | Closest old affine-retraction/projector/T3/nullspace passages, exact matrix and independent raw model checks, historical versus exact evidence, code output behavior, no empirical speedup conclusion. |

## Mathematical review

### Compiler, projector and singular systems

Substituting the entire declared original projection gives homogeneous
equality corrections only because the supplied baseline is checked to
satisfy `E*zbar=e`. A false constant row or invalid baseline is rejected
first. Every finite bound and every one-sided nonequality condition must
remain in A. An active inequality has not become a true equality. Product
supports must include all incidences, including currently zero errors:
otherwise a correction could move such a selected product away from its
required graph value through recourse. The direct-factor label count
justifies `D<=2*p` for singleton labels, not arbitrary action lists.

For the sparse Gram, a row with degree d contributes its d-squared outer
products. Since d<=N, their sum is at most `N*nnz(E)` after raw input is
read/normalized. The `N x N` zero initialization is covered by dense
algebra/storage. For real u, `u^T E^T E u=||E u||^2`, so the Gram and E
have identical kernels and row spaces. Eliminating the bounded-size Gram
therefore acquires a valid row basis without pretending a tall equality
matrix costs only cubic work in N.

Independent F rows make `F F^T` positive definite. The displayed projector
is symmetric; direct multiplication proves idempotence, annihilation by E
and identity on its kernel. It is the real Euclidean orthogonal projector
and has rational entries. Rank zero gives I, including dimension zero;
full equality rank gives zero. No spectral decomposition, conditioning
premise or strictly interior point is needed.

For support selector R, `R P R^T=(R P)(R P)^T`. The squared-norm identity
gives the same kernel for this Gram and `(R P)^T`, so their ranges have the
claimed equivalence. Because every equality correction equals P times
itself, `G*lambda=d` is consistent exactly when the equality/target system
is consistent. A null difference between two multiplier solutions maps
to a zero correction by `w^T G w=||P R^T w||^2`. Hence the correction is
independent of the chosen particular multiplier.

For every other feasible equality correction u, `u-h` lies in ker(E) and
has zero selected coordinates. Thus
`h^T(u-h)=lambda^T R P(u-h)=lambda^T R(u-h)=0`.
The Pythagorean identity proves unique minimum norm. Rational elimination
finds a rational particular solution whenever a real solution exists.
If inconsistent, a left-null witness of the symmetric Gram lies in
ker(G) and has nonzero dot product with d. This genuinely excludes the
target vector from the equality range, hence excludes that T5 slice.
It says nothing about original infeasibility or another original input.
Mapping that compiled witness to raw-row multipliers is separately charged.

### One-sided feasibility and objective meaning

`A*h=A*P[:,S]*lambda` and `c^T*h=c^T*P[:,S]*lambda` exactly justify the
cached tests. Since h is unique, these activities are also independent
of multiplier choice in singular cases. The full inequality slack vector,
variable bounds, and objective cutoff must be checked. Equality feasibility
and a small norm cannot replace these checks. A failed feasible-norm
proposal remains UNCLASSIFIED, not an empty-slice certificate.

For `-w-y<=0` at zero, forcing w to 1/4 with h=(1/4,0) moves inward.
Artificial hardening to equality produces (1/4,-1/4), which violates a
nonnegative y bound. Conversely `w-y<=0` rejects the same minimum-norm
proposal while (1/4,1/4) is feasible. Both examples can use the stated
half-input direct product and its old four-plane fiber. The separate
three-coordinate bound example is also a valid equality/norm distinction:
(1,-1/2,-1/2) has least norm for its constraints, but a y lower bound can
reject it while (1,0,-1) remains possible. A compatible finite box realizes
that boundary. Nonzero objective coefficients and a tight cutoff can
similarly reject an otherwise equality/box-feasible proposal.

On PASS, all touched products are graph-exact at the fixed original input,
and untouched fibers, recourse bounds and fixed rows have been checked.
The same point is feasible on the smallest selected-coordinate box and
therefore on every containing comparison box. Sound cutoff updates retain
its projection, giving T5's induction and SR3.2. `Lcert` must concern the
same relaxation; a nonlinear-optimum bound cannot replace it. A later
cutoff at least the witness value preserves the witness. Arbitrary new
rows, other-coordinate actions, a new hull, branching or fractional
integer rounding do not inherit this certificate. No best-witness or
search-time claim follows.

## Costs, bits and the one clarification

The full SR4.1 arithmetic bound is sound. Reading and evaluating the full
source costs `O(H+D)`, sparse equality outer products cost `O(H*N)`, and
the Gram/basis/inverse/projector computation costs `O(N^3)`. Dense A/P and
c/P caching fits `O(H*N)`, including its actual output size. Per support,
`k^2` indexed reads plus cubic exact elimination handles consistency or
a null witness; checking cached rows costs `O(M*k+k)`. Finite residual
bounds give `M>=N>=k` for nonempty supports. Empty supports retain the
baseline with constant flag/handle work. Thus all contributions fit
`O(H*(N+1)+N^3+n+sum k_i^3+M*D)` after separately charged acquisition and
lower-proof validation, including N=0 and models without affine recourse.

Dense P/T and one support workspace require the stated
`O(H+N^2+M*N+D+n)` rationals/words. Compact handles need not store n
full h vectors. One requested primal costs `O(N*k+N)` plus full raw
replay/output; all full vectors and raw dual/Farkas maps have their actual
additional costs. The tiny retained program intentionally serializes all
five points as requested evidence; this is not the generic compact-output
claim. No old cache is assumed valid after changing the fixed-input slice.

**Required local accounting clarification.** SR1 currently says sparse
row multiplication costs `O(nnz(A)*N)` and initializes every `M x N`
output entry. True constant/zero A rows are permitted and retained. For
example, with N=2, no equalities, four signed unit bound rows and t true
constant rows, `nnz(A)=4` while the declared dense cache has `2*(t+4)`
entries. Therefore initialization is not bounded by nnz alone. Write
`O((M+nnz(A))*N)` including initialization, or explicitly add `O(M*N)`
zero initialization to the coefficient-multiplication cost. No formula or
algorithm elsewhere changes: H already counts the M raw rows, so SR4.1
has paid for this. Dropping all validated zero rows before caching would
be a different optional normalization; it is unnecessary for the simple
accounting correction requested here.

For bits, K entries are finite sums/products of evaluated rational data.
Reduced rational or fraction-free elimination has polynomial minor/
determinant encodings for the row basis, its Gram inverse and P. Dense
T/g entries are finite dot products. Each support solution or null witness
comes from one bounded-size rational system; fixing free variables to zero
gives the claimed particular-solution encoding. A patch and its activities
have bounded algebraic depth after these systems. These facts establish
polynomial encoding and exact bit cost/storage in full L+H and action lists,
not cubic/linear bit time. Actual raw/certificate/output reading remains
charged. The use of a Gram is no numerical-conditioning recommendation.

## Independent retained reconstruction and factual findings

I independently decoded the pinned raw XML with standard-library XML and
exact decimal fractions, without importing the author decoder, projector
or retained checker. I checked all 33 bounds, objective coefficients,
37 raw affine rows and 20 direct path definitions, then rebuilt the 80
four-plane rows, eight column equalities and five capacity-RLT rows.
Every complete row equals the frozen 130-row JSON. The raw checksum is
`f56e0798ae4f647edb84702cf6abfc1dd84cda514bcf81a693ae21d6c0acb9ed`.

The baseline satisfies every row/bound and has value `-13220/23`. The
nonnegative raw multiplier/residual coefficient identity independently
proves the same lower bound, so it is an exact current primal/lower pair.
Substitution of originals 0..12 leaves all 20 W coordinates 13..32,
ten true equalities including two constant simplexes, rank eight, and
160 one-sided inequalities including all W bounds. I also checked all
stored complete source-moment columns and their ranks (two and three).

The equality space is especially transparent: each nonconstant equality
fixes one outlet's sum across its pool's sources. For one selected source,
the minimum-norm correction assigns its required error to that source and
splits its negative equally among the other sources in that column. This
gives each full h analytically, independently of the author projector.
All four products remain selected, including zero-error columns. The
result matches every stored multiplier, delta, full patch and point.

| q | Exact objective increase | Independently reproduced failures |
| --- | --- | --- |
| 0 | `415/23` | raw18, raw34 |
| 1 | `415/23` | raw18, raw34 |
| 2 | `1925/1587` | W28 bound, raw20, raw29, raw34, mc26 upper-a, mc28 lower-a |
| 3 | `-7215/529` | raw18, raw20, raw29 |
| 4 | `-160/69` | raw20, raw29 |

All violated activities, objective values and compiled-violation lists
match the JSON exactly. In particular W28 is `-25/138` in q2's proposal.
Negative proposed objective changes are attached to infeasible points and
contradict no lower certificate. None of the five gives a valid ceiling.
The full author static replay additionally byte-matches the entire frozen
JSON and verifies the checked original incumbent/cutoff.

RC's original strict gap greater than six is an explicit reviewed
dependency, supported by its two full reports and complete RC4 proof,
not a new inference from a saved scalar. I read that proof: residual
prices bound the two positive and two small cross-products; at epsilon<=6
their product difference is `69064880/174843907>0`, contradicting rank one.
The endpoint arithmetic is independently checked here. This does not
assert an exact original optimum or historical SCIP relaxation identity.

The stronger P whole-pool canonical proposal changes the original q
projection and has a different action contract. The rejected synthetic
ER6 comparison also has a stronger supplied root witness with middle
q and its W row zero and matching lower value, giving zero T5 allowance
for that label without repair. I checked those displayed ER6 values and
the explicit stronger-baseline discussion. The retained failure is useful
negative evidence about this norm selector, not generic T5 infeasibility.

## Local source/value comparison

The closest earlier local note is
`research-20261002/new-direction/affine-repair-exploration.md`, Section 2:
it already defines `R(x)=x-K(Ax-b)`, `L=I-KA`, exact retraction/idempotence
and supplied box preservation, and later warns about dense repair work.
The spectral-normalization note's nonzero-gap section already constructs
the rational orthogonal projector `C(C^T C)^(-1)C^T` with polynomial
encoding. Neither a projector nor rational projection is new here.

Current T3 equations (7)--(9) already provide equality recourse, signed
objective deltas and full row/bound/cutoff budgets; T5 already gives the
strongest fixed-input common-witness LP. SR chooses and compiles one norm
proposal without a supplied right inverse and returns UNCLASSIFIED if
inequalities fail. The final adaptive-OBBT certificates/feasible-repair
sections, October 3 R1--R4 and iterated-OBBT Section 1 already establish
the persistence/order/acquisition distinctions. Uniform original-feasible
repair and automatic sensitivity constants have stronger premises than
this pointwise checked lifted correction.

Retained Liberti--Pantelides (2006), Section 3.1, pp. 7--8, explicitly
forms product residuals and `A*u=0`, splits pivot/nonpivot columns and
recovers dependent products. Its following warning distinguishes original
nonlinear redundancy from redundancy of McCormick rows. It is direct
nullspace/elimination antecedent; SR must keep all actual old fibers and
rows, as it does. ER's sparse circuits and one-sided slack audits remain
stronger inexpensive baselines where applicable.

The shared support-Gram/cache interface is therefore supporting counted
operational work, not a new repair/projection principle. Its dense costs
can exceed sparse repair or warm-started LP work. The same-point retained
evaluation supplies no useful certificate. Different metrics, points or
inequality-aware methods could still succeed, and a failed minimum-norm
proposal proves no general repair lower bound. No novelty or practical
impact claim is cleared by this review.

## Actual targeted verification

I inspected `check_retained.py` output behavior first. With `--output` it
writes only the explicitly supplied scratch file; without it, it only
byte-compares its adjacent saved JSON. Bytecode writes are disabled. The
following commands ran from the repository root and exited zero:

```sh
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/check_identities.py initial
python3 -B research-20261026-bound-tightening/reviews/inputs/shared-affine-repair-r1/check_exact.py > research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/author-exact.log
python3 -B research-20261026-bound-tightening/reviews/inputs/shared-affine-repair-r1/check_retained.py --repo-root /home/sgusev/repo/minlp-notes --output research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/author-retained.json > research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/author-retained.log
cmp research-20261026-bound-tightening/reviews/inputs/shared-affine-repair-r1/retained-evaluation.json research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/author-retained.json
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/check_min_norm.py > research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/min-norm-results.json
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/check_retained_independent.py > research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/independent-retained.json
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/check_identities.py final
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/check_identities.py closeout
cmp research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/initial-identities.json research-20261026-bound-tightening/checks/shared-affine-repair-b-r1/closeout-identities.json
```

The report was copied from its review-owned draft using exclusive creation,
preserving any concurrently existing report. Initial/closeout identity
records are byte-identical.

The author replay passes its 216 fixtures and seven boundary groups.
The review-owned minimum-norm oracle instead parametrizes the full affine
constraint system by a nullspace basis and minimizes its squared norm in
those free coordinates; it does not use the candidate principal projector
Gram. It agrees in 768 rational matrix/action cases: 602 consistent and
166 inconsistent, including tall/redundant/zero equalities, mixed supports,
singular/full rank, rational targets and explicit null certificates. Further
probes cover inward/outward active inequalities, bound/cutoff failure,
empty dimension and the dense zero-row initialization boundary. The
independent raw XML/analytic-column checker verifies the complete retained
matrix and all five proposed vectors as described above.

These finite checks supplement the general proofs. They do not establish
asymptotic cost, numerical robustness, useful model frequency or solver
performance. No external/network access, dependency installation, solver
invocation, project-wide verification or CI inspection was used.
