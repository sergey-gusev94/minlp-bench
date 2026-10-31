# Targeted commands and observations

All writes are inside this packet. Native solver checkouts are accessed by immutable Git reads only. No solve, solver build, feature, PR, dispatch, watch, shared report edit, CI inspection or broad verification is performed.

1. Read the notes AGENTS.md, current report README/tools README, both full named JC06 notes, relevant antecedents and checkers, current RESULTS/REVIEW-MATRIX acceptance, and the prior JC07/JC04 owner/evidence context. Freeze 224 input files. The first broad discovery was truncated and exited 2 because the output directory did not exist. A freeze attempt exited 1 because instancedata.csv is external metadata rather than a harness-root Git blob. Partial copies were retained; metadata was read from the official corpus and authenticated against the immutable harness checksum file. The guessed modeling/nl.py path was absent; immutable Git grep located from_nl at modeling/core.py:14016. `failures.json` retains these setup observations.

2. Fresh read-only default-reader audit, with all numerical library threads one:

   ```sh
   env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -B audit_source.py > source-audit.log 2>&1
   ```

   Exit 0. First pass authenticates 377 Python sources, selected NLs/archive, and exact reader-map agreement. Final pass adds pre-import Rust-extension/wheel and 139 historical build-input authentication; it writes `source-audit-final.log`. The first duration and counts remain in source-audit.log; final detailed maps are source-models.json/source-screen.json/reader-authentication.json. Counts stay 164 selected, 155 expanded objectives, nine retained objective refusals, 124 row records, 120 with no products, four containing triangles. Zero native LP points and zero model solves. These are source/hash diagnostics, not speed measurements. No frozen capture/checker script was invoked.

3. New exact finite fixtures:

   ```sh
   python3 -B check_exact.py > exact-check.log 2>&1
   ```

   Exit 0. Counts 1,2,7,38,291 labeled forests of orders 1..5; seven oracle examples and the stated boundary facts pass. `exact-results.json` retains every oracle value/attainer and system/singular count. The combined-baseline direction minimum is 27138359/566280. General completeness follows from the report proof, not finite tests.

4. Isolated report build/readback:

   ```sh
   pdflatex -interaction=nonstopmode -halt-on-error standalone.tex > latex-build.log 2>&1
   pdftotext standalone.pdf pdf-readback.txt
   ```

   First build exited 0, five pages, with three overfull lines. Long baseline hashes and the operand/output phrase were reformatted; final builds/readback are retained separately as latex-build-final.log and pdf-readback.txt. This is not an actual shared-report build or ROOT integration review.

5. Read-only source-map and integrity verification:

   ```sh
   python3 -B verify_packet.py
   ```

   The first call failed because it compared edge-list order after canonical polynomial sorting with expression traversal order. Both lists contained identical edges; the verifier now compares edge sets. The failed log is retained in integrity-preseal.log; the corrected result is integrity-final.log. It checks all frozen inputs and immutable solver source bytes, all block/residual partitions and triangle reasons, independent eligible-row census, supplied exact direction and closed gates. Once content-manifest.json exists, it also checks every reviewed payload hash. Reviewers may direct a receipt to their own review subdirectory with --out. The verifier never invokes a solver or frozen checker and never overwrites the content manifest.

Two fresh independent reviewers audit the identical whole scientific payload, including proof, checker, source, numerical authority, improvements and costs. Final receipts and any retained findings/corrections are bound separately by FINAL-SEAL.json. Any post-review scientific change requires renewed acceptance by both reviewers on one identical final manifest.
