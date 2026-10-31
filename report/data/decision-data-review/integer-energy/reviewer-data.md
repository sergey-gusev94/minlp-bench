# Independent data and decision review: Discopt integer energy

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`, 2026-10-27.
Decision run: **40456908790**. Candidate:
`79313220d892c26cfb467429cd772c05d915a4e5`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`;
self-comparison **40441271447**.

**Verdict: the data support recommending OFF, overriding the numerical ON
default.** This is a recommendation review, not authorization to merge,
change a switch or run another benchmark. The chapter and ledger correctly
say the PR remains unmerged and the branch switch remains off. No blocking
data, attribution or decision error found.

## Independent calculation and provenance

Used `/home/sgusev/work/minlp-campaign/decision-data-review/recompute.py`.
It imports no report calculator. It computes from archived CSVs and the
prospective affected declaration, normalizing limit-result comparisons by
the objective senses in local MINLPLib metadata. SGM is
`exp(mean(log(time+1)))-1`, with 60 s for every unfinished result. Generated
analysis was compared only after the independent metrics were saved.

All **1609 unique names** match `sets/full.txt`; every reused base/reference
field matches the frozen self-comparison base arm exactly. Reference columns
also agree with local MINLPLib metadata. Run metadata records full/60 s/48
workers/16000 MB, the same host and results recipe as the frozen run, empty
base options, only `DISCOPT_INTEGER_ENERGY=1` in candidate options and explicit
reuse from 40441271447. The harness commit differs from the frozen run but
the results recipe is unchanged.

SHA-256 of the reviewed inputs:

| Input | SHA-256 |
|---|---|
| Feature `instances.csv` | `8507925dbeb7200bf9d1902a3483f0d3d90e794cec75cc23427eedc1fa071c3c` |
| Feature `run.json` | `232ba129f63fe0c0bd2fe0a9e04b8b2d8304f640cd398a77f65b7d39e2ec53f3` |
| Frozen self-comparison `instances.csv` | `9bc5f390d3132a6087b7606a9d310f0fc5e63e75bd99a311d7d589378a5fe937` |
| Pre-run `declaration/affected.txt` | `261659b5282109b9210a17d9ff0b79fd2995c5467c180ce7bc0acdcaae68f57c` |
| Reviewed feature chapter | `270485f2135699fb92273cc3f561a3c47bfdb794a6c85c1f7b1dfd24d1c6380e` |

`recomputed.json` includes hashes of all four feature artifacts, all four
frozen self-comparison artifacts, metadata and chapter, plus full metrics
and every affected row. `comparison-check.json` records the generated-analysis
comparison and independent script hash.

## Recomputed results and noise

| View | Finished base/candidate | SGM base/candidate (s) | Candidate/base |
|---|---:|---:|---:|
| Full, 1609 | 605 / 605 | 23.281522658206 / 23.295198575782 | 1.000587415083 |
| Common finished, 605 | 605 / 605 | 4.264835273826 / 4.272725127583 | 1.001849978546 |
| Declared affected, 6 | 6 / 6 | 0.686503045329 / 0.670000000000 | 0.975960710675 |
| Frozen self-comparison, full | 605 / 605 | 23.281522658206 / 23.287540355910 | 1.000258475264 |
| Frozen self-comparison, common finished | 605 / 605 | 4.264835273826 / 4.268306070800 | 1.000813817358 |
| Frozen self-comparison, affected | 6 / 6 | 0.686503045329 / 0.670000000000 | 0.975960710675 |

Both feature arms have 604 solved, 1 unverified and 1004 limited results;
there are **zero wrong, zero errors, no class changes, no gains, no losses,
no borderline flips and no >2x slowdowns costing more than 5 s**. The latter
screen was also applied to raw wall times on all rows. Independent observable
status/objective/bound checks against the reference bounds found no
contradiction. Returned primal vectors and hard-kill flags are absent from
the CSV, so this audit does not independently verify model feasibility or
reconstruct omitted flags.

The six declared rows are `ball_mk3_10`, `ball_mk3_20`, `ball_mk3_30`,
`ball_mk4_05`, `ball_mk4_10`, `ball_mk4_15`. All already finish as infeasible
with zero nodes in the baseline. Five are classed solved; `ball_mk4_15` is
unverified because no reference feasible value exists and its finite
reference dual bound does not prove infeasibility or contradict the result.
It must remain distinguished from a reference-verified solved instance.

Base times are 0.67, 0.67, **0.72, 0.72**, 0.67, 0.67 s. All six feature
candidate times are 0.67 s. Crucially, all six frozen self-comparison candidate
times are also 0.67 s, with identical finished classes and zero nodes.
The entire apparent affected-subset improvement is therefore reproduced
**exactly at CSV precision by the unchanged baseline self-comparison**.
The affected ratio below 0.98 cannot establish a feature-specific timing gain.

On the **1004 instances limited in both arms** (962 with finite reference
primal values), the base has 554 incumbents and candidate 552. Incumbents:
5 better, 6 worse, 544 same, 449 missing in both. Bounds: 66 better, 49 worse,
621 same, 268 missing in both.

| Mean gap | Base | Candidate |
|---|---:|---:|
| Final | 0.824521441235 | 0.823905308707 |
| Primal to reference | 0.473976144958 | 0.475995009991 |
| Dual to reference | 0.704472911993 | 0.704397632988 |

The unchanged self-comparison itself changes incumbents on 9 better / 4 worse
cases and bounds on 28 better / 32 worse cases. Therefore the feature-run
limit-result changes alone do not isolate this exact row-proof mechanism
from differing time-limited work. The independent counts/means agree with
the archived summary and generated report analysis; CSV SGMs agree with the
chapter and tables. Slight differences from unrounded server summary SGMs
are expected and explained by the report's CSV convention.

## Decision, attribution and limitations

The literal protocol numerical default is **ON**, because net finished gain
is zero, affected ratio is below 0.98, full ratio is below 1.01, and no
correctness or loss explanation blocks it. The report correctly says so;
calling OFF the numerical default would be an error.

The reasoned override to **OFF** is supported. All intended cases already
finish at zero nodes; no completion is added; the only favorable affected
timing movement exactly repeats the subset's own baseline noise. This
does not show a beneficial default recognition cost. Conversely the tiny
full-set slowdown does not prove a statistically established regression;
the recommendation rests on absence of demonstrated benefit, not that claim.
The six subsecond targets are sensitive to timing/CSV granularity.

Activation is supported by local exact-option checks. The archived server
artifacts do not include solver activation logs, so the chapter correctly
does not infer activation from timings alone or claim all limit-result
differences are feature effects. The standard limitations are present:
one solve per arm, reused earlier base, no held-out test set, unknown
between-run variation and untested combinations. This data audit does not
replace the independent implementation/proof reviews.

No source, shared report or remote action was performed. Only these external
review artifacts were written.
