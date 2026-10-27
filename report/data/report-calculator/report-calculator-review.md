# Independent report-calculator review

Reviewer: `/root/benchmark_coordinator`, independent of the report calculator's author. No shared report sources were edited during review.

Reviewed file: `/home/sgusev/worktrees/minlp-campaign-report/report/tools/analyze_run.py`.

Final SHA-256: `a8adda75d8965210987d7b2de744bbaae95819ac4fa753569666f7fc992ee72d`.

The prior reviewed base was `38eaab5934344c4f81ce4a19778320dd4193322ea97025eb3900b048127a6baa`; the final version adds the affected-subset noise comparison described below.

Verdict: **PASS** for the report-only calculation and validation scope. This does not attribute solver errors or decide whether a feature should be enabled.

The shifted geometric mean uses a one-second shift, observed times for solved or unverified results, and the declared time limit for all other classes. Common-finished means include exactly instances finished by both arms. Gains, losses, borderline flips, wrong-class records, and qualifying common-finished slowdowns are retained separately for investigation. In particular, an early node-limited result is still unfinished and receives the time-limit penalty; its short observed runtime is not credited as speed.

I independently checked the CSV formulas against direct three-record product calculations, including an early node limit, a newly finished unverified result after 55 seconds, and a slowdown from 2 to 8 seconds. Finished counts, gain/loss sets, the borderline flag, slowdown detection, and both shifted means matched the independent values.

I exercised the real CLI on copied frozen-baseline data. Matching metadata succeeds. Nonempty base or candidate noise options, unequal workers, duplicate affected names, and absent affected names are rejected. Review found that the previous version still accepted noise measurements from a different host, memory limit, or build recipe. The author added equality and presence guards for `host`, `memory_mb`, and `results_recipe`, plus the required one-second shift. All mismatched and missing-metadata probes now reject. The prior-base hash was verified before these checks; the final hash was separately verified for the extension below.

The 11 CLI checks and synthetic arithmetic evidence are retained in `/home/sgusev/work/minlp-campaign/report-calculator-review/final-checks.json`; initial finding evidence is in `checks.json` beside it. Current real baseline data pass the corrected CLI.

The calculator deliberately labels a newly wrong class rather than assigning solver fault. Every wrong result and every loss still needs the chapter's manual investigation. It also does not establish whether a predeclared affected subset is mathematically appropriate or whether a feature activated on the server.

## Affected-subset noise extension

I also reviewed the subsequent small extension at SHA-256 `a8adda75d8965210987d7b2de744bbaae95819ac4fa753569666f7fc992ee72d`: it looks up exactly the same validated affected names in the baseline self-comparison, calculates their metrics using the existing function, and adds a `Self affected` summary row only when affected summary totals were requested. **PASS** for this extension; previous arithmetic and metadata guards are unchanged.

An independent direct calculation from the six predeclared integer-energy rows gives base SGM `0.6865030453292833`, candidate SGM `0.6699999999999999`, and ratio `0.9759607106748265`. Exactly the same six candidate times and ratio occur in the unchanged-baseline self-comparison. The updated JSON and both six-instance TeX rows reproduce these independent values. Thus the apparent subset ratio alone cannot distinguish a feature improvement from this observed subset variation. Detailed evidence is in `report-calculator-review/energy-subset-noise.json` and `energy-final/`.
