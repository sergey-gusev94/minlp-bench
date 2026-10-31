# Report calculations

`analyze_run.py` reads copied `run.json`, `summary.json` and `instances.csv`; it never runs a solver or changes the harness. It generates `analysis.json`, `summary.tex` and a table containing every declared affected instance.

Example, from the repository root:

```sh
python3 report/tools/analyze_run.py report/data/feature/run-id \
  --affected report/data/feature/declaration/affected.txt \
  --self-comparison report/data/discopt-baseline/40441271447 \
  --label feature --out report/features/generated/feature
```

The example uses the historical pinned Discopt noise reference. By default,
the calculator requires explicit matching workers, CPU placement and recipe
metadata: null matches null, and an ordered pinning list matches only the
same list. Missing metadata or mismatches fail before output is written.

The user-approved 24-worker automatic profile keeps that original reference.
For such a cross-profile comparison, add `--historical-noise-reference` to
the command above. It permits only worker, placement and the reviewed recipe
differences and adds `historical_noise_reference` to `analysis.json`, with
both profiles, their differences and an interpretation note. The measured
harness commit is also recorded in each profile. Baseline/self-comparison
SHAs, solver, instance names, time limit, empty baseline options, host, memory
and one-second shift remain checked. The known worker-comment recipe change
was reviewed as semantically unchanged; the flag is not permission to skip
the protocol for a substantive build or parser change.

Corrected SCIP feature comparisons use
`report/data/scip-baseline-corrected-ab5d7f0d/40779254550` as their accepted
source-bound self-reference, under the same 24-worker automatic profile.
They do not use the historical-reference flag to bridge to a767 or run
40077599340. Future cohort noise is computed from the corresponding frozen
self rows. This source transition is separate from the worker-only policy.

Historical noise is contextual evidence, not a current-profile variation
estimate or proof that new base results equal the old pinned CSV. Current
base and candidate share a profile through the harness cache/run contract.
Keep the new-profile base identity separately when those results arrive.

The affected list must be fixed by the structural declaration before the run. Add `--summarize-affected` only when its size and structure warrant aggregate statistics; a one-instance subset should use its individual row instead. The summary then includes the same affected subset in the baseline self-comparison, so subset noise can be compared directly with the feature result.

Times come from the copied CSV, rounded to 0.01 s. The shifted geometric mean uses a 1 s shift and the run's time limit for every result outside `solved` or `unverified`. The common-finished view uses only instances finished by both arms. Gains and losses include unverified finishes and retain flips after 55 s as explicitly marked borderline cases. Wrong-result classification does not establish attribution: every wrong row, loss and large slowdown still needs human investigation in the chapter. Full paired limit comparisons are copied from the harness summary, which knows objective sense.

Large-slowdown auditing uses the actual serialized CSV wall times across every result class, including unfinished solves. Both thresholds are strict: more than twice the base time and more than five added seconds. Exact fractions prevent decimal boundary roundoff; this does not change unfinished SGM penalties. The slowdown and metadata regression tests run with `python3 -m unittest discover -s report/tools -p test_analyze_run.py -v`.

Saved-result auditors must load the measured harness object named by
`run.json`'s `bench_commit`, rather than assume the current `bench.py` matches
an older run. Automatic-placement metadata uses `cpus: null` and null raw
CPU identifiers; pinned records keep their integer CPU identifiers.

The original numerical review binds tool hash `a8adda75…`. Subsequent grouped table headers and the all-class/exact-threshold audit have separately bound focused reviews in `data/report-calculator/`; no statistical values changed on the eight retained analyses checked during that correction. Later decision runs use the corrected tool.

`decision_impact_table.py` renders the compact measured-evidence overview from the decision JSON, preserving borderline counts and historical qualification status:

```sh
python3 report/tools/decision_impact_table.py \
  report/data/campaign-decisions/measured-decisions.json \
  --topic-map report/data/campaign-execution/topic-map.json --document main \
  --out report/features/generated/decision-impact.tex
```

Document selection is explicit: `main` excludes archived methods according to the master topic map. The historical performance master and all ledger events remain intact. A scope disposition does not generically suppress legitimate later performance decisions.

Within the selected document, the last record for each feature supplies its
current row. The append-only master order preserves historical source epochs
while a later source-specific decision replaces that feature's current view.
Selection is not restricted to ON/OFF outcomes. The CLI regressions run with
`python3 -m unittest discover -s report/tools -p test_decision_impact_table.py -v`
from the repository root.

The archived historical view was also checked with the same selector:

```sh
python3 report/tools/decision_impact_table.py \
  report/data/campaign-decisions/measured-decisions.json \
  --topic-map report/data/campaign-execution/topic-map.json --document heuristics \
  --out /tmp/heuristics-impact-selection-check.tex
```

The standalone archive uses the original retained result and full provenance inputs. This selector check returns its one historical OFF row; it does not make the archived method active again.

Use `--document engineering` for the three archived solver engineering
methods. It returns their original one ON and two OFF recommendations while
`--document main` excludes all three. The mathematical, implementation,
result and provenance components are shared unchanged with `engineering.tex`;
they are unreachable from `main.tex`.

`check_topic_report.py` validates all three document include graphs, label
resolution, source-content hashes and document counts. It also checks the
exact engineering scope authorization, the unchanged 61-record performance
master and 69-row ledger prefix, the three appended scope events and the
unchanged heuristic source/PDF:

```sh
python3 report/tools/check_topic_report.py \
  --out report/data/engineering-scope/report-check.json
```

New measured topics use `data/measured-topic-extension/tranche.json`, whose
accepted hash is pinned in `measured_extension.py`. The first admission added Discopt book/star R1 OFF; path R1 is the second admission.
The previous zero-admission descriptor is preserved with the normalized receipts. Its separate pending registry supplies no advice.
Canonical maps/source records/matrix/ledger retain complete immutable historical
prefixes at `8e5d98d82bf4d466caff7554a9fce2cf8d4eb734`; never increase old
checker counts or edit historical authority files to admit a feature.
New entries require an explicit root-approved descriptor, source qualification,
accepted source/run/artifact/analysis identities, exact transitive TeX input
hashes and two bound DATA reviews.
The checker retains its original historical fields and adds `current` with
combined measured totals. Canonical impact-table generation validates the same
metadata authority before selecting a document. Historical Git objects must be
available locally; the gate fails closed if they are absent.

Run the focused admission and immutable-history regressions with:

```sh
python3 -m unittest discover -s report/tools -p test_measured_extension.py -v
```

They use disposable file copies and read-only historical Git objects, with
clearly synthetic feature/PR/run evidence; they run no solver. Passing these
tests does not establish a live DATA judgment or replace root's current-report
checker, report build, PDF inspection or review of actual accepted data.

Pending statuses describe admission to the measured registry. A qualified feature
whose experiment is running or awaiting DATA acceptance remains
`qualified-unmeasured` here until a root-accepted measurement is admitted.
Raw experiment completion alone supplies no advice. The current descriptor admits
Discopt book/star R1 and quadratic path R1 with their accepted OFF decisions.
Pending entries retain JC05, BT03 and the thirteen additional theory source/cost
deferrals, without measured counts or advice. Both path ports have separate
accepted R1 OFF admissions.

The v1 tranche retains one accepted first admission per feature. Its descriptor
and TRANCHE_SHA256 remain independent of source-history migration. The source
registry keeps first-admission rows; source-specific current projection comes
from validated `current_sources`, not an overwritten old row. Historical source
text is checked against its exact frozen Git version when a successor changes
the current six layers.

`source_history.py` adds the a023455 R1 registry/event checkpoint and exact
original R1 evidence preservation. Its separate HISTORY_SHA256 defaults to
None: no successor descriptor, source, measurement or advice is authorized.
Later root acceptance may pin `data/source-history/revisions.json` schema2,
with a linear predecessor-bound chain, immutable source record for each event,
full frozen source snapshot for every superseded version and an explicit
current acceptance. The last accepted event supplies canonical current advice;
full matrix/ledger history remains intact. Same-feature source revisions add
measurements and events, not topic/feature counts. Judgment-only revisions keep
the same source/measurement and add only a reviewed judgment event.

Every successor reuses the existing qualification, two independent DATA reviews
(including gpt-6.1-sol), canonical five files plus analysis, baseline/options,
correctness/loss and six-layer/transitive source contracts. Historical receipts
and versioned dependencies stay byte-identical in place and bound by their
original hashes; frozen Git blobs supply earlier source bodies and graphs.
Missing objects or evidence fail closed. Root must preserve historical narrative
and distinguish measured source from qualified but unmeasured PR head. This
migration admits no book R2 judgment or measurement. No merge or default changes.

Run `python3 -m unittest discover -s report/tools -p test_source_history.py -v`
for synthetic same-feature source/judgment succession, projection/counts and
adversarial evidence/history regressions. Existing v1 tests retain their original
8e5 disposable fixture checkpoint; the shipped production checkpoint remains
a023455. Root checks the actual combined report after any independent v1 first
admission, successor migration or future DATA acceptance.

Current integrated extension: main22 topics/43 implementations/13 ON/30 OFF;
master26 topics/47 features/64 performance records/75 ledger rows. Book R1
remains byte-identical. Path R1 contributes two source-specific OFF admissions. Nine full theory
packets add pending entries
only, with independent native source/cost gates. The path admission changes its descriptor pin; the separately reviewed
source-history tooling adds frozen-version validation and explicit successor
projection. No successor is authorized while HISTORY_SHA256 is None. Later
book c16 repair qualification has no R2 admission here. The original20/40 and
book21/41 checkpoints above remain history; see development-status.tex.

Publication includes all five canonical files for each new run. Check their
Git object presence in the resulting commit; local path/hash validation alone
does not establish that an artifact was published.


Current book R2 source-history admission uses the existing schema2 mechanism:
same feature `discopt-book-star-cuts`, topic `jc03-book-star`, source
`c16c3f4377dcb0c88a1e0a2d314ade7066c65437`, run `41010901828`, accepted OFF
without override. The independently pinned descriptor is
`data/source-history/revisions.json`; the six current layers and transitive
inputs are bound by `data/source-history/book-r2/acceptance.json`. Immutable
`9b332a9fed93a04c11213296581c923cbefb78e5` supplies the frozen first-source
graphs. The canonical source registry retains its R1 row; validated
`current_sources` selects the accepted R2 source. R1 source, receipt, reviews
and OFF decision remain unchanged. Main remains 22 topics / 43 implementations /
13 ON / 30 OFF; four extension measurements include both book epochs, and one
successor adds a 65th performance record and 76th ledger row.

This current status supersedes older no-successor checkpoint wording only
after ROOT completes actual integration, checker/build/readback and two fresh
whole-actual-report reviews. The descriptor and compiled history pin authorize
the exact reviewed chain, not an author assertion or a queued run. No tool
behavior, solver default, merge or baseline changes. Ordered suffixes are the
current supported shape; a future IM02/JC04 first admission needs a separately
reviewed migration. Unsupported first-admission/successor interleaving must
fail closed.


Schema 3 supports append-only interleaving after the accepted book R2 history.
Schema 2 still uses its original first-admissions-then-successors layout and
keeps the same descriptor hash and outputs. The shipped pins remain unchanged;
installing this tooling alone accepts no new descriptor, source or DATA decision.

A ROOT-approved schema 3 descriptor has the existing `chains` plus `positions`.
Every position owns exactly one matrix/ledger row pair using zero-based
`matrix_index` and `ledger_index`. Positions cover the complete extension suffix
in physical order, starting at 61/72. A `kind: first` position names `feature`;
a `kind: successor` position names the exact bound `acceptance` reference from
its chain. No row may be omitted, duplicated, reordered or assigned twice.
Each first position names the feature in both its physical matrix row and its
ledger solver/name pair. First positions follow the independently pinned tranche
admission order; a new first admission cannot reuse an existing measurement run.
Each chain's first admission precedes all its successors, which follow their
predecessor order. The last event remains the only explicit current selection.

Schema 3 also seals the published registry and event prefixes at
`3dbdf186668e3c7b9817c269116f9a3c5b1e0b79`: 65 matrix records, 76 ledger rows,
three first admissions and the accepted R2 successor. It preserves the original
admission and successor authorities, actual-report gate, input manifest and both
whole-report reviews. A superseded event may gain its immutable snapshot commit;
its acceptance, source and kind remain identical. Frozen snapshots must contain
the actual physical matrix/ledger prefix. Source bodies always come from exact
Git blobs; a missing historical object never falls back to live text.

New first admissions still append one topic/source entry per admitted feature
under the existing tranche rules. A successor adds no topic or implementation.
A source successor adds one distinct measurement; a judgment successor retains
its predecessor's source and measurement. The canonical checker and impact table
use the same validated current projection. This migration changes no scientific,
qualification, DATA, correctness, loss, override or graph gate. Every future admission remains ROOT-controlled. The separately normalized
IM02 OFF admission is bound by this publication's final actual-report gate;
JC04 remains unaccepted.

Run the additional real-prefix, synthetic-admission regressions with:

```sh
python3 -m unittest discover -s report/tools -p test_interleaving.py -v
```

The shared disposable fixture now materializes only exact Git blobs requested by
the checker during setup, rather than exporting the old report corpus. Normal
filesystem semantics resume before tests, preserving missing-file and tamper
checks. No solver, native build or benchmark runs. ROOT still owns application,
descriptor changes and pins, actual report checks and whole-report review.


OT02 private next-admission checkpoint (pending ROOT adoption): schema 1
normalizations at data/measured-topic-extension/ot02-r1 bind the already
accepted complete original DATA reviews and ROOT OFF judgment. Only two
compiled descriptor hashes change; validator logic and historical authority
are unchanged. Schema 3 appends position67/78, preserves all prior positions
and book R2 selection, and removes only SCIP from OT02 pending. JC01 stays
qualified-unmeasured. Prospective totals are main25/46/13ON/33OFF,
master29/50/68matrix/79ledger; six first ports, seven extension measurements
and one successor. Theory is27complete/18remaining, with90 slots partitioned
6acceptedOFF+1qualified+47otherreviewed+36unreviewed. No private fixture or
preview supplies adoption, an actual-report vote or publication authority.


Later ROOT adoption: the exact OT02 checkpoint above is now installed with
tranche926ef0d8d83a1faea16109721589121e8c55aac6b2685a9159cde541fa164be2
and historydb85ef600b6c6dd97867916cea101e11a3ab0f6e0aebae17674a660f3e880020.
The ROOT adoption/application records govern current admission; captured
preparation flags stay immutable. No validator algorithm changed. New SCIP
feature comparisons are separately held for shared native allocation
correction/baseline gates. A future baseline epoch needs reviewed authority
that preserves old receipts; changing BASELINES alone is insufficient.

The later user instruction uses reviews of changes and affected parts, with
prior reviews reused for unchanged material. Repeated whole-report reviews
are not a publication requirement. Canonical metadata, actual build/layout
and necessary new source/DATA checks remain. See the current ROOT review policy.


Later JC01 first admission: ROOT accepted the complete new-run DATA reviews
and OFF judgment for ef302b56/run41142523410. Position68/79 is appended;
all earlier positions, chains, book R2 selection and ledger bytes remain
unchanged. Current totals are main26/47/13ON/34OFF and
master30/51/69matrix/80ledger; seven first ports, eight extension
measurements and one successor. The90-slot inventory is7acceptedOFF,
zeroqualified,47otherreviewed,36unreviewed. Only two literal descriptor
pins change; no validator algorithm changes. Earlier OT02 and pending
JC01 wording above remains historical. Review changes and affected parts;
no repeated whole-report review is required.
