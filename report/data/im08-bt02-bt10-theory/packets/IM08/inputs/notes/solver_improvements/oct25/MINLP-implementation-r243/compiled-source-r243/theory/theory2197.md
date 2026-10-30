# R140: interface-preserving local dominance inside a larger MINLP

Status: derived only. No component extractor, native fixing integration or experiment.

The current prototypes solve an entire admitted at-most-one model. A potentially broader use is a certified reduction inside a larger model, without solving its unrelated nonlinear part.

Partition variables into a local component's private variables x and interface/outside variables (z,w). Suppose:
- Every constraint involving private variables is included in the local component proof.
- All remaining constraints depend only on (z,w).
- The objective is F(z,w) plus a local cost f_i(x,z) for alternative i.
- At every feasible local state with alternative i, a checked replacement chooses alternative j and private variables x' while leaving z and w UNCHANGED.
- The replacement preserves every local constraint and does not increase the local cost.

Then the replacement is valid for the full MINLP: outside constraints and F are unchanged. A locally dominated alternative can be eliminated globally while preserving at least one full-model optimum, regardless of nonconvexity or complexity of the outside problem. A strict version can exclude only nonoptimal points under R139's conditions.

This is why identity dominance has a compositional advantage over reflection. A reflection that changes an interface state z can violate outside constraints or change F(z,w). It is NOT a valid local reduction merely because the local h is even. Such a transport is safe only if z is private, or the entire affected outside model is proved invariant/compatible too.

An extractor needs an exact incidence boundary: inspect every occurrence of private variables in the complete objective and constraints, reject hidden/lazy/decomposition semantics outside the contract, and bind the local proof to the current full-model version. A declared list of component rows alone is insufficient if another row references an eliminated private variable.

For an at-most-one component with an exact resource balance, each private activity pattern fixes throughput. Identity replacement can then be checked pointwise over the interface domain without minimizing the outside F. R131 multiplier certificates could cover multiple interface variables. Whole-model direct scalar solving is not required.

A future native experiment could compare verified binary fixings from such a component with native presolving on a model containing additional unrelated nonlinear constraints/objective terms. The fixing is an objective-preserving dual reduction, not a globally valid feasibility cut. Native dual-reduction settings and solution-enumeration requirements must be respected.

Potential gain: make the theory useful in heterogeneous models rather than only complete synthetic templates. Potential cost: incidence extraction and local proof construction. Reusing existing solver incidence structures is important; no zero-overhead claim or implemented recognition is established.
