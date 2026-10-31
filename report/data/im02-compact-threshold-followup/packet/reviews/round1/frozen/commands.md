# Commands and execution scope

All writes were under this freshly created output directory. Initial `test ! -e` verified absence. Read-only shell work used `cat`, bounded `sed`, `rg`, directory inventories and immutable `git ls-tree/show` for report3dbdf186668e3c7b9817c269116f9a3c5b1e0b79, Discopt8740242d1688072bd9b444cc106a5b2370ccad86/candidate90d0dd45e64262ca1977cc7a8eaf3004b34b5200 and SCIPab5d7f0d7f94588f9112b5a2800e53da1a855bcf. No live solver source or current report content was used as immutable authority.

The standard-library `programs/capture.py` copied local sealed context and fetched exact Git blobs. It captured328 files/35352787 bytes and14 transitive published TeX leaves; see source-manifest. The first capture attempted the wrong candidate helper filename and failed (preserved in failures.md); the correct frozen path is `_relax/onehot_floor.py`. Later captures expanded the frozen baseline audit scope. Copied old programs were read, never executed/imported. The saved scalar pilot, official DATA and all original failures were not modified.

Actual independent checks, all standard-library and authored here:

    python -B programs/check.py > results/check.json
    python -B -O programs/check.py > results/check-optimized.json
    cmp results/check.json results/check-optimized.json
    python -B programs/evidence.py > results/evidence.json

Each completed final command exited0; check receipts agree exactly. Earlier math/schema/serialization failures are preserved as their script versions and failures.md. These are real development failures, not scientific counterexamples to the theorem. The mathematical side-row and frustration counterexamples remain passing negative controls.

`python -B programs/render_tex.py` generated report.tex from the complete development/source-cost expositions, then source readback checked its identity. No TeX executable, PDF extraction/render, native program, scientific suite, solver import, solve, build, benchmark, remote operation, dispatch, PR/ref/default/tag/baseline edit or watch occurred. No checkout/worktree was created. Reviewers may execute only own standard-library scripts/check replays and write only their review directories.
