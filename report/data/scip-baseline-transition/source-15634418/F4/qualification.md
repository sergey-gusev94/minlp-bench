# Standalone power-domain lock correction

The standalone source is `6708eebac2101ce645342bc1277f1f66a4e90042`, based directly on frozen SCIP `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. It contains only the power-domain change from combined commit `6061a3cb9f9e844a7749185df3a4ee51b5cfe702`. The separate log and NL-reader corrections are intentionally absent. This branch isolates one fix; it is not the complete corrected baseline by itself.

The power callback formerly used monotonicity on intervals containing inputs outside the expression's domain. A nonintegral power does not support negative arguments under this handler's semantics. A negative power excludes zero, including an interval endpoint. The correction returns unknown for these unsafe activity enclosures, allowing the existing nonlinear lock machinery to retain both rounding directions. It preserves the existing monotonicity rules when the enclosing interval stays inside a supported component of the domain. An overly wide enclosure may suppress a valid reduction; this is conservative. The fix changes no model domain, feasibility tolerance or objective definition.

The production file and new regression file are byte-identical to their versions in the combined power-fix commit. The power group of `tests/src/expr/monotonicity.c` is also identical; all other test groups retain their original baseline bytes. In particular, no preceding log-test changes were accidentally imported. The complete stable patch ID matches `4e9f4855a9f78e3d598d0b89f41e28d122bab031`.

Debug and Release each pass 12 monotonicity tests and five original-model domain regressions. The five regressions fail against the unmodified objects in both modes; the square-root test also crashes in Debug. Four independently saved CIP examples were solved with the standalone full executables:

| Original example | Exact optimum | Old Debug | Old Release | Fixed Debug and Release |
| --- | ---: | --- | --- | --- |
| `sqrt-domain` | 0 | assertion failure | wrong optimum -200 | 0 |
| `reciprocal-positive` | 1 | false infeasibility | false infeasibility | 1 |
| `reciprocal-negative` | -1 | false infeasibility | false infeasibility | within 1e-6 of -1 |
| `reciprocal-square-positive` | 1 | false infeasibility | false infeasibility | within 1e-6 of 1 |

For the square root, the argument must be nonnegative, so the objective is at least zero, attained at x=y=0. For each reciprocal example the integer argument must avoid zero. The positive cases have an argument at least one and attain the maximum one; the negative reciprocal has an argument at most minus one and attains the minimum minus one. The fifth committed regression covers the positive reciprocal square root, with the same integer-domain argument and maximum one. These are exact truths used to judge the numerical solves, whose reported values remain subject to SCIP's existing tolerances.

The local executables reuse 435 pinned same-mode baseline objects and replace only `expr_pow.c.o`. Test executables additionally replace the main object with their test translation unit. The original `expr_log.c.o` and `reader_nl.cpp.o` remain unchanged. Link dependency-output flags are removed so the old build directories are not modified. This is an incremental complete-executable relink, not a fresh full-source rebuild. Commands, compiler flags, input-object hashes, binary hashes and full logs are retained. No local timing or server-performance claim is made.

The first qualification script stopped because it expected every baseline CLI control to return zero; the legitimate old Debug assertion returned -6. The corrected checker retains that failure explicitly and requires every fixed case to return zero with the correct objective and bound. The initial log is preserved separately. No production or committed test change was needed.

A read-only official GitHub API lookup at `2026-10-28T05:58:58Z` resolved upstream master to `bde7ec60c23edb143eed0b3ab0270d4a57a183c6`. Its exact power-handler blob still contains both unsafe callback branches. The source, API response and timestamped check are retained; this claim is limited to that checked revision.

No remote branch, tag, main, PR, benchmark or combined-worktree change was performed by this preparation task. Independent final review, publication and baseline movement remain parent decisions.
