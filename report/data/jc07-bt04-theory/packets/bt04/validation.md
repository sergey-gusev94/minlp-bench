# Targeted validation and evidence limits

All paths below are within this assigned packet unless absolute. No global
verification, CI, solver build, feature experiment or production test was run.

Executed:

1. `python check_exact.py > check-results.json` and later `python -B check_exact.py`:
   PASS, with the same reported results. The exact mathematical checker compares
   a memoized tree oracle against a separate signed bounded-circulation oracle
   on 300 singleton flow/star decisions. It also checks the native NS5/NS6
   noncomposition boundaries, an extra-row rejection, parallel-edge recognition,
   signed/zero/isolated cases and the endpoint distinction. These are finite
   checks, not general proofs, native qualification or timing evidence. Its
   transparent tree implementation may do squared-degree work and is not the
   optimized linear algorithm proved in development.md. Assertions are research
   checks and do not define a production trust boundary.
2. Matching baseline Python `source_audit.py`, then `-B source_audit.py`: PASS.
   All 53 official domains, 92 original rows and complete objective matched the
   retained schema under the explicit permutation and binary64 decoding. The
   archive SHA matched the harness pin, the official file matched its archive
   member, and the local official-file count was 1609. Only the predeclared lee2
   file and the seven retained inputs received structural checks. This does not
   qualify a native auxiliary map or current LP point.
3. `timeout 30s <baseline-python> observe_discopt.py > observations/discopt.log 2>&1`:
   returned normally after the ordinary 3-second solve limit. Source authentication
   checked all 377 installed tracked Python files, with no mismatch. Native
   extension matched the installed baseline wheel; its source-to-build provenance
   is the supplied matching facility, not a new independently reproduced build.
   Result: time_limit, no objective/bound, zero nodes; no captured OBBT/spec state.
   No profiler callback changed rows, bounds or solver routing. The output warning
   is retained verbatim and not diagnosed as a new baseline defect.
4. Authenticated SCIP AB5 release binary, initial menu-command attempt: no model
   loaded because `threads` was not available at that menu level; process exit
   zero is not solve success. `scip-attempt0*.json/log` preserve the failure.
   Corrected attempt uses `-s observations/scip-observe.set` then the full argv in
   `observations/scip-command.json`; PASS as a bounded observation, interrupted
   at the ordinary 3-second limit. Settings file explicitly contains lp/threads=1,
   parallel/maxnthreads=1 and limits/time=3. Full unaltered default-search output,
   post-limit LP and transformed CIP were retained. Binary SHA matches the AB5
   immutable receipt. No added feature/plugin, presolve override or feature row.
   No binary64 probing-state witness/cutoff/substitution/pending-direction capture.
5. `pdflatex -interaction=nonstopmode -halt-on-error report-driver.tex`:
   PASS; local standalone report fragment compiled to five-page report-driver.pdf.
   A second compile followed small spacing edits before the final freeze.
   `pdftotext -layout report-driver.pdf observations/pdf-readback.txt` and
   `pdfinfo report-driver.pdf`: PASS. Readback covers the final decision and
   reopening condition as well as the mathematics. This is a local report
   build/readback, not root shared-report integration or visual page review.

Observed SCIP OBBT/LP counts and wall-clock fields are diagnostic native log
values. They are not independent cost benchmarks, candidate effects, exact
certificates or solver-speed claims. Native singleton success, acquisition
cost and marginal flow cost remain unmeasured/null. No warm LP was skipped.
The observation settings were deliberately bounded; failure to reach a state
within this bound does not establish absence on a longer run.

All new checks passed on first execution. The failed SCIP command attempt is
preserved. Older NS checker failures, historical NB assumption clarifications
and old scoped acceptances remain in antecedents and are not counted as new
validation. Fresh reviewer findings and correction responses, if any, are
retained under reviews. The final seal supplies exact review/content identities
without circular self-hashing.
