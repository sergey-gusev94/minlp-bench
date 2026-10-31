Current mathematical review status: the complete r2 pair is reconciled in
[ACCEPTED.md](../../reviews/ACCEPTED.md). The source-audit record below is
historical and does not itself supply either mathematical review.

# Bounded repository-local comparison for FCERT

2026-10-26. Source comparison only; this is neither independent mathematical
review. No network, downloads, installation, external services, or child
agents were used. No source was edited. Local absence cannot establish
publication priority. Every new claim/example/cost remains at 0 / 2 reviews.
Paths below are relative to the repository root unless stated otherwise.

## Exact antecedent versions and use

Read root AGENTS.md and research-20261026-bound-tightening/AGENTS.md.
Read the frozen fast-forest FM0--FM6 RESULTS in full, using a full read
and a focused second read of FM1--FM6. Read its companion local audit.
Read the original forest-cutoff RESULTS, especially the model, exact scalar
operations, conditional-value proof, primal reconstruction, and cost/bit
sections. The first combined display was truncated; focused reads supplied
the relevant missing FM text. These files are concurrent antecedents;
FCERT does not independently review or promote them.

SHA256 observed during this assignment:

```
reviews/inputs/fast-forest-messages-r1/RESULTS.md
6ba78d3689afaa758321d26051ebd8e43297e47462f7bc83ae82f0dc1c7dbafb
reviews/inputs/fast-forest-messages-r1/manifest.json
03dc7bba597dc6ea89aca11b0d4e34421d7a8b6222d7bc77b73556b07918d678
directions/forest-cutoff/RESULTS.md
842f8148f3c99b1731595c06890cc61d91149efc9c0abff79fdfea1fde3bbeb0
```

These three paths are relative to research-20261026-bound-tightening.
No runtime import of either producer appears in the FCERT checker.

FC0/FC1 already give the exact continuous affine forest model, scalar
convex PL operations, minimum/primal reconstruction, and explicit-message
cost. FC3 removes the dense cutoff from the graph and compares its scalar
minimum. FM0--FM4 propose a faster persistent implementation and attainer;
FM5 proposes its polynomial bit bound; FM6 accounts for repeated calls.
FCERT takes no credit for any of these results, reservoir peeling, or
all-cutoff filtration. Its fast complete contract is explicitly conditional
on the frozen producer. The certificate pass uses the original sparse rows
and proposed primal, not FM message internals or smooth KKT assumptions.

## Prior rigorous LP certification

Read relevant retained full-text sections, without following any links:

- `literature/papers/neumaier2004-safe-bounds-in-linear-and/fulltext.md`,
  Neumaier and Shcherbina, *Safe bounds in linear and mixed-integer linear
  programming*: §§3--4, especially the bounded residual correction,
  original-versus-presolved LP warning, and infeasibility certificates.
  Rigorous lower bounds from approximate multipliers, exact/interval
  residual checking, and ray-style infeasibility proofs are antecedents.
  FCERT's exact algebra is not a new certification principle. Its model
  is much narrower, allowing a linear arithmetic certificate constructor
  instead of a general approximate-dual correction procedure.
- `literature/papers/steffy2013-valid-linear-programming-bounds-for/fulltext.md`,
  Steffy and Wolter, *Valid Linear Programming Bounds for Exact
  Mixed-Integer Programming*: §§2, 3.1, 3.2, and 3.6. Project-and-shift
  repairs approximate dual solutions using a full-rank subset and an
  interior corrector; §3.6 treats both exact dual rays and bounds beyond
  a cutoff, with explicit applicability limits and fallback to exact LP.
  Thus neither optimal dual output nor a cutoff/infeasibility distinction
  is novel here. FCERT does not need an approximate dual, interior
  corrector, selected nonsingular submatrix, or setup LP. It instead
  requires a forest and, for optimum prices, an exact optimal primal.
  The paper also explains why finite primal bounds fit its setup
  assumptions; zero-width bounds here are not evidence against that paper.
- `literature/papers/jansson2004-rigorous-lower-and-upper-bounds/paper.md`
  is an unread/metadata-only local record. No detailed theorem comparison
  with Jansson is asserted; the retained primary full text is absent in
  that package. Its title and metadata alone do not justify a novelty claim.

The final checker recomputes signs, stationarity, RHS, and objective equality
from rows. An exact representation does not excuse omitting original-row
mapping after bound absorption. This is consistent with the earlier safe
certification literature, not an alternative to its correctness standard.

## Tree consistency and message/LP duality

- `literature/papers/faltings1994-arc-consistency-for-continuous-variables/fulltext.md`,
  Faltings, *Arc-consistency for continuous variables*: introduction and
  §3/Theorem 3.2 as identified in the retained text/audit. Upward/downward
  continuous tree consistency, exact reconstruction on trees, and finite
  tree termination are antecedents. Its general binary continuous regions
  require more geometry; FCERT0's arbitrary arity works because a factor
  is only one scalar affine resource constraint. FCERT0 is a specialized
  derivation of interval projections, not a new tree-consistency principle.
- `literature/papers/wainwright2005-map-estimation-via-agreement-on/fulltext.md`,
  Wainwright, Jaakkola, and Willsky, *MAP estimation via agreement on trees:
  message-passing and linear programming*: §II-B explicitly has finite
  discrete alphabets; §IV/Theorem 1 and Corollary 1 give the LP relation
  and exactness on a tree; §V/Theorem 2 and Corollary 2 give message
  fixed-point/dual relationships and ordinary max-product's exact LP
  interpretation on trees. Tree messages producing optimal dual
  information is therefore established. This is not a source theorem
  for rational multipliers on continuous arbitrary-sign high-arity affine
  forests, nor for the specific linear transposed-price pass here.
- `literature/papers/moallemi2010-convergence-of-min-sum-message/fulltext.md`
  is a retained artifact dated 28 May 2007, *Convergence of the Min-Sum
  Algorithm for Convex Optimization*. Read its introduction and model:
  strict convexity, coercivity, differentiability, scaled diagonal
  dominance for convergence; §5 discusses approximate continuous messages.
  It is not a source for singleton-bound normals or exact degenerate LP
  multiplier recovery. Do not conflate the directory year with the
  artifact date or invoke its smooth hypotheses for this LP model.
- `research-20261022-structural-oracles/theory/literature.md`, bucket
  elimination, two-way messages, and caching sections, already credit
  Dechter/Kask and the general elimination/reuse methodology. FCERT claims
  neither that methodology nor a generic inference speedup.

The FM local audit flags tree total-variation algorithms and the limitations
of the locally available primary text. That remains an unresolved comparison,
not novelty evidence for FCERT. A broader source audit might identify the
transposed-price specialization or provenance pass under other terminology.

## October 8 certificate theory and OBBT scope

Read `research-20261008-discopt/certificate-theory.md`, especially §§1--2,
§§6--9, and `research-20261008-discopt/literature-audit.md`, certificate reuse
and branch-screening sections. The theory already uses

```
r=c+A^T lambda+E^T nu,
q=c0-b^T lambda-d^T nu+sum_i min(r_i*l_i,r_i*u_i).
```

It allows arbitrary residual signs, free equality multipliers, and
nonnegative inequality multipliers. It discusses exact multiplier repair,
coordinate-ascent stalling, zero knot weights, no-strict-interior cases in
scalar repair, actual row identities, repeated operands, and emitted
floating-row guards. It separates valid certificate evaluation from
approximate trial generation. Its certificate is valid without exact
stationarity after including the complete residual box minimum. FCERT2
constructs a globally attaining multiplier vector on the forest subclass;
its bound prices make stationarity explicit. This is not a new weak-duality
formula or a general multiplier-repair algorithm for arbitrary LPs.

Observed theory SHA256:

```
59c48863b97f9fe82245dc435921245c59e972dbf0660f02ed208c7cf00438d4
```

Also inspected:

- `paper-adaptive-obbt/sections/certificates.tex`, especially
  `sec:cert-cost`, `prop:round-check`, and the protection/fixed-box scope.
  The source explicitly distinguishes primal witnesses of absent tightening
  from dual proofs of reductions, and checking from discovery. FCERT supplies
  checkable negative fixed-projection repairs, not a new protection theorem.
- `research-20261003-adaptive-obbt/theory/remaining-benefit.md`, R1--R3:
  continuous rebuilt-relaxation scope, primal filtering, lifted isotonicity,
  and exact finite witnesses are existing. A deletion certificate for a
  single current projection is not a claim about every future hull.
- `research-20260922/iterated-obbt/theory.md`, §1 and Lemma 1:
  monotonicity and preservation/limit scope are antecedents. No iteration,
  convergence rate, or runtime theorem is added by FCERT.

## Search/access limits

Used local `rg --files`, `rg -n`, `sed`, `cat`, and SHA256 reads only.
Initial repository-wide filename discovery was too broad and truncated;
it was not treated as exhaustive evidence. Subsequent source reads were
restricted to the named current sources and retained primary packages.
A combined output containing long primary excerpts also truncated;
focused section reads and term locators were used for the stated claims.
No literature database was changed and no missing text was fetched.
The review requirement is still outstanding for every FCERT claim.
