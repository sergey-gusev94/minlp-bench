Add a default-off native presolver for logarithms whose affine integer arguments have small finite images. It exposes those images through binary selectors and outward log tables while SCIP continues to solve the original constraints and objective. This is an implementation candidate; solver-speed qualification remains pending.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Branch: `feat/finite-log-images`, created from the frozen baseline.
Reviewed commit: `29a1d63c6a33914dcf331485f641387f8dc0caea`.
Exact decision-run options: `presolving/finitelog/enabled=TRUE`.
Branch default: `FALSE`.

## Formulation and source authority

For `a(x)=c+sum a_i*x_i`, interpret stored binary64 coefficients exactly. With common dyadic denominator `D`, `A_i=D*a_i`, and `g=gcd |A_i|`, the integer image is `t=sum (A_i/g)*x_i` and `a=c+(g/D)*t`. Complete finite convolution computes `T`. With `m=min T`, introduce binary selectors satisfying `sum y_t=1` and `sum (A_i/g)*x_i-sum (t-m)*y_t=m`.

A new variable `l` retains the original equality `l=log(a(x))`. Certified table intervals give `sum L_t*y_t <= l <= sum U_t*y_t`. Every feasible source point extends with its actual selector and log value, and every extended point retains all original constraints and the objective. These are redundant graph formulations; SCIP retains incumbent and bound authority.

The log intervals use exact rational atanh series with 24 terms and the geometric tail `2*z^49/(49*(1-z^2))`, for `z=(r-1)/(r+1)` after normalization `a=2^k*r`, `1<=r<2`. The same series encloses `log(2)`. Binary64 table endpoints are compared back against exact dyadic values and moved outward when needed. This does not assume a libm logarithm error bound. The complete derivation is in `chapter-draft.tex` and `report-notes.md` in the campaign packet.

## Admission and implementation

Every row owned by SCIP's `nonlinear` handler must have affine-plus-constant-weighted-log syntax. Other constraint handlers are preserved untouched and may impose arbitrary constraints. Every log argument must use explicit binary/integer variable types; implied continuous variables refuse. The full independent argument box must have minimum at least 1.

Caps: 128 current variables and constraints; 8 distinct log expressions; 16 variables per argument; integer bounds of width at most 16 and magnitude at most `2^20`; normalized coefficient numerators at most `2^20`; dyadic denominator exponent at most 128; 2–32 image values; 2,048 source operations; recursion depth 64; and 8,192-bit rational numerators/denominators. Active pricing, active Benders, reoptimization, modifiable rows, unsupported syntax, nonpositive/tiny boxes and cap failures refuse before additions. Unsupported children are checked even under zero multipliers.

Planning completes before publication. Native stop checks run during source traversal, per log/image, during rational series, and before each bounded formulation. A started group finishes at most 33 new variables and five constraints; a stop prevents later groups. The disabled callback returns before source work. No-Boost builds retain the default-off parameter and explicitly reject an enable request. CMake and Makefile registrations are covered.

## Local checks actually run

Evidence directory: `/home/sgusev/work/minlp-campaign/finite-log/scip/`.

- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build.py`: incremental complete candidate executable, recompiling both changed production units and relinking unchanged frozen-baseline objects. This was not a fresh full-source build.
- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build_tests.py`, followed by `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 /home/sgusev/work/minlp-campaign/finite-log/scip/build/test --verbose`: all 16 committed Criterion regressions passed; memory checks passed.
- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/check_optional_builds.py`: supported C++14 production compilation, C++11 unavailable stub compilation, and its explicit-enable refusal regression passed. Normal and Boost-disabled CMake configurations succeeded. `make --dry-run all LPS=none EXPRINT=none GMP=false MPFR=false BOOST=false PAPILO=false EXACTSOLVE=false ZIMPL=false READLINE=false SYM=none TPI=none` succeeded and includes the new object.
- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/local_checks.py`: `nvs09`, `nvs18`, `nvs24` and `alan` each ran twice on the baseline and twice on the feature-off candidate. Settings: `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=20`, `limits/time=300`; the harness clean environment plus `BLIS_NUM_THREADS=1`. Status, objective, bound, nodes and LP-call/iteration counts matched exactly, and no time budget bound.
- The same script serialized the exact planned candidate options. Both synthetic affine-log targets activated and solved to the enumerated optima `3-3*log(10)` and `0`. The real `nvs09` model refused its unsupported product-power grammar.
- The author's arithmetic check passed 656 comparisons against 100-digit reference arithmetic. The two independent reviews added their own arithmetic and exhaustive original-model checks, recorded separately below.

Local results support no timing or solver-speed claim.

## Independent reviews

Both complete code, mathematics, source authority, build and local-evidence reviews approve the exact final commit:

- GPT `gpt-6.1-sol`: `review-gpt-6.1-sol.md`; final reruns include all 16 supported tests, the unavailable build check, 1,184 enclosures against 200-digit arithmetic, and 24 signed/dyadic two-coordinate models checked against exhaustive original objectives (14 activations).
- `/root/scip_boolean`, independent of this implementation: `review-independent.md`; private recompilation, 16 supported and one stub test, and 24 additional activating signed/dyadic models checked against complete integer enumeration. Separate small-slope stress checks remain numerical-tolerance checks.

## Affected subset declared before the decision run

Use the five-instance structural admission-candidate screen in `affected.txt`: models in `full` with at most 128 variables/constraints, logarithm as their only nonlinear operator, and at least one nonlinear declared integer/binary variable. The instances are `cvxnonsep_nsig20r`, `cvxnonsep_nsig30r`, `cvxnonsep_psig20r`, `cvxnonsep_psig30r`, and `cvxnonsep_psig40r`.

Native grammar, variable-type, positive-box, image and group checks can refuse members of this conservative subset. This list is not observed activation or selected performance. The chapter must show every listed instance and the full-set side effects.

## Decision and limitations

The required `full`, 60 s, 48-worker comparison against `baseline`, reusing its stored results and using the exact candidate options above, has not been started by this agent. No PR URL, run ID, performance decision or default promotion is asserted in this packet. The pull request must remain unmerged under the user's instruction.

The implementation intentionally excludes domain-hole and tiny-positive log arguments. Two frozen-baseline log issues are isolated under `baseline-issues/`; they are outside this admission scope and are not feature successes. No baseline tag was moved. Native solves remain floating point computations, and no exact-real global certificate is claimed. Feature interactions and end-to-end speed remain unmeasured.

