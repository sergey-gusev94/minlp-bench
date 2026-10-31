# IM03 whole-packet review B: initial frozen payload

Verdict: **CHANGES REQUESTED**, limited to the concrete checker issue below and
an explicit power-domain qualification. The main continuous square-root
projection result is mathematically sound under its displayed assumptions.
The honest deferral and closed source/cost gates are justified.

Reviewed payload-manifest SHA256:
`1fbbc95df62ee752ba57504c0f5a1164dc12cbe54cfe684e4375d61dbde8001e`.
All 100 payload files match before and after this review. Captured source-map
identities pass; independent Git-blob SHA1 reconstruction matches all 16
recorded frozen source blobs. This is not a whole-solver correctness audit.

## Findings

1. **IM03-B-01, P2, checks/source_screen.py positive qualification/output.**
   `qualify()` returns `objective` as a dictionary with `(kind,index)` tuple
   keys. `screen()` places that object in the result and the CLI calls
   `json.dumps(..., default=str)`. JSON's default callback does not convert
   dictionary keys. A positive result therefore raises TypeError. Exact
   reproduction on `fixtures/direct-pair.nl` is preserved in
   `serialization-failure.json`. This does not change the immutable official
   negative screen, which found no positives, or invalidate the proof. It
   does prevent the source checker's selected positive grammar from producing
   a complete canonical record. Return sorted structured coefficient records
   and test successful JSON serialization/roundtrip, including exact dyadic
   objective coefficients, sense and offset.

2. **IM03-B-02, P2, report-theory.tex Other normalization and shifted boxes.**
   The general-power aside introduces `a_i x_i^p`, then says a smaller positive
   normalization gives a lower-only cost bound, without explicitly retaining
   `0<p<1`, positive `a_i`, and `x_i>=0`. In this paragraph's concave-resource
   context those restrictions are necessary. Negative p reverses the
   underestimate direction, while p>1 is outside the concave minimum theorem.
   State the inherited domain explicitly. This is a scope correction to an
   explanatory aside; the selected square-root theorem and all executed
   fixtures remain in scope.

No other actionable finding was identified across proof, numerical/export,
source and native cost claims or improvement dispositions.

## Whole-packet assessment

The greedy vector majorizes every capped allocation, and the finite
piecewise-linear representation supplies the missing elementary concave-sum
argument. Disjoint group attainment proves the exact subset image for the
pair. Prefix/reflected-prefix cells have the claimed concavity; strict lower
endpoint violations safely exclude only their own cells. Retaining every
unresolved cell and exporting its interval hull preserves disconnected
feasible pieces. The four-variable holes and shifted-cost counterexamples
are valid. Original-row attainment is correctly unnecessary for a proved
lower-only containing-domain restriction and correctly required for primal
or whole-model claims.

The two-radical polynomial and sign guard are correct. The isqrt enclosures
are outward by exact integer inequalities. No approximate minimum prunes.
Equality, negative-radicand/invalid-subset/precision/work-cap refusals and
conditional/local scope are distinct. Boxwise coefficient-error delivery
and downward/upward coordinate conversion are valid contracts; no native
implementation or deadline/bit-cost guarantee is claimed for the offline
fixture.

The complete grammar is deliberately narrow. The lexical prefilter is
incomplete, all 19 full parses are refused, and the 1,609-entry inventory does
not prove absence of another representation or useful containing block.
The full original bytes, every parsed row/domain, objective sense/offset and
dyadic AST numbers are preserved. Unsupported original rows are not dropped
into feasibility or optimum claims. The source and cost gates remain closed
separately for Discopt and SCIP, with ready_for_code=false.

The identified owners are authentic frozen-source paths. Discopt's actual
solver calls reach generic root FBBT and OBBT helpers; its model-bound bridge
refuses globally adopting optimality-derived boxes. SCIP's nonlinear handler
queues reverse propagation and uses local bound-tightening APIs; its OBBT
filter/timing/iteration defaults match the report. Generic owner existence
is correctly not promoted to IM03 exposure or native activation. The
consolidated nonlinear-row refusal and five ROOT methods do not establish a
complete IM03 bridge.

The possible mechanism—combining a resource equality with a concave budget
before LP probes/branching—is plausible, with explicit native FBBT/OBBT
competition and complete recognition/conversion/revalidation/arithmetic/export
cost obligations. No speed conclusion is drawn from row counts, operation
counts, gaps or the synthetic examples. The unchanged-hull adverse case,
historical cold-detector overhead/tolerance failures, shifted-domain hazards,
finite-screen refusals and adjacent moment/R15 limitations are retained.
Meaningful improvement dispositions are specific and bounded.

The standalone report build/readback is an author-local artifact. It does
not satisfy ROOT actual integration/build/readback/two-review requirements,
and no separate explicit implementation release exists. The inherited
publication/count bindings are context, not a release. This review adds no
family, source advice, native result or authorization.

## Checks and limits

Executed only fresh targeted outputs under `reviews/reviewer-B`:

- `checks/packet_check.py`: all 100 payload file hashes, 34 captured input
  identities, gate/evidence contracts and supplied ROOT gate hash pass.
- `checks/projection_check.py`: 546 vertex comparisons, 5,049 guarded radical
  comparisons, 992 grid observations and four refusals pass.
- `checks/source_check.py`: synthetic grammar, exact stored tenth, five
  negative cases and all 19 frozen official parses pass.
- `independent_checks.py`: 400 known feasible exact-square allocation checks
  over random heterogeneous caps/subsets, including low precision/depth;
  16 Git-blob hashes; all 19 official dimensions, row/domain coverage,
  objective senses and dyadic AST leaves pass.
- Positive-output serialization reproduces IM03-B-01.

My first temporary independent script accidentally shadowed Python's map
built-in and failed before writing its result. That reviewer-script failure
is preserved separately in `reviewer-script-failure.json`; the corrected
script/result are retained. It is unrelated to packet code.

Read all final authored documents and checkers, the synthetic fixture,
manifest and evidence summaries; revalidated every captured payload blob.
Inspected claim-bearing native source paths and their actual root callers,
relevant original U01 primary theory/kernels, original historical review and
adverse passages, and official source structure. The large full baseline
snapshots were provenance inputs, not a claim of complete solver-code
correctness review. No retained old kernel was executed. No native solver,
feature rerun, source recapture, project-wide check, CI inspection, shared
report edit or external action was performed. Parent will issue a corrected
final payload for another whole-packet/hash check; this initial review stays
immutable.
