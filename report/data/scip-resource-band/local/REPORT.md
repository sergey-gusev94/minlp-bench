# Native SCIP dense binary resource band

The feature is implemented and locally checked at `5b026aa999f5fec5029928487342f79e13831bbc`. The prior approval was withdrawn following a raw-expression scope counterexample. Both renewed full reviews approve the corrected exact SHA, and local qualification is complete. The protocol decision is pending. No local run establishes a timing improvement. The branch remains default off and unpublished by its author.

## Change and scope

Branch `feat/resource-band` starts from frozen SCIP baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The switch is `presolving/resourceband/enabled`, default `FALSE`; exact planned `cand_opts` is `presolving/resourceband/enabled=TRUE`. With it off, the callback returns immediately after reading its switch.

The new presolver optimizes a containing binary capacity relaxation whose full effective objective is exactly `D + p*z + A*(w*z)^2`, with nonnegative integer weights and positive integral `A`. Equal-weight groups must form a dense mixed-radix resource lattice. The producer bounds all carry-fee differences, retains an inclusive global optimum window, performs at most one local residue contraction, and evaluates at most three resource ordinals. It never enumerates the full resource curve or original binary masks. A wider window or interrupted proof produces no result.

The exact relaxation optimizer must satisfy every original affine row. A complete reparse proves original/live polynomial and row equality. Only then may the presolver fix all binary coordinates and the exact integer objective carrier. This path publishes neither an infeasibility proof nor a floor-only result. Unsupported source or failed attainment leaves the normal solve unchanged. The full proof is in `theory.md`.

## Admission and ownership

Limits are 32 binary coordinates plus one free continuous objective carrier, 64 original rows, the first four affine row directions, capacity 257..8190 after exact gcd normalization, expression depth 64, 200,000 charged work checkpoints, and 256 installed constraint handlers. All input integer coefficients and performed arithmetic intermediates have absolute value at most 2^40. Integer curvature and integral fees are a deliberate narrower scope than rational carry mathematics. Only a minimization source with everywhere-defined sum/monomial quadratic syntax is supported; products of sums and fractional or domain-restricted operands decline even under a zero coefficient.

The carrier has native objective coefficient 1 and occurs only as coefficient -1 in the unique nonlinear row with sides `[-infinity,0]`. Native binary linear objective terms enter the full polynomial. Their value is subtracted to reconstruct the carrier; an original objective offset remains with SCIP. Original INTEGER[0,1] to transformed BINARY is admitted as the same explicit finite domain. Weakly implied continuous coordinates are refused.

Every mapped source row must remain global, active, enabled, checked, enforced, nonmodifiable and nondeleted. The complete mapped row set must be bijective, and all handler checked rows must belong to it. Unknown row-free feasibility handlers, active countsols, pricing and Benders decline. Accepted handler names assume pinned stock semantics. All mapped variables remain loose, with unchanged bounds and objective. Native cliques, fixed/aggregated/multiaggregated extra columns, VLB/VUB, both implication lists, and original/global/local holes decline, including metadata on the carrier. No `SCIPcheckSol` callback supplies proof authority. The contract is a static model; arbitrary callbacks mutating its source during fixing are not admitted as a documented model extension.

## Raw witness arithmetic correction

The prior 842 source admitted a zero-scaled child with 30 nested scalar sums of factor 2^40. The finite polynomial certificate was accepted at cost -40000, but native evaluation of the hidden child returned SCIP_INVALID (1e99). The exact old public presolver published 11 fixes. Its recorded final ordinary status/objective remained optimal/-40000; no wrong optimum or status is demonstrated. The defect is that publication escaped the declared raw-intermediate numerical scope.

The corrected presolver checks the original and mapped live ASTs at the exact winner and reconstructed carrier with a callback-free integer evaluator. It visits every operand even under zero, supports only admitted var/val/sum/prod/pow1,2 semantics, shares the source depth/work limits, checks each operation against 2^40 and requires both objective rows to evaluate to zero. It preserves all existing source, native ownership, default-off and at-most-three-candidate contracts. Two committed tests cover the original public refusal and transformed-variable raw witness map. Exact old source, reproducer, commands, logs and the expected failing old refusal regression are retained in `raw-witness/`; the full prior packet is archived under `superseded-842a7f9f-raw-witness`.

## Local checks

Build and committed tests:

```sh
resource_build=/home/sgusev/build-scip/minlp-campaign-20261027/scip-resource-band
cmake --build "$resource_build" --target scip unittest-presol-resourceband -j 2
"$resource_build/tests/presol/unittest-presol-resourceband" --verbose
```

All 31 tests pass. They include 60 fresh dense source models against independent exhaustive original-mask oracles; known global `[0,200]` to local `[200,200]` contraction; grouped ties, zero weights, reordered columns, native unary objectives and offsets; exact capacity scaling and equality; a legitimate four-way resource minimum that declines; incomplete work and arithmetic bounds; and source/native-ownership counterexamples. The producer and test translation unit also pass 31 tests under UBSan. The shared SCIP library was not instrumented in that check. Exact commands are retained in `raw-witness/ubsan-command.json`.

Three original NL targets activate under the exact planned option, return exact primal and dual values, and solve with zero nodes and every LP iteration category zero:

| Target | Exact original-mask optimum | Role |
|---|---:|---|
| local-contraction | -40000 | Global window0..200 requires the one local pass. |
| native-linear | -18788 | Native linear objective split and a negative constant. |
| grouped-ties | -14387 | Repeated weights and tied prefix fees. |

`generate-local.py` creates expanded quadratic NL and independently enumerates all original masks. `check-local.py` checks both activation and complete answers. The first diagnostic found an overly strict same-type admission check: the NL reader declares INTEGER[0,1] while transformation upgrades it to BINARY. The committed guard permits both explicit types while preserving exact bounds. The superseded diagnostic is retained in the evidence logs; it supplied no performance claim.

The feature-off comparison uses the frozen baseline binary `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip` and the branch binary. Each is run twice on `local-contraction`, `nvs01`, `nvs02` and `ex4_1_1`, with `lp/threads=1`, `parallel/maxnthreads=1`, node limit 1 and a nonbinding 1000-second time limit; BLAS/OpenMP environment threads are 1. All 16 observations match within each model in status, primal objective, dual bound, nodes and all LP iteration categories. Local elapsed times are omitted. The constructed baseline/off case stops at node 1 with incumbent -40000 and dual bound -40203.3333333; the enabled case completes exactly. This is a complete-solve and search-work observation, not a timing claim.

## Structural census and affected declaration

A fixed raw NL header gate selects nvars<=32 and nrows<=63 before source inspection. Among 1,609 official headers, 448 pass and 1,161 are skipped. Of the selected cases, 447 parse, 2 have complete supported source capture (`st_test5`, `st_test6`), and 0 pass the resource proof plus full original attainment. One ordinary native reader error is `ann_fermentation_tanh` (unsupported tanh); it is not counted as a source decline. No transformation, presolve, optimization or elapsed deadline is used; deadline-censored count is 0. Inputs, exact producer, output and counts are retained in `source-census.c`, `run-census.py`, `census-inputs.txt`, `census-output.log` and `census.json`.

The declared affected structure is the exact admitted source described above, with its fixed caps and complete original/live authority. `affected.txt` is empty among the successfully parsed gated official cases. No official-family activation or speed benefit has been established. Constructed targets provide positive native activation, not official coverage.

## Reviews and pending decision

Renewed full source reviews are requested for corrected commit `5b026aa999f5fec5029928487342f79e13831bbc`. The new GPT gpt-6.1-sol receipt is `review-raw-witness-gpt-6.1-sol.md`; it approves this exact successor after rereading the full source and independently rerunning 31 CMake tests and 39 UBSan cases, including 1,200 varied grouped models against 12,019,712 original masks, every carry edge and both band extrema (744 accepted, 456 wide-band refusals, 565 local passes), seven additional safety and integration probes and three fresh NL checks. The second renewed review, `review-raw-witness-independent.md`, also approves the exact SHA after rereading the whole source and theory, independently passing all 31 tests and a separate UBSan driver with 200 dense models, 239,104 original masks, 55 admissions (12 local passes) and six raw-operator/work checks. Old 842 receipts remain withdrawn history; they are not copied as approval of the successor. These checks establish mathematical/code readiness, not a performance decision.

The planned protocol decision uses solver SCIP, base `baseline`, candidate `feat/resource-band`, set `full`, 60 seconds, and exact `cand_opts` above. All other workflow defaults apply. Reuse the stored base from frozen SCIP self-comparison 40077599340; do not request `fresh_base`. No decision run, copied decision data or ledger row exists yet. Open PR #16 (https://github.com/sergey-gusev94/scip-dev/pull/16) currently has the superseded 842a7f9f remote head; root must update it to the corrected local candidate before dispatch. Explicit fork metadata is retained in raw-witness/pr-metadata-before-update.json. Root owns publication and run coordination. This packet stays `ready:false` pending explicit coordination even after local reviews complete. Nothing has been merged.

The feature is reviewed alone. Interactions remain unmeasured; dev/full have been seen during development and are not held-out data. A later decision must retain the protocol's single-solve and reused-base limitations. A smaller finite proof does not by itself establish solver-time improvement.
