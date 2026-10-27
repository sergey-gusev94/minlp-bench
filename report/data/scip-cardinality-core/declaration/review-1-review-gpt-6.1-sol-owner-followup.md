# Independent closure review: retained native owners

Reviewer: GPT gpt-6.1-sol. No production source or committed tests authored or edited by this reviewer.

Verdict: APPROVED as a code/mathematics review at `f16c99e1a160f4fdf04f6318dd9b70032cb8b5c6`, against frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. The approval of `f12aceea` remains revoked. This is the final corrective disposition for the reviewed code, not root-ready or benchmark authorization. The author's final activation/off-check refresh must complete before operational handoff.

## Concrete defect and correction

A legal earlier native presolver can create a transformed-only bounded owner y in [0,1] and multiaggregate y=x0+x1. Original and active variable counts both remain five, and both row counts remain two. The retained owner instead appears in SCIP's fixed/aggregated inventory. For count two and objective -6*x0-6*x1+x0*x1, the unrestricted pair (1,1) has value -11, while the retained y bound excludes it and makes the true restricted minimum -6. The old feature submitted the invalid -11 incumbent. A general point checker plus active inventory was insufficient: the constructed solution could store zero for the unknown inactive owner.

The final production delta adds `SCIPgetNFixedVars(scip)!=0` to enabled admission. Every admitted original variable is already required to map directly to an active variable, so any retained fixed/aggregated owner is outside the supported source and causes refusal. The public inventory explicitly includes aggregated and multiaggregated problem variables; this guard therefore closes the demonstrated case. It does not merely compare active counts or rely on a feasibility check to discover unknown owner values.

The committed regression creates the transformed-only owner through public APIs, verifies unchanged original/active counts and nonempty inactive inventory, and requires both zero feature bound changes and no incumbent. The source/core arithmetic and optimization algorithm are otherwise unchanged from the complete prior review. The existing stop, C++11, row-authority, hidden clique/implication/vbound/hole, objective and source/current polynomial guards remain intact.

## Independent verification

- Recompiled and ran `review-transformed-owner.c` against the matching final library as `review-sol/transformed-owner-final`: both feature-off and feature-on preserve no incumbent and zero feature bound changes during the isolated presolve. The former -11 submission is absent.
- Reran both matching canonical CTest targets: all five core and three integration functions passed, including the new retained-owner case, seventeen native solver cases in total and the 1,260 exhaustive core comparisons.
- Independently checked the restricted optimum: with x0+x1<=1 and total count two, value -6 is attained by selecting exactly one of x0,x1 and one of x2,x3; the excluded pair is the sole value -11 configuration.
- The earlier 96 independent exact C++11 kernels, complete production C++11 compile and legal rowless-handler probe remain applicable to the unchanged kernel and other guards. Discopt's separate exact-SHA approval is unaffected.

No remaining code or mathematical blocker was found. Historical review and the withdrawn old-SHA finding remain in `review-gpt-6.1-sol.md`. No operational records or publication were changed by this reviewer.
