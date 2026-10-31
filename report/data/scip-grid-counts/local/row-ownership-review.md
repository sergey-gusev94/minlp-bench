# Scoped row-ownership audit

Reviewer: GPT gpt-6.1-sol, `/root/sol_grid_review`.
Exact candidate: `fd6257cc8352f7ed0f103590f9a24d74f1de5227`.
Verdict: **existing approval remains valid for this reported issue**.
No source changes are needed.

The Boolean counterexample used a stored objective row with original
checked/enforced flags false and a disabled current counterpart. Grid-counts
does not derive a proof from mere table membership:

- `recognize`, `src/scip/presol_gridcounts.c:264`, refuses every original
  source row that is unchecked, unenforced, modifiable or local.
- `liveModelMatches`, line 503, maps every original row to its actual current
  constraint. Lines 504–507 require existence, active/enabled status,
  checked/enforced flags, global/nonmodifiable ownership, no deletion and
  matching handler identity. It also compares current row sides, variable
  sets and exact epigraph polynomial with the source.
- The callback requires this check to succeed at line 611 before native
  original/live point validation and before the fixing loop at line 627.
  Recognition has no independent source-infeasibility publication path.
  Its only cutoff return is from a contradictory native fixing, after all
  source and live authority checks have succeeded.

The committed public-API test `refuses_disabled_source_constraint` disables
a mapped assignment row and verifies zero feature fixings. I independently
reran it successfully on this exact candidate.

I also compiled and ran two local public-API probes in
`row-ownership-review.c`: one sets the original nonlinear objective row
unchecked and unenforced, transforms the problem, and disables its current
counterpart while both tables still contain six rows; the other preserves
the original flags and disables only the current nonlinear objective row.
Both cases produced **zero grid-count fixings**. The two tests passed with
no API error, and the worktree remained clean at the exact candidate above.
Raw output is `row-ownership-review.log`.

This is a narrow ownership audit. It does not replace the earlier whole
mathematical/code review or the separate native-metadata correction review.
