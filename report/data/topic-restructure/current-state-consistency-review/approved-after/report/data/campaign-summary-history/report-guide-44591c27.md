# Report

The cumulative report of the SCIP and discopt development campaign is organized
into 23 active mathematical topics covering 42 solver-specific implementations. One incumbent-only method is preserved in the separate [heuristic archive](heuristics.pdf), built from [heuristics.tex](heuristics.tex). Each
topic explains the problem and expected work reduction, states the shared
mathematics, presents each solver's implementation and evidence, and discusses
the separate results together. [PROTOCOL.md](../PROTOCOL.md) defines the process.
Grouping features into a topic does not combine their pull requests, checks,
runs or decisions.

The accepted main view has 42 performance recommendations: 14 `on` and 28
`off`. The [current topic summary and impact table](chapters/features.tex)
retains each isolated comparison. All 42 implementations now have advice
bound to their qualified heads. Earlier recommendations, including native
Boolean OFF, aliases OFF and aggregate e304 OFF, remain history in the
[measured master](data/campaign-decisions/measured-decisions.json) and
[append-only ledger](decisions.csv).

Discopt supplies 22 recommendations, eight ON and fourteen OFF, against its
unchanged baseline. Twenty native AB5 topics supply six ON and fourteen
OFF, with 21 distinct source-specific feature comparisons and 22 judgment
records. [Aliases](topics/binary-aliases.tex) is ON after its accepted
late-controls reassessment of the unchanged run `40809990538`; that advice
adds no comparison or workflow. [Aggregate-row a61](topics/integer-aggregate-row.tex)
and the corrected-source [count-frontier](topics/count-frontier.tex) are OFF.
Their earlier source-specific evidence remains separate. Native
[integer quadratic](topics/integer-quadratic.tex) is ON by explicit override
of strict numerical OFF; its full ratio remains above the unchanged 1.01
guard. Each topic retains its positive results, losses, costs and limits.

The corrected SCIP baseline is frozen at
`ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, through annotated tag
`b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb`. Accepted source comparison
`40771432260` and fresh self-comparison `40779254550` retain their different
roles. The [baseline chapter](chapters/baselines.tex) binds the actual move,
freeze, BASE/cache origin and source-bound noise. It preserves every
inherited wrong/error flag, actual elapsed cost, quality change, process
risk and source limitation. Old a767 and failed-source evidence remains
historical. Neither freeze nor finite validation establishes global solver
correctness, a timing distribution or a unique runtime cause.

All four requested logical temporal controls are incorporated: two per
solver. The [baseline/control evidence](baselines/execution-and-controls.tex)
retains their actual profiles, ordering and individual favorable and
adverse observations without a FIFO assumption. Discopt has three fresh
24-worker baseline observations: the origin BASE and two control CANDs.
Native AB5 has four fresh baseline arms across three dedicated workflows:
self BASE, self CAND and the two control CANDs. Cached BASE copies count
once. The six derived native contrasts are not six independent observations
or a timing distribution. Administrative recovery preserves original bytes
and adds no control slot, workflow measurement or fresh solve. The
post-freeze AB5 record has 24 measurement workflows: 21 feature comparisons,
the self-comparison and two controls. Control context supplies no automatic
rescore, noise refresh, unique causal diagnosis or risk waiver.

All results remain isolated by solver, source, baseline, options and
measurement role. Gains and savings are not summed across comparisons, and
ON advice does not establish the performance of an assembled configuration.
The [selection boundary](chapters/scope.tex) and 65-contract catalog remain
unchanged; the theorem-only C11 gap is unimplemented and not selected for
the 42-implementation scope. Its exclusion creates no open implementation
or experiment task. Incumbent-only work remains in the separate archive.

All solver PRs remain unmerged under the user's instruction. Recommendations
change neither branch defaults nor merge status. No combined-feature or
integrated-configuration comparison has been performed in this no-merge
scope. Any later integration and its full-set 60/600-second comparisons
require later explicit user authorization; they are not extra jobs promised
by this report.

The [dated final publication manifest](data/campaign-execution/publication-snapshot-final-v1/manifest.json)
retains 53 exact current PR bodies: 42 features, ten correctness changes
and the closed archival development. Its dated observation records 52
open, nondraft, unmerged PRs and one closed unmerged PR; report PR 1 is
excluded and no readiness action is claimed here. Thirteen older Discopt
prior publications lack expected-body hash or publication-pointer metadata.
Their exact final current bodies and current qualified-source approvals
remain retained. This limits reconstruction of those earlier publication
states, not current approval or declaration coverage. Historical files and
Git records keep their recorded bytes; this does not claim that every
original external publication artifact is still accessible.

