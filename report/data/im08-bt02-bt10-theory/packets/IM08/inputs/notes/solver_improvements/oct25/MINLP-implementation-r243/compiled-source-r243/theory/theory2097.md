# R127: an at-most-one activation constraint removes the Lagrangian gap by enumeration

Status: derived only, unimplemented and untested. This is a direct structural alternative to dual relaxation, not a claim that arbitrary nonconvex duality gaps disappear.

Assume nonnegative activities, positive resource weights, activation x_i<=M_i*b_i, an exact resource balance sum w_i*x_i=R, and at most one binary b_i on. For R>0, exactly one activity is on. For each candidate i:
  b_i=1, x_i=R/w_i; all other b and x are zero;
  y_i=(R/w_i)*z; all other products are zero.
A candidate exceeding its activity cap is infeasible.

Every ordinary extra linear row in x,y,b,z then becomes an affine constraint in the SINGLE shared state z. Original variable bounds also reduce to interval restrictions or constant feasibility checks. Their exact intersection gives a closed state interval, a singleton, or an infeasible candidate. Nonredundant product bounds can be handled here rather than rejected, since the active product is linear in z.

The objective becomes h(z) plus an affine state term and fixed activity-cost values. If h has degree at most four, each candidate is a rigorously solvable scalar polynomial problem. Enumerate at most n candidates and take the minimum certified lower and feasible upper values. All discarded candidates require checked infeasibility of their state interval; skipping an inconvenient candidate would be unsound.

For R=0, every activity is zero but there may be no binary on or one empty-on binary. Enumerate those n+1 patterns because fixed charges and extra binary-dependent rows can matter. This is distinct from silently setting all binaries off.

This exact reduction does not need concavity of the activity cost at the fixed throughputs; it needs reliable evaluation/enclosures there. A first implementation may retain the current positive-power reader scope, but that is an implementation restriction rather than a requirement of the enumeration theorem. Unequal effective activity capacities can also be checked candidate by candidate in principle.

The two-item K=1 dual-gap example is solved directly by this enumeration: the extra x0>=1 excludes the x1-only pattern, leaving x0=2. No multiplier search or convexified mixture is required. Whether the implementation is faster than native presolve on such a tiny case remains unknown.

Important limits: interval rather than equality resource bounds leave an extra continuous degree of freedom; K>1 does not inherit this one-dimensional reduction; nonlinear omitted rows need separate substitution/domain proofs. Original full-model binding, complete candidate coverage and exact state-interval reconstruction are mandatory.
