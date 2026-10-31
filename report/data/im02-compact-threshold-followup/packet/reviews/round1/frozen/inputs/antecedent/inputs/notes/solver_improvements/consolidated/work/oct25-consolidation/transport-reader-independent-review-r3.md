**TL-R2-01 is closed at the static transport-source level.** The exact R3 reader bytes preserve the inherited READ cap across lazy import and downstream work. One unchanged authored test has a separate defect, TL-R3-01 below. This review grants no integrated harness/log acceptance, execution, native qualification, performance/default approval, or full-process clock release.

This is a fresh independent R3 limited to transport's reader-cap repair and its test/owning-native boundaries. Only this file and its JSON companion were written. No project imports, test collection/execution, `-O` subprocess, native/ASL/solver calls, builds, benchmarks, CI inspection or delegation ran. Paths below are relative to `solver_improvements/consolidated`.

**Reader-cap disposition.**

At `features/transport/__init__.py:24–55`, both public readers have the explicit signature `(path, *, enabled=False, form='monge', budget=.5, deadline=None)`. The wrapper captures `started` before lazy admission import. It selects `cap=min(started+budget, deadline)`, or `started+budget` for relative-only callers. Builtin boolean/type/finite-value checks reject invalid inputs; an expired finite cap reaches the deadline refusal without a duration floor.

The wrapper checks before and after lazy import, passes the selected cap and original started directly to `admission._read`, and checks again before publication. The private reader no longer samples a later clock to create a relative allowance. Direct `transport.admission.read_scip/read_discopt` names alias the public wrappers.

At `admission.py:265–323`, the initial `_work(deadline)` protects both OFF and ON. ON admission, ordinary import, raw authority, compilation, replacement construction and authority replay use the same cap. A late admission success or refusal cannot begin an ordinary read: `_ordinary` checks that cap first. Fallback must revalidate the source within that same cap; expiry discards rather than starting another allowance. Every returned status—off, declined, no_change and applied—passes the public publication check. A late returned owner is closed before refusal. Cleanup failure propagates; it does not produce successful fallback.

OFF has no O input and consults no oracle cap. The caller must supply `deadline=D, budget=D-now`; ON must supply `deadline=min(D,O)` and its actual remaining allowance. Under the supplied Q1V3 invariant O<=D, ON `deadline=O` is equivalent. The default .5 budget still tightens a larger inherited cap unless the caller supplies its intended budget. Actual dispatcher forwarding was not inspected in R3: this is source compatibility for the planned arguments, not an executed integration result.

**Applied solve and native call boundaries.**

The unchanged `native.py` retains its R2 identity. `admission.py:298` assigns the original public entry to `replacement.started`. The existing single solve first checks the live READ owner, then reconstructs D from `started+(D-started)`. An expired READ owner cannot revive. Extraction, revalidation and publication retain that solve deadline; postsolve receives no extra allowance.

I traced the actual source routes without imports: SCIP ordinary reading uses `scip_runtime.new_model`, then guarded `hideOutput/readProblem`; Discopt ordinary reading calls `dm.from_nl`, whose implementation calls the Rust file parser and `model_from_repr`. SCIP's separate theorem import uses the string parser and `model_from_repr`. Raw authority remains mandatory before recognition. Construction and stored-model audits still use the guarded native owner APIs.

`_get` checks before attribute access; `_call` checks before method lookup and invocation. A late getter/call prevents the next owning boundary or final publication. SCIP cleanup uses `freeProb`; failure raises `_CleanupFailure`. Discopt has no separate explicit release operation in `_discard`; deterministic native reclamation remains unqualified. An already entered factory/import/parser/solver call remains cooperative, including its internal calls. This source review proves neither preemption nor a hard complete-process bound.

**Tests and TL-R3-01.**

Textual counting confirms 36 authored functions: eight algebra/transport, nine deadline, five native-contract, eight raw-equivalence and six new reader-deadline functions. These are definitions, not collected case counts. All remain UNRUN.

The six new functions provide distinct proposed confidence. They advance one clock across public entry, lazy import and private entry for both consumers and ON/OFF, including exact and later expiry; assert zero ordinary/replacement calls; check the exact original started and tighter/looser/absent cap; exhaust a relative-only allowance during import; exercise late admission success and refusal; close every returned status at late publication; and reject invalid caps before lazy import. The alias identity check binds direct-admission callers to the same wrappers. These checks would detect renewed time even when a final refusal alone would hide the defect.

Their limits matter: imports are simulated through hooks after admission has already been imported in the test module. Publication uses stand-in owners, not actual Read/Native lifecycle integration. They do not execute the dispatcher, an expired-O/live-D caller branch, cold native imports, real cleanup failure, ABI behavior or resource closure. Existing deadline tests separately propose late-getter, expired-owner, parameter and no-extra-postcheck controls.

**TL-R3-01 — P2, existing test defect: the optimized-Python nonmatch stand-in reaches the real frozen importer.**

At `tests/test_native_contracts.py:89–117`, the embedded script sets `receipt=object()` and mocks `_ordinary`, `_RawAuthority` and source revalidation. It does not mock `_import_frozen`. The SCIP route at `admission.py:281` invokes that real importer before the mocked authority. If its imports succeed, accessing `receipt.nl` raises; unavailable imports can fail earlier. The reader's exception path then returns `declined` through the mocked revalidation, while the script requires `no_change`. Expiry also cannot establish the required result.

This is a static control-flow finding, not an observed test failure. The file is unchanged from R2. The owning correction should supply an inert theorem import consistent with the mocked authority, or a faithful fixture/reader boundary, while retaining ordinary-object identity and no-replacement assertions. This finding does not reopen TL-R2-01 or invalidate the six new clock functions. It prevents treating all 36 authored functions as ready or passing without a test correction.

**Prior findings, preservation and identities.**

R1 P0 full raw identity and the originally cited applied native P1 locations retain their R2 static dispositions. The joint Source/support/checker R3 acceptance for checker `742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27` is an explicit premise, not a fresh checker proof here. The R3 diff changes no raw authority, algebra or source limits. R1's log-bound closure remains context only.

TL-R2-02 ordinary SCIP harness and TL-R2-03 log remain with their separate active owners. Neither receives closure here. Current harness/log sources and native binaries were not inspected.

All 72 named input hashes match their final observations. All 28 indexed R2 preimages match their recorded hashes; all 57 direct file entries in the R3 response/manifest match. The JSON records every full before/after hash, byte count and read limit. Primary identities are:

- `__init__.py`: `7e1c7f9bcfacbeb8201665ec9de4eb52d2a93b49efdbdf41d6ac999c515415fe`.
- `admission.py`: `18561c8e039547c23a11378c47128274c9601e65d5ebaca327b94caef1ee051c`.
- `native.py`: `9cd6777fdea08281e7efa24565d829101328cd0dcd27341ade6d42de06842d7d`, unchanged from the R2 preimage.
- R3 response JSON: `fce5e76e64dd43c9a9cd4d21a8bad23ee492b6a1f55b9ca2d755a265b02d2826`.
- R3 manifest: `5182735ad1755b6a9ff32a48bef74266419951d7e10566f163c9140c7b327d84`.

Preserved old sources, R1/R2 findings and receipts were not rewritten. Transport 84/65/65/7/19 and adverse R240–R242 outcomes remain historical context, not rerun or current qualification. No stopped experiment, full-library or long run was restarted. Defaults remain OFF.

**Read and verification limits.**

I read the complete current public wrapper, admission/native owner, SCIP factory, new reader tests, deadline tests and native-contract tests. Model/checker/Discopt core/SCIP reader/README were sampled at the exact ranges in JSON. Compiler/Hall algebra, the other two test files and fixtures were hash/name context, not freshly re-reviewed. R2 preimage diffs cover the two production files changed by this repair; other preserved content was hash-verified.

Actual work used named `cat`, `nl/sed`, `rg`, `diff -u` and standard-library Python text/JSON/hash inspection. The two diffs returned the expected status 1 for changed files. No syntax/AST or project verification ran. CI was not inspected. Initial discovery mistakenly scanned broad repository/solver-improvement paths and produced truncated archive-heavy listings; the first repository-relative work path was missing. Subsequent substantive reads used corrected named package paths. Truncated combined displays were recovered with bounded reads or selected JSON parsing. Context documents were initially read before their first recorded hashes; detailed current source/test reads followed those hashes.

Static closure of this reader repair does not release tests, native activation/parity, performance, full-process clock/watchdog/resource qualification, scientific claims, exact native/global certificates, defaults or the still-unrepaired harness/log routes.

