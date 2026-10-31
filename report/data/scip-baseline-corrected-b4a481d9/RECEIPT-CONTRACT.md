This is a future metadata contract, not an approval or actual freeze receipt.
Only ROOT may install real evidence, append the real frozen ledger row and
independently repin the complete baseline-events descriptor after review.
`postimages/report/tools/test_baseline_events.py:FreezeEventTests.freeze` is the
complete executable synthetic fixture. Every new record it constructs is test
data. The small example bundle is likewise synthetic and is never application
input. No future descriptor pin or real b4 freeze receipt is supplied here.

The existing schema-1 descriptor keeps its exact `schema, events` shape. Each
new event uses the existing `ledger_index, ledger_sha256, receipt, authority`
fields. Indices name physical rows, increase strictly, and exclude only validated
baseline events from feature projection. Every reference is exactly
`{"path":"report/...", "sha256":"<64 lowercase hex>"}`. Hash file bytes, not
reserialized JSON; `ledger_sha256` is the existing canonical `object_hash(row)`.
Keep all existing descriptor entries and ledger bytes intact.

A freeze receipt has:

- `schema: 1`, `status: "ACTUAL_REVIEWED_BASELINE_FROZEN"`, `recorded_UTC` (an
  explicit UTC ISO timestamp), `solver`, `commit`, `annotated_tag`, `self_run`
  (positive decimal string), `profile`, `moved_receipt`, `evidence`,
  `ROOT_authority_sha256`, and `remote_after`.
- `commit` and `annotated_tag` match the last validated move for this solver;
  `moved_receipt` equals that move's exact bound reference. The move must still
  be unfrozen. A duplicate freeze cannot qualify. A later move resets context.
- `profile` contains exactly `solver, set, time_limit, memory_mb, workers, cpus,
  shift, bench_commit, results_recipe, host, platform`. This bounded path is for
  the current full/60s/16000MB/24-worker/auto-CPU/shift-1 profile. Harness SHA,
  recipe (12 hex), host and platform are explicit. All profile values must match
  the bound run metadata exactly, including numeric serialization types.
- `remote_after` binds the prior move's holding branch, `refs/tags/baseline`
  and `refs/tags/baseline^{}` to the same source and annotated object. This is
  recorded evidence, not a live remote query or permission to change refs.

`evidence` contains exactly seven bound files: `run.json, summary.json,
instances.csv, report.md, results.jsonl, own-base.json, self-noise.json`. Basenames
must match roles. ROOT preserves material raw artifacts and readable reviews;
these metadata checks never recompute metrics or decide correctness.

The bound real harness `run.json` retains its native shape: all profile keys,
`arms.base/cand.sha` equal to `commit`, empty options in both arms, explicit
`base_reused_from: null`, absolute `dir` ending in `<self_run>-<solver>-full`,
and valid `started < finished`. A missing finish, explicit queued/running status
or unsuccessful conclusion rejects. If present, `status` must be `completed`
and `conclusion` must be `success`. Native naive harness timestamps remain
naive; the tool does not invent a UTC conversion. The self ID differs from the
old-to-fixed comparison ID.

One common `identity` object contains exactly the receipt's `solver, commit,
annotated_tag, self_run, profile`. Its equality is checked in the origin, noise,
ROOT and DATA records:

- `own-base.json`: `identity`, `run` (run.json ref), `run_directory` (exact
  run.dir), `measured` (exact run.finished), explicit `base_reused_from: null`,
  `raw` (results.jsonl ref), `csv` (instances.csv ref).
- `self-noise.json`: `identity`, `run`, `own_base` (own-base.json ref), `raw`,
  `csv`. Include the reviewed noise results and scope/caveats alongside these
  required bindings. No old AB5 source/self/noise substitution is allowed.

The separately descriptor-bound ROOT authority has `schema: 1`,
`status: "ROOT_ACCEPTS_COMPLETED_FRESH_SELF_OWN_BASE_NOISE_AND_ACTUAL_FREEZE"`,
`accepted_UTC`, the same `identity, moved_receipt, evidence`, `baseline_frozen:
true`, `self_started_after_move: true`, and `data_reviews` containing two bound
records. The freeze receipt's `ROOT_authority_sha256` equals this authority's
bound SHA256. ROOT assesses and accepts the actual completed fresh self,
correctness/outcomes, own BASE origin and source/profile-bound noise. ROOT also
checks that self started after the move using the real clock context; this
explicit attestation avoids guessing the timezone of naive harness clocks.
The tool checks move UTC <= ROOT acceptance UTC <= actual freeze receipt UTC.

Each DATA record has a distinct nonempty `reviewer_id`, `verdict: "PASS"`,
`complete: true`, `scope: "complete-official-DATA"`, and the same `identity` and
`evidence`. The paths and byte hashes of the two records must also differ.
Retain the actual review text and material inputs with these records. This is
a small explicit acceptance envelope ROOT may prepare around actual reviews;
it is not another review-voting engine or a substitute for official DATA review.
The independently installed descriptor pin is the human authority boundary.

The ledger row has `kind=baseline`, `name=<solver>-baseline`, empty `pr`,
`commit=<current moved source>`, empty `baseline`, `runs=<self_run>`,
`outcome=frozen`, `chapter=chapters/baselines.tex`, date matching receipt UTC,
and note containing `Receipt: <receipt path without report/>.`. Feature history,
feature baseline meanings, advice and activation are unchanged. A successful
synthetic fixture proves support; it never authorizes a real freeze or dispatch.
