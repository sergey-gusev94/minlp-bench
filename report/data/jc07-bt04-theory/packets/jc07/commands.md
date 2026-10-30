# JC07 actual targeted commands and outcomes

All relative commands below were run in this output directory unless a full path is given. No CI/global suite, production solver modification, feature row, bound alteration, PR, dispatch or other-task poll occurred. One baseline observer process at a time was used; all numerical library threads were one.

1. Default reader structural screen:

       OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -B source/scan.py > source/scan.log

   Exit 0. Census 1609; selected 164; 155 exact polynomial objectives; nine unsupported checker expressions retained in source/summary.json. Full selected source bytes retained. This performs no model solve. `source/corpus-authentication.json` additionally records a SHA256 comparison of every one of the 1609 local files with its member of the pinned archive, whose full SHA and metadata SHA were verified.

2. Read-only Discopt baseline-equivalent LP observer:

       OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -B source/observe_discopt.py > source/discopt-observation.log 2>&1

   Exit 0. Run once for initial introspection, then renewed to save all actual matrix/primal/dual bytes needed for independent exact certification. RLT settings true/true, producer-specific skip flags unchanged; 24 original+24 square columns, 116 rows; observed LP 14438.999999999605. scipy warns that its `threads=1` option is unrecognized by its wrapper and is passed verbatim to HiGHS; the warning is preserved. This is not a full default solver run or timing result. The observer adds no feature rows and never writes source bounds. Authentication receipts compare all 377 installed Python sources and 139 build Rust/Cargo/source inputs to frozen Git objects, and wheel extension to installed extension. Build log and dependency versions are retained.

3. Exact original-source row support and complete-objective checks:

       python -B checks/source_bounds.py > checks/source-bounds.log
       python -B checks/verify_evidence.py > checks/verify-evidence.log
       python -B checks/contract_fixtures.py > checks/contract-fixtures.log

   All exit 0. Every original row/domain/objective coefficient of ex2_1_8 is checked; all ten concave row vertices, complete objective partitions, actual LP dual signs/stationarity and primal feasibility pass. The exact LP bracket has upper 14439 and gap 70947/175921860444160. Row-1 lifted value5967/support6387; row-6 lifted2144/support2366. All raw one-type supplied rows and tightened rows with any one-type center choice are unviolated at this query. Additional fixtures cover normalization, lower-only validity with no original attainer, square-epigraph slack refusal and outward coefficient compensation. These scripts are mathematical checkers, not native feature implementations.

4. Full preserved mathematical checker replays:

       python -B inputs/notes/research-20261026-joint-convexification/directions/quadratic-coupling/check.py > checks/author-check.log
       python -B inputs/notes/research-20261026-joint-convexification/reviews/budget-star-strong-final-r2/independent_check.py > checks/strong-review-check.log

   Both exit 0. The author has 44 exact arrangement/original-face comparisons; the historical independent checker has 55, plus eight polygon degeneracy checks. Both verify the 1/160 support example; the latter verifies both witnesses, all 324 literal products, ten budget equations and 129 projection laws with atom extensions. Existing full programs were read and frozen; they remain research checks. These historical identities are not the new final reviewer identities.

5. SCIP observation: exact argv and return code in source/scip-command.json; settings in source/observer.set. The immutable release executable was hashed before execution against the copied snapshot receipt. Node1/time5, lp/threads1/parallel-maxnthreads1, default presolve/separation. Exit 0; model read and node-limit result verified explicitly. Initial bound14439; final root bound14797.8705410201, primal15638.9998909301, 137 LP iterations, four cuts. Saved full statistics and transformed CIP. No native speed inference. A first command incorrectly used an advanced-setting menu name and never read a model, despite exit0; `scip-command-failed-menu.json` and `.log` preserve it. The correction used an explicit settings file; it did not suppress presolve or choose another route.

6. Standalone report build/readback:

       pdflatex -interaction=nonstopmode -halt-on-error standalone.tex > checks/latex-build.log 2>&1
       pdftotext standalone.pdf checks/pdf-readback.txt
       pdftoppm -f 3 -l 3 -scale-to 1300 -png -singlefile standalone.pdf checks/report-page3

   Exit0, five pages. A first build had one overfull inline branch-list line; that line was split into breakable inline formulas, the PDF rebuilt and read back. Page3 was visually inspected with the local image viewer. This is an isolated component build; it does not replace root's required actual shared-report integration/build/readback/reviews.

7. Source access failures and exact limits:

   The official Kiwiel repository PDF web open at https://rcin.org.pl/Content/139441/PDF/RB-2002-77.pdf failed with `(400) Timeout fetching`; local frozen full text was read at Section2/Fact2.1. https://arxiv.org/abs/2609.35595 fetched successfully (official abstract, v1 September28). Li2023 and Edirisinghe2017 metadata explicitly have no full text and were not used to clear priority. Early discovery named absent output directory (created afterward), nonexistent `directions` paths/one misspelled `convexification` path, and an absent development.md while searching; these did not yield evidence. API introspection tried Constraint.lhs (actual member is body) and PyModelRepr.variable_bounds (actual methods are var_lb/var_ub); their AttributeErrors were corrected before the saved observer. All nine actual objective polynomial refusals are retained individually, not counted as no-reader/no-structure proofs. Unbounded residual extraction failures and every attempted structural match are saved.
