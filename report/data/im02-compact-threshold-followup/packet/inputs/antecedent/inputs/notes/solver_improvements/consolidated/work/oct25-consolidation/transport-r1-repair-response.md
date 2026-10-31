P0/P1 transport repair response for NEW R2

TL-R1-01/P0 and TL-R1-02/P1 are addressed in source. The independent R1 remains
changes-required evidence. No author acceptance, correctness qualification, native
parity or performance claim is made. Tests, project-package imports, native/ASL/
solver/build/benchmark jobs and CI remain UNRUN. Root owns the new R2 and any later
release. No current-experiments, shared checker, log package, runtime/default,
report or past evidence was edited.

P0 now requires the actual shared verify_imported_model check before Source
construction, group extraction or replacement. It compares the complete raw O+G,
all row coefficients/sides, domains, objective sense, original ordinals and operator
structure. Source comes from the verified RAW table, never an imported polynomial
or two agreeing imports. The actual theorem model, raw table and verified mapping
are retained privately and checked again before publication/point claims. Raw
partial-domain constructs unsupported by the class refuse even under zero factors
or powers. Read labels preserve original .col order, separate from internal x0,x1,...
names. Ordinary fallback remains the SAME unmodified object but carries no transport
raw-feasibility authority; a lossy underlying importer remains possible there.

The checker can conservatively refuse nonlinear/opaque imported views or equivalent
operator rewrites. Such refusal blocks NL rewriting; there is no alternate capture
or version-check bypass. Supported declared Source algebra is unchanged. Current
nonlinear NL activation/parity is unqualified, not cleared by a source-level port.
The shared checker was not edited. Its stable SHA-256 is
742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27.
Its exact current text is also retained in transport-r1-preimages/dependencies as
read-only provenance, never an import path. Full dependency hashes are in the JSON.

P1 now requires a finite absolute native deadline at entries, preflight and
readback, before imports/getters/expression/model/parameter/solve boundaries.
Both consumer mutation loops stop after an operation exhausts the allowance.
An expired handle cannot be revived. A single solve uses original started+time_limit,
with remaining native time recomputed after readback/parameter setup. All later
extraction, source checks and postsolve readback use that SAME complete deadline;
the prior renewed one-second allowance is removed. Calls already entered may finish
late; transport starts no later boundary call afterward. Existing shared factory,
reader and library internals are cooperative, not preempted. Cleanup is allowed
after expiry, and ambiguous cleanup/release raises without returning a model.
The external root watchdog remains necessary.

Raw affine row senses remain unchanged. Native comparison permits >= to <= only
through exact negation of every coefficient AND the constant, as required by the
selected DSL. No shared orientation code, tolerance, scaling or raw claim was weakened.

The public read/build/solve argument signatures remain. Native deadline=None now
refuses before work; private preflight/readback helpers and Native construction need
finite deadlines. The dispatcher calls described by root are argument-compatible:
read_{backend}(enabled=bool,form='monge',budget=positive min(O,D)-now), then applied
handle.solve(time_limit=D-handle.started,threads=1), with the existing external late
checks. No reread/renewal or current worker edit was introduced.

RESULT CONTRACT RECONCILIATION IS REQUIRED before exposure if the worker assumes a
fixed schema or finite-number-only validity. All ten old solve keys remain. Three
keys are added: native_bound_valid, original_columns and source_authority. Discopt
validity requires its bound_valid and a finite supplied bound; SCIP validity comes
from its finite non-infinity native global-dual API. Invalid/missing bounds are
withheld. This is numerical native validity, not an exact dual certificate.
Original raw vectors, exact residual evaluation and separately checked rounded
assignments remain distinct. Read also exposes its observed verified ordinal mapping.
Ordinary direct solver results need their owning API validity; transport emits no
ordinary raw/bound authority. The unchanged harness has NOT been inspected or
certified compatible with these schema/validity changes.

Thirty authored test functions now exist (text/AST count, not collected cases).
New tests cover the literal applied-path counterexample, near-unit J/G coefficients
of both signs, tiny O+G constants, row sides, maxima, original labels/ordinals,
partial-domain operands, unverified tables and theorem-model mutation. Deadline
mocks cover both consumer variable/row/preflight expiry, expired owners/readbacks,
a getter finishing late, SCIP parameter expiry with ZERO optimize, remaining-time
recomputation and no renewed postcheck. None ran. All ten Python files and embedded
scripts/README examples parse as AST, and production assert count is zero. That is
static inspection only, not import, collection, correctness or native evidence.

All sixteen initially preserved files still match their preimage hashes; both R1
review files remain unchanged. Historical84/65 rounded/65 raw/7 nonzero raw/19
no-incumbent evidence is untouched and gives no qualification for this repair.
The preservation, exact API/result keys, detailed response/locations, static checks
and dependency bindings are in the adjacent transport-r1-* and transport-* JSON.

Final owned file identities (absolute paths, full SHA-256):

- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/__init__.py
  SHA-256 8c3c0b402afc989419b285497a68cc9bb3f8523d061f55cd10f98f9a6bf046f0
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/admission.py
  SHA-256 012a4a06045fd2bc9aef445be0c35bb8b1fe91d0b6c7e0d0375bc019be390a97
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/compiler.py
  SHA-256 8691e3304dcca4c1bacd86fc4a4f2d65f42a61022e5099bde477d57706971c86
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/hall.py
  SHA-256 a318ccc9f122b20a548c988cbe75f058a166ea4d1c3a4ffb9691a210603d0c0d
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/model.py
  SHA-256 e14ea4bddb585fe8e4296b7b170f824bea9f3f3d43b17cf1b04c99844395d777
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/native.py
  SHA-256 9cd6777fdea08281e7efa24565d829101328cd0dcd27341ade6d42de06842d7d
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/README.md
  SHA-256 7cfc06a96efdf0b1cd8d1f054d55b7a99591d3b850cf595c1eed9d738f0e945c
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/tests/test_deadlines.py
  SHA-256 e996fee2b7ab7f68e99babaddbd584e21ec092c907a8ca76e009acd0cb694913
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/tests/test_native_contracts.py
  SHA-256 671b94729f776457bba3657b5a63691f817a3846fff58ea31c2b975acaa828b8
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/tests/test_raw_equivalence.py
  SHA-256 b4eefee00966730fef9bb7946eb67742a82704282048db99fc09635f355e3082
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/tests/test_transport.py
  SHA-256 c7a1f8e3e91a129a04cba435a23864a72550d2ab8786549a2a30c3d410394cf0
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/tests/fixtures/lossy-oneof.col
  SHA-256 701766ef9c91e993fdcbb8156719b5f55df736613fe73aab058fe17395c912bb
- /home/sgusev/repo/minlp-notes/solver_improvements/consolidated/features/transport/tests/fixtures/lossy-oneof.nl
  SHA-256 8b8c6f12d409b0bd54b0543bed2b63b638205ecdf12bb8583a4dc4176b059830

No source changes are planned after these identities. Root should use these exact
bytes plus the unchanged dependency for a NEW independent R2, then create any
separately authorized fresh execution release. Do not reuse/restart old experiments.
