# Actual commands, outcomes and replay boundary

All authored files are under this assigned directory. Shell reads of other source, protocol and prior evidence paths were read-only. No network, project-wide test, CI inspection, shared report write, solver build/source edit, worktree creation, experiment dispatch or watch occurred. Frozen native sources were read with `git -C /home/sgusev/repo/{discopt-dev,scip-dev} show COMMIT:PATH`, `git grep`, `git ls-tree` and `git cat-file --batch`. The byte manifests, not mutable HEAD, identify the inputs.

## Input capture and failure

`python3 capture_inputs.py` copied 38 notes/protocol documents to `inputs/`, then exited 1 while decoding a binary official NL as ASCII (`UnicodeDecodeError`, byte 0x9a at offset 535). The original code is retained as `diagnostics/capture_inputs-r1.py`. No partial NL inventory was written. `python3 inventory_nl.py` then exited 0: all 1,609 files / 888,949,447 complete bytes hashed, 1,557 g-format files with bounds and 52 b-format files with no bound extraction. No claim of complete NL semantic parsing follows. The original `capture_inputs.py` is retained as a historical failed command, not an idempotent regeneration command; it refuses to overwrite existing document copies.

The source-capture inline Python used the 13 paths in `inputs/solver-manifest.json` and full frozen Git object names. All successful extracted bodies remain in `inputs/discopt/` and `inputs/scip/`. A guessed `python/discopt/modeling/_nl.py` path was absent and skipped; no claim rests on it. `python3 verify_sources.py` exited 0: 377 installed immutable runtime Python files matched baseline Git blobs and 550 prior native/source-facility entries rechecked. Its receipt binds the existing extension and copied prior wheel provenance; it performs no rebuild or independent binary attestation.

## Native diagnostic commands

From this directory, each command had the following exact prefix and arguments, replacing NAME with the listed case. Stdout and stderr went to `diagnostics/NAME.log` (or the suffixed log for revisions). Exit status was 0 for each process; the script deliberately records its caught exceptions in JSON, so process exit 0 alone does not establish diagnostic success.

```sh
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 timeout 25s /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-theory-speed-20261030/theory/integer-cutoff-events/trace_discopt.py NAME
```

Revision 1 (`diagnostics/trace_discopt-r1.py`) ran ex2_1_8, st_iqpbk1, st_bpaf1a, nvs03, ex1221, nvs05. The first four completed observations. The last two caught an observer `IndexError` on a later keyword-bound root call; preserve their partial traces and complete tracebacks. Revision 2 (`diagnostics/trace_discopt-r2.py`) binds the root signature and ran ex1221 and nvs05, writing disjoint `*-r2/` outputs and logs. Both completed observations. Revision 3 (`trace_discopt.py`) adds pass-through per-probe coefficient capture and ran ex1221 and nvs05, writing disjoint `*-r3/` outputs/logs. Both completed observations. No submitted solver function behavior or return value was edited. Instrumentation overhead and binding solve budgets make native counts capture-specific. All ten processes had solve arguments `threads=1, deterministic=True, max_nodes=16, time_limit=10`; aggregate external timeout allowance was at most 250 seconds, with at most three diagnostic processes at once. This is bounded source diagnosis, not a timing experiment.

`python3 summarize_trace.py` exited 0 and wrote `diagnostics/summary.json`, preserving every successful/failed case. The observer sees Python OBBT owners only. It neither counts all Rust endpoint solves nor observes all branch or new-cut invalidations; those counters are null. No SCIP process or fresh SCIP callback trace was run. Static owner/caller observations are not a substitute for that missing cost gate.

For a fresh trace, create a new subdirectory here, copy `trace_discopt.py` into it, create its `diagnostics/` directory, and run that copy with the same immutable runtime facility. The script locates its output relative to itself and refuses to reuse an existing case directory. Verify input hashes first. Do not rerun against the stored scientific output directories. This diagnostic can be slower than the original solve and supports no performance conclusion.

## Exact checks

```sh
PYTHONDONTWRITEBYTECODE=1 python3 inputs/notes/research-20261026-bound-tightening/reviews/inputs/integer-events-r1/check_events.py > diagnostics/antecedent-check.json
python3 check_contract.py > diagnostics/contract-check-r2.json
```

Both exited 0. An inline standard-library JSON comparison established complete equality of the first result to the frozen antecedent `check-results.json`. The initial local checker version and output remain as `diagnostics/check_contract-r1.py` and `diagnostics/contract-check.json`; a redundant assertion was removed before the final rerun, whose totals are identical. The accepted upstream checker itself was unchanged. Results are finite checks, not general proof, native qualification or speed evidence.

To replay without overwriting, redirect each frozen checker into a new reviewer-specific file under `reviews/`. Hash the payload before and after. `verify_sources.py`, `inventory_nl.py` and `summarize_trace.py` use exclusive result creation; do not rerun them over retained receipts. Their source is supplied for inspection and disjoint-copy replay.

## TeX and readback

```sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory diagnostics/tex tex-check.tex
pdftotext diagnostics/tex/tex-check.pdf diagnostics/tex/readback.txt
```

Initial build exited 0 but had overfull boxes, including an unbreakable SHA256. It remains under `diagnostics/tex/`. Hash line breaking and local emergency stretch were corrected; the final component was built twice with the same pdflatex command using `diagnostics/tex-r2` as output directory. Both exited 0. The second build has no warnings, errors or overfull boxes and produces six pages. `pdftotext diagnostics/tex-r2/tex-check.pdf diagnostics/tex-r2/readback.txt` exited 0. The six-page text was read back against the source. Two proof clarifications (candidate preservation and initialized prefix invariant) were then added, with two-pass build/readback in disjoint diagnostics/tex-r3. A readback assertion found that the prefix-invariant text replacement had not applied to TeX; the first pre-review seal/source/commands were preserved under reviews/pre-review-r1 before correction. Final disjoint diagnostics/tex-r4 contains both clarifications, has six pages and no warnings or overfull boxes. Two readback assertion failures and the correction are recorded in reviews/author-readback-check.json. This is an isolated component check, not ROOT's actual-report integration/build/readback gate.

A reviewer must build in a fresh reviewer directory if desired and preserve the original logs/PDF. The wrapper uses article, geometry, amsmath, amssymb and hyperref; the component supplies no global report metadata changes.

## Final sealing and reviews

`seal_payload.py` creates a new manifest using exclusive writes and includes every pre-review file except the manifest itself and its digest. It excludes `reviews/` and the later `FINAL-RECEIPT.json` only; these are the explicit append-only review/acceptance envelope. The manifest records path, byte count and SHA256. `verify_payload.py` verifies the sealed manifest/digest and every listed file, and refuses unlisted payload files. Review outputs, failures and final identities bind the identical sealed bytes. Reviewers must not read one another's reviews, edit the payload, run native solves, dispatch work, spawn agents or write outside their assigned review subdirectory. Payload changes after review require a new versioned seal and two fresh entire reviews; no old acceptance transfers automatically.
