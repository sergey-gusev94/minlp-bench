# Algebraic topic scope audit

Retain all twelve implementations below. Each publishes a theorem-backed optimum, fixing, infeasibility certificate, valid cut or equivalent formulation. No method in this subset relies on uncertain theory or an incumbent-only improvement rule.

| Topic | Guarantee | PRs |
| --- | --- | --- |
| integer-quadratic | Complete exact ellipsoid enumeration certifies a global optimum; interrupted search publishes no partial bound or fixing. | https://github.com/sergey-gusev94/discopt-dev/pull/4; https://github.com/sergey-gusev94/scip-dev/pull/3 |
| integer-energy | The exact graph-square/separable lower bound proves a row contradiction. It publishes infeasibility only when the strict contradiction is certified. | https://github.com/sergey-gusev94/discopt-dev/pull/1; https://github.com/sergey-gusev94/scip-dev/pull/8 |
| finite-energy-cover | A proved necessary finite cover is optimized completely; original-model attainment or a complete filtered scan establishes global optimality. Suggested centers alone have no authority. | https://github.com/sergey-gusev94/discopt-dev/pull/15; https://github.com/sergey-gusev94/scip-dev/pull/12 |
| integer-aggregate-row | Exact rank-one identities and integer square roots derive affine necessary-row consequences. These are valid cuts, not an incumbent-search heuristic. | https://github.com/sergey-gusev94/discopt-dev/pull/20; https://github.com/sergey-gusev94/scip-dev/pull/20 |
| diagonal-attainment | A Jensen inequality proves diagonal attainment; strict rigorous interval separation certifies the unique global optimizer used for native fixing. | https://github.com/sergey-gusev94/discopt-dev/pull/3; https://github.com/sergey-gusev94/scip-dev/pull/7 |
| finite-log-images | Discopt independently validates exact residual lower bounds, original point feasibility and the requested gap. SCIP installs a mathematically redundant finite-image graph and retains ordinary solver result authority. | https://github.com/sergey-gusev94/discopt-dev/pull/12; https://github.com/sergey-gusev94/scip-dev/pull/11 |

Finite-energy-cover center proposals and finite-log multiplier/primal suggestions are explicitly untrusted. The independent exact certificate supplies publication authority. A finite work cap changes admission, not the truth of an accepted consequence.

Evidence and input hashes: `algebraic-methods-scope.json`. No tests, solves, source/report changes or PR actions.
