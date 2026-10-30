# R144: prove the local reduction, not an unnecessary local global optimum

Status: derived; direct pointwise-certificate implementation is the next test priority.

R140 currently reuses a complete local scalar optimization certificate to justify binary fixings. That certificate includes scalar minimizations, a local optimum bound and a local primal witness. None of those is necessary for the actual accepted action: an interface-preserving replacement of one alternative by another.

The minimal mathematical obligation for a fixing is:
1. Complete private-variable incidence boundary and original-data binding.
2. Complete source/target feasible domains under the admitted local structure.
3. A feasible identity replacement at every source state.
4. A nonincreasing local objective difference, with rigorously checked root facts.
5. A retained replacement target (or checked acyclic coverage chain).

No local scalar objective minimum, optimizer, gap or local full-vector witness is needed. The full-model solver still computes the actual global bound and solution after the verified fixings. Dropping irrelevant optimization work does not weaken the reduction proof if all five obligations remain independently checked.

For positive exact resource and K=1, candidate throughput is fixed. Candidate domains follow from original state/product bounds; scalar costs are affine in state plus fixed-throughput power constants. R142 sparse shared-root differences can therefore certify the reduction directly.

Infeasible local patterns may also be fixed off with a complete domain proof. If every pattern is infeasible, a separate full-model infeasibility contract would be needed; an initial prototype should simply decline rather than invent a point or objective.

This is proof-obligation specialization, not a new global optimization theorem. Its expected benefit is avoiding unnecessary scalar solving and duplicate local optimality checks. Extraction, root enclosures, model binding and native search effects still cost time, so only matched experiments can establish a speed benefit.
