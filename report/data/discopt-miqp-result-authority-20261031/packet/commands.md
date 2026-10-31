# Qualification commands

Production cwd: /home/sgusev/worktrees/minlp-variable-layout-epoch, while on the
retained repair branch. It is now restored to its original old branch; do not
mistake the current checkout for the final source. Exact final source and patches
are retained here and on the repair branch/PR.

All Rust invocations used external CARGO_TARGET_DIR equal to this packet's `target`.
All maturin builds used `venv/bin/maturin build --release --interpreter
<packet>/venv/bin/python --out <packet>/wheels[-rN]`. They did not use maturin
develop, install to a source checkout, or alter the original runtime link.
Private wheels were installed with `uv pip install --no-deps --reinstall --python
<packet>/venv/bin/python <wheel>`. Final solver.py was copied byte-exact to this
private venv. See runtime-r3.json and binary-inventory.json for exact load identities.

Meaningful commands and retained outcomes:

* `cargo test -p discopt-core --lib result_authority_weak_dual_is_not_primal`:
  exact-base failure, base-regression.log and base-reproduction-tree_manager.rs.
* Iterative `cargo test -p discopt-core --lib bnb::tree_manager`:
  rust-tree-r1/r2/r3.log, including first compile failure and migrated fixtures.
* `cargo test -p discopt-core`: rust-core-r4.log, 813 library PASS then
  two presolve integration failures. Existing library corpus-parser test also ran;
  no new scanner or benchmark sweep was run.
* At exact ef4 base in this same reserved checkout,
  `cargo test -p discopt-core --test presolve_determinism`:
  base-presolve-controls.log, same two failures. Returned to repair branch afterward.
* `cargo test -p discopt-core --lib bnb::milp_driver::lazy`:
  review-regressions-before-r2.log shows both new assertions failing before fix.
* `cargo test -p discopt-core --lib bnb::`:
  rust-bnb-r5.log, 342 PASS after fixes.
* Python commands used `PYTHONDONTWRITEBYTECODE=1 <packet>/venv/bin/python -m
  pytest -o addopts='' -p no:cacheprovider` before their selections, never a source
  PYTHONPATH override or source-tree extension link.
* `python/tests/test_miqp_result_authority.py
  python/tests/test_1064_structured_node_recovery.py -q`:
  python-focused-r3.log, final 30 PASS; earlier focused logs retained.
* Those files plus `test_1064_round_fix_resolve.py`,
  `test_1383_stale_certificate.py`, `test_crossed_pair_certificate.py`:
  python-controls-r2.log, 60 PASS / 3 SKIP / 2 existing suspension/error failures.
* `python/tests/test_miqp_result_authority.py -k stale_primal -q` on pre-fix native:
  review-binding-before-r2.log, 2 FAIL as expected.
* `-m smoke python/tests/test_1321_bound_readonly_invariant.py -q`:
  smoke-bounded.log, 19 PASS.
* `-m slow python/tests/test_adversarial_recent_fixes.py
  -k oa_maximize_synthetic_concave -q`: adversarial-synthetic.log, 1 PASS.
* Final `ruff check --no-cache` on the three changed Python files, plus
  `cargo fmt --all` and `git diff --check`: PASS. Initial lint objections retained.
* Reviewers independently retained their own commands, runtime marker/hash gates,
  30-test replays, 5-test Rust lazy replays and production binding/driver probes.
* `pdflatex -interaction=nonstopmode -halt-on-error -output-directory=tex-build
  standalone.tex`: final build-final-r6.log, no overflow warning. Earlier warnings
  are retained in versioned build logs.

No full smoke/adversarial corpus selections, campaign, archived campaign program,
server dispatch, watch, merge, baseline/reference/default/tag changes were run.
Read-only remote PR verification used gh and git ls-remote. PR31 was pushed/created
once and linked via link_pull_request; no later PR mutations occurred.
