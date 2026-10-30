# SCIP OT02 F1 cap: bounded implementation deferral

No production feature or PR qualifies. The existing checkout is clean on the independent local branch `feat/nuclear-root-bounds`, at frozen baseline `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. No solver source was changed, no feature parameter was registered, and no native bound was published. This is a qualification investigation with a bounded deferral, not an implemented improvement or a finding that a safe small port is impossible.

ROOT's release was valid. The actual-report gate SHA256 is `1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e`; the separate pilot release is `6fe1e0bc4e8848ffd7cc0df40881f078da9a2b657829097c0618781fe8cadd8e`. Both were checked before code. The dated theory/diagnostic `ready_for_code=false` flags were preserved, not treated as a revocation of the explicit release. The correct base for a future qualified SCIP PR remains `baseline/corrected-20261028`.

The only new code is output-local `facility_probe.c`, `qualify.py`, `check_evidence.py`, and focused runner regressions in `test_runner.py`. Three runner tests verify partial timeout, failed-command and successful-command receipt retention; they are evidence-tool checks, not solver or mathematical qualification. `qualify.py` independently reconstructs the retained exact SCIP source, tests the existing native arithmetic facility, and records ordinary baseline observations. It imports no old checker and does not regenerate a sealed capture. `check_evidence.py` verifies immutable evidence; its PASS does not qualify native code. Every original theory/diagnostic file, including failed attempts and reviews, is bound in `upstream-before.json` and rechecked unchanged. The exact output target is `final-manifest.json`; whole-review receipts and final status are in `ready.json`.

## Prospective policy and source identity

Before new qualification results, `policy.json` fixed the producer policy to the minimum of row-sum and automatic `y=V*K` normalization/peaking bounds. No fixed CW proposals, eigenvalue solver, LP acquisition, burn-aware strengthening, reload enumeration, or model repair was selected.

The structural cohort is complete original `min(-lambda_T)` with zero offset, nonnegative physical variables and G, positive invariant V and burn coefficient, all burn/eigen/normalization/peaking identities, integral [0,1] selectors, complete node/type rows, and fresh-terminated acyclic same-weight predecessor averages. F2/F3 are excluded; extra side rows remain. No filenames or row signatures admit a source. Numerical resource caps and native cohort membership have not qualified, so this structural declaration is not a dispatch-ready affected list. A future full comparison still covers all 1,609 inputs and all refusals.

The one inherited SCIP-native F1 map is `nuclearva.nl`, SHA256 `9a0c434fd8e6310d3892c8b02a1b80019b54864606da9a5713012dd6a1e1db3f`. `source-audit.json` binds the actual raw capture, full exact canonical export and reviewed selected map. The new independent expansion agrees with all 351 variable domains, all 317 polynomial rows and sides, and the complete objective. Its 4,947 expression visits and maximum 60-bit reduced arithmetic are offline reconstruction counts, not native costs. All final polynomial coefficients happen to be exactly representable in binary64, with at most 53 odd-mantissa bits. This observation does not justify unchecked floating-point aggregation or tolerance matching on other expressions or mutations.

The stored fresh coefficient is exactly `5404319552844595/4503599627370496`; it differs from decimal 6/5 by `-1/22517998136852480`. The seven OSiL-decimal burn-aware certificates and the eighteen older Discopt reader certificates have not become SCIP certificates. No source on the 104-node anomaly was repaired or newly admitted.

## Mathematical contract and result actually checked

No mathematical contract was implemented in production. The new offline arithmetic replays the two selected bounds on the previously reviewed source map whose raw and canonical bytes are authenticated above. It does not independently qualify a new F1 recognizer.

For that checked map, burn monotonicity and acyclic weighted predecessor induction give `0 <= k_it <= K`. Normalization makes final flux nonzero. The final eigen equations and G >= 0 imply

`lambda_T <= K * max_i sum_j G_ij`.

For `p_i=phi_iT*k_iT`, the normalization and peaking rows give `V'p=1` and `0<=p<=c`. Multiplying the eigen rows by `V_i*K`, and using `p_i<=K*phi_i` and `lambda_T>=0`, yields

`lambda_T <= max { A'p : V'p=1, 0<=p<=c }`, where `A_j=sum_i V_i*K*G_ij`.

Sorting `A_j/V_j` and filling to normalization equality computes this fractional knapsack exactly. The resulting automatic cap is

`112432268678687481523067734401745529165210686889965 / 93536104789177786765035829293842113257979682750464`.

Its smallest outward binary64 is `0x1.33b7952d234ecp+0` (about 1.20202), giving the safe objective floor `-0x1.33b7952d234ecp+0`. The exact cap and its predecessor comparison are retained. This is weaker than the prior diagnostic's all-eight CW cap `0x1.33727edb55902p+0`; that stronger value is not claimed for this selected policy. Neither cap is a feasible point, full optimum, completion or speed result.

A finite bound could improve ranges of an unbounded factor, nonlinear envelopes and pruning. The inherited ordinary-presolve gap and authentic frozen self endpoints justify that possibility. They do not show that subsequent ordinary LP/search would retain the gap, save work, or finish another instance.

## Native facility result, cost and alternatives

The authenticated default release has `SCIP_WITH_BOOST`, GMP, MPFR and exact solving disabled. CMake ties SCIP's exact rational backend to exact-solver configuration; the retained ordinary route uses its dummy `scip::Rational` class. The linked public-API probe sets `SCIPrationalSetReal(r,1.2)` and obtains zero from both `SCIPrationalGetReal` and `SCIPrationalGetSign`. The probe links the same 434 authenticated non-main baseline objects used by the prior observer. Its exact commands, logs and binary hash are retained. This is a rejected facility-reuse candidate, not a newly discovered ordinary SCIP correctness bug: that facility is unavailable on this configuration.

The existing directed interval operations remain useful for outward cap validation, but overlapping enclosures or a difference interval containing zero cannot establish exact source identities. The probe records a difference enclosure containing zero and checks rounding-mode restoration. It supplies no admission or bound certificate.

The exact automatic-cap replay reaches 167-bit reduced fractions. A representation storing each reduced numerator/denominator in signed 64-bit integers would refuse. This is an offline width audit, not a failed C implementation or a proof against all fixed-width approaches. Source coefficients alone fit a much smaller dyadic representation; a checked source reader combined with directed cap arithmetic, a wider bounded representation, or private use of already installed Boost remain plausible alternatives. None was implemented or qualified in this investigation. Adding a broad numerical framework or changing the build recipe merely to activate the unavailable backend was not justified by this one-source pilot.

The bounded outcome is therefore: the direct reuse path fails, and there is no qualified replacement. This is not an impossibility result or a measured rejection of the method. There is no native acquisition/nonmatch/callback cost, allocation/deadline/4,096-bit refusal qualification, publication/readback or continuation-cost evidence. Offline widths, prior 49 ms JSON/proof timing, and the facility probe's own time must not be reported as feature overhead.

## Controls, ownership and open gates

`baseline-controls.json` and three raw logs record three matching frozen-build ordinary-route observations on nuclearva. The first nuclear14a control reached the external 90-second process ceiling; no result is available and it was not repeated. Settings are exactly `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, `limits/time=1e20`; the internal time limit is nonbinding. A separate 90-second process ceiling bounds each local command. Status, printed objective/bound, node count and LP calls/iterations are compared after excluding wall times. Same-build reproducibility is baseline evidence only. There is no candidate OFF arm or activation/readback, so the protocol's feature OFF and ON gates remain unmet.

The static consumer assessment retains the legal callback requirement: `SCIPtightenVarUbGlobal` permits PROBLEM, TRANSFORMING, PRESOLVING and SOLVING, not PRESOLVED. A future first root presolver must authenticate its complete original source and exact unit relation to an active transformed target, capture/release ownership, refuse unsupported aggregation/sign/offset, handle copies/re-solves, and read the actual global bound after publishing. Bound changes may reorder arrays, so borrowed variable-array positions cannot survive the call. Existing stronger bounds must remain stronger, infinity sentinels use `SCIPisInfinity`, and recognition failure cannot imply infeasibility. No such implementation, lifetime test or readback was performed here.

Missing/changed burn/type/eigen/normalization/reload, cycle, nonbinary, sign, objective, renamed/permuted source, extreme arithmetic and no-weakening native regressions remain mandatory for an eventual feature. Prior checker fixtures retain their original scope and do not satisfy these new production tests. The local baseline observations and evidence-integrity checks do not replace them.

SCIP's mathematical result is inherited and accepted on the one exact stored map. Native qualification is deferred. This report-ready include is supplied for ROOT's review; no shared report was edited or built here. DATA acceptance and completed-solve speed judgment are not started. Discopt has no new implementation or experiment evidence from this assignment.

## Preserved adverse history and handoff

The upstream manifest preserves initial theory HOLD/FAIL reviews, row-constant and binary-multiplicity corrections, unsafe rounded historical caps, unsupported per-pattern uniqueness and pruning claims, source-reader and compile failures, the old vacuous max-epigraph construction, and the incomplete nuclear104 presolve. The stronger OSiL evidence and historical timings retain their original source/profile limits. The actual 104-family matrix anomaly remains unchanged. The new facility-reuse rejection is retained alongside these records. The first qualification runner failed to catch the nuclear14a timeout, so its partial stdout was lost. The exact command, exception summary and initial runner/receipt bytes are preserved under `attempts/`; the final runner records future timeouts correctly. The three successful nuclearva observations were reconciled from their saved logs without rerunning them. No full six-control PASS is claimed.

A bounded reopening would first qualify a small exact source representation on the unchanged default build, with explicit source/work/allocation/deadline/bit limits and source-mutation tests. It would then implement the legal root consumer and actual stored-bound readback, prove unchanged OFF/default behavior, and obtain two fresh independent entire-source reviews at its final immutable head. No unqualified plugin or PR is left behind. ROOT alone can release a later standard full1609/60/24-auto comparison; this packet provides no experiment-ready source, speed recommendation, merge, tag or default change.
