**Changes required.** This fresh independent R2 finds three remaining P1 deadline defects: transport renews its caller's reader deadline (TL-R2-01), its ordinary SCIP harness path can start optimize/readback after D (TL-R2-02), and log's SCIP consumer can start subsequent native calls after D (TL-R2-03). The original P0 raw-equivalence defect and P2 Discopt-bound defect are closed by source inspection. The original transport build/solve deadline locations are repaired, but the integrated deadline requirement remains open.

Tests, collection, imports, native/ASL/solver calls, builds, benchmarks and CI were **UNRUN** in this review. Full-process and native qualification remain pending. Defaults remain **OFF**. Only this file and its JSON companion were written. Paths below are relative to `solver_improvements/consolidated`.

**TL-R2-01 — P1: the transport reader renews inherited O/D after allowance sampling.**

The actual dispatcher computes `budget=min(D,O)-t0` for enabled transport, or `D-t0` for OFF, then passes only that duration (`work/oct25-consolidation/current-experiments/methods.py:63–67`). The public wrapper lazily imports admission/native code before entering `_read` (`features/transport/__init__.py:22–29`). At `admission.py:269`, `_read` samples a later t1 and sets `deadline=t1+budget`. Its internal deadline therefore exceeds the inherited cap by t1−t0.

An unexecuted clock witness is t0=100.00, O=100.25, D=105.00 and budget=.25. If lazy imports/read entry reach t1=100.20, transport uses100.45. Admission finishing100.30 can then start ordinary native reading after O. The harness's O check at return rejects the late result, but cannot prevent those calls. The OFF reader similarly rebases its public D duration.

Required repair: pass the inherited finite absolute reader cap through the public wrapper into `_read`: min(D,O) when enabled and D when OFF. Use that cap, or clip the local budget against it, before admission, native reads, construction, fallback and publication. Preserve the applied solve's D−handle.started contract. This requires an actual API/dispatcher change; argument compatibility with the present relative-only API does not establish absolute deadline compatibility.

Required regressions, all unrun: advance one controlled clock between dispatcher allowance sampling and actual reader entry, including the lazy import boundary, for both backends. Check enabled O and disabled D separately. Assert zero later native calls at expiry; checking only that the final result is refused misses the defect.

**TL-R2-02 — P1: ordinary SCIP transport still has the parameter-expiry defect.**

At `current-experiments/methods.py:83–97`, OFF, declined rewrites and verified nonmatches solve the unchanged ordinary SCIP model directly. A D check computes the allowance at line87; `setRealParam` is then followed immediately by `optimize`. No check separates optimize from `getBestSol`, or the subsequent variable/solution/objective/bound/status reads. Applied transport's new guarded `Native._solve` is not used here.

A time-parameter call can enter before D, finish at D+.01, and still be followed by optimize. A late optimize return similarly starts result getters. The final D check at line105 runs after these calls and disposal. These are static control-flow counterexamples, not observed native failures.

Required repair: check the same inherited public D before each ordinary SCIP parameter, solve and read boundary, recomputing the remaining solve allowance at its boundary. On expiry, dispose without starting the next call. Cleanup may still run after D. Transport's author correctly assigns ordinary solving to the caller; this is a required harness repair, not evidence that the applied owner is still missing its new guards.

Required unrun controls: time-parameter expiry with zero optimize for OFF and fallback/nonmatch, plus optimize/getBestSol/getSolVal expiry with zero later getters and confirmed disposal.

**TL-R2-03 — P1: log's SCIP constructor, parameters and extraction can continue after D.**

At `features/log_formulations/consumers.py:41–43`, `Model(...)` is followed by `hideOutput()` without another check. At lines239–254, `setIntParam` is followed by two gap-parameter mutations without checks. `work.remaining()` notices expiry only when evaluating the later time parameter. After the post-optimize check, solution, value, bound, objective and status reads run without intervening checks.

For example, a thread-parameter call entering at100.9 and returning at101.1 under D=101 is followed by both gap-parameter calls. A late factory return starts hideOutput; a late getBestSol starts later extraction. A later refusal prevents successful publication but does not meet the requested rule against starting the next native call after D.

Required repair: use the existing Work's same absolute deadline immediately before each owning native constructor-output, parameter, solve and result-read boundary, including each candidate-value read. Keep one solve and the final original-point/source audit. No additional allowance is needed.

Required unrun controls: factory expiry with zero hideOutput, first-parameter expiry with zero later parameters/optimize, and first-getter expiry with zero later extraction. Existing both-backend row-expiry controls remain useful but do not exercise these gaps.

**Disposition of the original findings.**

TL-R1-01/P0 is closed at the static consumer-source level. `admission.py:86–114,266–303` requires the actual shared `verify_imported_model` before Source construction, recognition or replacement. Source is translated from the verified raw table, not from a captured imported polynomial. The old second-import comparison is gone. The checked actual theorem model, complete ExactSource and issued ordinal mapping remain privately retained and are replayed before native publication and checked rounded-point claims.

The raw boundary covers O+G including constants, all original affine row sides and coefficients, complete domains, objective sense and original ordinals. Near-unit snapping or tiny-constant deletion must refuse. Transport accepts only complete zero-one integer/binary minimization, affine rows and its domain-free quadratic class. Eager traversal rejects unsupported log/exp, variable/zero division and non-square powers even beneath zero factors/powers. Unsupported or opaque importer views conservatively decline; this is not evidence of nonlinear NL activation.

The shared checker still has SHA-256 `742900a0f4072d08dd828f7a0dda94ab0db67d528f45b66f319b3f63fdc27c27`. The joint Source/support/checker R3 acceptance is a dependency premise for those exact bytes. I separately reviewed transport's use of that premise; it is not automatic consumer approval. Native row comparison's >= normalization negates every coefficient and the constant, preserving the raw residual's meaning.

TL-R1-02/P1 is closed for its originally cited applied build/solve locations. Finite `_work`, deadline-aware preflight and `_call/_get` guard transport-owned construction, readback, parameter and solve boundaries. An expired owner cannot be revived; the single solve uses original started+time_limit. Extraction, full revalidation and publication use that same deadline. The renewed postsolve receipt/readback allowance is removed. TL-R2-01/02 prevent extending this scoped closure to the complete integrated transport route. Existing library/factory/parser internals remain cooperative calls; this review does not demand their preemption.

TL-R1-03/P2 is closed at the static consumer-source level. Log's new result boundary requires `bound_valid is True`, a finite nonsentinel bound, permitted status and known-or-absent provenance, ordered endpoints, and consistent optional reported-gap claims. Local, infeasible, unbounded, unknown or inconsistent claims withhold the bound. An optimal numerical formulation claim additionally requires explicit gap certification, an incumbent, a finite gap matching the current formula and closure at the tolerances actually passed to solve.

False, missing or nonboolean validity leaves the finite number only as a diagnostic. It cannot reach reserve correction or the original-point inversion guard, so that untrusted number cannot discard a separately validated feasible point. A valid open-gap time/node/iteration-limited bound remains usable, including without an incumbent. A qualified bound contradicting the checked original upper endpoint still refuses. `formulation_gap_closed` does not change original `certified_optimal=False`, `gap_certified=False` or `exact_lp_bound=None`. The current core/status/gap contracts were inspected as source, not imported.

**Actual harness compatibility, separate from mathematical correctness.**

The inspected live dispatcher is `current-experiments/methods.py`, SHA-256 `5ff3ed4a6809c2ece299ba0dd7e35582033a015b0cee16b4e105c238ec9f1a84`. It selects old named result fields; it does not enforce an exact transport key set. All ten old solve keys remain. The three new keys therefore do not break this extraction.

On the applied path, transport withholds invalid/missing native bounds as None before the harness forwards `native_dual_bound`. Thus ignoring the new `native_bound_valid` field does not promote a finite unqualified diagnostic on this actual path. The owning current Discopt API supplies its validity; SCIP uses its finite non-infinity global-dual getter. These remain numerical claims.

The harness also drops `original_columns` and `source_authority`. Its request columns are independently checked against original .col bytes; original-point adjudication checks complete coordinates, domains, all rows, objective, sense and constant. It retains the unrounded native point as its point and keeps the rounded Source assignment separately. A valid rounded assignment does not substitute for a perturbed native vector. The endpoint remains native_numerical and canonical native consequence remains unverified; the dropped metadata does not silently become an exact/raw certificate.

Worker serialization accepts the primitive/tuple/Fraction data it receives and does not receive transport's native_result object. Current result-shape compatibility is therefore established by inspection, with metadata-forwarding limits stated. The integrated deadline contract fails TL-R2-01/02. Log has no released arm in this dispatcher; its direct run API was reviewed, without claiming harness activation.

**Mathematics and native authority.**

The complete live transport algebra and certificate replay were reread. Disjoint fixed-cardinality centering, binary square folding only on an applied plan, complete anchor-eliminated transport, source-derived sparse support/Hall cuts, nonnegative residual masses, metric signs and rectangular Monge replay remain coherent by inspection. For D=−w<=0, the epigraph contribution is (w/2)|X−Y|−(w/2)(X+Y). Quantile coupling attains the full transport block LP at fixed marginals. This does not make the lift equal to the original nonlinear polynomial at arbitrary fractional coordinates. All original affine rows remain; the separate signed-cover/min-cut theorem with no extra side constraints is not implemented here.

Both replacement consumers inspect stored domains, objective/offset and all rows against the compiled exact target. SCIP additionally audits its ordinary native view and only eliminates a checked free objective carrier. Original .col labels remain separate from selected internal x0,x1,... ordinals; outputs follow original Source order. Transport's exact residual evaluation of the raw vector and all-original-row checking of a separately rounded binary tuple retain distinct authority. Ordinary fallback carries no transport raw-feasibility proof.

The complete live finite-log reader, image/enclosure/selector/line kernels and independent original validator were reread. Direct receipt bytes retain binary64-derived O+G, row sides, bounded integer domains and eager restricted operands. Positive-image filtering retains strict log domains; singleton images avoid dividing by an index difference. Directed rational conversion/log and negative-weight endpoint reversal support the coefficient enclosures. Negative log weights permit continuous selectors by convexity; positive and zero weights retain binary selectors. Finite line checks are discrete guarantees.

Plan.reserve sums table-coefficient errors. The line variants have separate finite-sample errors and already lower-surrogate semantics; subtracting the table reserve is conservative, not a total line-approximation-error claim. The original candidate validator evaluates the eager original expression and all exact rows independently of selectors and native diagnostics.

Log still lacks final stored-native semantic readback. Scalar representability/source checks alone do not qualify aggregated native rows, constants, offsets or coordinates. Deterministic native resource release and both packages' native parity also remain unqualified. These are retained qualification boundaries, not newly alleged native corruption. Full-process watchdog/resource closure remains root-owned.

**Exact identities, preservation and read limits.**

The supplied log closure was independently reproduced with `jq -jcS '.owned_files' work/oct25-consolidation/log-formulations-r2-manifest.json | sha256sum`:
`1b8b67419146a5c0141b69501600d8c8002cdcc5c8380389a1d4447f322ec60c`.
The manifest file itself hashes to `d3ff44aaf2b831d7010bb5630239b9b5bcf98b95a5c772d33128bffef591003c`; these are different identities. All57 listed live/preserved entries match. All16 transport preimages match their preservation index, and the transport response's nine dependency hashes match current observed files. Both R1 artifacts remain unchanged.

Primary repair identities, unchanged through this review:

- transport admission: R1 `c1b3517d179de02e6c7e811bb70f86d7448496bf7265172a0a077f03d17a728a` → `012a4a06045fd2bc9aef445be0c35bb8b1fe91d0b6c7e0d0375bc019be390a97`.
- transport native: R1 `bce189bd676de73c623e2445b400e7b7b84e7ba2e1434dd616a374e1696c4e79` → `9cd6777fdea08281e7efa24565d829101328cd0dcd27341ade6d42de06842d7d`.
- log consumers: R1 `a3c7dc057608d08309c51c643c889ffd4e88ebcefb29881aca4a193075d5c705` → `eff4eea31f16b301b39dc9f103908a00852f8b062671c4ea2787a75c0e1a9a4b`.

The JSON records exact first/final hashes for120 named inputs and exact repair preimage/current hashes.119 inputs stayed stable. The context harness test file changed concurrently from `582fa14bee7a970d365f763661b284ef5680d1795ed357218116454267513827` to `5ac583da2f0510a8edc62152d92ab828ed1fa01fa2698201077acf6b3b047404`. Its transport excerpt was reread through line115; full changed-test acceptance is withheld. Package sources, actual methods/worker/records/checker sources and the shared checker stayed stable. Some preservation/context hashes were first captured after those context excerpts had been read; the JSON distinguishes those observations from the primary pre-read hashes.

Every live package production/test file and all twelve fixture files were read. The JSON lists exact sampled dependency/harness/preimage ranges. The shared checker grammar and large Discopt runtime were sampled at the relevant boundaries, not wholly re-reviewed. Remaining preserved files were hash-verified, not silently counted as fully read. Retained R183/R241/R242 research sources were not reread in this R2; R1 remains their historical crosswalk.

Actual work used cat, bounded nl/sed, scoped rg, sha256sum, jq and in-memory tool JavaScript for JSON/hash comparisons and artifact assembly. No Python/AST interpreter, package import, author static-check script, test collection or test execution ran. Text counts are30 authored transport functions and24 log methods, not collected cases. Their proposed clocks and literal cases remain unrun.

An initial manifest search mistakenly scanned the consolidated tree recursively and returned a truncated archive-heavy list. A later recursive search of current-experiments also reached preserved before/ copies. No implementation claim rests on those copies; substantive reads used exact live paths. Other combined reads truncated and were replaced by bounded reads or full named JSON loading. Missing initial work-path and guessed closures.py lookups were resolved without execution.

Root should obtain the three narrow owning repairs and a fresh independent review, then bind exact dependencies for any separately authorized targeted execution. Native activation/parity, full-process qualification, scientific/performance claims and default release remain pending. Historical transport84/65/65/7/19 and adverse R240–R242 evidence remain historical; no stopped experiment or full-library/long run was restarted.
