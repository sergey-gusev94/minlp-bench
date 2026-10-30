# Shared affine repair: independent full review A, round 1

2026-10-27. Reviewer `/root/cs_review_b`, assigned this separate review A.
I am independent of the SR author and did not read another current SR
review or its scratch.

**Verdict: the core mathematics, retained evaluation and headline complete
cost/storage/bit bounds pass. One local cache-cost sentence requires the
minor accounting clarification below.** No change to the projector,
minimum-norm rule, retained outcomes or headline bound is required. This
is one full review, not the required pair. It establishes neither priority
nor practical savings; the producer fails every retained singleton tested.

## Frozen target and identity

The target is every file in `inputs/shared-affine-repair-r1/manifest.json`:

| File | SHA-256 |
| --- | --- |
| RESULTS.md | `d5fec02b85739b2eee0ee4ec236919d9ebd3c08a7f4beecb89d4ec588be3fbaa` |
| LOCAL-AUDIT.md | `da653cc6221f0a91c2c5e3fe0c13d3dcf1f09950ae9b64607e684bce78120ec3` |
| VERIFICATION.md | `cd620885bdd1599c845aa3c6fac770b71b4a9f9adda8038424a0b7e0b56e4126` |
| check_exact.py | `bc6a12210c22a3879990534301a0370782eadee4a50f5432816267df01684428` |
| check_retained.py | `e05b04c86350ff43b3a464d1ea0988afe2df1c4bd755289312dac27568c41ca5` |
| retained-evaluation.json | `5b34ecb1f3118189b70140a9a73eff36ac96f454aa33cf4abbcc291568abf62a` |
| sources.sha256 | `fb2c8ef76cc7dc27c29ce22e2a82efa3510fe210b574a90fc5ccead8b1477b76` |
| dependencies.json | `46cf95b66d31a78d70daa91fd13f68e1f0cecb58cedc34ef29edce2b95be0adc` |

All eight frozen identities, all seven corresponding live author files,
all three declared dependencies and all 18 source hashes matched at intake
and closeout. The dependencies pin the exact decoder plus RC acquisition
and relaxation JSON. Evidence is in
`../checks/shared-affine-repair-a-r1/{initial,final}-identities.json`.
This review concerns these bytes; substantive later changes need fresh
coverage.

I read root/topic AGENTS.md, PROGRAM.md, the complete frozen package and
the relevant local sources. No producer, frozen package or central ledger
was edited. I wrote only this report and its scratch. No external service,
network research, dependency installation, solver, integration, project-wide
verification, CI inspection or child agent was used. Some combined source
reads were truncated; focused excerpts supplied the relevant passages.
No absence or novelty inference relies on truncated output.

## Required minor cache-accounting clarification

SR1 says sparse multiplication costs `O(nnz(A)*N)` and initializes every
entry of the explicit dense M-by-N cache. The arithmetic dot products have
that bound, but initializing all zero entries also costs `O(M*N)`.
There can be arbitrarily many constant zero rows after fixed-input
substitution, so M need not be bounded by nnz(A). Finite variable bounds
do not remove that example.

State the full cache formation/initialization cost as
`O((M+nnz(A))*N)`, with row metadata/read costs already charged to H;
or use the encompassing `O(H*(N+1))` directly. The N=0 case can omit the
empty numeric cache. **SR4.1 already includes this cost**, because H counts
every raw row and M is O(H). The complete dense memory bound also already
counts M*N. This is a local accounting clarification, not a change to the
proposed algorithm or final complexity theorem. The parent should apply
and record it before describing every local cost claim as reconciled.

## Complete claim coverage

| Unit | Verdict and independently checked scope |
| --- | --- |
| SR0 | Pass. Complete fixed-input projection, distinct direct products and square labels, every constant row and inequality side, finite bounds, exact baseline/cutoff/lower proof, complete supports including zero errors, sparse raw input and invalid/unsupported distinctions. |
| SR1 | Pass with the cache-initialization clarification above. Sparse E-row outer products, kernel/row-space equivalence of E and E-transpose-E, N-by-N rank work, full-row-rank Gram inverse, exact rational orthogonal projector, cached A/c products and their complete costs. |
| SR2 | Pass. Singular principal-Gram consistency in both directions, independence of the selected multiplier solution, unique minimum-norm correction, rationality, explicit left-null inconsistency witness, empty support and limits of raw-row certificate output. |
| SR3 | Pass. Complete one-sided inequality/bound/cost/cutoff checks, cached versus direct activity changes, UNCLASSIFIED on proposal failure, active-row hardening boundary, genuine alternative feasible repair, T5 induction and integer/model/cutoff qualifications. |
| SR4 | Pass. Complete raw mapping and equality compilation, all query solves and inequality sides, dense-cache memory and workspace, sparse handles versus full reconstruction/output, rebuilding scope and polynomial exact bit costs. |
| SR5 | Pass. Raw source/parser binding; all 130 LP rows, boxes, primal/lower proof and original incumbent; complete 20-W slice; rank and side counts; every one of the five patches, objective changes and violation sets; stronger supplied pool witness; explicit dependence on reviewed RC for the nonlinear gap. |
| SR6 and audit | Pass as bounded interpretation. Projection/affine-repair/T3/T5 overlap is explicit; the retained failures demote this producer, not every repair family or model. No useful new retained ceiling, prevalence or speed claim follows. |
| Checkers and supporting boundaries | Pass within the finite scope described below. Neither checker is a generic nonlinear frontend or evidence that norm projection solves the inequalities. |

## Independent mathematical assessment

For any real u, `u^T E^T E u=||E u||^2`, so E and K=E-transpose-E have
the same kernel and therefore the same row space. A sparse row of degree d
contributes d-squared outer-product entries. Summing gives at most
N*nnz(E), plus explicitly charged raw reading/normalization and N-squared
initialization. Elimination on the N-by-N K, rather than an uncharged tall
E, obtains a full-row-rank basis within O(N-cubed) rational operations.
Its Gram is positive definite, so the stated P is symmetric, idempotent,
annihilated by E and identity on ker(E). Zero and full equality rank are
covered. No active inequality is silently used as an equality.

For a support selector R, set B=R*P. Then B*B-transpose=R*P*R-transpose=G.
The kernels of B-transpose and G coincide by the squared-norm identity,
so their range orthogonal complements give range(G)=range(B). This proves
consistency equivalence for the target d. For any two solutions of the
singular Gram system, their correction difference has squared norm zero,
so h is unique even when lambda is not. Any feasible equality correction
u obeys `h^T(u-h)=0`; the Pythagorean identity proves the unique norm
minimum. These are real statements with rational solutions by elimination.
An inconsistent symmetric Gram supplies a rational null vector pairing
nontrivially with d and therefore proves actual equality infeasibility.
It does not promise uncharged multipliers for the original raw rows.

The cached activities and objective equal direct multiplication because
h=P[:,S]*lambda. Passing every row, finite bound and cutoff therefore
gives a feasible smallest-box witness. Its products incident to the action
are graph-exact; every untargeted product retains its old fixed-input fiber.
The existing T5/nesting induction proves the stated restricted future
ceiling. Failure of this norm selector at an inequality or cutoff does
not disprove the existence of a different common witness, and a negative
proposed cost change at an infeasible point is not a valid bound.

Both active-inequality examples are sound. For `-w-y<=0`, the correction
(1/4,0) moves inward. Hardening that row to equality imposes
(1/4,-1/4), conflicting with y>=0. For `w-y<=0`, the norm proposal fails
while (1/4,1/4) satisfies the actual one-sided row and unit bounds.
The additional bound example has the same distinction. Strict interior
anchors are unnecessary for checking a concrete repair, but norm
minimality does not supply inequality feasibility.

After the cache correction, the complete bound follows from raw O(H+D)
work, O(H*N+N-cubed) compilation, O(k-cubed) principal-Gram solves and
O(M*k) full activity checks. Nonempty supports have k<=N<=M; empty supports
reuse the already checked baseline with constant output work. Thus
SR4.1 covers all n flags/handles without concealing an optimization call.
Dense P/K/basis/workspace fit N-squared, T fits M*N, and stored query
solutions total O(D). Raw data and output records retain their stated
cost. Producing one full h takes O(N*k+N), followed by O(H) raw replay and
actual output. A finite reference using dense matrices is not a claimed
sparse frontend or runtime proof.

The bit argument is valid for reduced rational or fraction-free algebra.
K entries are explicit sums of rational products; elimination, Gram
inversion and support solves have determinant/minor representations of
polynomial encoding. Cached dot products and activities are finite sums
of those values, so intermediate and output bits stay polynomial in the
full input encoding. This does not preserve the arithmetic exponent as a
bit exponent, remove dense memory, or guarantee numerical conditioning.

## Independent retained-file reconstruction

The review checker contains its own exact XML decoder. It does not import
the pinned producer decoder or retained-checker row construction. It
checks zero raw row/objective constants, exact decimals, sparse linear and
quadratic coefficients, product identities and all bounds. Independently
rebuilding the 37 raw affine rows, 80 McCormick planes, eight column rows
and five capacity-RLT rows matches every declared sparse row in the
130-row JSON.

The current 33-field point satisfies every row/bound/cutoff and has value
L=-13220/23. The exact nonnegative raw-upper-row multiplier identity,
remaining nonnegative coefficients and nonnegative coordinate bounds
independently prove that same lower bound. The supplied original incumbent
also passes all raw/strengthened rows and every graph product. RC's strict
original gap greater than six remains a **reviewed dependency**: the
ACCEPTED entry identifies the exact frozen RC snapshot and its two full
reviews. I read its quantitative proof for context rather than claiming
that rerunning SR's JSON check reproves the nonlinear gap theorem.

At fixed coordinates 0--12, the complete residual consists of 20 W fields.
There are ten true equalities including two constant simplex rows, rank
eight, and 160 inequality sides including W bounds. The equality subspace
separates by pool/outlet column. Therefore, when one source path error is
forced, its minimum-norm correction is that error in the selected source
and the negative error divided equally among its other pool sources.
The review checker derives this formula directly from the column equations
and verifies it against an independent stacked-system norm oracle.

Every resulting full patch and violation set equals the frozen record:

| q | Objective change from L | Independently reproduced obstruction |
| --- | --- | --- |
| 0 | 415/23 | raw18 and raw34 |
| 1 | 415/23 | raw18 and raw34 |
| 2 | 1925/1587 | W28=-25/138, raw20/raw29/raw34, two McCormick sides |
| 3 | -7215/529 | raw18/raw20/raw29 |
| 4 | -160/69 | raw20/raw29 |

All four products per label are included, even the zero-error A/C fields.
All five proposals fail. The full source signatures have the stated rank,
and no donor dependence is needed to form these equality projections.
The stronger supplied whole-pool P proposal is also independently checked:
changing qP to (0,1) retains every declared row, makes all P paths exact,
and keeps value L. The compiler does not improve that different-input
witness. ER6 itself explicitly supplies the stronger q-middle-zero root
point, so omitting that reservoir would make a synthetic impact comparison
misleading. These observations support the stated demotion, not a general
repair impossibility or a conclusion that OBBT is profitable.

## Targeted commands and results

These commands ran from the repository root and exited zero:

```sh
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-a-r1/check_exact.py > research-20261026-bound-tightening/checks/shared-affine-repair-a-r1/author-matrix-replay.log
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-a-r1/check_retained.py --repo-root /home/sgusev/repo/minlp-notes > research-20261026-bound-tightening/checks/shared-affine-repair-a-r1/author-retained-replay.log
python3 -B research-20261026-bound-tightening/checks/shared-affine-repair-a-r1/independent_checks.py
```

The first two use byte-identical copies of all required frozen files. The
retained invocation defaults to byte comparison and writes no frozen data.
The first reproduces all 216 author fixtures and seven boundary groups;
the second reproduces every recorded retained proposal.

The independent script compares 1,120 arbitrary-target repairs with a
direct stacked-equality minimum-norm oracle; 524 are inconsistent. It also
compares the compiled projector with an independently constructed
kernel-basis projector, checks left-null certificates and complete cached
row/cost changes, tests 195 tall equality rows, and handles empty residual
dimension. Its retained half independently decodes/reconstructs the full
raw problem and checks every field described above. Evidence is finite;
the general algebra, costs and encoding were assessed through proofs.
Initial/final SHA-256 checks separately verify all target/dependency/source
identities. No project-wide or CI result is asserted.

## Source and practical-value comparison

Directly inspected antecedents include T3's supplied equality-repair map,
row budgets and aggregate correction, and T5's complete fixed-input slice
in `directions/objective-benefit/main.md`. The old affine-repair exploration
already has `R(x)=x-K(Ax-b)` and its retraction identities; the old spectral
normalization note already constructs an exact rational orthogonal projector
with polynomial encoding. The final adaptive-OBBT manuscript and October-3/
September-22 notes already supply protection, feasible-repair qualifications,
lifted nesting and finding-versus-checking costs. None is a new SR principle.

Liberti--Pantelides Section 3.1 in the retained primary text explicitly
uses product residuals u=w-xy, the nullspace equation A*u=0, and pivot/free
elimination. Its subsequent warning about nonredundant McCormick rows is
relevant: SR correctly retains every actual fiber and row rather than
inferring relaxation equivalence from original nonlinear equivalence.

The useful surviving unit is a fully counted dense compiler and an exact
negative evaluation on a real certified point. It removes a supplied
equality inverse but does not find inequality-feasible repairs, improve the
best T5 witness, or establish an economic selection rule. Dense memory,
normal-equation conditioning and competition with sparse repairs or
warm-started LPs remain substantive. Different metrics, starting points,
block proposals or a full T5 solve can behave differently. Publication
priority, broad applicability, numerical robustness, pass frequency and
net solver savings remain unresolved after this review.
