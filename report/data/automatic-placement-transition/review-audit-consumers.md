# Scheduling transition: audit/report consumer review

The two authorized automatic self-comparisons can be collected. One report-tool gate must be added before a future automatic decision run is compared with noise: require exact CPU placement equality with its self-comparison. Existing pinned runs and their historical audits and references should remain unchanged.

This was a local read-only source review. I ran no solver, tests, remote command or dispatch, and changed no repository, report worktree, tags or caches. Only this review and its JSON companion were written externally. The report worktree remains owned by its assigned agent.

## Concrete report-tool gap

`/home/sgusev/worktrees/minlp-campaign-report/report/tools/analyze_run.py:160-171` checks solver, time limit, workers, baseline SHA, empty baseline/self options, host, memory and result recipe. It does not check `cpus`. Thus a new automatic decision run can be accepted with an old pinned self-comparison if the other checked fields match. Require both metadata fields to exist and require exact equality: `null` matches `null`; an ordered selected list matches that same list. The analyzer reads metadata and CSV, not raw `cpu`, and its calculations do not iterate over `cpus`; no other null-handling change is needed here. Keep old pinned noise references for old pinned runs and select the new automatic reference for new decisions.

The harness records requested placement: `bench.py:239-240` stores the supplied `cpu`, and `README.md:88-91` explicitly defines `null` as automatic placement rather than an observed CPU. New-auto audits should require `run.cpus is null` and each raw solve `cpu is null`, without claiming actual CPU residency or exclusive allocation. Historical `binary-aliases/structural-revision/decision-crossrun-audit.py:35,43,52` deliberately requires the old list, harness commit and integer CPU. Leave that fixed-run script intact; it is not a new-auto template. Existing `baseline-audit/scip_fibers_csv_review.py:159-165` already includes `cpus` in exact frozen-contract equality and handles null naturally.

## Measured harness provenance

The measured source should come from `git show <run.json bench_commit>:bench.py`, rather than whichever `bench.py` happens to be checked out. These existing historical tools show why:

- `discopt-highs/limit-analysis.py:7-8` imports `/home/sgusev/repo/minlp-bench/bench.py` with `spec_from_file_location`, while line 79 labels the result as `e8843128...`. That mutable file now equals `54c904b...`.
- `scip-boolean/main-only/decision-investigation/audit-results.py:14-17` imports the same mutable main-repository file without binding the import to the measured object.
- `scip-grid-counts/main-only/audit-repeat.py:23-28` reads immutable `e8843128...:bench.py`, checks it against report-worktree `bench.py`, then imports that file. It is currently correct because the report file still equals the old object, but a future checkout can make its historical equality check fail.
- `scip-grid-counts/decision-investigation/audit.py:11,39-41` imports report-worktree `bench.py` before checking its equality to the old object. `decision-data-review/audit.py:84` hashes that mutable report file as `harness_bench`, although its CSV calculations do not import it.

Keep historical fixed-run scripts and receipts intact. For new audits, fetch and hash the object recorded by the run, then parse its reviewed functions. `functional-repair/decision-classification.py:195-214` already uses `run["bench_commit"]`, `git show`, and AST parsing without executing the harness. Its AST allowlist also covers `solve`, so a new-auto audit must explicitly review the changed solve AST rather than weaken the historical guard.

Direct immutable-object comparison shows identical ASTs between `e8843128c3c362e74ff9658ec190a2cfb4e2a9da` and `54c904b2b3dec555339d0af9c808d7b18911fc0a` for `ATOL/RTOL`, `fnum`, `tol`, `classify`, `gap`, `compare`, `parse_scip`, `sgm`, and `report`. `solve` changes as expected. This is evidence that numeric/classification/report rules did not change; it does not establish future run completeness or observed CPU scheduling.

| Measured object | Git blob | SHA256 of bench.py |
| --- | --- | --- |
| `e8843128...:bench.py` | `6c64769bdc6248037e412d44aaf20c8215d2303b` | `0e0d707a27ca5aedc9e5832541c2d9024ea33721354d93f5b26c469c66016ac1` |
| `54c904b...:bench.py` | `f63714dc3f016c07516d3a723b84bba8efb1c830` | `f45860bdd5e5525dbd2c9cee0a5f4ae8f8cd1d6387aacb1548a8d6d4e68cddf3` |

The JSON companion records inspected source hashes, exact AST hashes, source locations, commands and scope. Automatic run completeness, actual null fields, matched references and the new freeze remain post-run checks.
