Certified binary aliases simplify a scalar binary quadratic objective before ordinary solving. The current comparison gains a clear Ising completion, while the full set loses two net completions and becomes slower. **Recommendation: OFF, with no override of the protocol default.** Keep the switch OFF and this PR open and unmerged under the user's instruction.

| Item | Exact value |
| --- | --- |
| Baseline | `8740242d1688072bd9b444cc106a5b2370ccad86` |
| Measured candidate | `707e35972e940c53ed439eb907aa02fabc95d846` |
| Branch | `feat/binary-aliases` |
| Switch | `DISCOPT_BINARY_ALIASES=1`; default OFF |
| Current comparison | [40966498449](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40966498449) |
| Primary / prospective exposure | All 1609 / all 147 predeclared names below |

### Method and correctness contract

For an affine binary equality `a_s*x_s + sum_{i!=s}(a_i*x_i)=b`, endpoint recognition sets `L=sum_{i!=s}(min(0,a_i))` and `U=sum_{i!=s}(max(0,a_i))`, and requires `L<U` and `{b,b-a_s}={L,U}` exactly. Its aliases hold at every feasible point, including with other supported source rows. The separate strict route requires a row-free full binary cube. For spins `s_i=2*x_i-1`, each unordered quadratic pair appears once and `H_i=2*a_i+sum_j(q_ij)`. The strict tests `abs(H_i)>sum_j(abs(q_ij))` and `abs(q_ij)>abs(H_i)+sum_{k!=i,j}(abs(q_ik))` prove, respectively, `s_i=-sign(H_i)` and `s_i=-sign(q_ij)*s_j`. Nonzero fields are included. A violating assignment admits a strictly improving feasible spin flip. Exact field and edge transfers preserve every original optimizer through the full chain. Ties give no certificate; maximization is oriented only for proof.

The owning helper validates every raw objective/row child before cancellation, uses exact rational arithmetic and a bounded positive common integer scale, installs a relation basis implying every quotient substitution, and applies binary idempotence. A cold private clone retains original coordinates, names, bounds and rows. Its original-sense objective is replaced by the exact quotient, and stale NL/source handles are cleared. Every emitted coefficient must be exactly representable as one finite binary64 literal; otherwise the plan refuses. This reduces objective dependence without physical variable elimination or a new postsolve map.

The outermost guard sees the complete ordinary result after route/fallback merges. Every transformed incumbent requires complete original exact-bit coordinates, declared fixings, every original row and installed relation, matching exact original/quotient/reported objectives, and agreement with the actual original public evaluator. Incompatible statuses and bound directions reject the whole transformed result. Ordinary native solving supplies any bound and gap claim; the feature adds no scalar certificate. At most one original-model fallback uses known remaining wall and nodes. If preparation has exhausted the remaining whole-solve wall before any transformed attempt, the captured ordinary original entry runs once with literal `time_limit=0` and `incumbent_time_extension=0`, preserving its own early validation and zero-budget termination without a fresh positive allowance. A refusal of only the smaller preparation allowance still leaves the ordinary original solve its remaining whole-solve budget. Reentry is context-local. Ordinary delegation preserves the caller's positional/keyword form and omitted defaults. Original-model results retain their existing owner-correct fingerprint; accepted private results rebind it to the original model. Private dual/KKT/witness data are withheld.

Preparation, including lazy import and copying, uses a cooperative `min(3 seconds,0.05*time_limit)` allowance, 2048 coordinates, 80,000 terms per stored polynomial, 300,000 source frames, two million counted preparation operations and 512-bit exact intermediates. Copying can overshoot a check; all elapsed time is charged. Exact original-point evaluation separately refuses intermediate growth beyond 512 bits. There is no heuristic search or repair in this feature.

### Current result and decision

The protocol calculator uses `instances.csv`, a 1-second shift and the 60-second penalty for unfinished cases. Finished counts include the protocol's solved and unverified classes.

| View | Finished BASE → candidate | All-instance shifted-mean ratio | Common-finished ratio |
| --- | --- | --- | --- |
| Full 1609 | 609 → 607 | 1.0251017076290614 | 1.087149957034618 (606 common) |
| Predeclared 147 | 76 → 77 | 1.0086049905233478 | 1.054796735866038 (76 common) |

`ising2_5-300_5555` is the clear gain: BASE is limited; candidate finishes in 9.5780868 seconds and 3 nodes, reporting objective 8579363 and upper bound 8579791. This is a native/reference-tolerance finish, not an exact optimizer certificate. Local exact-source qualification establishes its 263 aliases and 34,876 → 655 objective terms. The separate 13-plan source-admission census is not used as the performance subset. `toroidal2g20_5555` keeps its completion, with observed wall 46.5260 → 36.4675 seconds.

All three lost completions are outside exposure and keep the BASE incumbent:

| Instance | BASE wall / nodes | Candidate wall / nodes | Current adverse result |
| --- | --- | --- | --- |
| `cvxnonsep_psig20` | 59.6928424 / 4795 | 60.4488184 / 4153 | Feasible, no finite bound; borderline BASE finish |
| `squfl020-150` | 67.3097287 / 13 | 70.3680399 / 13 | Feasible, weaker bound 556.6237360411287; borderline BASE finish |
| `tspn08` | 53.7894993 / 115 | 60.4025026 / 113 | **Clear proof loss**, feasible with weaker bound 289.8591964023055 |

Both proper later empty-option baseline controls finish all three with their BASE scalar/node tuples. They do not explain away these losses or estimate the feature's marginal cost. The common BASE is one cached observation; neither control nor this comparison refreshes the historical noise reference.

All 21 uncapped wall increases above five seconds are retained, all outside 147. No pair meets both strict severe thresholds; that does not remove the actual costs. Among paired limits, 188 instances are adverse: 36 worse incumbents and 162 weaker bounds, with ten overlaps. There are 19 adverse cases inside 147 and 169 outside. The 41 favorable paired cases remain separate; all three full-set gap means worsen. Incumbents disappear ten times, finite bounds disappear eight times and appear once. Availability and directional quality counts have their own roles.

There are no new WRONG or error classifications in either arm. Kills increase 4 → 5. The extra current `parabol_p` kill reaches the 120-second watchdog at 120.0582150 seconds with return code -9, no completed worker JSON result merged and null status/scalars/nodes. The tail is a large-domain advisory, with no observed NaN, traceback, incumbent or certificate claim. Its internal termination phase and cause remain unknown. BASE and both proper controls exit normally; BASE's already-limited status does not waive the additional process risk.

The current initial mechanical screen remains **UNRESOLVED** and is preserved separately from the current individual process disposition and final raw/ROOT saved-DATA consistency reviews. All seven retained current tails and the NULL-worker watchdog frame have their own review. The final reviews establish consistency and provenance; they do not relabel the initial screen, identify the kill cause, establish the result-file state or termination phase, replay final points, or prove global solver correctness. No predecessor populated-JSON or teardown disposition transfers to this current frame.

A bounded current-source investigation found no concrete remaining feature defect or evidence-supported substantial revision. Existing original-source header evidence gives 20 coordinates and a discrete-count upper bound of 10 for `cvxnonsep_psig20`, and 44/28 for `tspn08`; both therefore contain continuous coordinates. `squfl020-150` has 3020 coordinates, exceeding the 2048 cap. If presented unchanged, none can pass this method's admission guards. This is static source qualification, not a server runtime-admission observation, a zero-overhead claim or an explanation of any loss. Import, binding, checks, nested dispatch and elapsed-time deduction remain possible effects. The archived worker records omit alias counters, routes and phase timings. Source traces found no remaining tuning/backend/thread/context mutation or metadata-driven allocation of extra solving; a narrow resource-label effect after incumbent withdrawal is retained. Local setup probes do not explain the server's seconds of cost. **The causes of the losses, global slowdown and extra timeout remain unclear.** No further source revision or experiment is justified by this diagnosis.

The OFF judgment follows the protocol default: full net finishes are negative, full timing exceeds the 1.01 guard, cohort timing does not meet the speed threshold, and the clear loss remains unexplained. The genuine Ising benefit supports retaining the correct mathematical option behind its disabled switch. It does not establish a full-library speedup or remove quality/process risks. No merge or default change is performed.

### Qualification and execution

All **99 focused tests pass**, including independent truth tables, exact arithmetic/refusal/publication boundaries, original ownership and budgets, actual determinism/HiGHS scopes on admission/refusal, original argument form and omitted defaults, and zero/zero/one fingerprint recomputation contracts. Formatting and diff checks pass. Two independent whole-current-source reviews, including GPT `gpt-6.1-sol`, approve this exact source and all production/test changes with no open findings.

A renewed OFF check runs 20 fresh processes: five cases, two repetitions per source, frozen baseline and this head. With `DISCOPT_BINARY_ALIASES=0 DISCOPT_DETERMINISTIC=1 DISCOPT_MILP_CONCURRENT_CROSS=0`, one thread, `time_limit=120` and `max_nodes=10`, semantic results and all non-timing statistics agree exactly, including official nvs04/nvs06. No budget binds and the optional module is never imported. Exact-option native Ising and Sonet checks at this head activate and pass the original-point guard without fallback; explicit `deterministic=True` is tested with environment default zero. Local checks supply no timing claim. Both sources use the unchanged native extension built from baseline 874.

The recorded current-head qualification commands below are line-wrapped; their working directory was `/home/sgusev/worktrees/minlp-discopt-binary-aliases`.

```sh
PYTHONPATH=python \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
-m pytest -q python/tests/test_binary_aliases.py
```

Outcome: **99 passed** (`postrun-diagnosis/tests-fingerprint-ownership-v1.log`); formatting and diff checks also pass.

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/external-off-check.py \
> /home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/external-off.log 2>&1
```

Outcome: the current script launches **20 fresh processes**, supplies each baseline/branch `PYTHONPATH` and OFF/determinism/thread settings, checks repetition before cross-source equivalence, and records `pass=true`. All five cases match; no time/node budget binds and the helper is never imported. Its current `external-off-receipt.json` retains each concrete worker command and result.

```sh
DISCOPT_BINARY_ALIASES=1 DISCOPT_MILP_CONCURRENT_CROSS=0 \
DISCOPT_DETERMINISTIC=0 PYTHONHASHSEED=0 OMP_NUM_THREADS=1 \
OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 JAX_ENABLE_X64=1 JAX_PLATFORMS=cpu \
PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-binary-aliases/python \
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python \
/home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/local-activation-final.py \
> /home/sgusev/work/minlp-campaign/no-port-followup-20261029/discopt-aliases/revision-707e3597/activation-final.log 2>&1
```

Outcome: at exact source 707, Ising strict and Sonet endpoint each activate and pass the original-point guard without rejection/fallback, preserving the original source. The script uses `time_limit=60`, `max_nodes=1`, `deterministic=True` and `threads=1`; both return feasible one-node points, not completed performance proofs. `activation-final.json` binds the exact head, options, native extension and results.

The current full comparison uses harness `255831890a6a446257916e8f9e2df039976a9456`, 60 seconds, 24 workers, automatic placement (`cpus=null`), 16000 MB, empty BASE options, sole candidate option `DISCOPT_BINARY_ALIASES=1` and no `fresh_base`. Matching cached BASE originates from 40616068911. Historical source-specific noise 40441271447 retains its recorded 48-worker profile and role. The proper 24-worker controls are 40644002760 and 40771856920; recovery transport 40655812264 adds no independent sample. Source/profile/BASE identity, complete raw DATA, metrics, reference classifications and individual process risks were independently checked.

### Prospective declaration and retained provenance

The exposure rule was published before outcomes: `1 <= raw-header n_variables <= 2048` and `nbv+niv+nlvbi+nlvci+nlvoi >= n_variables`, interpreted by the pinned parser. Every later refusal/no-change case remains in the 147; all 1609 stay primary. The exact 147-name SHA256 is `68a0c9ca7df7b98babd65c6340b6b34c6ee42bccca8553f60f755ec773b39dbc`; full-set SHA256 is `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`. The 13 exact-plan census is source-only, clock-independent and separately bound. Both Chimera targets remain in exposure and refuse nonrepresentable quotient coefficients. Splitting literals would be coalesced by existing ordinary coefficient consumers; an incumbent check cannot certify a bound for a rounded objective. This is a current consumer limitation, not an impossibility claim.

<details>
<summary>All 147 predeclared exposure names</summary>

```text
ball_mk2_10
ball_mk2_30
ball_mk3_10
ball_mk3_20
ball_mk3_30
ball_mk4_05
ball_mk4_10
ball_mk4_15
cardqp_iqp
celar6-sub0
chimera_k64ising-01
chimera_k64ising-02
chimera_k64maxcut-01
chimera_k64maxcut-02
chimera_lga-01
chimera_lga-02
chimera_mgw-c16-2031-01
chimera_mgw-c16-2031-02
chimera_mgw-c8-439-onc8-001
chimera_mgw-c8-439-onc8-002
chimera_mgw-c8-507-onc8-01
chimera_mgw-c8-507-onc8-02
chimera_mis-01
chimera_mis-02
chimera_rfr-01
chimera_rfr-02
chimera_selby-c16-01
chimera_selby-c16-02
chimera_selby-c8-onc8-01
chimera_selby-c8-onc8-02
color_lab2_4x0
color_lab3_3x0
color_lab3_4x0
color_lab6b_4x20
crossdock_15x7
crossdock_15x8
ex1263a
ex1264a
ex1265a
ex1266a
gear
graphpart_2g-0044-1601
graphpart_2g-0055-0062
graphpart_2g-0066-0066
graphpart_2g-0077-0077
graphpart_2g-0088-0088
graphpart_2g-0099-9211
graphpart_2g-1010-0824
graphpart_2pm-0044-0044
graphpart_2pm-0055-0055
graphpart_2pm-0066-0066
graphpart_2pm-0077-0777
graphpart_2pm-0088-0888
graphpart_2pm-0099-0999
graphpart_3g-0234-0234
graphpart_3g-0244-0244
graphpart_3g-0333-0333
graphpart_3g-0334-0334
graphpart_3g-0344-0344
graphpart_3g-0444-0444
graphpart_3pm-0234-0234
graphpart_3pm-0244-0244
graphpart_3pm-0333-0333
graphpart_3pm-0334-0334
graphpart_3pm-0344-0344
graphpart_3pm-0444-0444
graphpart_clique-20
graphpart_clique-30
graphpart_clique-40
graphpart_clique-50
graphpart_clique-60
graphpart_clique-70
hmittelman
ising2_5-300_5555
maxcsp-ehi-85-297-36
maxcsp-geo50-20-d4-75-36
maxcsp-langford-3-11
nvs03
nvs04
nvs06
nvs07
nvs09
nvs10
nvs11
nvs12
nvs13
nvs15
nvs16
nvs17
nvs18
nvs19
nvs23
nvs24
pb302035
pb302055
pb302075
pb302095
pb351535
pb351555
pb351575
pb351595
prob02
prob03
qap
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
qspp_0_13_0_1_10_1
qspp_0_14_0_1_10_1
qspp_0_15_0_1_10_1
sonet17v4
sonet18v6
sonet19v5
sonet20v6
sonet21v6
sonet22v4
sonet22v5
sonet23v4
sonet23v6
sonet24v2
sonet24v5
sonet25v5
sonet25v6
sonetgr17
st_miqp1
st_miqp2
st_miqp3
st_test1
st_test2
st_test3
st_test4
st_test5
st_test6
st_test8
st_testgr1
st_testgr3
st_testph4
tln12
tln2
tln4
tln5
tln6
tln7
tloss
tltr
toroidal2g20_5555
toroidal3g7_6666
```

</details>

The predecessor [40957509506](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40957509506) measured `afc3234cb8615c9b0d3f06a936f331dda359a23e`. Its source, qualification records, declaration, raw results and adverse evidence are preserved as superseded-source provenance. A confirmed API defect converted keywords to positional arguments and could bypass explicit determinism/HiGHS option contexts; it withdrew that source's qualification. The measured worker used defaults that did not exercise the demonstrated context mismatch, so this defect is not a measured-loss explanation. Corrected707 preserves call form and removes proven redundant original fingerprint work. This decision uses the separately qualified current comparison only; predecessor benefits, repeated cached BASE and process frames do not become new independent samples or current risk waivers.
