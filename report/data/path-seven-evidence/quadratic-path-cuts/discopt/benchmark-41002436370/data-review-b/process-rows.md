**Process terminations and uncapped runtime**

All seven hard-kill records have rc=-9 and killed=true. Their classifier result is limit. Most have no status or worker timing; all have no incumbent/bound. The BASE acopf worker did write time_limit and timing before the process group was killed, so a worker status is not proof that the process exited cleanly. Only these recorded fields are evidence; cause of hangs/resource pressure is unresolved.

| Instance | Base status / wall / killed | Cand status / wall / killed |
|---|---|---|
| acopf_caseactivsg70k_qcqp | time_limit / 120.2649108 / True | — / 120.3022332 / True |
| autocorr_bern30-30 | — / 120.0281609 / True | time_limit / 63.8632276 / False |
| parabol_p | time_limit / 116.5732208 / False | — / 120.0552227 / True |
| watercontamination0202 | — / 126.032741 / True | — / 124.4997342 / True |
| watercontamination0303 | — / 124.7088843 / True | time_limit / 66.92906409 / False |

The 120-second watchdog can return later because scheduling, SIGKILL delivery and process-group reap add delay. This is an explanation of what the harness measures, not an attribution of the observed delay.

Finished runs retain their full time in protocol SGM, including BASE camcns (63.6985103961 s) and squfl020-150 (67.3097286660 s), and CAND camcns (65.7148383150 s). Candidate squfl020-150 is unfinished and is charged 60 s despite 64.4610870010 actual seconds. Every arm over 60 s is retained in process.json, with all fields and raw precision.
