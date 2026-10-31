# Direct proof and scope

This is the implementation author's mathematical argument for an unreviewed
candidate. The accepted independent source-disposition review supplies the
historical theorem's scope; it does not approve this new code.

Let the supplied problem have objective

`Q(x,y) = offset + sum_i (h_i*x_i^2 + c_i*x_i + f_i*y_i)`,

domains `y_i in {0,1}`, `0 <= x_i <= U_i*y_i`, and coupling
`r(x) = x_s - sum_feeds(a_i*x_i) - d <= 0`.
This port requires rational `h_i>0`, `U_i>0`, and `a_i>0`. The coefficients
`c_i`, `f_i`, `d`, and `offset` may have either sign. The captured extra rows
are affine constraints, and may further restrict this feasible set.

For any rational `lambda >= 0`, feasibility gives
`Q(x,y) + lambda*r(x) <= Q(x,y)`. Each independent tilted block has minimum

`m_i(t) = min(0, f_i + min_{0<=x<=U_i}(h_i*x^2 + (c_i+t)*x))`.

The first candidate is off: `(x,y)=(0,0)`. On the active interval, derivative
`2*h_i*x + c_i+t` has a unique zero. A quadratic with positive curvature
minimizes on the closed interval at zero, capacity, or its stationary point
when that point lies in the interval. The kernel evaluates all these
candidates exactly. Active zero `(0,1)` contributes `f_i`, which matters for
negative fixed charges; off and active zero cannot be conflated. Endpoints
also handle the clipped stationary point outside the interval. Ties require
no unique argmin and either feasible selector may attain the minimum.

Expanding the Lagrangian gives feed tilt `-lambda*a_i`, sink tilt `lambda`,
and constant `offset-lambda*d`. Thus

`L(lambda) = offset-lambda*d + sum_feeds m_i(-lambda*a_i) + m_s(lambda)`

is the exact minimum of the independent-block Lagrangian. Consequently,
`L(lambda) <= Q(x,y)+lambda*r(x) <= Q(x,y)` for every feasible point of the
supplied problem, including all extra rows. A returned floor is valid even
when extra rows exclude its minimizers, or when the feasible set is empty.

The checker independently recomputes this floor, validates every selector and
continuous interval, checks the coupling and every supplied extra row, and
recomputes the original supplied objective with its offset. Only exact equality
`Q(x,y)=L(lambda)` yields a certificate. This proves global optimality of that
point for the supplied problem. The checker also explicitly checks
`lambda*r(x)=0`, which is already implied by equality in the bound chain.
No convexity of the binary feasible set, dual maximization, or strong duality
is assumed. All proof guards use explicit exceptions or comparisons, with no
Python assertions in the kernel.

The all-on producer sets each feed to capacity and the sink to
`t=d+sum(a_i*U_i)`, with all selectors one. It declines if `t` is outside the
sink's closed interval. When `t<U_s`, it tries
`lambda=-(2*h_s*t+c_s)`, including at `t=0`. This is a proposal only. When
`t=U_s`, it tries the lowest value in the following interval:

`low = max(0, max_i((2*h_i*U_i+c_i)/a_i),`
`                 max_i((h_i*U_i^2+c_i*U_i+f_i)/(a_i*U_i)))`

`high = min(-(2*h_s*U_s+c_s), -(h_s*U_s^2+c_s*U_s+f_s)/U_s)`.

The derivative inequalities make capacity minimize each tilted active
quadratic; the value inequalities compare that capacity choice with off.
All denominators are strictly positive under the admitted assumptions.
An empty interval or negative proposed multiplier declines. Every candidate
still passes the independent floor and complete feasibility/equality replay.
The producer does not assume that stationarity alone establishes optimality.

Concrete limitations are part of this contract. With one feed `h=1,c=f=0,U=2`,
sink `h=1,c=f=0,U=1`, `a=1,d=0`, saturation proposes an impossible sink flow
2, while the all-zero feasible point has the global value zero by sums of
squares. With feed `h=1,c=f=0,U=a=1`, sink `h=1,c=2,f=0,U=2`, and `d=-1`,
the saturated sink is zero and the derivative proposal is negative; nevertheless
`lambda=2` certifies the saturated feed and zero sink with value 1. The
explicit certificate API covers that witness without broadening the producer.

Extra-row counterexample: feed `(h,c,f,U,a)=(1,0,0,1,1)`, sink
`(h,c,f,U)=(1,-6,0,3)`, `d=offset=0`. At `lambda=4`, the relaxed floor is -4,
attained by both flows one. Adding `x_feed<=0` leaves this relaxation floor
unchanged but forces both flows zero; the restricted optimum is zero.
The certificate must fail full feasibility. Binding the new row without
checking it would be insufficient.

The independent tiny test reference enumerates at most three total blocks.
For each fixed selector mask and lower/upper/free coordinate face, it considers
inactive or active coupling. The inactive free coordinates solve
`x_i=-c_i/(2*h_i)`. With active coupling coefficients `r_i` and fixed-bound
coordinates, solve
`lambda=(sum_fixed r_i*x_i - d - sum_free r_i*c_i/(2*h_i))`
`       / sum_free(r_i^2/(2*h_i))`,
then `x_i=-(c_i+lambda*r_i)/(2*h_i)`. If no coordinate is free, an active
face needs exact coupling equality. Positive curvature ensures that a minimum
on each selector polytope lies among these candidates: choose its minimal
coordinate face; its free coordinates either have zero gradient or satisfy
the active affine row's KKT equation. Bound multiplier signs need not be
filtered, because extra enumerated points are still feasible and cannot beat
the actual minimum. Checking all feasible candidates gives an independent
reference without using the kernel's separable minima or proposal formulas.
These tests are authored but unrun.
