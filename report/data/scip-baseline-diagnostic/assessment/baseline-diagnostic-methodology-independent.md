# Independent methodology judgment: SCIP baseline diagnostic 40555497107

**Recommendation:** yes, this direct baseline-only control sufficiently explains the two recurring borderline crude-oil losses at the level needed for an explicit protocol judgment to recommend the beneficial native features ON. It shows that those losses and substantial node-count changes can occur without any feature code or feature option. It does not establish their unique cause, prove zero feature overhead or estimate a feature's causal effect. Root may accept that remaining uncertainty in exchange for the separately established clear gains. This is a methodology recommendation, not a decision or source/state change.

The earlier OFF judgment was reasonable when the losses lacked a direct control. Preserve it, all earlier measurements and its stated reasons. A new recommendation should say that new baseline-only evidence resolved that evidential objection; it should not rewrite the earlier OFF history or suggest that the feature source changed to repair these losses.

## Identity and comparison checked

Run metadata binds both arms to frozen SCIP `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, empty options, `full`, 60 seconds, 48 workers and 16,000 MB. Host, platform, result recipe, shift and other recorded settings match the original self-comparison. The candidate's recorded build path is exactly the original baseline build path, including source and recipe keys. This is verification of the recorded source/build identity, not an additional independent executable-hash attestation.

The base is explicitly reused from 40077599340. Reviewer independently compared all seven `base_*` CSV columns for all 1,609 names: 11,263 field comparisons are identical. The diagnostic therefore changes no historical comparator. Its fresh candidate arm is not another copy of those old results: the recorded harness commit `e8843128c3c362e74ff9658ec190a2cfb4e2a9da` schedules `arms=["cand"]` when base reuse is selected, builds that candidate and executes its missing tasks. Only the base result records are copied. Matching source SHAs do not cause the candidate results to be reused. The cache-writing block runs only when base reuse is absent, so this diagnostic path does not refresh the stored baseline.

The root-authorized plan identifies these inspection targets prospectively and explicitly forbids a new freeze/noise reference/cache change. They are previously problematic controls, not an outcome-selected feature cohort. Recorded plan timing precedes the fresh execution. Metadata, the preserved coordinator verification and the separate raw audit agree with the actual authorized inputs. No new run, tag, cache, PR or solver action was performed for this review.

## What the control establishes

The independent metadata/CSV comparison confirms:

| Instance | Old stored baseline | Fresh identical baseline | Interpretation |
| --- | --- | --- | --- |
| `crudeoil_lee2_09` | solved, 59.87 s, 204 nodes | limit, 60.06 s, 145 nodes | Same incumbent; valid upper bound remains open. |
| `crudeoil_lee3_05` | solved, 59.77 s, 413 nodes | limit, 60.08 s, 225 nodes | Same incumbent; valid upper bound remains open. |
| `p_ball_30b_5p_3d_m` | limit, 60.04 s, 11,124 nodes | solved, 59.76 s, 11,498 nodes | Same incumbent; proof now closes. |
| `wastepaper4` | solved, 57.97 s, 18,671 nodes | solved, 58.05 s, 18,671 nodes | Stable inspected control; not every near-limit case flips. |

All three changed classes are borderline under the fixed 55-second rule. The large crude-oil node differences show that between-execution variability can include proof/search work, not merely the same trajectory shifted by a few tenths of a second. This control makes a feature unnecessary for the recurring losses to occur. It is stronger evidence than finding the same flips in several different feature candidates, because the negative control contains none of those features.

The bounded review inspected the root and independent CSV/raw audit results rather than duplicating all 3,218 raw classifications. They report unchanged five inherited wrong and seven inherited error cases, no new wrong/error/process anomaly or severe slowdown, 796→795 solved cases, CSV full SGM ratio 1.0005080896 and common-finished ratio 1.0013763385. The small aggregate shift is compatible with a material local change near the limit; neither fact cancels the other. Actual overrun times remain separate from the standard 60-second unfinished penalty.

## Proper protocol inference and decision tradeoff

The protocol requires each loss to be investigated and explained, and gives a judgment rather than an automatic statistical test. It also explicitly marks flips after 55 seconds as borderline rather than clear gains/losses. A direct frozen-source control reproducing both losses provides an adequate empirical explanation that baseline-level execution variation can produce their class and proof-work changes. It is not necessary to identify one OS, CPU, solver sub-budget or scheduling mechanism before a justified judgment can accept these borderline risks. The report should say that this explanation is adequate for the decision despite the unresolved decomposition of causes.

On the supplied and checked feature-run metadata, Boolean source `96437b4f9dcb5e05418536c51bac909112791655` has 15 clear intended gains and a raw full increase of 14 solved cases; grid source `39fdb21f20ab63fe429c2f54166c8f8c42ae90ee` has four clear intended gains and raw net +3; reflection source `881467871d671a92c080dd09b3836329cf4a0a43` has five clear intended gains and raw net +3. All retain the two crude-oil losses in their saved result tables. Given the separate correctness reviews, full-set ceiling and required investigation checks, explicit ON recommendations are supportable. The control addresses the specific unresolved-loss objection; it does not confer readiness or ON status automatically on any other feature or future revision.

The packing gain must be treated with the same caution as the losses: it now occurs without a feature and should not be credited as a clear feature-specific benefit. Keep its raw gain and both raw losses in each run's totals and tables. Do not subtract the control's net change from feature counts, replace old base rows, divide SGM ratios to manufacture an adjusted effect or redefine a prospective affected subset. The compelling positive evidence remains the intended clear completions, their exact mechanism/local checks and retained isolated measurements.

Recommended decision wording is: “A later execution of the identical frozen baseline reproduces both borderline crude-oil proof losses and substantial node changes without this feature. We therefore judge these losses consistent with baseline-level between-execution variation and accept the unresolved possible feature contribution, in exchange for the independently demonstrated clear gains. All raw losses, initial OFF judgment and control results remain recorded.” This is appropriately weaker than saying the feature caused none of the loss or has zero overhead.

## Limits that must remain explicit

This is one new execution compared with an older stored base, not a simultaneous fresh two-arm self-comparison and not an independent refreshed noise distribution. It does not replace original self-comparison 40077599340, move a tag, change a threshold or establish a statistical error bar. Source/settings equality cannot isolate hardware load, solver time-budget choices, scheduling or other execution factors. The exact source-independent contribution to any particular feature result is unmeasured. No general causal or uniform-speed claim follows.

The result cannot excuse a new wrong answer, clear feature-specific loss, unexplained severe slowdown or a source/correctness defect. Each must still be investigated on its own evidence. Branch defaults remain as measured, the user forbids merges, and root alone records any revised recommendation. No extra run or variant research is recommended to settle this narrow methodology question.

## Evidence binding

`baseline-diagnostic-methodology-independent-evidence.json` records source metadata, the fixed target rows, inspected feature source/run identities and input hashes. SHA-256: `28a93fec2cffe1991c930504aba7ead15dceb9955c580c6b4e334b7a5dbbe754`.

Principal frozen artifacts:

- Diagnostic `run.json`: `98c39b2586cd6f55c076f64b723b7a9a5318f9e77d81e16fe96f9374ac2620cb`.
- Diagnostic `instances.csv`: `cb83018b94ef938db8e39c57c613c11740f919c42ef1021236521c83e5a0c43e`.
- Original baseline `instances.csv`: `a63d24027d7714dc51f1fad0d4a5863e43bdc1caf6a5c5d69fec3135941bbffe`.
- Prospective plan: `44f38689cad97e0a46e3e812afc8a26e34f5ecbb9accf206702841352c4e2ac8`.

Signed `/root/discopt_inventory`. This bounded independent methodology review performs no automatic decision, source/readiness/report/PR edit, remote action, solver execution or new variant investigation. The separate editor/raw reviewer retains ownership of complete raw classification and final report integration.
