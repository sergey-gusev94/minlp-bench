# Independent decision assessment of native Boolean main-only scope

Reviewed candidate: `96437b4f9dcb5e05418536c51bac909112791655`.
Decision run: `40540761157`; earlier valid measurement: `40526279754` at `b056113e71052358c3950b30ba12d7ac83f466c3`.
Frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, reused from `40077599340`.
Reviewer: `/root/singleton_repair`, independently recomputing the decision data rather than authoring this feature. This is a decision assessment, not a new code review or root authorization.

The numerical evidence favors ON strongly. The remaining two crude-oil losses were investigated and bounded by source scope, but their exact execution-time cause is unresolved. Two defensible decisions remain: strict OFF if the protocol's loss explanation gate requires identifying that cause; or an explicit ON judgment accepting the documented near-cutoff proof risk in exchange for fifteen clear, replicated target gains. I favor the latter engineering tradeoff if root records that acceptance plainly. I do not certify an exact causal explanation or an automatically satisfied loss gate, and root retains the decision.

## Recomputed results

I read the copied `instances.csv` and `run.json` files for both runs, the predeclared 55-member affected set, the fixed decision rules and the baseline self-comparison. I recomputed shifted geometric means with shift one, CSV-rounded solved/unverified times, and 60 seconds for every other class. A separate read-only agent independently obtained the same final numbers. The full recomputation is `decision-second-independent.json`; it explicitly treats a flip as borderline only when its finished arm exceeds 55 seconds. A limited arm's 60-second time alone does not make a target gain borderline.

| Measure | First b056 measurement | Final main-only measurement |
| --- | ---: | ---: |
| Full solved, baseline to candidate | 796 to 809 | 796 to 810 |
| Full raw gains / losses | 16 / 3 | 16 / 2 |
| Clear gains / clear losses | 15 / 0 | 15 / 0 |
| Full shifted-mean ratio | 0.952093852871 | 0.952351000548 |
| Finished-by-both ratio | 0.976597105046 (793) | 0.977365475577 (794) |
| Affected solved, baseline to candidate | 14 to 29 | 14 to 29 |
| Affected shifted-mean ratio | 0.239468848522 | 0.239997275821 |
| Affected finished-by-both ratio | 0.121660305262 (14) | 0.124290767676 (14) |
| Outside-cohort shifted-mean ratio (1554) | 0.999579300819 | 0.999785516050 |
| Outside-cohort finished-by-both ratio | 0.998805940746 (779) | 0.999425295154 (780) |

Both runs show the same fifteen clear Bernasconi gains: baseline time limits become candidate proofs in 0.03–0.21 seconds at zero nodes. None of the 55 declared cases is lost. The full-set numerical default thresholds are comfortably met: positive net solved gain and ratio below 1.01, as well as a full ratio below 0.98. No slowdown satisfies both greater-than-twofold and greater-than-five-second tests, using exact rational comparisons of the actual serialized wall times across every class; no shifted-mean penalty times enter this scan. Five wrong classifications and seven errors remain in the same rows; their known baseline disposition remains the campaign's correctness audit, not something this performance assessment replaces.

The earlier measurement is retained, not erased. Across the two candidates the only class change is `wastepaper4`, which recovers from a time limit to solved at 58.3123 seconds, with the baseline's 18671 nodes and objective/bound. Recovery is not attributed to the main-only policy. Both measurements reuse the same October 24 baseline; two October 27 candidate runs do not constitute a new independent baseline self-comparison or an estimate of between-run noise.

## Every remaining flip

The exact JSONL records, not only rounded CSV times, show:

| Instance | Baseline result | Final candidate result | Nodes, baseline to candidate | Final gap |
| --- | --- | --- | ---: | ---: |
| `crudeoil_lee2_09` | optimal at 59.874130 s | time limit at 60.075917 s | 204 to 124 | 0.0158139001 |
| `crudeoil_lee3_05` | optimal at 59.774875 s | time limit at 60.067620 s | 413 to 247 | 0.0052920185 |
| `p_ball_30b_5p_3d_m` | time limit at 60.043149 s | optimal at 59.760663 s | 11124 to 11498 | 0 |

All records have return code zero and `killed=false`. Both crude-oil problems maximize. Their incumbent values remain exactly the baseline values, 101.174566259022 and 85.4489133394566; the final upper bounds are 102.800238963156 and 85.903516335253. These are incomplete optimality proofs, not degraded recorded feasible values or bounds in an invalid direction. The packing incumbent also remains exactly unchanged. Reference crossings are within the fixed harness tolerance, as the existing classification audit explains. Point vectors are not stored, so these summary records do not independently verify a returned vector.

Each flip has its finished arm after 55 seconds and is borderline under the protocol. The two losses nevertheless remain genuine observed failures to finish by the cap. Their persistence in both valid measurements is a reason for caution. The material node deficits cannot be explained by simply saying the identical search was delayed by 0.2–0.3 seconds. In the first candidate crude-oil nodes were 115 and 109; the final values 124 and 247 still do not reproduce baseline progress. Neither the borderline label nor unchanged incumbents establish a cause. The packing gain is likewise not credited as a feature-specific clear gain.

## What source inspection establishes

I rechecked the final guard, the previously accepted copy/depth delta and the fresh matching-SHA local source census in `decision-investigation/source-census.json`. All source/binary/input SHA256 values and before/after observations agree with the retained files. The local probe brackets the actual callback before ordinary remaining presolve and interrupts afterward. It is a source/first-call census, not server tracing or a timing experiment. Original/current counts are 2079/2079 variables and 4827/4827 rows for crude-oil2; 1280/1280 and 2786/2786 for crude-oil3; 195/195 and 249/249 for packing; 76/76 and 38/38 for wastepaper. Each first Boolean callback makes zero mathematical changes and returns before source extraction.

The two crude-oil models and packing have immutable original variable counts greater than 121 in the supported static-source solve. Every admitted main callback requires both current count at most 121 and equality of current and original counts. Thus they cannot reach extraction even if ordinary presolve later shrinks transformed rows or columns; this is stronger than merely being outside the metadata cohort. For wastepaper, the first callback's multiple-row refusal is established, and the normal one-call limit prevents reconsideration in that same presolver lifecycle. Its recovery is not extrapolated to other restart or reinitialized states.

For every plugin copied by SCIP's callback, the private copied marker remains true despite enabled-parameter copying. Independently installed plugins followed by public problem copying carry positive sub-SCIP depth. Both routes return before optional source/DP/publication work. The independent three-route regression and native copy implementation establish this contract. Under these supported routes there is no hidden Boolean polynomial optimization in a copied heuristic subproblem that could explain the final losses.

These findings exclude direct Boolean mathematical optimization or model mutation as the source of the investigated crude-oil changes in the supported scope. They do not prove zero overhead. Registration, plugin/copy-data allocation, presolver dispatch, cheap guard calls, clock accounting, compiled program layout and ordinary solver timing can differ. Ordinary SCIP sub-NLP code explicitly passes remaining global solve time to its subproblem (`heur_subnlp.c`, around lines 797–806), so timing can affect work inside a node; that code fact is not proof that this mechanism caused these records. The artifact has no progress traces, LP/NLP histories, subsolver time allocation or feature activation log. Host and budget effects cannot be separated from integration costs. The exact cause and magnitude of any feature-attributable residual overhead remain unknown.

## Two defensible decisions

**Strict OFF.** The protocol says an unexplained loss blocks ON. If “explained” means the investigation must identify why these two candidates perform less proof work, that condition is not established. OFF behind the switch is then the conservative, protocol-consistent outcome despite the strong numerical benefit. The report should retain the gains and the negative result of the causal investigation, rather than assert that the guard alone explains the elapsed behavior.

**Explicit ON risk judgment.** A different defensible reading is that the loss investigation must characterize the observed failure and bound its mechanism and risk sufficiently for a decision, rather than prove a unique timing cause. Here every loss is named, occurs at a baseline proof boundary already beyond 59.7 seconds, preserves the recorded incumbent, has a valid remaining bound, and is structurally outside all optional mathematical work in the final main/copy scope. No aggregate off-target slowdown or severe slowdown is measured. The repeated fifteen clear subsecond proofs and roughly 4.76% full shifted-time improvement materially outweigh the two unresolved near-cutoff proof losses for a user prioritizing more solved instances in less time. Under that reading I support ON, with the two losses and residual integration/timing uncertainty explicitly accepted in the chapter. This is a judgment about measured benefit and bounded risk, not proof of harmlessness or a claim that no loss remains unexplained causally.

Root should say which reading and tradeoff it adopts. The report must not say “all losses were random noise,” “main-only fixed the crude-oil losses,” “no feature code executes,” “zero overhead,” or “identical search.” Further identical server repetitions are not demanded by this assessment: they would add measurements without recovering the missing traces or isolating the mechanism. A specific new code or correctness issue would warrant new investigation; none is established here.

No source edits, solver test reruns, new server requests, publication, readiness changes or merges were performed for this decision assessment. Root retains the final outcome and report wording.

## Final author-audit review and binding

I read the final `decision-investigation.md`, the independently written `decision-review-classification.md`, the classification script/results and the matching-SHA source census. The final author note accurately distinguishes a strict causal-loss OFF outcome from an explicit favorable risk judgment; it does not clear that strict gate or make root's decision. Its original-count/copy proofs, retained raw loss descriptions, wastepaper nonattribution and artifact limits are sound. The independent classification receipt reproduces all 3218 records, checks the run's checker AST, and confirms the five wrong/seven error semantic tuples and hard-kill classes remain inherited. It supplies no missing search traces or timing cause. No substantive disagreement remains with those bounded findings.

The repeated-flip context for initial native Boolean, grid counts, Q03 and final Boolean is retained separately at `campaign/native-repeated-flips-context.md` and `.json`. Different feature heads sharing one old baseline are not independent noise estimates and do not establish one common cause.

Final hashes of the reviewed author investigation, classification receipt, audits and context are in `decision-review-independent-binding.json`. My recommendation remains explicit: numerical benefit strongly supports ON as a consciously accepted risk tradeoff; strict OFF is the conservative result if identifying the loss cause is required to pass the loss gate. Root must state which decision it adopts and why. No exact-cause certification or readiness action is implied.
