Transport API — TL-R2-01 inherited READ cap repair for a fresh R3 review

Only features/transport/, its tests, and transport-* work handoffs are owned.
No source_admission.py, log package, current-experiments, runtime/default, report
or past evidence is edited. Reviewed bytes are retained in transport-r1-preimages.
Tests, project imports, native/solver/ASL/build/jobs and CI are UNRUN for this repair.

Top-level import transport and public signatures:
  read_scip/read_discopt(path, *, enabled=False, form='monge', budget=.5, deadline=None) -> Read
  build_scip/build_discopt(source, *, form='monge', deadline=None, plan=None) -> Build
  handle.solve(*, time_limit=10., threads=1) -> dict
  handle.revalidate(*, deadline=None), close(), context manager
Read retains model,status,reason,handle,receipt and now mapping. Mapping records
successful raw comparison at return, not authority over a later-mutated ordinary
model. Build retains status,reason,handle. Importing transport loads no solver.

Native construction requires a finite absolute deadline: deadline=None declines
before native imports/work. Read uses its finite preprocessing budget. Private
preflight(target, *, deadline), _scip_readback(model,target,deadline),
_discopt_readback(model,target,deadline) require finite deadlines. Native's private
constructor now requires keyword deadline and optionally raw_authority. This is
an explicit mock/harness boundary change, not a default relative allowance.

NEW explicit kw-only reader keyword: deadline (not read_deadline). It is a finite
absolute time.perf_counter() READ cap supplied by the caller. Public wrappers
capture entry before lazy imports, use min(entry+budget, deadline) when supplied,
and guard before and after lazy admission import. Relative-only calls retain the
entry+budget cap across lazy import; _read receives started and deadline directly
and never resamples/renews the budget. Every ordinary/off/fallback/nonmatch/applied
result has a final public deadline check; late owners are closed before refusal.
Direct admission.read_scip/read_discopt are aliases of those same public wrappers.
Expired/nonfinite caps cannot authorize later native work. No source caps changed.
Caller contract: enabled deadline=min(D,O); disabled deadline=D, ignoring O.
With Q1V3 O<=D, deadline=O when enabled is identical. Forward actual budget=O-now
(ON, <=1) or D-now (OFF) and record actual args/scope even on refusal/late return.
No positive floor. Applied solve still uses D-handle.started with now<D, and an
expired READ owner cannot be revived. External watchdog remains necessary.

An expired handle cannot be revived. The one solve chooses its complete deadline
from original handle.started+time_limit while the preprocessing owner is still
live. A tighter revalidate deadline cannot extend it. All later getters, parameter
and model mutations, and optimize/solve calls check that same absolute deadline;
postsolve does not renew an allowance. A call already entered may finish late,
but no later native work is started. Cleanup may run after expiry; failed cleanup
cannot fall back to an uncertain model. An external watchdog remains necessary.

Read now requires source_admission.verify_imported_model on the ACTUAL selected
Discopt theorem model before any polynomial Source construction/group extraction.
That complete raw O+G/rows/sides/domains/operators check must issue the verified
original ordinal mapping. Source is derived from its RAW table, not an imported
polynomial or a second agreeing import. The actual theorem model, raw table and
mapping remain privately owned for repeated comparison before publication/point
claims. SCIP additionally audits its ordinary native view against that raw source.
Shared dependency observed unchanged:
742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27.

The selected mapping is internal x0,x1,... positions versus arbitrary unchanged
.col labels. Source/returned points use original ordinals. Unsupported checker
model views/operator structures decline; transport never routes around that check.
Raw class additionally requires complete zero-one domains, minimization, affine
rows and domain-free quadratic expressions. Variable/zero divisors, non-square
powers and partial-domain operands beneath zero factors/powers are unsupported.
No nonlinear NL activation/parity is claimed by source presence or these unrun tests.

handle.solve preserves these old keys:
  native_status, native_result, raw_original_point, native_objective,
  native_dual_bound, raw_source_residuals, rounded_source_assignment,
  source_signature, complete_seconds, scope
NEW keys:
  native_bound_valid: explicit numerical native validity, NOT an exact certificate.
    Discopt requires bound_valid plus a finite supplied bound. SCIP uses its finite,
    non-infinity native global-dual API. Invalid/missing bounds are withheld.
  original_columns: original ordinal labels.
  source_authority: verified_raw_model or declared_exact_problem.
Raw native vectors and separately checked rounded assignments remain distinct.
Ordinary fallback returns no transport raw-feasibility/bound authority. Its direct
solver result must use its owning API's own bound-validity contract.

The dispatcher must add the explicit deadline keyword; relative-only calls cannot
retain an earlier caller cap across work preceding public entry. Applied solve
arguments and result keys are unchanged by TL-R2-01. R2 inspected compatibility of
the named old result extraction but rejected integrated deadlines. TL-R2-02 ordinary
SCIP belongs to the harness owner; TL-R2-03 log belongs to its owner. Neither is
edited or accepted here. No current worker/current-experiments file was changed.
R2 closed original P0/P1 locations by static inspection; new R3 and execution remain
pending. Current paths/hashes/UNRUN status: transport-r3-repair-response.json and
transport-r3-manifest.json. R1/R2 receipts and exact inputs are preserved.
