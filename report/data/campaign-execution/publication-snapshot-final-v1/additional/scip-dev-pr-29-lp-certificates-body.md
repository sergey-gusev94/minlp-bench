LP certificate checks can accept an unsupported infeasibility or objective cutoff. Small aggregate coefficients can have material effects at large column bounds, and cached values can bypass a later requested validity check. This repair keeps those bound contributions, honors requested checks after cached retrieval, and validates ordinary complete-column objective-limit reports before accepting a cutoff.

For example, `1e-8*x >= 0.5`, `0<=x<=1e8`, is feasible at `x=5e7`. With dual feasibility tolerance `1e-7`, the old Farkas checker drops the aggregate coefficient and accepts supplied multiplier one as an infeasibility proof. The full maximum activity is one, so the corrected check rejects the proof. Upper bound `1e6` gives maximum `0.01` and retains the genuine infeasibility control. More generally, each nonzero aggregate coefficient contributes its signed maximizing column-bound term; only exact zero is skipped. Existing floating-point comparisons and checking settings still apply.

`SCIPlpGetDualfarkas` now rechecks cached multipliers when an enabled validity check is requested, and `SCIPlpGetSol` no longer returns cached values before a requested primal or dual check. In non-exact mode with `lp/checkdualfeas` enabled and all columns present, `SCIPlpSolveAndEval` validates an `OBJLIMIT` report against its finite LP objective and requires that objective to reach the actual LPI limit. It restores the cutoff representation before returning, including on getter errors, and uses the existing retry/numerical-error path for unsupported claims.

The engine regression minimizes `z` subject to `1e-8*x+z>=1`, with `0<=x<=1e8`, `0<=z<=2`, and cutoff `0.5`. Its true optimum and supplied dual bound are zero; the injected objective one cannot justify cutoff. The old engine accepts it, while persistent unsupported reports make the repaired engine return `SCIP_LPERROR`. With `x<=1`, the supported bound `1-1e-8` preserves the genuine cutoff. The test supplies LPI status/objective/solution outputs while running the actual solve, checker and retry branches. The Farkas/getter tests use real SCIP rows and columns with supplied LPI proof/solution values. These are deterministic design tests, not a claim that the tiny model naturally makes a backend emit those values.

The actual publication branch is `publication/repair407420-lp-certificates`, head `8486ea877f4ed73d7abf847b7b5e1bef4a91994f`, based on `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Its complete diff is `src/scip/lp.c`, `tests/src/lp/farkas.c` and `tests/src/lp/objlimit.c`. Their blobs equal the corresponding files in combined candidate `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`; the other correctness families are not repeated in this PR.

Actual endpoint qualification passes five Farkas/getter groups and two objective-limit groups per mode. Every inherited production object comes from the pinned matching-mode `a767` build. Each LP unit compiles this endpoint's `lp.c` by inclusion and links 433 inherited `a767` objects; the normal main and LP objects are omitted. The shared endpoint receipt records 123 passing groups per mode across four publication endpoints; this PR contributes seven of those groups. Endpoint qualification did not run native models. Earlier controlled source comparisons fail the affected small-coefficient, cached-check and unsupported-cutoff cases while retaining genuine controls.

The recorded LP test commands were:

```sh
endpoint_qualification=/home/sgusev/work/minlp-campaign/baseline-transition-20261028/regression-407420/publication-endpoint-qualification/ab5-local-v1
"$endpoint_qualification/debug/lp-certificates/lp-farkas" --verbose -j1
"$endpoint_qualification/debug/lp-certificates/lp-objlimit" --verbose -j1
"$endpoint_qualification/release/lp-certificates/lp-farkas" --verbose -j1
"$endpoint_qualification/release/lp-certificates/lp-objlimit" --verbose -j1
```

Each used its recorded private working directory and dependency environment, with BLAS/OpenMP thread counts set to one. Exact compiler/linker arguments, working directories, object/source hashes and logs are bound by endpoint qualification receipt SHA256 `8d87c5e4eb005bf7a7810934cc846a1b8c14d9daf66830436de6af474372f82d`.

Combined-candidate evidence remains separate: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` passes 201 unit groups per mode, MAIN58 status/bound checks and all 68 legacy native controls. Normal limits count within MAIN58; both original portfolio runs stop at the time limit with dual bound zero below the known feasible objective `0.0295`, without establishing optimality. Four separate logical diagnostics retain three native `ERROR` outcomes and one normal time limit under the bound numerical policy. The original 62-run batch is not passed. Those inherited numerical symptoms have unresolved causes; matching historical displayed trajectories does not establish identical internal LP data or a backend cause.

The injected unit's `SCIP_LPERROR` is a deliberate refusal of an unsupported proof. The native diagnostic errors are unresolved recovery failures. The repairs do not claim to cure backend/fallback errors. The earlier original-model trace had 14 checked, rejected Farkas calls and no cache hit; cache-contract repairs are not assigned as its cause. A later native all-columns `OBJLIMIT` acceptance was independently diagnosed as a separate path. No speed or global correctness claim follows from this bounded qualification.

Current canonical bindings for combined source `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` are:

- Accepted author qualification index: SHA256 `e7959f58b056ffbe2fd1cb21ed83e268f5443274cd923be6c9b51af5624e4e3b`.
- GPT gpt-6.1-sol bounded whole-source PASS: SHA256 `c5d0e5971d7cdb202fc3b5b78f98731ab30a2d1ab3cb8693216cd2503a6e9ec9`, retaining the documented numerical residual.
- Second independent bounded whole-source PASS: SHA256 `3168b0693825f9e7ff4182220b782134865dab47e666096d7ae9de8165ecabc8`, retaining the same residual limits.
- Core handoff: SHA256 `ed36728d219a79b21c00170c7ebe59df2b4a09208357707976a2c0e495a47971`, binding both reviews, author qualification, static impact and the separate qualification receipts.

Upstream report: [SCIP lp-certificates report](https://github.com/scipopt/scip/issues/257).
