# Deployment contract: one optimum is not all feasible or all optimal solutions

Status: requirements for future native integration, not an implemented native plugin.

The current dominance/transport/coverage certificates preserve the optimal value and at least one original-feasible optimizer for the single minimization objective. They do not preserve every feasible point, every tied optimum, or the original solution-pool distribution. This distinction already appears in the R129 theorem and must remain explicit when judging the user's no-drawbacks goal.

A future native integration must respect the solver's dual-reduction/solution-enumeration contract. Disable these reductions when the task requires all feasible or all optimal solutions, preserves a particular solution pool, or uses additional objectives/preferences not included in the verified objective. Reoptimization after an objective or constraint change requires rebuilding/revalidating every affected proof; old objective-dependent deletions are not permanent feasibility facts.

SCIP documents separate strong and weak dual-reduction controls:
https://scipopt.org/doc/html/PARAMETERS.php
SCIP's symmetry documentation explicitly describes removal of feasible solutions while retaining a symmetric representative:
https://www.scipopt.org/scip/doc/html/SYMMETRY.php
PaPILO's public parameters distinguish reductions that never remove optimal solutions from unrestricted dual reductions:
https://github.com/scipopt/papilo/blob/main/parameters.txt

The current pilots solve fresh explicit NL minimization models. They are not installed inside arbitrary SCIP sessions, do not claim to support enumeration/reoptimization modes, and do not bypass those native settings. All features remain OFF.

Irrelevant-model overhead is a separate requirement. A mathematical applicability proof does not make recognition, parsing, hashes or proof checks free. A future native design should reuse existing structural indices and invoke the specialist only on matching constraint events, rather than scan every model unconditionally. That is an engineering proposal, not a zero-wall-time theorem or a measured implementation.

Implicit constraints, lazy-constraint callbacks, decomposition-specific semantics and hidden objectives must be represented in the validity boundary before a native reduction can be trusted. The current explicit-model guard is not a blanket authorization to remove alternatives in foreign solver contexts.
