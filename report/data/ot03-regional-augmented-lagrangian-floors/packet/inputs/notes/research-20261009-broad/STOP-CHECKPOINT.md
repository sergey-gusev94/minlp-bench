# Stop checkpoint, 10 October 2026

The user asked me to finish the current developments and stop. Every
development in progress at that point is finished, measured and documented. No
new direction was started.

## State

- **Solver:** discopt branch `perf/broad-20261009`.
  - Final measured revision: `78da2b55`.
  - Documentation and PDF: `c69c6773`.
  - Main checkout: `/home/sgusev/repo/minlp-notes/discopt-exp` (worktree).
- **Report:** `docs/performance-research/developments.pdf`, 149 pages, SHA256
  `2c42b7d35d21fb0f15061e0d90c8a38ad4811969d6e766cb32e59fcb1e8d2a42`.
  - Built with
    `latexmk -pdf -interaction=nonstopmode -halt-on-error developments.tex`.
  - The build had no errors, undefined references or over/underfull boxes.
  - Page 15 (the final table) was rendered and checked visually.
- **Final comparison:** 692 models, 60 s.
  - Solved: original 414, final 496; no wrong result.
  - Shifted geometric mean over common solves: ×0.54.
- **Feature branches merged into it:** `perf/native-coverage`,
  `perf/certify-fixes`, `perf/convex-route`, `perf/highs-node-lp`,
  `perf/al-bound`, `perf/binary-poly`. `exp/reliability-branching` (negative
  result) and `exp/node-timing` (scratch instrumentation) are not merged.

## Verification actually run (targeted, local)

- **Rust**, after the final merge: `cargo test --release --lib -- bnb::` gave
  388 passed. `cargo test --release --lib al_bound` gave 20 passed after the
  last AL fix.
- **Python:** 17 targeted test files covering the native kernel, HiGHS, AL,
  probe-first, binary polynomial, certification fixes and convex-route flags.
  - 247 passed and 2 failed.
  - The 2 failures were `test_1153`, whose 2,000-node cap no longer forces a
    node-limit exit because nvs19 now solves within it. It was changed to 50
    nodes, and both tests then passed.
- **Not run:** project-wide test suites, `pytest -m smoke`, the adversarial
  suite and CI.

## Known open items

- **Build requirements:** the default build needs cmake, a C++ compiler and
  libclang (`LIBCLANG_PATH`) to compile HiGHS. Release wheels must be checked.
- **Time overruns:** the root-relaxation fallback after a bound-less native exit
  can overrun the time limit on the largest models. This is pre-existing.
- **Four lost models:** ex8_2_1b, waternd1, clay0305m and ex14_2_5 (see the
  README).
- **AL bound** (opt-in): four review rounds found floating-point defects. All
  are fixed and tested, but further ones cannot be excluded. Its benefit is at
  tight tolerances only.
- **Stash incident:** a subagent used a bare `git stash`/`git stash pop` twice
  on the shared stash stack. The stack is now empty. If another session had
  stashed changes, they may have been consumed.
- **Pre-existing test failures**, outside this work: the binary-polynomial
  agent's runs showed `test_1456_presolve_work_inventory` and a flag-audit
  count test failing on the base commit as well.
