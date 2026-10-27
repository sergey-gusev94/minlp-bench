# Source and copy-scope audit for main-only repeat 40551787665

This read-only audit binds candidate `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee` in `/home/sgusev/worktrees/minlp-scip-grid-counts` to retained run `40551787665`, whose sole candidate option is `presolving/gridcounts/enabled=TRUE`. The worktree was clean. The final recommendation remains pending the separate baseline-only diagnostic `40555497107` and root judgment. Initial measurement `40526309748`, of `fd6257cc8352f7ed0f103590f9a24d74f1de5227`, remains **USED** evidence; the final scope policy does not erase it. This note performs no raw-result reclassification, solver run, test, build, benchmark, remote action, feature edit or shared-report edit. Only this evidence note and its binding receipt are written.

## Main models cannot enter recognition under ordinary static presolve

The final callback initializes `SCIP_DIDNOTRUN`, reads the enabled switch, then checks the private copy marker and public sub-SCIP depth [presol_gridcounts.c:580](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:580). Its remaining initial gate requires round zero, original minimization, native ownership conditions, 5–512 original variables, 3–129 original constraints, and equality of current and original counts [line 585](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:585). The constants are `MAXVARS=512` and `MAXROWS=128`; the constraint gate is `MAXROWS+1` [line 33](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:33).

| Pinned main input | Original sense | Original variables | Original constraints | Sufficient refusal |
| --- | --- | ---: | ---: | --- |
| `crudeoil_lee2_09` | MAX | 2079 | 4827 | MAX sense; each original-size cap also fails independently |
| `crudeoil_lee3_05` | MAX | 1280 | 2786 | MAX sense; each original-size cap also fails independently |
| `p_ball_30b_5p_3d_m` | MIN | 195 | 249 | 249 original constraints exceed 129 |

The OR expression short-circuits: this table gives independent sufficient reasons, not a claim that every listed getter executes at each invocation. Any refusal returns before the grid initialization at line 594, dynamic pair-buffer allocation at line 597, `recognize`/`construct` at line 598, original/live point checks at lines 624–626, and variable fixings at line 637. Thus those mathematical and publication operations are excluded at these three main callbacks, without needing an assumption about the size of the eventual reduced model.

The counts are permanently outside this feature's contract **for the pinned static main models during ordinary transformed presolve and its restarts**:

- `SCIPgetNOrigVars` returns `scip->origprob->nvars` [scip_prob.c:2838](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:2838); `SCIPgetNOrigConss` returns `scip->origprob->nconss` [line 3712](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:3712). These getters do not select the reduced inventory according to the current presolve stage.
- Transformation passes `origprob` as source and `&transprob` as target [scip_solve.c:287](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_solve.c:287). `SCIPprobTransform` creates a separate target, then copies the original variables and constraints into it [prob.c:583](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/prob.c:583), [line 597](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/prob.c:597), [line 620](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/prob.c:620).
- Ordinary presolve variable deletion rejects original variables and operates on `transprob` [scip_prob.c:2068](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:2068); original-variable deletion belongs to the `PROBLEM` branch [line 2055](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:2055). Constraint deletion similarly selects `origprob` only in `PROBLEM`, and `transprob` in presolve/solve [line 3429](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:3429). The ordinary presolve deletion flush explicitly receives `transprob` [scip_solve.c:517](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_solve.c:517), [line 816](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_solve.c:816).
- `SCIPgetObjsense` reads `origprob->objsense` [scip_prob.c:1400](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:1400); `SCIPsetObjsense` is restricted to the `PROBLEM` stage [line 1417](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_prob.c:1417). Normal transformed objective normalization therefore does not turn the main MAX guards into MIN guards.
- An ordinary restart calls `freeSolve(scip, TRUE)`, returns to `TRANSFORMED`, and calls presolve again [scip_solve.c:2697](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_solve.c:2697). Another round zero can occur; original ownership and the size exclusions remain. The feature's `nrounds!=0` guard separately blocks every nonzero round within a presolve pass.

This is a lifecycle argument for an unchanged main input, not a claim that the original model can never be changed by an application. Deliberate problem-stage model edits, new problems, externally reconstructed models and custom callbacks are outside that static premise.

## Three supported copy routes are refused before recognition

The final constructor sets private `data->copied=FALSE` [presol_gridcounts.c:654](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:654). Its registered copy callback includes the target plugin and sets that target's private marker to TRUE [line 553](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:553). The execution guard tests `data->copied || SCIPgetSubscipDepth(scip)>0` before source eligibility, allocation or recognition [line 583](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:583). Copying the public enabled parameter cannot clear the private marker.

Generic presolver copying invokes the source plugin's copy callback [set.c:1039](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/set.c:1039), [presol.c:84](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol.c:84). Generic full copying includes plugins and then copies settings [scip_copy.c:2687](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_copy.c:2687), [line 2725](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_copy.c:2725). Independently, public problem copying sets target depth to source depth plus one [line 458](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_copy.c:458), and `SCIPgetSubscipDepth` reads that stored value [line 2589](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/scip_copy.c:2589).

| Supported route | Guard that excludes recognition |
| --- | --- |
| Ordinary full/original copying with copied presolver plugins | Private marker, and positive depth for the copied problem |
| Presolver-plugin and parameter copying followed by a fresh depth-zero problem | Private marker, even when `enabled=TRUE` is inherited |
| Independently installed target plugins followed by public problem copying | Positive public depth, even though the plugin marker starts FALSE |

The committed regression documents all three routes on otherwise eligible 11-variable, 6-row models with exact count optimum 3 [tests/src/presol/gridcounts.c:379](/home/sgusev/worktrees/minlp-scip-grid-counts/tests/src/presol/gridcounts.c:379). It checks inherited TRUE, mathematical eligibility, zero grid fixings/no incumbent in each copy, and a preserved main control that fixes 11 variables and solves at zero nodes [line 439](/home/sgusev/worktrees/minlp-scip-grid-counts/tests/src/presol/gridcounts.c:439). This audit inspects that source and the existing approved evidence; it reruns no regression.

These exclusions precede any decision about a child's mathematical shape or objective sense. In particular, transformed MIN copies of the original MAX crude-oil parents are excluded by marker/depth, so the known MAX-to-MIN copy distinction in the initial `fd6257` investigation no longer creates an admitted route among these supported contexts. The earlier initial-run source caveat remains correct for that earlier SHA.

The policy is not a universal provenance detector. An application can manually reconstruct data in a fresh depth-zero SCIP with independently installed plugins; that is a main instance under this policy. No inventory of every external integration or actual server subsolver invocation is claimed. The final run's retained aggregate artifact is not a main/subsolver callback trace.

## Residual work and attribution limits

Both original-size and copied-instance refusals retain `SCIP_DIDNOTRUN`. Although grid registers `maxrounds=1` [presol_gridcounts.c:660](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol_gridcounts.c:660), SCIP's execution gate compares that limit with `presol->ncalls` [presol.c:439](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol.c:439), and increments the counter only for a result other than `DIDNOTRUN` [line 519](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol.c:519). Therefore one permitted counted call is not proof of one callback dispatch. Callback dispatch/clock work [line 472](/home/sgusev/worktrees/minlp-scip-grid-counts/src/scip/presol.c:472), enabled/eligibility branches, plugin registration, copy-marker handling, automatic stack storage, and compiler/layout effects are not quantified here. A zero displayed counted-call total would not establish zero entries.

The source excludes optional grid recognition, count optimization, point checking and fixing for the three pinned main inputs and the supported copy routes. It does not prove zero whole-solve overhead, identical search, random noise, a causal mechanism for any node/time change, or a recommendation to enable the feature. Raw classifications and diagnostic `40555497107` are owned by the coordinator and remain outside this source audit.

## Evidence bindings

The pinned NL headers state the dimensions above; their objective records are `O0 1`, `O0 1` and `O0 0`, consistent with retained MINLPLib metadata MAX, MAX and MIN. SHA-256:

| Input | SHA-256 |
| --- | --- |
| `crudeoil_lee2_09.nl` | `24bac9f8e9b905977113d1e883f2a62fa3ca8d83cd7c8323fef9ba7f10808599` |
| `crudeoil_lee3_05.nl` | `18edc4d35a45d03efcab5ab7d44d9c9084051fabda4edb63e5f1ef747df06ed3` |
| `p_ball_30b_5p_3d_m.nl` | `3b48688364f366f3e254b38891c93562763477029db6f1417f69f584a196b06b` |

The corresponding existing first-callback census is `/home/sgusev/work/minlp-campaign/scip-boolean/decision-investigation/source-census.json`, bound to Boolean candidate `b056113e71052358c3950b30ba12d7ac83f466c3`; it observes original/current counts 2079/4827, 1280/2786 and 195/249 before that Boolean callback. It is supporting input/reader-shape evidence, not a final-grid callback trace. Read-only comparison found no differences between that SHA and final `39fdb21` in `reader_nl.cpp`, `scip_prob.c`, `prob.c`, `scip_solve.c`, `scip_copy.c` or `presol.c`. An independent delegated source-only audit also checked the original/transformed lifecycle and restart distinction.

`decision-repeat-source-receipt.json` binds this note, exact source/test files, the three NL inputs, metadata, supporting census and retained repeat `run.json`. It records scope rather than benchmark or publication approval. The companion coordinator investigation owns raw-result facts; the initial measurement stays USED and no default-on conclusion is supplied here.
