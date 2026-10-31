# Native finite-fibers fixing safety after the grid metadata finding

Final source: `7b85e870a714c2a0243f7cb63b8a83368339598a`.

The concrete clique failure is already refused before any finite-fiber fixing. The implementation does not use `SCIPcheckSol` as its proof of complete live feasibility. It explicitly refuses global cliques; VLB/VUB relationships; active implications; original, global or local holes; unmapped active or fixed/aggregated owners; unknown handlers that run without constraint objects; active counting; pricing and Benders. Captured variable types/implied types and source row identity/flags must remain valid, and the exact winner is checked against every supported live row and bound.

`native_clique_restriction_prevents_source_fixing` adds a transformed clique through the public API to the Boolean polynomial model whose unrestrained optimum fixes both bits to one. The feature makes zero fixings; the solver returns the correct restricted optimum -6. Independent reviewer probes additionally cover VLB, VUB and binary-to-general-integer implications, with callback execution confirmed.

The final completeness delta adds explicit local-hole refusal and a budgeted scan of `SCIPgetFixedVars`. `added_fixed_variable_owner_refuses` registers an earlier presolver that creates/adds/fixes an extra transformed variable, asserts its actual FIXED status and verifies that finitefibers executes with zero fixings. All 26 committed cases pass. Repeated deterministic off-checks remain identical, and the same ten development targets activate.

An original/current row impossibility certificate can remain valid under additional restrictions. This feature instead performs whole-model optimization and publishes optimum-preserving integer fixings, so an unchecked restriction could exclude its attaining point. The stronger closed-owner refusal is therefore intentional, including on its unified infeasibility path.

Both final whole-feature reviews approve the same source commit:

- `review-gpt-6.1-sol.md`.
- `review-independent.md`.

The pending-deletion API question was independently inspected: SCIPprobDelVar refuses removal of a direct transformed-original counterpart, while newly created transformed extras fail the active/fixed ownership scans. No additional deletion guard was needed.

No server dispatch, automatic repeat or publication was performed by this author.

## Bounded multiaggregated owner followup

The coordinator's later original-owner case is also refused. A public earlier presolver creates the legal representation of original `z in [0,1]` as `z=x+y`, with binary x,y, then deletes the explicit link. The supplementary probe asserts actual `SCIP_VARSTATUS_MULTAGGR` and verifies that this same owner occurs in `SCIPgetFixedVars`. The feature callback executes and performs zero fixings. For an original owner, the direct mapped-variable status guard already rejects MULTAGGR; the final fixed/aggregated ownership scan also protects against newly introduced owners outside the source map.

`metadata-bounded-owner.c` and `.log` preserve the author probe; the executable includes the 26 committed cases plus this one supplementary admission case, all 27 passing. GPT gpt-6.1-sol independently repeated the same bounded-owner metadata assertions in `reviewer_inactive_owner.c/.log` and appended the result to its final receipt. Production source remains unchanged at 7b85e870.

The initial supplementary probe also attempted a full ordinary-solver continuation and expected optimality. That expectation failed. The independent reviewer observed infeasibility with both feature ON and OFF, with zero feature fixings; matching continuation logs are retained in its evidence. The author's initial failed expectation is retained in `metadata-bounded-owner.initial-full-solve.log`. The final probe is therefore explicitly an admission/ownership check, not a claim about the baseline's full-solve handling of this custom aggregation setup.

## Unchecked, unenforced and disabled owning-row followup

The mandatory live-owner check is at `presol_finitefibers.cpp:920`: every transformed counterpart of a captured row must be present, active, enabled, nondeleted, enforced and checked. Fresh polynomial and side equality are also required. `checkLive` runs before the infeasibility branch and before all integer fixings. Original stored row bodies are only used to propose a proof; they do not receive publication authority without the live checks.

`row-ownership-probe.c/.log` tests the coordinator's specific pattern using one integer objective variable x∈[-10,10] and one stored nonlinear row with original checked/enforced FALSE and current disabled. With x²<=1, an invalid use of the stored body would suggest the false minimum -1; with x²<=-1, it would suggest false infeasibility. Both feature OFF and ON return the correct optimum -10 with zero feature fixings. The ON callback is explicitly confirmed to have run. Other presolvers are disabled for the probe so they cannot mask the ownership guard. Both supplementary cases pass; the executable includes the 26 committed cases as well, with all 28 passing.

The probe's first version incorrectly required the disabled feature's `SCIPpresolGetNCalls` counter to be positive; SCIP excludes DIDNOTRUN callbacks from that statistic. The fixture assertion was restricted to feature ON, and its initial counter-expectation failure log is retained. No production failure or source change occurred.

## Transformed-only bounded inactive-owner followup

A separate public-API probe creates an extra bounded continuous variable only during an earlier presolver, adds its link to x+y, legally multiaggregates it, and deletes the transformed-only link. It explicitly verifies original/live variable counts 3/3 and row counts 1/1, zero cliques/VLB/VUB/implications, MULTAGGR status, and actual membership in `SCIPgetFixedVars`. The original source map contains only x,y and the objective carrier, so the extra owner is absent from that map. The final fixed/aggregated array scan therefore refuses it. The callback executes with zero feature fixings.

`metadata-transformed-owner.c/.log` preserve the supplementary admission test. Its executable includes the 26 committed cases plus this one additional case, all 27 passing. This is separate from the earlier original-owner probe: the new owner never enters the original model. Production remains unchanged at 7b85e870; no full-solve correctness or timing claim is made from this admission check.
