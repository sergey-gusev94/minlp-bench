# Targeted verification record

2026-10-26. **Author checks only; all SF1–SF7 claims remain 0/2 independent
reviews.** No optimization or solver call, child agent, external research,
network request, dependency installation, retained source edit, project-wide
verification or CI inspection was performed.

## Reproduce the audit

From `/home/sgusev/repo/minlp-notes`:

```bash
python -B research-20261026-bound-tightening/audit/native-structure-fit/check_structure.py
python -B research-20261026-bound-tightening/audit/native-structure-fit/check_structure.py --check
python -B research-20261026-bound-tightening/audit/native-structure-fit/crosscheck.py
sha256sum -c research-20261026-bound-tightening/audit/native-structure-fit/sources.sha256
git diff --check -- research-20261026-bound-tightening/audit/native-structure-fit
```

The first command writes only the derived `structure.json` in this assigned
directory. `--check` recomputes it and compares its canonical serialized
bytes without writing. The other commands are read-only. Python uses only
the standard library; `-B` and `sys.dont_write_bytecode` prevent imported
retained readers from writing bytecode outside the assigned directory.

The exact parser reads decimal coefficients as `Fraction`, expands the
retained compressed coefficient arrays, checks declared sizes and variable
ranges, and combines coefficients within a row/monomial. It supports only
the encountered linear/quadratic schema; an unexpected section, missing
finite variable bound, product identity, graph mapping or parallel-arc
ambiguity raises an error. It is not a generic nonlinear frontend.

The main script checks every Lee2 nonlinear and mass-balance coefficient,
every sign-paired terminal row, original-only row classification and
objective placement. It records finite bounds and discrete variable types.
For PQ it emits simplex/product/terminal maps and verifies each terminal's
matching capacity row. It preserves distinct STP expressions and checks
Adhya2's common 35-row physical side system under its explicit index map.

Graph counts use ordinary incidence components and `E-V+C`; physical block
sizes use an explicit biconnected-edge traversal. Every product-bearing
singleton is checked for common-factor star shape and for cycles left in
its affected base components after deleting forced product columns.
Unchanged cyclic components are excluded from the latter calculation.
Original-only rows are counted separately as constant checks; they are not
vertices in the reported nonconstant residual graph. Finite fibers are
variable intervals rather than additional unary factor vertices. Distinct
source rows remain distinct except for Lee2's explicitly verified sign-pair
normalization, which has its own separately reported graph.
There is no recognition from names alone, numerical presolve, row deletion,
point substitution with guessed values or search over action batches.

`crosscheck.py` uses the already retained standard-library reader
`research-20260922/scouting/minlplib-open-data/osil.py`. It compares all seven
models' names, types, bounds, linear coefficients, quadratic pairs, row
endpoints and objective coefficients against the exact reader (after
conversion to the old reader's float representation). An independently
written union-find computation verifies the raw monomial-lift cycle ranks
and the path-side cycle ranks. This is distinct algorithmic evidence for
those counts, not another independent agent review or a second semantic
mapping proof. The old reader cannot certify exact decimal rational data;
the new reader preserves those independently.

## Results of commands actually run

- Generation completed for all seven files. It reported seven distinct
  source hashes, six named problem groups, raw original-projection ranks
  `0,0,0,0,0,0,45` and path-repair ranks
  `8151,24762,40720,116954,116,116` in `INPUTS` order.
- The retained-reader cross-check was first run as an inline Python command
  against all seven files; all coefficient/name/type/bound comparisons
  passed. It was then retained as `crosscheck.py`, extended with row-endpoint
  and independent union-find checks, and run successfully for all seven.
- The first `--check` failed because the in-memory result used tuples and
  integer dictionary keys while JSON decoding gives lists and string keys.
  The comparison was corrected to canonical serialized bytes. No model,
  graph algorithm, generated number or retained table was changed by this
  correction. The corrected `--check` then passed, reproducing the retained
  table byte for byte and completing all source/mapping/graph assertions.
- `sha256sum -c .../sources.sha256` passed for all 39 explicitly listed
  model/supporting sources. `git diff --check -- .../native-structure-fit`
  exited successfully. Since the new files are untracked, a separate
  standard-library whitespace check read every file in the assigned
  directory and verified final newlines and no trailing whitespace;
  all six files passed. These are targeted local checks, with no CI
  result inferred.

## Bounded investigation commands and incidental failures

The root instructions were read with `cat AGENTS.md`; topic instructions,
program and assessment with `cat research-20261026-bound-tightening/{AGENTS.md,PROGRAM.md,ASSESSMENT.md}`.
Focused `sed` reads covered the assumptions in
`directions/{native-model-bridge,native-simultaneous-screening,star-local-actions,component-local-ceilings}/RESULTS.md`,
their local audits, the retained parsers and module descriptions, and the
certificate/remaining-benefit/iterated-OBBT sources listed in RESULTS.md.
Discovery used scoped `rg --files`, `rg -n`, and `find -maxdepth` listings
of these assigned directions, the pooling topic/code and the campaign.
The campaign's original-OSiL directory was listed at depth one (28 file
names), and only its three named pooling files were parsed. The four `spp`
files were the complete immediate `spp_data/` input set. No repository-wide
model extension glob or recursive all-model read was used.

The historical inspection read `assessment.md`, module descriptions,
small beginnings of `out/adhya2.log` and `out/sppa0_pq_Apoly.log`, campaign
`results.md`, `experiment-audit-results.json`, `source-manifest.json` and
selected metadata fields from `records.jsonl`. Run records were read only
to extract existing structural/point-provenance metadata. No run was started,
no solution values were evaluated, and no speed/quality statistics were
adopted. `jobs.json` and `cases.py` were inspected for context only.

Some early concatenated source/XML reads produced truncated tool output;
focused reads and complete machine parsing supplied the actual model
evidence. These truncations establish no absence. An exploratory `rg`
included nonexistent campaign `manifest.json`; the real file was
`source-manifest.json`. A focused `sed` of the empty
`directions/cost-aware-star-batching/RESULTS.md` location failed; no result
was attributed to that missing file. An exploratory record-summary command
failed on a `null` discovery dictionary; the corrected metadata extractor
uses `(record.get("discovery") or {})`. One exploratory print of a retained
serialized model was oversized/truncated; it was replaced by bounded hash,
atom-count and vector-length extraction. None of these attempts supplied
absence evidence or changed an input source.

The source hashes are pinned to the files inspected in this audit. Live
topic notes may change after handoff; a later hash mismatch should be
reported as source drift and investigated, not silently overwritten.

## Deliberately unverified

No point/fiber/cutoff feasibility, rational primal/lower-bound certificate,
complete PQ-to-P relaxation equivalence, semantic solver binding, useful
singleton pass frequency, joint-action selection, running-time benefit,
full repository deduplication or broader model population was verified.
Unsupported structure is not an infeasibility result. There are no CI
checks or external independent reviews in this record.
