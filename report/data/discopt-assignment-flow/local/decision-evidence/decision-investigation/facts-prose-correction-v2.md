# Assignment-flow facts: prose correction v2

This additive note corrects one description in the frozen assignment-flow facts for run `40604050344`. The original `facts.md` (SHA-256 `e8810400142cda9f53bf5630d005dc59680a2a7e5b83b76c4fdbb4893af93113`), `evidence-index.json` (`f98db6a0ab5d6a51ed9710ae80ba38cf46e875ae8b4bf0274db4e3c12c751389`) and final root judgment (`3cb974fcfca3c739cba5b460dbb5d547e6fa266e44c9c2cebd09a734101127cb`) remain unchanged. This file does not replace or silently retarget their historical bindings.

The frozen prose incorrectly says that waterund32 loses its reported bound. The saved numerical records were already correct: its minimization lower bound weakens from **233.7149918855948 to finite 0.0**. Its objective remains 638.7348514408155. The dual gap to the reference feasible value changes from 0.6340866420815433 to one. A gap of one does not establish that a bound is missing.

The actual disappearance is gams02: its lower bound changes from **-2786.40711883657 to missing**. Both its recorded dual gaps are one; again, that statistic alone does not identify bound availability.

| Case | Sense | Reference primal / dual | Base bound | Candidate bound | Recorded dual gaps | Raw base / candidate lines |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| waterund32 | min | 638.7167531 / 330.2692926 | 233.7149918855948 | 0.0, finite | 0.6340866420815433 / 1.0 | 1334 / 2963 |
| gams02 | min | 89466860.66 / 87127954.23 | -2786.40711883657 | missing | 1.0 / 1.0 | 408 / 2023 |

Use this replacement wording for the affected passage:

> The largest dual-gap increases include waterund32, 0.634087→1 as its finite lower bound weakens from 233.7149918855948 to 0.0; netmod_kar1, 0.343417→0.440281; and kriging_peaks-red020, 0.376771→0.426780. Gams02 separately loses its reported lower bound -2786.40711883657, while its dual gap remains one.

The correction reads only these two existing saved records. It changes no numerical value, class, count, gap calculation, source policy, measurement or outcome. The 51 worse-bound count, 57 adverse-row union and root OFF judgment are unchanged. No new solve, test, probe, statistical audit, source work, server/remote action or recommendation is introduced. The companion JSON binds the frozen history and the existing CSV/raw/quality evidence.
