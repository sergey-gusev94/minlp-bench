# SCIP finite log images

Baseline: a767087e2e1cc3908eb4fbb9581b2336a9a4529b. Branch: feat/finite-log-images. Candidate options: `presolving/finitelog/enabled=TRUE`. Default: FALSE.

The native implementation adds a redundant bounded formulation to the original model. It never replaces the objective, publishes a custom bound, or fixes original variables. This differs from the archived replacement-model adapter. Existing original nonlinear constraints and SCIP's original solution/bound checks remain authoritative.

## Complete source and admission

Every current transformed row owned by SCIP's `nonlinear` constraint handler must be affine plus constant-weighted logarithms of affine expressions. Constraints owned by other handlers are preserved untouched; they are not restricted to affine rows. The proof uses redundancy of the added log graph formulations and does not assert whole-model source optimization. Each log argument uses at most16 explicitly binary or integer typed variables (continuous implied-integer variables refuse), finite exact integer global bounds of width at most16 and absolute value at most2^20. The normalized exact binary64 coefficient numerators have absolute value at most2^20 and their common dyadic denominator has exponent at most128. Each complete argument image has2–32 values. Every full-box log argument is at least1. At most8 distinct log expressions,128 variables,128 constraints,2048 expression operations and8192-bit rational numerator/denominator are admitted. Active pricing, active Benders decomposition, reoptimization and modifiable constraints refuse.

A failed admission or arithmetic check refuses the complete feature before any variable or constraint is added. A stop noticed before publication discards the planned batch; a stop between completed formulations leaves only that valid published prefix. The entire supported expression is inspected; a zero scalar does not make an unsupported child acceptable. Unsupported power/product contexts, continuous arguments, wide images and small/nonpositive affine boxes remain on the ordinary solver route. The positive-box guard avoids existing native integer-log secant/domain issues; it is a material scope restriction.

## Derivation

Write an argument as a(x)=c+sum_i a_i x_i, with x_i in finite integer boxes and all stored binary64 coefficients interpreted exactly. Choose a common power-of-two denominator D and let A_i=D*a_i, g=gcd_i |A_i|. Then t(x)=sum_i (A_i/g)x_i is integer and a(x)=c+(g/D)t(x). Exact set convolution produces its finite image T; independent boxes are used, so affine side constraints only reduce the image. Let m=min T.

For each t in T introduce a binary y_t and impose sum_t y_t=1 and sum_i(A_i/g)x_i-sum_t(t-m)y_t=m. Coefficients and sides of these rows are exactly representable binary64 integers under the caps. Every original integer point uniquely selects its actual t.

Introduce l and retain the exact original relation l=log(a(x)) as a nonlinear equality. If L_t<=log(c+(g/D)t)<=U_t, add sum_t L_t*y_t<=l<=sum_t U_t*y_t. Every original feasible point extends with its unique selector and exact l; every extended feasible point still satisfies every original row. Projection therefore preserves the feasible set and objective. Relaxing selectors gives a valid interval graph hull. Numerical SCIP solves remain numerical, not exact-real global certificates.

The log bounds use exact rational series, independently of libm. Normalize a=2^k*r with1<=r<2 and z=(r-1)/(r+1), so0<=z<1/3. With N=24,

S_N=2*sum_{j=0}^{N-1} z^(2j+1)/(2j+1),

0<=log(r)-S_N<=2*z^(2N+1)/((2N+1)*(1-z^2)).

The bound follows by replacing every remaining odd denominator by2N+1 and summing the geometric series. Compute log2 by the same formula at z=1/3. Add k times its interval, reversing endpoints for negative k. Finally convert rational endpoints to binary64 and compare back against their exact dyadic values, moving outward with nextafter when needed. Rational bit caps refuse excessive work. A per-execution cache reuses identical exact log arguments; log2 is lazily cached only when the feature runs.

## Local checks

`python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build.py` builds the complete candidate command-line binary incrementally from the pinned baseline objects, recompiling both changed production units (`presol_finitelog.cpp` and `scipdefplugins.c`) and relinking with all unchanged baseline objects and dependencies. This is an incremental build, not a fresh full-source compilation. The baseline archived source matches the frozen commit except generated NoGitInfo. Normal feature CMake configuration completed successfully in `cmake-check/`; its log records the exact dependency choices.

`python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build_tests.py` builds the committed Criterion regression suite against the pinned debug library and the new production plugin. Run with OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1. Result:16 passed. It covers default off, finite integer interior optimum, both objective senses, negative affine coefficients, complete grammar/refusal boundaries, continuous/nonlinear arguments, nonpositive/tiny boxes, oversized images, reoptimization active pricing, active Benders and an already exhausted solve budget. Memory checks pass.

The independent100-digit numerical enclosure check in `arithmetic_check.cpp` tests656 dyadic values (odd1..31 times2^k, k=-60,-57,...,60): all lie within the computed outward bounds. This is an arithmetic check, not a proof substitute; the proof above establishes the tail.

`python3 /home/sgusev/work/minlp-campaign/finite-log/scip/local_checks.py` serializes the exact planned cand_opts string through the harness's settings format and uses its clean environment, additionally setting BLIS_NUM_THREADS=1. Four real off-check instances (`nvs09`, `nvs18`, `nvs24`, `alan`) are each solved twice by the baseline and twice by the candidate with the feature off. `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=20`, `limits/time=300`. Status, objective, bound, nodes and every reported LP-call/iteration total match in all four repetitions. No time budget binds. The recorded times support no timing claim.

Feature-on targets `target-positive.cip` and `target-negative-weights.cip` both activate with the exact candidate options and solve optimally. Their independently enumerated scalar-cardinality optima are3-3log10 and0, respectively. The real `nvs09.nl` refuses because its product-power expression lies outside the complete affine-log grammar. `local-results.json` retains all numeric solve records; output logs live under `off/` and `on/`.

## Declared affected subset

Before the decision run, declare structurally: models whose current rows owned by the `nonlinear` handler are affine plus constant-weighted affine logarithms, all log arguments meeting the bounded integer positive-box and image limits above, with no active pricing/Benders/reoptimization/modifiable rows. The archive's source-only screen found no official models under its related stricter replacement-model scope; this does not establish zero admissions for this native recognizer. The full comparison remains necessary to measure refusal overhead and side effects. No instance names or reference objectives are used for recognition.

## Known baseline issues outside admitted scope

`domain-hole.cip` has x,y integer[-2,2], z[-200,200], minimizes z subject to z>=log(x+y). The exact optimum is0, attained at x=1,y=0,z=0. Both pinned release/debug baselines report optimal200 after fixing x,y to invalid log-domain endpoints; the exact fixing owner is not yet isolated. Inputs and output are retained in this directory and have been sent to root for separate upstream triage. An earlier broad table variant prevented that fixing but exposed the existing integer-log secant assertion at0<refpoint<1 (`expr_log.c:148`). The final native feature refuses those entire source boxes. Tiny-scale logs likewise stay outside its scope. These are not reclassified as feature successes, and no baseline tag was moved.


## Build and stop review corrections

Both build systems now include the new C++ production unit. CMake discovers Boost optionally and defines SCIP_WITH_FINITELOG only when headers are available. The Makefile adds the object to SCIPPLUGINLIBCPPOBJ and defines the same availability macro under BOOST=true. Ordinary no-Boost builds keep a parameter-only stub: default FALSE works, while an explicit TRUE request reports that Boost is required, restores FALSE and returns SCIP_INVALIDCALL. No silent enable is accepted.

Both normal and Boost-disabled CMake configurations succeeded. `check_optional_builds.py` compiles the supported production unit under C++14 and the unsupported stub under C++11, matching the Makefile's established BOOST=true/false language levels; its unavailable-build Criterion test passes. `make --dry-run all LPS=none EXPRINT=none GMP=false MPFR=false BOOST=false PAPILO=false EXACTSOLVE=false ZIMPL=false READLINE=false SYM=none TPI=none` succeeds and includes presol_finitelog.cpp in the compile/link plan. The first attempted target name `scip` was invalid for this Makefile and was corrected to its established `all` target.

The enabled path checks SCIPisStopped during source traversal, per log and image, during rational log-series terms, after planning and immediately before each formulation is installed. All plans are validated before publication. A started formulation finishes its bounded publication (at most33 variables and5 constraints); a noticed stop prevents later formulations from starting. The report must not describe this as a hard wall-clock interruption inside an API call.

The active-Benders refusal is tested directly at the presolver callback boundary: a synthetic zero-subproblem decomposition cannot enter the complete native Benders initialization lifecycle. This avoids confusing a pre-existing core Benders initialization error with a feature test.


The finite image uses declared binary/integer types, rather than SCIPvarIsIntegral, which also accepts weakly implied continuous variables. Weak implied integrality guarantees an optimal integral representative, not integrality of every feasible point, and may break after adding constraints. A dedicated regression marks both continuous log arguments weakly implied integral, confirms the distinction in SCIP's API, and verifies that no finite table is installed. This keeps the projected-feasible-set claim within its stated source domain.
