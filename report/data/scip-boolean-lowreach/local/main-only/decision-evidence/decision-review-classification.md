# Boolean repeat: independent classification audit

The repeat retains two crude-oil losses and the borderline `p_ball_30b_5p_3d_m` gain. `wastepaper4`, lost in the initial run, now finishes in both arms. All four keep the same reported incumbent across the reused baseline and both candidate runs. The repeat has the same five inherited `wrong` and seven inherited `error` cases, with no new case in either set.

This is a read-only audit of retained artifacts. No solver was run and no solver source or shared report was edited. The separate [decision-review-classification.json](/home/sgusev/work/minlp-campaign/scip-boolean/main-only/decision-review-classification.json) contains the raw anchors, reference calculations and input hashes. A second independent agent checked the twelve inherited gate cases.

## Run binding and complete classification check

Run `40540761157` measures candidate `96437b4f9dcb5e05418536c51bac909112791655` against baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, with `presolving/booleanlowreach/enabled=TRUE`, the full 1609-instance set, a 60-second limit and 48 workers. Baseline results are reused from `40077599340` (measured 2026-10-24), rather than measured side by side with this candidate. The initial run `40526279754` used candidate `b056113e71052358c3950b30ba12d7ac83f466c3`. Both candidate runs started on 2026-10-27. See [run.json](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/run.json).

All 3218 repeat records were reclassified with the run harness `e8843128c3c362e74ff9658ec190a2cfb4e2a9da`; its checker functions match the current local functions. The pinned reference CSV hash matches `data/minlplib.sha256`. Every class matches the CSV and the summary counts, gains, losses and wrong-case list. All 1609 reused base raw objects exactly equal those in the initial artifact. The four shared-report artifact copies also exactly match the download.

| Class | Baseline | Initial candidate | Repeat candidate |
| --- | ---: | ---: | ---: |
| solved | 796 | 809 | 810 |
| limit | 801 | 788 | 787 |
| wrong | 5 | 5 | 5 |
| error | 7 | 7 | 7 |
| unverified | 0 | 0 | 0 |

The repeat has 16 gains and two losses; the initial run had 16 gains and three losses. The same 15 `autocorr_bern` gains remain; the extra gain is p_ball. This audit does not make the final protocol/default decision.

## Four retained comparisons

| Instance | Baseline: status; wall / solver seconds; nodes | Initial candidate | Repeat candidate |
| --- | --- | --- | --- |
| `crudeoil_lee2_09` | optimal; 59.874130244 / 59.79; 204 | time_limit; 60.071510976 / 60.00; 115 | time_limit; 60.075917051 / 60.00; 124 |
| `crudeoil_lee3_05` | optimal; 59.774874570 / 59.69; 413 | time_limit; 60.080295639 / 60.00; 109 | time_limit; 60.067619526 / 60.00; 247 |
| `p_ball_30b_5p_3d_m` | time_limit; 60.043149296 / 60.00; 11124 | optimal; 59.912982551 / 59.85; 11498 | optimal; 59.760663352 / 59.70; 11498 |
| `wastepaper4` | optimal; 57.965415062 / 57.92; 18671 | time_limit; 60.029865256 / 60.00; 18660 | optimal; 58.312307408 / 58.27; 18671 |

The two losses and p_ball gain meet the protocol's borderline rule: a finished arm exceeds 55 seconds. The two losses have repeat-minus-baseline wall differences of 0.201787 and 0.292745 seconds, but node differences of −80 (−39.22%) and −166 (−40.19%). These are substantial search-work differences; the records do not support describing them as identical searches shifted by a fraction of a second. P_ball closes the bound in 59.760663 seconds and 11498 nodes, versus the baseline limit at 11124 nodes. Wastepaper now finishes in 58.312307 seconds with the baseline's same 18671 nodes; its initial candidate stopped at 18660 nodes. None is a >2× slowdown costing >5 seconds.

| Instance | Sense; same incumbent | Baseline bound | Initial candidate bound | Repeat bound; relative final gap |
| --- | ---: | ---: | ---: | ---: |
| `crudeoil_lee2_09` | max; 101.174566259022 | 101.174566259022 | 102.800238963156 | 102.800238963156; 0.0158139000505 |
| `crudeoil_lee3_05` | max; 85.4489133394566 | 85.4489133394566 | 86.3133863636369 | 85.903516335253; 0.00529201847829 |
| `p_ball_30b_5p_3d_m` | min; 8.218287544216 | 0.0 | 8.218287544216 | 8.218287544216; 0 |
| `wastepaper4` | min; 0.00347914838997159 | 0.00347914838997159 | 0.000239792779951497 | 0.00347914838997159; 0 |

The crude-oil bounds are upper bounds for maximization. The crudeoil2 bound is unchanged between candidate runs; crudeoil3's upper bound improves from 86.3133863636369 to 85.903516335253, while remaining open. Wastepaper's repeat lower bound closes at its incumbent; p_ball again closes at the same incumbent. These recorded status changes concern reported proof completion, not a better reported feasible value.

The checker uses `tol(v)=1e-6+1e-4*max(1,abs(v))` and converts maximization to minimization orientation. All selected numeric checks pass. In particular:

| Instance | Reference primal / dual | Relevant incumbent-reference difference | Tolerance |
| --- | ---: | ---: | ---: |
| `crudeoil_lee2_09` | 101.1745663 / 101.1745663 | incumbent − dual = -4.09779943311e-08 | 0.01011845663 |
| `crudeoil_lee3_05` | 85.44891308 / 85.44891312 | incumbent − dual = +2.19456595119e-07 | 0.008545891312 |
| `p_ball_30b_5p_3d_m` | 8.218290367 / 8.218290367 | incumbent − dual = -2.82278399943e-06 | 0.0008228290367 |
| `wastepaper4` | 0.003479162687 / 0.00347913949 | incumbent − dual = +8.89997159e-09 | 0.000101 |

Crudeoil3's slight maximization crossing above its reference dual and p_ball's slight minimization crossing below its reference dual are both far within the fixed tolerance. Wastepaper's incumbent lies between its reference dual and primal. Every selected raw record has `rc=0` and `killed=false`. The raw data do not include returned point vectors, so this audit does not independently certify primal feasibility.

Raw anchors (base / initial candidate / repeat candidate):

- `crudeoil_lee2_09`: [raw line 228](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:228) / [raw line 1854](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:1854) / [raw line 1854](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1854).
- `crudeoil_lee3_05`: [raw line 711](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:711) / [raw line 2336](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:2336) / [raw line 2336](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2336).
- `p_ball_30b_5p_3d_m`: [raw line 200](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:200) / [raw line 1827](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:1827) / [raw line 1826](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1826).
- `wastepaper4`: [raw line 327](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:327) / [raw line 1958](/home/sgusev/work/minlp-campaign/downloads/40526279754/bench-40526279754/results.jsonl:1958) / [raw line 1957](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1957).

## Inherited wrong and error cases

For all twelve cases, `(status, objective, bound, nodes, rc, killed)` is identical in both arms of both candidate-run artifacts. Both baseline self-comparison CSV arms also agree on every retained class/status/value/node field. Wall times, CPU assignments and some printed solver times vary; they are not claimed identical.

| Wrong case | Unchanged objective = bound | Reference trigger, excess | Applicable tolerance | Repeat raw lines base / candidate |
| --- | ---: | --- | ---: | --- |
| `emfl050_5_5` | 18.9135980590373 | bound above known primal / claimed optimum worse, 0.0019451690373 | 0.001892165289 | [raw line 755](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:755) / [raw line 2361](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2361) |
| `ex7_3_5` | 1.20593672543405 | incumbent below reference dual, 0.00071632256595 | 0.0001216653048 | [raw line 687](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:687) / [raw line 2274](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2274) |
| `hybriddynamic_fixedcc` | 1.47352686807125 | incumbent below reference dual, 0.00025090992875 | 0.0001483777778 | [raw line 1510](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1510) / [raw line 3095](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:3095) |
| `hybriddynamic_varcc` | 1.53587537971815 | incumbent below reference dual, 0.00053978128185 | 0.0001546415161 | [raw line 1270](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1270) / [raw line 2859](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2859) |
| `sepasequ_convent` | 481.120332550933 | incumbent below reference dual, 1.37946264907 | 0.04825097952 | [raw line 1273](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1273) / [raw line 2879](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2879) |

All five are minimization problems, remain `optimal` with `rc=0`, and violate the same fixed reference gates. Existing baseline reference/tolerance adjudication remains applicable; this audit reproduces the numeric gates and does not re-prove that adjudication.

| Error case | Unchanged failure | Return code | Repeat raw lines base / candidate |
| --- | --- | ---: | --- |
| `ann_compressor_tanh` | unsupported: tanh | 0 | [raw line 470](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:470) / [raw line 2055](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2055) |
| `ann_cumene_tanh` | unsupported: tanh | 0 | [raw line 87](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:87) / [raw line 1678](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1678) |
| `ann_fermentation_tanh` | unsupported: tanh | 0 | [raw line 1170](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1170) / [raw line 2754](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2754) |
| `ann_peaks_tanh` | unsupported: tanh | 0 | [raw line 1229](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1229) / [raw line 2815](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2815) |
| `batchs201210m` | SCIP Error (-6): error in LP solver; node 688, LP 2021 | 255 | [raw line 425](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:425) / [raw line 2012](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2012) |
| `fuzzy` | unsupported: vararg expression | 0 | [raw line 1491](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1491) / [raw line 3076](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:3076) |
| `wastewater12m2` | SCIP Error (-6): error in LP solver; node 1616, LP 8016 | 255 | [raw line 1295](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:1295) / [raw line 2890](/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl:2890) |

All seven errors retain absent terminal status and are not killed. The four tanh cases and fuzzy have absent objective/bound/nodes; both LP-error cases retain the same partial objective and bound. Each failure signature and LP failure location occurs in all four corresponding raw records.

## Evidence limits and hashes

The selected raw records provide no feature activation, LP-iteration total, branching trace or copied-subproblem history. They cannot isolate a mechanism for the crude-oil losses, quantify overhead or establish timing noise. The two candidate measurements also use different source scopes, so their differences do not isolate the main-only guard's effect. This audit preserves the observations and leaves causal attribution to separate source/run evidence.

- Repeat raw JSONL: `4ef79246a5ae05e33f586b5e92b156270d85dfceb1369826e2a95df2da6e31b5`.
- Initial raw JSONL: `19c19db7629f4bfc312fb5ff2502cd919e57a6e712cbb5063df0e45d9cb58cf7`.
- Pinned reference CSV: `0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283`.
- Complete input hashes and per-record calculations: [decision-review-classification.json](/home/sgusev/work/minlp-campaign/scip-boolean/main-only/decision-review-classification.json).
