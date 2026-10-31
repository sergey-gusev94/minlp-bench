# Exact integer aggregate-row cuts

This is a fresh implementation of the R209–211 weighted integer quadratic row idea. The notes supply the topic and earlier performance motivation, not source code or measurements for this campaign. The implementation is a row presolver, not a whole-objective shortcut or a cardinality solver. Arbitrary other constraints, continuous variables and objectives remain with ordinary SCIP.

## Exact rank-one recognition

Capture one current, global, active, enabled, checked, enforced, nondeleted, nonmodifiable nonlinear row as the exact rational polynomial represented by its binary64 coefficients. Supported syntax is finite values, declared binary/integer variables, sums, products and integer powers 0, 1 or 2. Each child is validated before a zero coefficient or power can erase it. The polynomial has degree at most two. Current row variables must be active; continuous variables, unsupported operators and domains in this row refuse. An associated original nonlinear expression is separately parsed as an eager syntax/domain guard. Unrelated model rows are not parsed or restricted.

For an upper row side use `q(x)=p(x)-rhs`; for a lower side use `q(x)=-p(x)+lhs`. Write

`q(x)=x^T M x + l^T x + c`,

where diagonal entries are the captured square coefficients and off-diagonal entries are half the captured cross coefficients. Choose `M_pp>0` and set `r_i=M_pi/M_pp`, so `r_p=1`. Verify every entry of `M=M_pp*r*r^T` and `l=l_p*r` by exact rational equality. Consequently

`q(x)=M_pp*(r^T x)^2+l_p*(r^T x)+c`.

No floating rank tolerance or square root enters recognition. A rank-two perturbation or a nonproportional linear term refuses. Let `L` be the LCM of denominators of the rational `r_i`, and let `g` be the GCD of the integer weights `L*r_i`. The primitive weights `w_i=L*r_i/g` have GCD one and

`r^T x=(g/L)*t`, with `t=sum w_i*x_i` integer.

Thus the row side is exactly `A*t^2+B*t+C<=0`, with `A=M_pp*(g/L)^2>0`, `B=l_p*(g/L)` and `C=c`. This covers heterogeneous signed rational weights and general integer domains. Not every integer value of `t` needs to be attainable: equivalence on all integers implies equivalence on the attainable subset.

## Integer endpoints without floating root rounding

Clear the denominators of `A,B,C` with a positive exact LCM, giving integer coefficients `a>0,b,c`. Put `D=b^2-4*a*c`. Completing the square yields

`a*t^2+b*t+c<=0` iff `(2*a*t+b)^2<=D`.

If `D<0`, no integer aggregate is feasible. Otherwise let `k=floor(sqrt(D))`, computed by integer square root. Since `2*a*t+b` is an integer, the original condition is exactly `-k<=2*a*t+b<=k`. Therefore

`ceil((-b-k)/(2*a)) <= t <= floor((-b+k)/(2*a))`.

Signed integer division implements floor and ceiling exactly. A reversed interval is empty. Perfect-square discriminants, irrational real roots, negative endpoints, repeated roots and intervals containing no integer are all handled by this same argument.

## Publication and scope

The plugin retains the nonlinear row and adds a native two-sided affine constraint on the original current integer variables. Primitive weights and endpoints must be integers in `[-2^53,2^53]`, so all exported doubles are exact. An empty interval is represented by the contradictory affine row `0>=1`; the feature publishes no separate exact optimum or dual bound. On an equality or a ranged nonlinear row, only a convex sublevel side is reduced; the retained row still enforces the other side or the two-root equality. It would be incorrect to replace a general quadratic equality by its enclosing interval.

Every new affine row is implied by an actual enforced current row and declared integrality. Extra constraints, native cliques, holes, variable bounds, fixed/aggregate owners, pricing, Benders or custom constraint handlers can only further restrict feasible points and do not invalidate this consequence. No full-box, whole-model objective or point-checking authority is used. In particular, the guards required by optimum-fixing features are not copied into this feasibility-cut feature. Global/nonmodifiable current row ownership and explicit integer types remain required. Current coefficients/sides are captured fresh, so a generic expression mutation cannot silently reuse the stronger original math.

The source polynomial is exact for binary64 inputs, but subsequent SCIP solving and original-row checking retain native floating-point tolerances and certificate semantics. Exact affine implications do not promise preservation of every point that an unstrengthened nonlinear feasibility tolerance might accept. No solver result is relabeled as an independently rational global certificate.

CMake detects Boost multiprecision headers of version at least 1.68 independently of SCIP exact-solving mode. A Makefile build with `BOOST=true` enables the same implementation. Without available headers the default plugin still registers the switch and a no-op presolver; explicitly enabling it reports the missing build support, returns `SCIP_INVALIDCALL` and leaves the switch FALSE. Plugin registration is independent of PaPILO. A minimal no-Boost/no-PaPILO/no-LP CMake configuration and an assertion-enabled stub/default-plugin runtime test pass. The tests require registration through default plugins and do not self-register the feature.

The branch switch is `presolving/integeraggrow/enabled` (default FALSE). With it off, the callback returns immediately after reading the stored parameter, before model access. Enabled recognition is bounded by 128 variables per source row, 10,000 polynomial monomials, depth 64, 2,048 bits per accepted integer/rational numerator/denominator, and one million charged operations per transformed problem. Arithmetic intermediates have bounded operand sizes; LCMs and normalized coefficients are checked incrementally. Cancellation/limit exhaustion is latched, and a final stop check precedes each affine publication. A refused row leaves ordinary SCIP responsible for it; previously added valid rows remain valid. The presolver runs once per transformed problem and resets on a fresh transformation.

## Local evidence

All 19 committed full-implementation Criterion contracts pass in Release and Debug, and the separate unavailable-build contract passes. These contracts include a 120-model exact randomized oracle over every point of `[-5,5]^2`. Its separate integer/dyadic evaluation is compared with the actual emitted affine row. Other tests cover signed rational primitive weights, irrational root endpoints, concave lower sides, two-root equality retention, rank-two and linear-mismatch refusal, continuous factors, eager domains under zero, unchecked/unenforced/disabled owning rows, live expression mutation, a hidden clique that leaves a row implication valid, exact export refusal, bit-budget refusal, empty integer intervals, unrelated continuous/quadratic structure and feature-off behavior.

The constructed NL targets `weighted-binary12`, `weighted-binary30` and `weighted-integer6` each retain additional nonlinear and linear constraints and a continuous objective coordinate. Each emits one affine row. Complete native solves attain objectives 8, 17 and -18 respectively, agreeing with an independently written dynamic program that enumerates aggregate/count/first-coordinate states without using the recognizer. The exact planned candidate option is `presolving/integeraggrow/enabled=TRUE`.

The deterministic off-check repeats baseline and candidate-off twice each on `nvs04`, `gear`, `autocorr_bern20-03` and `nvs09`, with `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, and nonbinding `limits/time=1000`. All four arms match status, objective, bound, nodes and every printed LP iteration count. `run_local.py`, `generate_targets.py`, `targets/references.json` and `local-results.json` preserve commands, independent references and outcomes. Local runs support no timing claim.

Two independent full code/mathematical reviews, including GPT gpt-6.1-sol, remain required before PR publication or the protocol full-set decision run. No author remote action or merge is authorized.

## Declared structural subset

Before the protocol decision, `declare_subset.py` fixes all 848 full-set instances with a positive nonlinear-constraint count in NL header line 3 and a positive sum of declared discrete-coordinate counts in line 7. This is a conservative structural superset, including recognizer refusals and overhead, rather than a claimed activation list. Individual header hashes and the script/full-list hashes are preserved in `affected.json`. The other 761 headers cannot provide an integer-only nonlinear constraint row; a pure nonlinear objective is represented by a continuous carrier, which the candidate-row grammar refuses.

The just-transformed source census inspected those 848 candidate files without optimization. It recorded 842 no-match inspections, five work-budget refusals and the unsupported `fuzzy` reader failure (-2), with zero admitted source rows. This does not assert exhaustive runtime nonactivation after any initialization/presolve changes. The protocol full view retains all 1609 instances for side-effect checks.
