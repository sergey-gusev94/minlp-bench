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

Compiled documents: [main report](main.pdf) and [heuristic archive](heuristics.pdf).

## Building

```sh
cd report
latexmk -pdf main.tex
latexmk -pdf heuristics.tex
```

Both `main.pdf` and `heuristics.pdf` are committed; rebuild the affected document and commit it with every change
to the sources. Build products are ignored by [.gitignore](.gitignore).

## Layout

| Path | Contents |
| --- | --- |
| `main.tex` | active main document; includes 23 topic chapters in order |
| `heuristics.tex` | standalone archive; reuses one retained topic and its complete provenance |
| `chapters/` | introduction, baselines, selection boundary, topic overview, campaign outcomes and limitations and supporting appendices |
| `topics/<topic>.tex` | chapter wrapper; includes shared mathematics, each solver's implementation and results, and the joint discussion |
| `topics/theory/<topic>.tex` | self-contained problem, motivation, assumptions, theorem and proof; separate derivations for different algorithm variants |
| `features/<solver-feature>.tex` | current solver-specific admission, arithmetic, implementation, publication authority and local qualification |
| `results/<solver-feature>.tex` | current run evidence, numerical default, accepted judgment or pending status, and limitations |
| `topics/discussion/<topic>.tex` | comparison of solver coverage, results, acceptance differences, plausible mechanisms and unresolved causes |
| `provenance/<solver-feature>.tex` | complete supporting evidence, earlier used or superseded runs, revision reasons and decision history; included by the measurement-provenance appendix |
| `features/TEMPLATE.tex` | topic wrapper and authoring instructions for its component files |
| `features/generated/` | generated evidence tables and decision summaries |
| `data/<name>/<run-id>/` | copied run artifacts; see [data/README.md](data/README.md) |
| `data/campaign-execution/topic-map.json` | master topic order/paths and explicit main/archive document membership |
| `data/campaign-decisions/measured-decisions.json` | current incorporated recommendations and their evidence links |
| `data/campaign-scope/` | source inventories used for selection, separate from benchmark evidence |
| `data/baseline-audit/` | reproducible calculations from committed self-comparisons |
| `data/supplementary-baseline-controls/` | user-authorized temporal control plans, execution roles and later measurement context |
| `data/topic-restructure/` | immutable pre-migration sources and ledger, with path-migration receipts |
| `decisions.csv` | append-only decision and baseline-event ledger |

## Updating a topic

Use [the topic map](data/campaign-execution/topic-map.json) for identifiers,
chapter order and component paths. [features/TEMPLATE.tex](features/TEMPLATE.tex)
shows the structure. Keep chapter commands and topic or implementation labels in
the wrapper; component inputs use section or subsection headings at the level
needed by that wrapper. A topic with one solver has one implementation section.
Different source feature names, such as native Boolean lowreach, retain their
own identifiers within the shared topic.

Explain the final method without requiring the reader to reconstruct its
history. Share only mathematics that applies to the implementations covered.
State different assumptions and algorithms explicitly, with separate proofs
when needed. Keep solver-specific source capture, numerical contracts,
original/live ownership, publication permissions, caps and refusal behavior in
the implementation leaves. A source optimum, a carrier bound, a primal proposal
and a fixing that preserves one optimum have different authority.

Keep evidence separate for each solver. Preserve full measured commits,
baselines, settings, prospective structural declarations, local commands and
outcomes, exact-options activation and reproducible off-checks. Before a server
run, the protocol requires the applicable local checks and two independent
reviews, including GPT `gpt-6.1-sol`. Revisions renew the applicable reviews and
checks; repeat measurement when changed code affects its evidence. Local tests,
source admission and constructed activation do not establish server activation
or speed. Pending performance remains unknown.

The default decision run is `full`, 60 s, against the frozen `baseline`, with the
feature-on `cand_opts`, no `base_opts` or `fresh_base`, and all other inputs at
protocol defaults, now including 24 workers. Record reused-base identity and every
run's role. Retain separate baseline-only controls, used earlier measurements
and superseded measurements with their reasons. Server runs and merges follow
the authorization requirements in [PROTOCOL.md](../PROTOCOL.md).

Harness commit `54c904b2b3dec555339d0af9c808d7b18911fc0a` makes blank `cpus`
mean automatic operating-system placement with no `taskset`;
`255831890a6a446257916e8f9e2df039976a9456` changes the default maximum
concurrency to 24. Earlier measurements used 48 workers with explicit
pinning. Retain each run's `bench_commit`, workers, `cpus`, build recipe,
baseline cache and noise-reference role. The user keeps the original pinned
self-comparisons as historical noise references; worker/placement changes
require no additional self-comparison or freeze, baseline tag move or
retrospective rescore. Matching cache keys determine whether the current
base is reused or measured normally in that run, without `fresh_base`.

For an approved comparison across these profiles, explicitly pass
`--historical-noise-reference` to the calculator. Its output records both
profiles and differences. The old noise is not a current-profile variation
estimate or evidence that the current base CSV equals the old pinned base.
Substantive build, execution or parser changes retain their protocol gates.

When auditing a historical run, read `bench.py` from its recorded Git object,
for example `git show <bench_commit>:bench.py`. The current working file may
implement a later execution policy. Do not apply a historical raw-record
assumption, such as integer CPU identifiers, to automatic runs whose `cpu`
field is null.

Copy `summary.json`, `instances.csv`, `report.md` and `run.json` immediately after
each run because artifacts expire. Build each solver's full and affected views
from its copied `instances.csv`, listing every affected instance. Use subset
aggregates only when meaningful; a singleton needs an individual comparison.
Artifacts contain no solver output. Server activation evidence requires the
user-extracted `activated.txt` list and an explanation of its origin.

The supplementary temporal controls are described in the
[baseline methodology](chapters/baselines.tex) and their
[authorization packet](data/supplementary-baseline-controls/root-authorization.json).
Their plans and results are measurement context, with no new freeze or
feature-decision row. Preserve the cached BASE's single observation, each
fresh control CAND, actual windows, intervening developments and workload mix.

Preserve the decision gates: investigate every wrong result in either arm,
explain every lost instance and every slowdown exceeding both 2 times and 5 s,
and retain incumbent/bound changes where neither arm finishes. Mark flips after
55 s as borderline. State the protocol's numerical default and the accepted
judgment separately, explaining any override. A new solver-attributed wrong
result blocks merging until fixed and rerun; an unexplained loss blocks `on`.
The protocol defines the exact thresholds and SGM convention.

Joint discussion compares the separate observations without adding isolated
gains or claiming combined performance. State supported explanations and causal
unknowns, including missing expected speedups and adverse outcomes. These
isolated comparisons do not measure feature interactions. Any later integrated
comparison requires later explicit user authorization to integrate and define
its configuration. Keep complete provenance available in supporting sections
without allowing obsolete methods or historical status statements to replace
the current method and decision.

## Ledger and publication status

[decisions.csv](decisions.csv) has one row per feature-decision or baseline
event, with columns defined in [PROTOCOL.md](../PROTOCOL.md#ledger). Append new
decisions, retain earlier rows and their order, and use the latest decision per
`(solver, name)` for current summaries. Several rows may point to one topic.
A chapter-path migration changes only chapter references and retains the
immutable prior ledger and a mapping receipt. Withdrawn ideas retain their
ledger event and have no feature exposition; negative measured outcomes remain
covered.

For this campaign, `on` and `off` are accepted recommendations. All solver pull
requests remain unmerged at the user's request, and each implementation states
its actual branch switch default. An `on` recommendation changes neither the
code default nor merge status. Publication retains the protocol limitations:
development-exposed sets, one solve per arm, reused earlier baselines and
unmeasured feature combinations. No integrated comparison has been performed
within the current no-merge scope.

## Scope and archival publication

The root-authorized scope record is [data/heuristic-scope/root-scope-decision.json](data/heuristic-scope/root-scope-decision.json). Main generators must select `document=main` explicitly from the master topic map. Historical records and paths remain shared, but archived methods are excluded from main recommendations, counts and include graphs. A verified optimum, bound, valid cut, optimum-preserving reduction or justified solver improvement remains eligible under its stated contract; an incumbent-only primal proposal does not. Callback names and incomplete untrusted proposal searches do not decide this distinction.

The archive preserves conditional theory, implementation, local reviews, all measured gains and adverse outcomes, and complete provenance. Its [PR9](https://github.com/sergey-gusev94/discopt-dev/pull/9) was closed as not planned at `2026-10-28T00:26:29Z`, after archival publication, and remains unmerged. The branch and archival tag retain the measured source. The source branch and original performance OFF decision remain intact. Scope exclusion does not invalidate the theory or relabel the results.

Regenerate the main impact table with the explicit scope selection:

```sh
python tools/decision_impact_table.py data/campaign-decisions/measured-decisions.json --topic-map data/campaign-execution/topic-map.json --document main --out features/generated/decision-impact.tex
```
