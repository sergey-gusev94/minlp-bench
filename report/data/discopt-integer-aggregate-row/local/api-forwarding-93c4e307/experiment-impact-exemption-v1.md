# PR20 custom HiGHS option correction: experiment impact

Author assessment for exact clean successor
`93c4e3070c02f75ccd2cb9a5f4b3563e9b8629b5`, independently checked in the
two whole-source review receipts. Predecessor is measured
`32625d85c40617f7976871ee53bfb7a08f90db8b`; baseline remains
`8740242d1688072bd9b444cc106a5b2370ccad86`.

Verdict: the confirmed API bug is corrected. The saved benchmark setting and
its internally generated default calls cannot enter the new custom-option
branch. A server repeat is not needed solely for this correction. The old
measurement remains evidence for its exact old source, not a new measurement
of the corrected head. This is an experiment-impact exemption for a specific
API correction, not a performance-equivalence or speed claim.

The only production change is in
`python/discopt/_integer_aggregate_row.py:338–345`. It selects the new branch
only when both of these are true:

- the original caller keyword dictionary supplies non-None `highs_options`;
- the canonical bound keyword dictionary no longer contains that keyword.

On that branch a copy of `bound.arguments` is used to rebuild the positional
prefix without `highs_options`; the saved option is passed explicitly by
keyword. Later bound parameters become keywords naturally. The original bound
mapping, original request and option value are not mutated by the correction.
The default `else` retains the exact previous
`fn(*bound.args, **bound.kwargs)` expression. Recognition, rational arithmetic,
cut export, model ownership, budgets, telemetry, field attribution and bypasses
are unchanged. The feature remains off by default.

The worker for run `40623523333` calls
`Model.solve(time_limit=time_limit, threads=1)` at
`solvers/discopt_worker.py:31`. Its clean harness environment and saved
`run.json` provide no custom HiGHS option. The default is None. The candidate
option is only `DISCOPT_INTEGER_AGGREGATE_ROW=1`; the frozen base has no
candidate switch. Supplementary control `40644002760` compares baseline
8740242d with itself and does not introduce custom HiGHS options either. The
feature measurement remains bound to 32625d85, and the control remains bound
to 8740242d. Their saved data, reviews and accepted feature OFF advice remain
intact with those distinct source roles.

The nested-default source trace is closed under this guard:

- `Model.solve` forwards its existing `**kwargs` at
  `modeling/core.py:10907–10926`; it does not construct a non-None
  `highs_options` request. The active same-model feature scope bypasses a
  second rewrite.
- `solve_model` has `highs_options=None` at `solver.py:13551` and captures its
  current arguments at 14032. Cheap-first and lift-race calls preserve that
  captured value or omit the option. The unlifted probe forwards the existing
  formal value at 16658 and its generic re-solve uses the existing request at
  11275; neither constructs custom options.
- The relaxation, RENS and LNS/default submodel routes likewise either omit
  the request or forward the existing default. No production constructor of a
  non-None user `highs_options` dictionary is reachable from the benchmark
  request. The option is caller-owned. HiGHS's separate internal route options
  are not a Python `highs_options` caller request.

Thus a full-prefix nested call can still canonicalize default parameters,
but its `highs_options` is absent or None and the new branch is false. The
added guard check itself has no timing measurement here. This proof excludes
the changed custom-option behavior from the recorded measurement paths; it
does not claim byte-identical execution time for a changed Python function.

Local qualification uses the frozen final source: 33 committed contracts
pass; the six new cases previously produced three expected failures and three
passes on the original source. They verify actual HiGHS route output,
reserved-option validation with the feature on/off, sparse direct and
Model.solve controls, actual scoped options, trailing arguments and unchanged
caller state. Repeated OFF checks have 16 matching records on four models;
three activation sources retain one interval each and objectives 8, 17 and
-18. These are local contract checks without timing claims. Both fresh
reviewers, including GPT gpt-6.1-sol, review the whole feature and this
source-bound exemption rather than merely its small delta.

The old source and test bytes are preserved under `before-32625d85/`. All 157
previous evidence files hashed before editing were rechecked unchanged.
Nothing in this correction changes the other 21 audited active Discopt heads,
the separate aliases 707e3597 qualification/repeat, a baseline/tag, a default,
or a merge. PR20 is draft until root reviews the concrete source and completed
qualification/review packet. Its source/body have not been pushed by this
author.
