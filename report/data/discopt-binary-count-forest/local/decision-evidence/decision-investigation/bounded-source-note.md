# Bounded original-source assessment: three unchanged declared cases

Reviewer: `/root/scip_boolean/math_design`. Scope: read-only source/evidence assessment for Discopt decision run `40593625949`, measured source `a153e659`, without reopening qualification. I inspected the three original `.nl` files, the feature's current capture/minimize/witness logic, the prospective census and the existing qualification packet. No solver, test, variant, new run, source edit or remote action was performed. Literal objective simplification and row arithmetic below are a source assessment, not an optimization experiment.

The requested measured node observations are `st_miqp1` 3→3, `st_test5` 0→0 and `st_test6` 1→1. None of those node counts proves which helper or earlier route ran on the server. The existing artifact records do not expose a refusal trace for these models. The source nevertheless supplies a complete reason why this feature's successful unconstrained-attainer contract cannot close any of these original models.

## Shared structural admission and witness barrier

All three are minimizing original models. Every variable has the exact integer domain `{0,1}`: the nonlinear objective integer variables and, in `st_test5`, three additional declared binary variables have explicit `[0,1]` bounds. Their constraints are linear, represented by zero nonlinear row expressions and the listed Jacobian coefficients. Their objectives contain individual variable squares, but no cross-variable interactions. The exact Boolean identity `x_i^2=x_i` makes each objective an affine unary polynomial, so its interaction graph is an ordinary edgeless forest. Source size is small: five or ten variables and one, eleven or five original rows, respectively. This agrees with their prospective census membership; the census includes original-witness refusals.

The current `_minimize` ordinary-forest route retains every variable as a singleton group and chooses the smaller unary-cost value independently. `try_solve` then requires that this unconstrained objective attainer satisfy every original row exactly. On any violated row it declines without an incumbent, bound or infeasibility claim. All reduced unary coefficients below are nonzero, so each objective has a **unique** unconstrained binary minimizer. Searching alternative ties cannot change the witness outcome.

The existing `HANDOFF.md` already states that these are the three cohort members whose unconstrained attainers are refused by original constraints. My direct original-input inspection independently confirms the concrete violated rows below. This is a source-contract statement; without an activation/refusal trace it is not an assertion that the server actually entered this helper rather than completing through an earlier route.

## st_miqp1

Input SHA-256: `5036497d5ddf1515408c21a2d04b7b6a7e4dbe2c96f13e48d01875487428218e`.

The original objective is

`sum_(i=0)^4 50*x_i^2 + 42*x_0 + 44*x_1 + 45*x_2 + 47*x_3 + 47.5*x_4`.

On the Boolean cube this has unary coefficients `[92,94,95,97,97.5]`. Its unique unconstrained minimizer is the all-zero point, with value zero. The sole original row is

`20*x_0+12*x_1+11*x_2+7*x_3+4*x_4 >= 40`.

The zero point has left side zero and fails the row by 40. The one-half coefficient is exactly representable in binary64 and supported by the feature's rational capture; there is no evident fractional-coefficient admission barrier. The concrete barrier is original feasibility of the unique unconstrained attainer.

## st_test5

Input SHA-256: `eb735d061fd5c5f8350e45d9293b8b62f636bcc35c2cd76c5564b05f9f930c4a`.

The objective consists of `5*x_i^2` for `i=0..6`, linear coefficients `[-20,-80,-20,-50,-60,-90,0]` on those coordinates, and linear coefficients `10` on each of `x_7,x_8,x_9`. Its Boolean unary coefficients are

`[-15,-75,-15,-45,-55,-85,5,10,10,10]`.

Its unique unconstrained minimizer is `(1,1,1,1,1,1,0,0,0,0)`, with objective `-290`. This point fails exactly these original rows, using zero-based NL row numbers:

- Row 2: left side `9` exceeds upper side `-6`.
- Row 3: left side `-2` exceeds upper side `-23`.

The other nine original rows accept this point. In particular, row 4 has left side `-18<=-12` and passes. An initial quick message mislabeled row 4 as violated; the literal Jacobian arithmetic above is the corrected result. All row coefficients, sides and objective coefficients are small integers. No input-size, arithmetic-bit, type-count or ownership barrier is evident in this model; the unconstrained optimum is outside the original feasible set.

## st_test6

Input SHA-256: `3255e6388040e6bd1889ed5137ef16b6fd959783fefed830d93691bd5da36f67`.

The objective has `50*x_i^2` for every coordinate and linear coefficients

`[48,42,48,45,44,41,47,42,45,46]`.

The Boolean unary coefficients are therefore

`[98,92,98,95,94,91,97,92,95,96]`.

Its unique unconstrained minimizer is the all-zero point, with value zero. The five original upper row sides are `[-4,22,-6,-23,-12]`; all row expressions have zero constant. The zero point violates rows 0, 2, 3 and 4, while it satisfies row 1. Again, no alternate unconstrained optimum can repair this violation.

## Bounded conclusion

The unchanged measured node counts are consistent with ordinary fallback after original-witness refusal, and also with an earlier route completing before this hook. The available evidence does not distinguish these paths. There is no concrete cap, witness-ownership or source-admission bug exposed by these three literal inputs. They fail the successful feature contract for a mathematical reason: each unique unconstrained minimizer violates original constraints.

A constrained optimizer could in principle seek a different feasible point, but it would require a new constrained optimization contract and proof, not a simple correction to this unconstrained-attainment shortcut. These three cases therefore do not expose a simple justified implementation improvement within the measured feature. This assessment makes no policy or outcome recommendation and does not reopen qualification.
