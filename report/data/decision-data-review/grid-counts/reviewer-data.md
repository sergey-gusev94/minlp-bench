# Independent data and decision review: Discopt grid counts

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Decision run: **40457246063**. Candidate:
`c50a3fbf8c990a530615c1d61e452fda01ac8f63`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`;
self-comparison **40441271447**.

**Verdict: the data support the recommendation ON.** This is a recommendation
review, not approval to merge, flip the branch default or run another benchmark.
The chapter and ledger correctly say the PR remains unmerged and the branch
switch remains off. No blocking data, attribution or decision error found.

## Independent calculation and provenance

Used `/home/sgusev/work/minlp-campaign/decision-data-review/recompute.py`.
It imports no report calculator and computes directly from archived CSVs,
the pre-run affected declaration and objective senses in the local MINLPLib
metadata. SGM is `exp(mean(log(time+1)))-1`, with time 60 for every class
other than solved/unverified. Comparison tolerances and missing-value rules
match the harness's documented limit-result definitions. Generated analysis
was compared only after these independent metrics were saved.

All **1609 unique names** match `sets/full.txt`. Every reused base result
field and reference field matches the frozen self-comparison's base arm
exactly. Reference columns also match local MINLPLib metadata. Run metadata
records full/60 s/48 workers/16000 MB, the same host and results recipe as
the frozen run, empty base options, and only `DISCOPT_GRID_COUNTS=1` in
candidate options. The archived metadata explicitly names base reuse from
40441271447; the harness commit differs, but the results recipe is unchanged.

SHA-256 of the reviewed inputs:

| Input | SHA-256 |
|---|---|
| Feature `instances.csv` | `b016d395f5bbd7403ce1a95f246d6752e0db0358f4b5fe08295d67b0ef6d0bba` |
| Feature `run.json` | `44058b029d0edc9674dd4e618e58b918ad70fddceb15efe1a65d6ee4babb22a2` |
| Frozen self-comparison `instances.csv` | `9bc5f390d3132a6087b7606a9d310f0fc5e63e75bd99a311d7d589378a5fe937` |
| Pre-run `declaration/affected.txt` | `bcf091aad4750087ffc595dd57f0037618c0f359fd1af43fc755211961f0ad85` |
| Reviewed feature chapter | `03c7d5a8f230bff4933c4f1adaa8ea34e8072e380ff94497b65c77e78712760e` |

`recomputed.json` records hashes of all four archived feature files, all four
self-comparison files, metadata and chapter, plus full metrics and all affected
rows. `comparison-check.json` records the calculator comparison and script hash.

## Recomputed results

| View | Finished base/candidate | SGM base/candidate (s) | Candidate/base |
|---|---:|---:|---:|
| Full, 1609 | 605 / 610 | 23.281522658206 / 23.035831628746 | 0.989446951857 |
| Common finished, 605 | 605 / 605 | 4.264835273826 / 4.259110371631 | 0.998657649867 |
| Declared affected, 6 | 1 / 6 | 41.792132634283 / 1.479334691790 | 0.035397444412 |
| Frozen self-comparison, full | 605 / 605 | 23.281522658206 / 23.287540355910 | 1.000258475264 |
| Frozen self-comparison, common finished | 605 / 605 | 4.264835273826 / 4.268306070800 | 1.000813817358 |
| Frozen self-comparison, affected | 1 / 1 | 41.792132634283 / 41.841043704802 | 1.001170341580 |

Class counts are base 604 solved, 1 unverified, 1004 limited; candidate
609 solved, 1 unverified, 999 limited. Both arms have **zero wrong and zero
error results**. Independent checks of all observable status/objective/bound
contradictions against the reference bounds found none. The CSV does not
contain returned primal vectors or hard-kill flags; this is not independent
model-feasibility verification or a reconstruction of those omitted flags.

There are exactly five class changes, all limit-to-solved in the declaration:

| Instance suffix | Base class/time/nodes | Candidate class/time/nodes |
|---|---|---|
| graphpart_clique-20 | solved / 6.27 / 43 | solved / 0.82 / 0 |
| graphpart_clique-30 | limit (`feasible`) / 39.73 / 1370 | solved / 1.02 / 0 |
| graphpart_clique-40 | limit / 60.56 / 203 | solved / 1.27 / 0 |
| graphpart_clique-50 | limit / 60.72 / 77 | solved / 1.67 / 0 |
| graphpart_clique-60 | limit / 60.91 / 49 | solved / 1.92 / 0 |
| graphpart_clique-70 | limit / 60.96 / 23 | solved / 2.57 / 0 |

The `-30` baseline is unfinished because it reports feasible, despite stopping
before 60 s; it must not be described as a timeout. All five new completions
finish far below 55 s. There are **no losses, borderline flips or slowdowns
over 2x costing more than 5 s**, even when screening raw wall times over all
rows rather than only common-finished rows. The unchanged-baseline affected
subset has no class change.

On the **999 instances limited in both arms** (957 with finite reference
primal values), each arm has 549 incumbents. Incumbents: 4 better, 6 worse,
542 same, 447 missing in both. Bounds: 59 better, 40 worse, 631 same,
269 missing in both. Objective senses are normalized before comparison.

| Mean gap | Base | Candidate |
|---|---:|---:|
| Final | 0.824305608623 | 0.823679122504 |
| Primal to reference | 0.475948138664 | 0.476370893277 |
| Dual to reference | 0.703620473761 | 0.702393433848 |

These counts and means agree with the archived summary, generated analysis,
tables and chapter. CSV-derived SGMs differ slightly from raw server summary
SGMs because CSV times are rounded; the report correctly uses the CSV figures.

## Attribution, decision and limits

The protocol's numerical default is ON: correctness gate passes, net gain
is five, every loss is explained vacuously, and full SGM ratio is below 1.01.
The recommendation is also reasonable on substance: all gains are in the
prospectively declared six-model cohort, have zero search nodes and match
the exact objectives, while the same cohort does not change classes in the
baseline self-comparison. The large changes greatly exceed the observed
subset noise. These data establish a gain on this family, not a general
speedup on unrelated models.

The chapter correctly limits mechanism attribution: server artifacts lack
activation logs; exact-option local checks establish activation, and the
five gains are consistent with that mechanism. Neither altered limit results
outside the cohort nor small common-finished timing differences isolate a
feature effect. The report states the absence of a complete admission census,
one solve per arm, reused earlier base, no held-out set and untested feature
interactions. The self-comparison is a same-build side-by-side noise reference,
not a bound on between-run variation.

All work was read-only with respect to solver sources, report and external
services. Only these external review artifacts were written.
