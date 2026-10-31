Transport production R5 response for root narrow review

The named-row failure identifies a production keyword-forwarding defect. In the
tested native.py, `_call(work,obj,name,*args,**kwargs)` receives the method selector
`'addCons'` positionally and the native constraint keyword `name=...`. Python binds
both to the helper's `name` formal before entering the helper, so `addCons` never
runs. Both ordinary/lift row creation and the nonlinear-objective epigraph use
this route. The failure is broader than the row-expiry fixture: SCIP builds needing
a row or the quadratic epigraph decline before their intended native call.

The sealed output observes 0 rows where 1 was required. Neither that assertion nor
test-result.json captures Build.reason. From Python argument binding and `_build`'s
exception formatter, the inferred reason is `TypeError: _call() got multiple values
for argument 'name'`. That exact string is a STATIC inference, not a captured native
exception, new reproduction or rerun. The row count assertion is preserved and was
not weakened. A repair test must reach the intended boundary, not merely decline.

The only production edit renames the private selector formal to `method_name` and
uses that name in `_get`. The guarded lookup, second deadline check, argument and
keyword forwarding, exception handling and cleanup are unchanged. Public readers,
builders, solve/result contracts, inherited READ cap, original started clock, source
limits, exact raw checker, final stored-model checks and defaults are unchanged.
No harness/log/source-admission/live-runtime/report/evidence source is edited.

An AST/text audit covers all six live transport production modules and 104 _call/
_get sites. All method/attribute selectors are positional. Thirteen sites pass
native keyword arguments. Exactly two collided with old `name`, both SCIP addCons.
None uses the new helper formals work/obj/method_name as a forwarded keyword; no
expanded kwargs callsite was found. _get has no keyword forwarding. The only other
variadic wrappers are top-level build_scip/build_discopt, with no fixed formals.
The detailed named sites and exact file identities are in transport-r5-helper-audit.json.

The two existing declined-Build deadline controls now require the exact reason
`Refusal: transport work or deadline exhausted`, so an unrelated early TypeError
cannot masquerade as expiry. A new positive test function has four planned cases:
SCIP/Discopt, each with linear/quadratic objective. It drives the owning _build path
through fake factories and expressions to two row calls, objective publication,
a readback stand-in and a returned owner. SCIP requires exact forwarded names
_transport_row_0/_transport_row_1 and, for quadratic objectives, _transport_epigraph.
It also checks the objective auxiliary name and owner cleanup. This is positive
call-path/keyword-forwarding evidence only when executed; the mocked readback does
not qualify actual stored-native semantics or solver behavior. All R5 changes remain
UNRUN, including test collection. Reverting the selector rename predicts failure
of the new SCIP positive cases and of the strict row-expiry reason; NOT executed.

Before edits, 118 exact files were copied to transport-r4-tested-preimages: all14
tested package/test/doc/fixture files, existing transport review/handoff/receipt
files, all74 files named by the sealed artifact index plus that index, and the
actual root guard result. Each indexed artifact matched its sealed hash before
copying. The 186-binding source table is retained exactly in release.json; installed
runtime binaries are not redundantly copied. All preserved copies still match.
Only native.py and tests/test_deadlines.py differ among those live inputs. The
sealed runner, failure artifacts, receipts, prior reviews and R4 handoffs remain
unchanged. Nine read-only dependency hashes remain unchanged, including checker
742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27.

Old batch tests-transport-log-contracts-v1 remains 113 PASS / 1 FAIL, pytest exit1,
whole guard exit90, log UNSTARTED. Sealed closure/resource outcome is retained:
186 bindings unchanged, closure clean, no resource stop. Both prebound -O scripts
executed with exit0 under the old guard; child module origins were not independently
observed, so no whole-child provenance/native proof is inferred. Those executions
are old evidence for old bytes, not a passing R5 result. No stopped run was restarted.

This owner used named source/evidence reads, standard-library JSON/text/hash copying,
AST parsing and unified diffs only. All11 owned Python files and two embedded scripts
parse as AST; production has no assert guards. New collection/tests/imports/-O/native/
ASL/solver/build/CI/jobs were NOT run. There are now37 authored test functions, not
an executed case count. Root owns narrow R5 review and any fresh bounded test release.
No native activation/parity, scientific performance or default approval is claimed.

transport-r5-manifest.json lists full current paths/SHA256 and dependencies; the JSON
response records old/new identities and evidence limits. transport-r5-repair.diff
is the complete two-file delta. Earlier manifests remain immutable historical
receipts and should not be mistaken for current R5 hashes. Public API/cap handoffs
remain byte-identical, because their contracts did not change.
