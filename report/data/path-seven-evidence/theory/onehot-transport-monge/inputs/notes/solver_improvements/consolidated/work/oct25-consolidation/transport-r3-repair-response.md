TL-R2-01 repair response for NEW independent R3

The public transport readers now accept the explicit kw-only keyword `deadline`.
Its signature is `(path, *, enabled=False, form='monge', budget=.5, deadline=None)`
for both backends. The inherited value is a finite absolute `time.perf_counter()`
READ cap. Public entry captures `started` before lazy admission import. The local
cap is `min(started+budget, deadline)` if supplied, otherwise `started+budget`.
An inherited cap can only tighten the local allowance. Checks before and after
lazy import reject an already expired cap; `_read` receives the exact selected cap
and original entry clock without resampling a relative duration. Direct imports
from `transport.admission` alias those same wrappers and have the same signature.

The public path is `read_{scip,discopt}` -> `_read_public` -> guarded lazy import ->
`admission._read(deadline=cap, started=entry)` -> source admission, ordinary import,
raw authority, compiler, replacement native builder and fallback. Existing checks
at those boundaries use that same cap. Before returning any off/declined/nonmatch/
applied Read, the public wrapper checks it again and closes a late owner before
refusal. Calls already entered remain cooperative; an external watchdog is still
required. Cleanup may run after expiry; uncertain cleanup is not converted into a
successful fallback. No source/checker/work caps, equations or raw authority changed.

Caller contract: ON passes `deadline=min(D,O)` and actual `budget=O-now` for Q1V3's
O<=D and O-now<=1. With that invariant `deadline=O` is identical. OFF passes
`deadline=D, budget=D-now` and ignores expired O. No duration floor or reread is
introduced. Record actual supplied arguments and scope even on refusal/late return.
The applied single solve remains `handle.solve(time_limit=D-handle.started,threads=1)`
with the caller's `now<D` guard. An expired READ handle cannot be revived. No new
postsolve allowance is created. Solve/result keys and numerical validity contract
are unchanged, including native_bound_valid, original_columns and source_authority.

R2's original P0 and prior applied build/solve locations were accepted by static
inspection. R2 itself remained changes-required. This response addresses TL-R2-01
in transport source; NEW independent R3 is pending. TL-R2-02 belongs to the harness
owner and TL-R2-03 to the log owner. Neither source is edited or accepted here.
The shared checker remains exactly 742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27.
Full actual-model raw identity stays mandatory; unsupported nonlinear/opaque importer
views conservatively decline. No nonlinear native activation, parity, runtime,
performance, exact global optimum or default-release qualification is inferred.

Before edits, 28 current package/test/fixture/review/handoff/receipt/dependency files
were copied exactly to transport-r2-preimages, indexed in transport-r2-preservation.json.
All copies still match their hashes. R1/R2 review files, prior response/manifests,
old evidence and historical counts remain untouched. Current-experiments, log,
shared checker, live runtimes/solvers/defaults and report were not edited.

Six new test functions are authored in tests/test_reader_deadlines.py, all UNRUN.
Controlled clocks advance between caller sampling, public entry, lazy import and
_read entry for both consumers, ON and OFF, at and after expiry. The expected
ordinary and replacement native-read counts stay zero. Additional controls cover
relative-only import expiry, tighter/looser inherited caps, late admission success/
refusal without fallback work, every returned Read status disposed at late public
publication, invalid caps, and direct-admission alias signature identity.
All 11 owned Python files, embedded scripts and README Python snippets parse as AST;
production has no assert guards. There are 36 authored functions by text/AST count,
not collected tests. Project imports, collection/tests, native/ASL/solver calls,
builds, benchmarks, CI and jobs remain UNRUN. Hash checks are not runtime evidence.

The JSON companion and transport-r3-manifest.json give physical paths, full SHA256,
call locations, dependencies and exact API. transport-api.md is current. Older
transport-r1-repair-response and transport-manifest files remain historical receipts
for their original hashes; their preserved bytes are not rewritten as current.
Suggested narrow command for root after separate authorization, UNRUN here:
`PYTHONPATH=solver_improvements/consolidated/features python -m pytest solver_improvements/consolidated/features/transport/tests/test_reader_deadlines.py`.
Do not treat this suggestion or this response as execution authorization.
