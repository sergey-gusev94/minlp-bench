# Actual commands and scope

All writes in this task were confined to `/home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal`. There were no child agents, model/provider/settings switches, solver imports, native runs, frozen mathematical-checker or capture reruns, solver builds, shared-report writes, remote PR/workflow operations, dispatches or merges. Repository access was immutable Git reading only. No remote state was queried or changed.

Read-only discovery and inspection used `pwd`, `rg --files`, `rg -n`, `find`, `ls`, `wc -l`, `du`, `cat`, bounded `sed` and standard-library JSON reads. Both complete final developments, complete report leaves, producer checker code and all four final whole-packet reviews were read; the source/cost owners, scientific outputs, commands, failure histories and receipt schemas were inspected. Broad reads that returned truncated output were followed by focused reads of the omitted final-review/readback passages. Reading retained evidence is not a new mathematical/source approval vote.

`assemble.py` contains the exact conclusion-bearing input and source-integrity operations: SHA256/length checks for all 263 sealed payload entries, original final-review envelope/receipt checks, 39 solver/historical-harness `git show COMMIT:PATH` and `git rev-parse COMMIT:PATH` bindings, 476 protected-file hashes, immutable published-parent reads and exact byte comparisons. It also executes `git ls-tree -r -z a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548` in the report repository to locate exact published blobs. It never reads a live solver HEAD or runs scientific code.

The following commands were run. Paths are absolute so ROOT can identify the exact inputs and outputs. Shell output redirection stayed in the proposal.

```sh
python3 /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/assemble.py
```

First attempt: exit 1, `KeyError: 'review_sha256'` while inspecting the differently structured IM06 reviewer-B receipt. No proposed payload had yet been written. The exact script is preserved as `assemble-failed-01.py`. The corrected code reads reviewer B's existing artifact list and verifies the same final-review hash. The second command invocation exited 0: 342 originals, 252 copies, 23 gzip payloads, 67 published references, 39 immutable solver/harness bindings. Its initial stdout field `proposed_files=379` counted directories as well as files; use the final application manifest's 286 actual files as authority.

The standalone build ran from `proposed/report`, after creating `build-r1/chapters` under the proposal:

```sh
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1 /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/standalone.tex > /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1/console-pass1.txt 2>&1
pdflatex -interaction=nonstopmode -halt-on-error -output-directory=/home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1 /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/standalone.tex > /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1/console-pass2.txt 2>&1
pdftotext -layout /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1/standalone.pdf /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/standalone-readback.txt
```

All exited 0. The first pass reported expected cross-reference/outline rerun notices. The second pass has no warnings/errors/overfull boxes. No leaf or wrapper was changed between passes. Complete 13-page text was read, with focused follow-up reads for the initially truncated middle pages. Three representative page images were generated and inspected with `view_image`:

```sh
pdftoppm -f 2 -l 2 -r 105 -singlefile -png /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1/standalone.pdf /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/readback-im06-proof
pdftoppm -f 9 -l 9 -r 105 -singlefile -png /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1/standalone.pdf /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/readback-bt12-proof
pdftoppm -f 11 -l 11 -r 105 -singlefile -png /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/build-r1/standalone.pdf /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/readback-bt12-table
python3 /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/finish.py
python3 /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/verify_proposal.py > /home/sgusev/work/minlp-theory-speed-20261030/im06-bt12-report-proposal/verification.json
```

All exited 0. `finish.py` bound the exact parent gate/reviews and three additional input receipts, verified the parent PDF digest, prepared optional pending snippets, wrote build/readback metadata, and enumerated 286 new destinations with absent preimages. `verify_proposal.py` scanned the current immutable active TeX graph: 682 existing sources, 704 combined labels, no duplicates; all transport and preservation checks passed. `verification.json` records the complete result. The final seal operation is implemented by `seal_proposal.py`; its verification repeats transport checks once after the final verifier/documentation changes, then binds every application/support artifact without circular self-hashes. No scientific or native program is run.

Two discovery reads failed harmlessly: an unmatched `report/*.json` glob in `rg`, and an initial omitted `_relax/` component in an IM06 source path. Focused reads used the correct descriptor and frozen path. Neither changed any input or conclusion. All original author/reviewer failures remain intact in the 342-entry transport inventory; this command record does not replace them.
