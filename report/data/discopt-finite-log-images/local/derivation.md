# Finite integer affine-log images: discopt derivation

The implemented route is a fresh implementation of the finite image idea, not an import of the research adapter. It changes no original source model. The branch starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. The switch is `DISCOPT_FINITE_LOG_IMAGES=1`, off by default. No optional module is imported while it is off.

## Admitted source

There are 1–32 scalar declared integer/binary variables with finite integral bounds `l_i <= x_i <= u_i`, with `u_i-l_i <= 16`. There are at most 256 ordinary normalized affine rows. The minimization objective is

`f(x) = c_0 + sum_i c_i x_i + sum_j w_j log(a_j0 + sum_i a_ji x_i)`.

All source numbers denote their exact stored binary64 rational values. There are at most 16 log terms. Each affine argument has at most 64 reachable integer-box image values, and all tables together use at most 256 selectors. At least one image contains a nonpositive value: this selective scope addresses strict-domain holes and declines the archive's adverse all-positive controls.

Parameters, vectors/index nodes, non-affine rows, opaque expressions, variable divisors, higher powers, unsupported model structures, and nonrepresentable native affine coefficients cause refusal. Exact rational arithmetic is limited to 512 bits during source/image construction; the expression walk has depth 128 and 4096 visit caps. Shared DAG nodes are memoized. The solve deadline is checked before recognition, during its walk and during table construction. Parsing both operands before simplifying zero weights or zero exponents preserves hidden log/division domains. A log with weight zero still restricts its original argument to be positive.

Explicit solver/backend choices, custom NLP backend selections/options, callbacks, decomposition, NLP-BB selections, and warm starts retain the ordinary route. Existing selector and option validation precedes this hook.

## Exact image and selector link

For one affine argument `a_0 + sum_i a_i x_i`, choose `D` as the least common multiple of the denominators of the `a_i`. Set `b_i=D a_i`, `g=gcd_i |b_i|` (use `g=1` when all are zero), `s=g/D`, and `m_i=b_i/g`. Then

`a_0 + sum_i a_i x_i = a_0 + s sum_i m_i x_i`.

Exact finite convolution gives `T = {sum_i m_i x_i: l_i <= x_i <= u_i, x_i integer}`. For each `t in T` with `v_t=a_0+s t > 0`, introduce a binary selector `y_t`. Add

`sum_t y_t=1`, and `sum_i m_i x_i = sum_t t y_t`.

Every original feasible integer point has exactly one such selector per table. Conversely any integral lifted feasible point has a positive original log argument. Thus projection of the lifted feasible set equals the original domain and affine rows. Refusing an empty positive image conservatively leaves the original solver to decide infeasibility.

All link integers, original linear coefficients and row coefficients must round-trip exactly through binary64 before their native model is built. No rational link coefficient is silently rounded. Newly created selector names avoid original column-name collisions.

## Directed logarithm and objective authority

For each positive rational `v`, directed Decimal division at precision 80 gives `d_lo <= v <= d_hi`. Decimal's documented `ln` operation is correctly rounded to nearest. Moving each log result by one adjacent decimal outwards gives rational bounds `L(v) <= log(v) <= U(v)`. The exact case `log(1)=0` is handled directly. Multiplying by a negative weight swaps interval endpoints.

Choose binary64 `q_t` by rounding the lower weighted endpoint down, checking its exact rational relation after conversion. Therefore `q_t <= w log(v_t)` for either sign of `w`. Let

`g(x,y) = c_0 + sum_i c_i x_i + sum_j sum_t q_jt y_jt`.

On every feasible original point and its lift, `g(x,y) <= f(x)`. Consequently, any independently validated lower bound `B <= min g` is also a lower bound on `min f`. The corrected implementation obtains that bound through exact rational LP residual evaluation, as proved below; native MIP bounds are not used. No table-error reserve subtraction is necessary because each table coefficient is already an underestimator. For each table choose its smallest native cost `r_j`. Because selectors sum to one, `r_j` is a constant over that table. Replace each remaining cost difference by its binary64 downward rounding `d_jt <= q_jt-r_j`. Hence `C + sum_i c_i x_i + sum_jt d_jt y_jt <= g(x,y) <= f(x)` for `C=c_0+sum_j r_j`. Before solving, the implementation removes `C` and multiplies all remaining native objective coefficients by one exactly representable power of two `S`, chosen so their largest magnitude lies in `[1,2)`. It refuses a nonzero coefficient magnitude ratio above one million. This improves the native primal and dual suggestions on tiny objectives. Bound authority comes from the exact residual calculation below. The native absolute gap request is scaled by the same factor. The independently validated normalized Lagrangian bound `L(y)` is transported as `floor_binary64(L(y)/S + C)`. Its lower-bound authority follows from the exact residual proof below; no native MIP bound is transported.

## Independently validated global lower bound

Native HiGHS MILP bounds are not trusted. A reviewer supplied both a strict-zero-gap tie and a default-gap cancellation counterexample showing that native objective tolerances can give a false tree bound even after normalization. The corrected route uses an exact boxed Lagrangian certificate instead.

Write the normalized table relaxation as `min c^T z` with finite column boxes `l_i <= z_i <= u_i` and rational rows `L_r <= A_r z <= U_r`. A floating LP solve proposes row multipliers. Interpret each finite binary64 multiplier exactly as a rational. Replace nonfinite, missing, or sign-incompatible multipliers by zero. For a one-sided lower row, retain only nonnegative multipliers; for a one-sided upper row retain only nonpositive multipliers. Equality multipliers are free.

For a retained multiplier `y_r >= 0`, choose `b_r=L_r`. For `y_r < 0`, choose `b_r=U_r`. At every feasible point, `y_r (b_r-A_r z) <= 0`. Therefore

`L(y) = sum_r y_r b_r + sum_i min((c-A^T y)_i l_i, (c-A^T y)_i u_i)`

is a lower bound on the LP relaxation, regardless of LP convergence or dual feasibility. All residuals, products, sums and box minima are computed exactly with rational arithmetic against the table/row data. Expiring validation keeps only the completed multiplier prefix, which is equivalent to setting the remaining multipliers to zero and remains valid. The original bound is `floor_binary64(C + L(y)/S)`. No native tree bound, native optimality flag, or floating objective equality contributes authority.

An original integer-feasible LP point can finish directly if its independently evaluated objective interval closes this bound. Otherwise a native MIP solve is only a primal heuristic. A native MIP infeasibility claim is not transferred. If the full original box has at most 256 points and coordinates at most `2^40` in absolute value, complete exact source checking can independently bound every point. The minimum of their objective lower endpoints is a second global lower bound. Empty feasible coverage proves infeasibility. An interrupted enumeration grants no global authority.

Every returned coordinate is rounded only within `1e-6`, checked against the original box, and substituted into each exact original affine row. Every log argument must be positive. Directed original objective evaluation gives `[F_lo,F_hi]`. Certification compares `F_hi` and the downward-published global bound using exact rational arithmetic under the requested absolute/relative tolerance. Native table values never close an original gap by rounded equality.

The public Model.solve layer re-evaluates the original DAG in float64. To prevent that layer from replacing a correct interval value by an inaccurate cancellation result, the feature accepts a point only when that evaluator agrees with the interval within the requested accuracy. A less accurate point is refused as a publishable incumbent even when its mathematical value is known. Selector duals, KKT data, and other augmented-row diagnostics are not published as original diagnostics. The bound source is `root_relaxation`, with explicit exact-dual validation telemetry; complete small-box certificates may strengthen it.

## Local evidence

`tests.log`: 32 targeted tests pass. These cover directed intervals (including `2^-60` and `log(1)`), exact reachable images, signed table costs, zero-weight hidden domains, unsupported/undefined operands under zero powers, exact original-row verification, original value/gap publication with independently validated LP residual bounds, shared-DAG recognition, invalid route-option validation, name collisions, tiny-objective normalization under zero absolute tolerance, wide objective-range refusal, and scale/constant bound transport, arbitrary bad dual suggestions, complete infeasibility coverage, interrupted dual validation, and both reviewer cancellation regressions. The environment lacks pytest-timeout, so pytest emits its existing unknown `timeout` configuration warning; this is unrelated to the feature.

`activation.json`: exact planned candidate option `DISCOPT_FINITE_LOG_IMAGES=1` activates two eight-binary models, each with one seven-value table. For `s=sum_i x_i`, objectives are `s-3 log(s-1.5)` and `s-4 log(2^-60 (s-1.5))`. Complete enumeration of integer `s=2,...,8` independently verifies their optima. Both finish `optimal` at zero tree nodes using the exact validated LP bound. These are functional checks, not local speed claims.

`offcheck.json`: `chance`, `nvs03`, and `prob03` each have two baseline solves and two branch solves with the feature off, `DISCOPT_MILP_CONCURRENT_CROSS=0`, deterministic mode, one thread, `max_nodes=20`, and nonbinding 600 s time limits. Status, objective, bound and node count are identical in all four observations of each instance.

`scan.json`: the structural screen covers all 1609 frozen `full` names. Header dimensions skip 1155; 454 sources are loaded and checked. There are no admissions and no errors. This agrees with the archive's missing official-library coverage but is newly measured on the implemented recognizer. The affected subset of the standard decision run is empty. The declared structural definition, rather than an outcome-selected name list, is the admitted source contract above. Synthetic activation establishes a separate application scope.

## Limitations

There is no current official MINLPLib match, so a full-library run measures overhead and side effects, not an expected speed gain. Native MILP bounds and infeasibility flags supply no authority. A nonzero LP gap may prevent certification outside the capped complete-enumeration scope. Scalar-only admission deliberately refuses vector ASTs even if an equivalent scalar formulation would fit. The method does not solve continuous log-image problems, change native nonlinear log handling, or implement broad lazy-table policies. The source has no dynamic callbacks or coefficient mutation during the native solve. The archive does not motivate all-positive cases under the current selected policy. A native coefficient magnitude ratio above one million is refused; LP multipliers are only suggestions and are checked exactly; weak relaxation strength remains a practical limitation. All measured speed decisions require protocol server runs; local commands provide no timing evidence.
