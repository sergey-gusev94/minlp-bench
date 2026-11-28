# Working rules for agents

[PROTOCOL.md](PROTOCOL.md) says how work is measured and decided. These rules say how
to work without getting in the way. They apply to all agents and in all three
repositories (minlp-bench, scip-dev, discopt-dev).

## Workspace

- Never work in a primary checkout (`~/repo/<name>`). Use a worktree. When you merge a
  PR, run `git -C ~/repo/<name> pull --ff-only` afterwards, if that checkout is clean.
- Run `git fetch --tags --force` before branching, because baseline tags can move.
- Scratch goes only in `~/agent-work/minlp/<topic>/`. Delete it when the topic's PR is
  merged or closed. Give your scratch and worktree folders names no other agent would pick,
  for example with your role and model (`review-pr38-opus`), and delete only folders you
  created: agents running side by side otherwise remove each other's checkouts.
- No copies of source trees or report trees, no archives or tarballs, no library
  snapshots. Git and the server already keep what matters.
- Builds use one shared cache for each commit under `~/agent-work/minlp/builds/`, not one
  per task.
- Run `git worktree remove` when a PR closes, then `git worktree prune`.

## Machine

- Run suites, sweeps and other long or large jobs through `~/agent-tools/slot.sh`, with at
  most 4 workers. Check room first with `slot.sh --free`.
- Run solver binaries directly only through `~/agent-tools/solver.sh`, which caps memory and
  time.
- Give experiments a memory limit and a time limit, and set `OPENBLAS_NUM_THREADS=1`,
  `OMP_NUM_THREADS=1` and `RAYON_NUM_THREADS=1`, as the harness does. Discopt's NLP solver
  uses a Rayon pool, and a local solve with the default pool can deadlock where a benchmark
  solve cannot.
- A background command ends after 2 hours.
- Don't end your turn while work you started is running, because no notification reaches you
  after that. Run in the foreground or use `t3_background_wait`.
- Never touch other projects' files or processes.
- Check `df -h /` before large builds, stopping at 85% full.

## Git and GitHub

- One PR per topic in minlp-bench, one per feature in each solver fork. PRs are small
  and have short descriptions: what changed, the switch, class and gate, the affected
  set, local check results.
- Merge with merge commits, never squash. Branches are deleted on merge.
- Never force-push `main`, except as part of a baseline move under the protocol.
- Checks run locally; there is no CI job. Before opening or merging a PR in minlp-bench, run
  `python3 -m pytest tests -q` and `python3 tools/check_repo.py`; the second keeps large files
  and other unwanted files out of git.
- Before running a test or a long check, see whether upstream's CI or an existing result already
  answers the question. PROTOCOL.md section 6 says which tests run when.
- Build products are ignored: the PDF and LaTeX helpers live in `report/build/`. Run
  `make report` and confirm it builds without errors before opening a report PR.

## Benchmarks

Agents have no shell access to the server. Runs go through the queue,
`tools/dispatch.py add ...`, never through `gh workflow run` directly. PROTOCOL.md section
2 has the fixed profile.

## Status and writing

- Status lives in `report/decisions.csv` and the baseline table in README.md, never in
  PROTOCOL.md, never in handoff files.
- Write plainly and for a reader who has no background on your work. Say what a thing
  is and why it matters.
- No process narrative and no hashes in prose. Commit IDs belong in the ledger, in the
  run index and in commit messages.
- Questions for the user are stated on their own, at the end of your message, never
  buried in a status update.

## Solver bugs

Report them upstream following PROTOCOL.md, *Upstream bug reports*.
