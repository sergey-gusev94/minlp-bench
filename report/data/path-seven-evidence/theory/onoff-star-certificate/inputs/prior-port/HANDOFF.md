# Continuous on/off star port: source candidate

This delivery is an isolated exact rational sufficient certifier and the
historical saturated proposal, ready for fresh independent math and code
review followed by root's guarded focused test execution. It supplies no
self-approval or test result. Work stays within the two assigned new trees.

Implementation location:
`/home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/onoff_star/`.
Proof and metadata location:
`/home/sgusev/repo/minlp-notes/solver_improvements/consolidated/work/oct25-consolidation/onoff-star-port/`.

The package provides `lower_bound`, `certify`, `verify`, `propose`, and
`Refused`. README.md defines the tuple API, immutable certificate format,
assumptions, limits, and failure meanings. PROOF.md derives the lower bound,
complete feasible-equality implication, and proposal interval. It also proves
the independent tiny active-set reference's coverage.

## Historical authority and reads

The following historical bodies were read in full, without import or execution:

- `/home/sgusev/repo/minlp-notes/solver_improvements/oct25/MINLP-structured-transport-code-20261024-r183/payload/research/star_saturation_r1391.py`
  (chapter37 local-source-41; SHA256
  `ce889d65ff6089477bdf4d13ebb1311704144d7bfc476a54e46d105e293d36a6`).
- `/home/sgusev/repo/minlp-notes/solver_improvements/oct25/MINLP-structured-transport-code-20261024-r183/payload/research/source_star_saturation_r1393.py`
  (chapter37 local-source-40; SHA256
  `b8574888846b8df4fc4bd989bf32d5c8917929ca8a2afffbe1dbad40c62b7e06`).
- Their project parser dependencies, `exact_objective_only_nl_r1382.py` and
  `exact_text_nl_r511.py`, at the same exact directory. Their hashes are in
  input-hashes.json. Standard-library dependency implementations were not
  audited. Parser dependencies are provenance context; none is imported or
  ported here.

The exact coverage file was read at the two star dispositions and dependency
edges. Chapter37 `sec:local-star` / `eq:local-star-bound` and its surrounding
scope were read directly. The complete
`report-local-source-dispositions-independent-review-r1.md` was read; its JSON
companion is also pinned. That review accepts all 47 dispositions and the
short mathematical contracts at its stated identities, while explicitly
withholding implementation and native approval. The new code inherits no
approval from it. It implements a continuous on/off sufficient certificate,
distinct from positive bounded-integer diagonal or cardinality/count kernels.

The historical arithmetic can produce exact rational candidates within finite
caps: stationarity and capacity interval formulas require only rational field
operations with positive nonzero denominators. Therefore both the producer
and independent replay were ported. Historical assertions and coercive input
handling were replaced. The verifier reconstructs the independent minima and
complete supplied-problem attainment, and never calls the producer.

Additional affine rows are a small explicit part of the pure kernel contract:
they support complete replay of captured affine restrictions and the required
floor-versus-attainment counterexample. They do not add a model recognizer.

## Boundaries retained

Positive curvature, capacities, and feed coefficients are mandatory. Every
block retains its full zero-to-capacity continuous interval and independent
binary selector. Linear and fixed charges and the coupling offset can have
either sign. Objective offsets are included in both the floor and replay.
There is one coupling row with the specified direction. The supported extra
rows are dense exact affine constraints only. The supplied tuple is the
entire problem certified by the kernel.

Limits are 128 blocks including the sink; 32 extra rows; one saturation
proposal; at most four block candidates; 256-bit problem rational components;
4096-bit multiplier, point, certificate, and arithmetic-result components;
1 MiB binding; at most 200000 logical work units per public call. Callers may
lower the work cap and supply a finite absolute monotonic deadline. All phases
share the same work object. Checks are cooperative between bounded operations.
Refusal is explicit and does not establish infeasibility or lack of a global
optimum. The all-on proposal misses valid zero and zero-sink examples; tests
and proof preserve those counterexamples.

## Original-model and native parity gap

No original-model bridge is supplied. Selected static interface reads were:
Discopt Model's class introduction and constructor at 5668–5720;
`structural_oracles/source_capture.py` at 1–170 and 293–395, plus targeted
binary/carrier domain discovery; and `primitive_source/core.py` at 270–350
and 485–525. These are selected boundary reads, not an audit of their closures.
The original Model supports mixed continuous and binary coordinates, but the
inspected Source assembly admits binary coordinates and at most one free
continuous objective carrier. A bounded continuous star is outside that
Source contract. The primitive path similarly requires a free carrier for
its continuous coordinate. Neither can safely be reused as a star Source.

A future bridge must capture and bind the exact original expression graph,
all coordinates and selector identities, variable domains, objective sense
and offset, all rows, validation guards and parameters, and any file-backed
source correspondence. It must prove that extracted star coefficients and
activation/coupling rows describe a valid original relaxation, preserve the
literal-versus-stored coefficient meaning, reconstruct every original
coordinate, and replay every original row/domain and the objective before
claiming original attainment. Restricted domains, omitted/nonlinear rows,
shared selectors, source mutation, and rounding cannot silently inherit this
kernel's authority. Unsupported restrictions require refusal or their own
exact replay contract. No fake Source, alias, guard clearing, or producer
approval boolean is supplied. Native primal publication, raw/native parity,
readback, lifecycle and ROOT selector integration remain root-owned future
work, after review of a qualified contract.

## Verification and next steps

Tests are **UNRUN**, including collection. The test source contains a separate
exact active-set/KKT/endpoint reference for at most three total blocks,
completed-square examples, off/on ties and negative fixed costs, both proposal
branches, zero sink boundaries, the all-on miss with zero optimum, extra-row
nonattainment, signed offsets and nonunit coupling, certificate tampering,
strict types and malformed Fraction components, immutability, scale, work,
arithmetic, and deadline refusal cases.

Only AST, text, JSON and SHA256 artifact checks are permitted and recorded in
STATIC-CHECKS.md / static-checks.json. These establish syntax and artifact
identities, not mathematical or behavioral correctness. Named input hashes
were first recorded after the reads and compared at completion; equality at
those endpoints is not a filesystem lock or a claim about transient edits.
subject-hashes.json pins every candidate source/document listed in it, with
absolute paths. Metadata does not hash itself recursively.

The following targeted commands are provided for root after independent
review; **none was run here**. From
`/home/sgusev/repo/minlp-notes/solver_improvements/consolidated`:

```bash
PYTHONPATH=. python -m unittest discover -s features/onoff_star -p test_kernel.py -v
PYTHONPATH=. python -O -m unittest discover -s features/onoff_star -p test_kernel.py -v
```

The tests use unittest checks so optimized mode retains their guards. Root
should apply its existing guarded execution workflow. No project imports,
test collection/tests, optimized subprocesses, native/build/solver execution,
jobs, CI inspection, probes, locks, signals, benchmark, or delegation ran in
this source task. Existing Source/core/adapters/cardinality/count/flow/report/
library/engine/harness/resource/archive/review/evidence files were not edited.
