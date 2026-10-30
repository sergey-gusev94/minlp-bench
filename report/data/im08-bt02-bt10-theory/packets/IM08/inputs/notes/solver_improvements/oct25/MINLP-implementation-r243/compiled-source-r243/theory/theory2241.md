# R127 scope extension: unequal capacities do not invalidate at-most-one proofs

Status: derived earlier in R127; a dedicated reader extension is now being tested. This is implementation of an already identified scope, not a new novelty claim.

The general multi-active assignment method required equal effective weighted capacities. That assumption was inherited by the first K=1 reader, but the K=1 theorem does not need it. Positive exact resource fixes candidate i's throughput at R/w_i independently of every capacity.

For each activity, check R/w_i against its own activation/variable upper bounds. A too-small candidate is infeasible and can be fixed off. Feasible candidate product bounds still define its exact state interval. Existing identity cost-difference and fixing-strength proofs then apply unchanged.

The dedicated data contract should store per-activity resource capacities, not reuse the general assignment's shared H/full/residual semantics. A distinct admission status prevents accidentally feeding heterogeneous-capacity data into a solver whose proof assumes homogeneous capacities.

An all-too-small family may be globally infeasible, but the current local-fixing pipeline can conservatively decline until its separate infeasibility-return contract is implemented. Zero resource and more than one active activity remain outside the current pointwise component scope.

The expected value is broader applicability to unequal equipment capacities, not automatically faster solving on previously admitted models. Original-data binding, complete domains and all incidence checks remain mandatory.
