# Improvement decisions and baseline comparison

Both fresh reviewers must assess every decision here against the complete report.

| Decision | Reason and contract |
|---|---|
| Ordinary current-primal filtering first | An attained endpoint with a checked current lift may already avoid a direction. SCIP already implements this. Repairing a finite pool on a smaller common hull is a different cost and output contract. |
| Deduplicate exact full projections | Equal projections have identical freely repairable fibers in the same state. Keep immutable canonical IDs and charge raw record acquisition, exact comparison and any original label mapping. Old lift diversity adds no information to this problem. |
| Stop at face witnesses | At most `2n` full lifts certify the greatest box. Interior points need not be feasible; full-subpool output and its up-to-`k` extra calls/storage are optional. |
| Retain identical-box selected successes | A deletion can preserve all endpoints. With exact identical full state, a still-selected lift stays feasible. Trim to the new face set, keeping only `O(nq)` lift entries. The check's tied-face example reduces calls from 5 to 4. This improvement is proved; no general cache is added. |
| Discard on box/state change | Nesting transports upward, not downward. The stale square success, changed-row/cutoff identity refusals and resurrection of deleted candidates are checked. Fixed-state change refuses the whole run; a newly admitted full-`V` restart is required to regain completeness. A mutable incomplete LP handle is not state identity. |
| Immediate UNKNOWN refusal | Keeps the safe-deletion invariant and cannot return false EMPTY. A heuristic checked positive can succeed; failure never authorizes deletion. An outer hull after refusal is diagnostic. |
| Compare one full-pool pass | It costs at most `k` repairs when all points succeed; discovery worst-case `2nk` does not dominate it. `k=O(n)` erases asymptotic improvement over quadratic whole-pool peeling. |
| Compare full-lift validation / fresh warm probes | Checking old lifts can be cheaper than repair. Generic exact LP repair per face may cost as much as a fresh endpoint solve. Account for useful lost dual/genvbound information as well as bound movement. No avoided-call estimate is inferred from aggregate trace counts. |
| Defer all-cutoff history | No admitted cheap exact minimum oracle or repeated immutable-state cutoff event. Historical FC explicit-message minima are more expensive and conditional; Boolean repair is insufficient. No need to build or newly prove an unused filtration. |
| Defer forest/backend/session/acquisition infrastructure | The three sources fail earlier gates. A complete incidence forest must include every side row and the dense cutoff; deleting inconvenient rows is invalid. BT04 lee2 is cyclic and lacks admitted native state. BT06, BT01 and BT03 retain their own mechanisms. |
| No convex mixtures or new projections | They change the finite input/optimization problem and acquisition cost. The returned box is greatest only among self-consistent subpool hulls of the supplied reservoir. |

No oracle optimality, general consistency novelty, literature absence or measured native speed claim follows. Local source searches identify antecedents; they cannot establish a publication-priority result or eliminate future improvements.
