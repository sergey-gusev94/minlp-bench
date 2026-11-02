# Working rules for agents

[PROTOCOL.md](PROTOCOL.md) says how work is measured and decided. These rules say how
to work without getting in the way. They apply to all agents and in all three
repositories (minlp-bench, scip-dev, discopt-dev).

## Workspace

- Never work in a primary checkout (`~/repo/<name>`). Use a worktree. When you merge a
  PR, run `git -C ~/repo/<name> pull --ff-only` afterwards, if that checkout is clean.
- Run `git fetch --tags --force` before branching, because baseline tags can move.
- Scratch goes only in `~/work/<topic>/`. Delete it when the topic's PR is merged or
  closed.
- No copies of source trees or report trees, no archives or tarballs, no library
  snapshots. Git and the server already keep what matters.
- Builds use one shared cache for each commit under `~/work/builds/`, not one per task.
- Run `git worktree remove` when a PR closes, then `git worktree prune`.

## Machine

- The machine is shared with other projects. Use at most 8 cores (`make -j8`,
  `cargo -j8`, `pytest -n 4`). Never touch other projects' files or processes.
- Check `df -h /` before large builds. At 85% full, stop and clean up your own scratch
  first. If that isn't enough, ask.

## Git and GitHub

- One PR per topic in minlp-bench, one per feature in each solver fork. PRs are small
  and have short descriptions: what changed, the switch, class and gate, the affected
  set, local check results.
- Merge with merge commits, never squash. Branches are deleted on merge.
- Never force-push `main`, except as part of a baseline move under the protocol.
- Checks run locally; there is no CI job. Before opening or merging a PR in minlp-bench, run
  `python3 -m pytest tests -q` and `python3 tools/check_repo.py`; the second keeps large files
  and other unwanted files out of git.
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
