# Recorded SCIP bug catalog

The campaign records two isolated correctness defects still present in old baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Both corrections are included in proposed combined source `d04f564e6a6eaf4eaafdda3d0c281c73b13f08ef`. Four earlier issue fixes are already in the old baseline. Two numerical LP failures remain unresolved; neither logarithm correction establishes a repair for them. This catalog therefore supports “the two recorded source defects are corrected,” subject to the separate fresh reviews, rather than a claim of global bug-freedom.

## Corrections already in the old baseline

| Issue | Recorded correction | Commit |
| --- | --- | --- |
| SCIP-242 | Sign of product terms in nonlinear presolveSingleLockedVars | `8bc8130ce8e9007fd2e61a72f8888aa5efaab3f2` |
| SCIP-243 | Comparison of passed solutions in heur_trysol for maximization | `b68f5f30500e7940ea943934502bf9a3c4ae286d` |
| SCIP-244 | Stale propagation bounds in SCIPtightenExprIntervalNonlinear | `39b0c2ef323555f5765d1e860d62630a694a4692` |
| SCIP-245 | Dual RHS values for bilinear inequalities in prop_obbt | `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` |

Git ancestry independently confirms each commit in both `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` and the initial combined candidate. Follow-up `0dacfc800d63d7e181c0e03d1953a0c8cd102541` clarifies/tests the negative-coefficient single-lock case and is also already present.

## Two pending source defects included in the candidate

- **Integer-log secant, issue 249 / internal PR 14:** the positive fractional reference below one gives a zero secant endpoint. The retained reproducer aborts in Debug; the Release reproducer already solves at zero. Do not recast that evidence as a demonstrated Release wrong answer. The candidate uses the first positive integer pair.
- **Log-domain locks and dual fixing, issue 250 / internal PR 15:** unconditional increasing monotonicity can permit an argument to be fixed outside the logarithm's strict domain. The retained feature-free exact-zero model is falsely solved at 200 or declared infeasible by both old builds. The trace identifies `prop_dualfix`; the candidate withholds the one-sided monotonicity when the child activity enclosure is not wholly positive.

These are the only isolated pending SCIP correctness source defects in the recorded catalog inspected here. The initial candidate inclusion was checked against its pinned Git blob. Fresh whole-code reviews, final qualification, the instance impact matrix and benchmark evidence remain separate tasks.

## Five inherited wrong flags

| Instance | Recorded explanation |
| --- | --- |
| `emfl050_5_5` | Listed feasible reference below the proven exact optimum. |
| `ex7_3_5` | Point accepted within SCIP feasibility tolerance has objective beyond the saved reference. |
| `hybriddynamic_fixedcc` | Same feasibility-tolerance/reference issue. |
| `hybriddynamic_varcc` | Same feasibility-tolerance/reference issue. |
| `sepasequ_convent` | A point at 481.12 violates a constraint by about1.6e−8 while other solvers prove about482.50. |

These explanations are documented in the pinned harness README. The machine-readable catalog retains every baseline scalar/reference value. This review did not reconstruct the returned point vectors; it does not independently prove their feasibility or reinterpret their harness classes.

## Seven inherited errors and six kills

| Cases | Category | Recorded evidence |
| --- | --- | --- |
| `ann_compressor_tanh`, `ann_cumene_tanh`, `ann_fermentation_tanh`, `ann_peaks_tanh` | Unsupported input capability | NL reader rejects `tanh`; rc 0 but no solved problem/status. |
| `fuzzy` | Unsupported input capability | NL reader rejects a vararg expression; rc 0 but no solved problem/status. |
| `batchs201210m` | Unresolved numerical LP failure | Node 688, LP 2021; rc 255, SCIP error −6. |
| `wastewater12m2` | Unresolved numerical LP failure | Node 1616, LP 8016; rc 255, SCIP error −6. |

The two LP failures are real inherited solver errors with no isolated cause or established source correction in these records. They must remain explicit baseline limitations and impact-check cases. The five reader errors are deliberate unsupported-construct exits, not evidence that a mathematically wrong answer was returned. No claim that either category is cured by the two logarithm patches is supported.

The six old 24-worker baseline hard-kill names are `acopf_case13659pegase_qcqp`, `acopf_caseactivsg70k_qcqp`, `arki0018`, `parabol_p`, `radar-3000-10-a-8_lat_7`, `saa_2`. They remain limit outcomes and do not alone establish another correctness source defect.

## Scope and preservation

The concrete supply-chain overruns are retained timing observations with unresolved cause. The old protocol says performance-only shared overruns do not by themselves justify a baseline move. The earlier nonlinear single-lock hypothesis for the logarithm counterexample was superseded by its actual dual-fixing trace. Other restricted-domain handlers are a stated patch boundary, not an additional proved bug. Resolved feature-branch validation/alias issues and the separate Discopt bug list are not uncorrected defects in the feature-free SCIP baseline.

All source files used by this catalog are frozen under `known-bug-catalog-inputs/`, with origin and SHA-256 in the JSON. Report documents come from immutable report commit `8d82c908c3e5667e7e589267bc0ab1bc0eb76480`; harness policy comes from commit 2558318. Mutable live report, registry and journal paths are not treated as immutable inputs. No solver, test, source, baseline tag, PR, merge or remote operation was performed.

Signed: `/root/scip_instance_impact/known_bug_catalog`.
