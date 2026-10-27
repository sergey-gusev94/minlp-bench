# Exact Boolean structural solver: independent theory audit

Scope: an optional exact objective solver, with no partial reduction committed to the ordinary model. This note is a design audit, not a review of the later implementation.

## Minimal robust implementation

The strongest coherent first route is exact source polynomial recognition, strict quadratic dominance reduction, and a bounded exact live-frontier dynamic program. The same DP also handles higher-degree polynomial terms directly. A forest is a small-frontier case when a suitable ordering is chosen; count compression and Fourier quotient methods can remain separate until ordinary frontier coverage concretely requires them. No speculative portfolio is needed to make this route useful.

The prior strong-bond implementation reported public Ising proof gains. Its 44-case, 132-call-per-arm additional panel reports optimality counts 24 to42 and worker seconds754.0 to597.5; a bqp500-9 incumbent regression is retained. These old observations are prioritization evidence only. The current MINLPLib full set contains ising2_5-300_5555 and chimera_k64ising-01/-02, but their recognition/activation has not been checked here. Previous live-frontier results identify sporttournament16/18/20/24; lowreach/reach work identifies autocorr_bern20-05,25-13,25-25,35-18. Every such model still needs a current structural admission check.

## Exact source contract

Interpret each stored finite binary64 literal as its exact dyadic rational. The accepted grammar is constants, owned variables, addition, subtraction, multiplication, division by a proved nonzero scalar, and bounded nonnegative integer powers. Repeated binary factors collapse because b^k=b for k>=1. Reject foreign references, cycles, nonfinite literals, unsupported operators, mutable/live parameters without a checked solve snapshot, and source domains not proved globally valid.

Inspect children before simplification. Algebraic cancellation must not erase the domain restriction in 0*log(x), log(x)^0, or0/(x-x). Unsupported syntax remains unsupported even when its expanded numerical coefficient would vanish.

Use a fresh owned dictionary for each wide sum and mutate only that accumulator. Cached child maps remain immutable. Charging the incoming coefficients once changes disjoint k-term accumulation from quadratic copying to linear map work. Intermediate operation/term/rational-bit caps must still be checked before cancellation propagates.

For a simple exact integer route, require all source coefficients integral and sum of absolute coefficients (including the constant) strictly below2^53. Then every partial assignment cost is a subset sum of the source coefficients, hence lies in binary64's consecutive-integer range and has no signed64 overflow. If supporting a common dyadic scale instead, scale exactly and check representable public objective/bound conversion explicitly; integer-looking rounded coefficients are insufficient.

## Strict quadratic dominance, derived independently

For F(x)=c+sum a_i*x_i+sum_(i<j)q_ij*x_i*x_j, put s_i=2x_i-1. Then4F=K+sum H_i*s_i+sum J_ij*s_i*s_j, where J_ij=q_ij, H_i=2a_i+sum_(j!=i)q_ij, and K=4c+2sum a_i+sum q_ij. All arithmetic is exact.

If |H_i|>sum_j|J_ij|, every minimizer has s_i=-sign(H_i). A point violating this sign improves when s_i flips: the field decreases by2|H_i| while all incident edges can increase by at most2sum|J_ij|.

If |J_ij|>|H_i|+sum_(k!=i,j)|J_ik|, every minimizer has s_i=-sign(J_ij)*s_j. Flipping a violating s_i decreases that edge by2|J_ij| and can increase the other terms by at most twice the right side. Strictness is essential; ties provide no every-optimum conclusion.

For a fixed s_i=a, update K+=a*H_i and H_k+=a*J_ik, then delete i. For a relation s_i=a*s_j, update K+=a*J_ij, H_j+=a*H_i, J_jk+=a*J_ik for k!=i,j, then delete i. Parallel edges combine exactly; zero edges disappear. Every accepted substitution preserves every global optimum of the current residual, and residual cost equals original cost for every lifted assignment. Store the relation and replay substitutions backwards, when the parent spin is already known. A work/deadline stop authorizes no completed optimum.

## Live-frontier dynamic program, derived independently

Choose an order. Charge each monomial when its last variable is introduced. After stage t, retain precisely the introduced variables that occur in a term whose last variable is later. A state records their bit values; its cost is the minimum sum of already charged terms over all histories with that state.

At the next stage, try the new bit0 and1, add all terms ending at that variable, then forget coordinates absent from all future terms. Histories reaching the same retained state have identical possible future contributions, so the smaller exact cost dominates. This proves the invariant by induction. At the final empty frontier, the single state plus the constant is the global minimum. A stored predecessor and introduced bit reconstruct the original binary assignment.

Predict the maximum joint frontier width and sum of state transitions before allocation; cap state count, total work, terms and traceback storage. Try natural/reverse or a bounded graph ordering only when these scans themselves fit a cap. Refusal gives no bound or certificate. Poll an absolute deadline in expansion, planning, reductions and every DP stage; charge all optional work against the solve budget.

## Side constraints and publication

Strict dominance is an unconstrained-objective argument. It cannot justify permanently fixing a constrained model: its constrained optimum may violate an unconstrained dominance relation.

There is a safe broader publication rule. Fully solve the objective over the complete binary box, obtain exact minimum m and an attainer x*, and independently verify x* against every original constraint and variable bound. The original constrained optimum is at least m, and feasible x* attains m, so it equals m. If x* is infeasible, decline and leave the original solver unchanged. A partial reduction or a feasible nonoptimal residual point does not satisfy this rule. A stricter recognizer admitting only unconstrained binaries and a checked objective-variable defining row is simpler and easier to review.

For an objective auxiliary, prove exactly the binding side and coefficient sign, reconstruct its value, and check all original bounds and rows. Normalize maximization to minimization exactly and reverse the public bound direction correctly. Numeric original-model verification is separate from symbolic polynomial identity; if ill-conditioned source evaluation disagrees materially, refuse rather than relaxing tolerances. No native dual-proof claim follows merely from returning a checked feasible point.

## Targeted mathematical checks

An independent exhaustive script generated100 integer spin models at each dimension1 through7 (seed20261027). For all456 admitted field/edge dominance implications, every full-enumeration minimizer obeyed the proposed relation and every violating assignment strictly improved under the prescribed one-spin flip. This is a boundary/regression aid, not a substitute for the proof above.

## Local antecedents inspected

- solver_improvements/oct25/discopt-source-tip-from-d98a7460-01dd94761d82/discopt/docs/performance-research/developments.pdf, section66, pages205–207: strict strong-bond reductions, exact wide-sum accumulation, adverse outcomes and scopes.
- solver_improvements/unpacked/discopt-latest/discopt/docs/performance-research/exact-binary-expansion.tex: cancellation counterexample, exact source identity, coefficient-error enclosure and integral publication.
- Same directory binary-frontier.tex: direct monomial live frontier, original-model publication and bounded work.
- Same directory binary-count-forest.tex: interaction-type count forest; useful broader variant, no public activation in that panel.
- Same directory binary-orbit-sections.tex and binary-cut-rank-trellis.tex: exact Fourier flip symmetries/trellises; established mathematics, extra recognition cost and limited public benefit.
- solver_improvements/unpacked/r73/research/low_reach_exact.hpp: complement-quotient recurrence audited as a more specialized path; fresh ordinary frontier is simpler to derive and verify.
