# Separable expansion refusal: independent design audit

Audited baseline: discopt8740242d1688072bd9b444cc106a5b2370ccad86. This is a design/mathematical review, before implementation. No solver files changed.

## Correct contract

The guard may abstain from a particular separable-objective matcher; it grants no new objective bound, feasibility, or optimality authority. Its successful contract should be: the existing expanded matcher cannot return an accepted bound for this raw term. If the legacy traversal completes, it returns None. A stronger unconditional “the legacy call returns None” would be inaccurate for admitted terms that provoke an old RecursionError or inspection timeout—the historical motivation includes precisely such failures.

Insert it only inside expand_powers=True, after _exact_univariate_polynomial has declined this raw additive term, and before _expand_integer_powers_for_relaxation. A successful guard must return None for the entire lower-bound computation. Dropping only the offending term while retaining a bound from the rest would be wrong.

The raw term's enclosing scale at this callsite is only+1 or-1 from _flatten_additive_terms(expr,1.0,...); it is not a hidden arbitrary tiny multiplier. If future callers supply another scale or perform earlier scale folding, that contract must be rechecked.

## Baseline-specific requirements

1. The per-call distribution budget is1<<20. Require a conservative expanded-occurrence estimate at most this number. Otherwise the legacy integer-power expander may return an unexpanded multivariate square; the later _match_scaled_even_power can legitimately produce a bound. Mere mathematical nonseparability would then not prove refusal.
2. Contrary to an older concern, this baseline's simple separable matchers skip exact zero only. _accumulate_simple_term and the main terms loop use scale==0.0; _scaled_affine_lower_bound and polynomial accumulation do not discard tiny nonzero mixed coefficients. The1e-12 thresholds elsewhere concern reciprocal matching/denominator enclosures, not mixed monomial coefficients. An exactly represented2^-900*x0*x1 returns None in a direct baseline probe.
3. Division by a variable, function calls, vector/indexed variables, parameters, foreign variables, custom expression subclasses, and powers outside{0,1,2} should be inconclusive. Excluding division entirely is the simplest first implementation. Literal nonzero powers-of-two division is defensible only when the exact coefficient scaling is incorporated in all bounds.

## Mixed-difference proof

On admitted scalar polynomial syntax, compute a syntactic degree at most2. Let a_i=1 for even registered-variable indices and0 otherwise; let b_i=1-a_i, so a and b have disjoint support. Evaluate four lanes exactly: f(0),f(a),f(b),f(a+b).

For f(x)=c+g^T*x+(1/2)x^T*H*x, H symmetric, D=f(a+b)-f(a)-f(b)+f(0)=a^T*H*b. A nonzero D proves that at least one mixed coefficient joins the two supports. A zero D is inconclusive: different cross coefficients may cancel, or all cross coefficients may lie within a support. No claim of separability follows from a zero probe.

The exact algebraic language is closed over real inputs: finite dyadic constants, registered scalar variables, sum/difference/negation, multiplication, and powers0,1,2. Optional division must have a literal proved nonzero power-of-two denominator. Visit every child before applying zero-factor or zero-power simplification. This prevents unsupported/domain-sensitive syntax such as0*log(x) or(log(x))^0 from disappearing behind a numerical zero/one. Exact polynomial zero/cancellation is harmless; unsupported source syntax is not a proof.

## Exact rewrite envelope

At each source node retain degree and a nonnegative dyadic coefficient envelope N/2^d. Denominators of all expanded coefficients divide2^d, and the sum of their absolute numerators at that common denominator is at mostN. Variables use N=1,d=0. A finite constant uses its exact binary64 integer ratio. Align denominators and add envelopes for sum/subtraction; multiply envelopes and add denominator exponents for product; square for exponent2. Carry full child multiplicity even when a shared DAG child is memoized once.

Keep N at least1, even for identically zero nodes. Otherwise a zero factor could erase a huge inner envelope, yet the legacy traversal would still fold/reassociate those huge factors before reaching the zero. Every node must independently satisfy N<2^53 and d<=900. The lower denominator guard places each nonzero admitted coefficient above binary64 underflow. The numerator bound ensures every admitted coefficient, signed partial sum, product, and combined affine-atom coefficient is exactly representable. The same envelope covers the legacy fold's exact Fraction aggregation followed by float conversion; no rounded integer-looking coefficient is accepted as evidence.

These conditions are intentionally conservative. Common-factor cancellation or normalized fractions can make actual coefficients much smaller than the envelope; refusal is inconclusive rather than an excuse to loosen the guard. Never turn the exact lane difference into a floating residual before testing it.

Power0 needs special attention: its result degree/envelope may reset to0/1, but its child still must have completed all independent syntax/range checks. For optional power-of-two division, update the signed lane numerators and dyadic denominator consistently; reject if any numerator/denominator limit is exceeded, including tiny reciprocal/huge divisor cases.

## Why this specific matcher must decline

After an affordable complete expansion, a degree-at-most2 polynomial in this grammar consists only of constants, affine terms, pure univariate powers and mixed quadratic monomials. The exact envelope ensures rewriting cannot erase the nonzero mixed-difference witness. Thus at least one mixed quadratic term survives.

A mixed product with two distinct registered scalar variables fails _match_scaled_monomial and the affine walker. It cannot match x*exp(x) or cosine because function syntax was excluded. It cannot be a nonconstant reciprocal because that syntax was excluded. A genuinely multivariate square would be accepted by the even-power matcher if retained, which is why expansion mode and the distribution-budget premise are necessary. In the admitted degree2 grammar, surviving pure-product powers can only be univariate: squaring a product of two variable-bearing factors would have syntactic degree4 and is excluded.

SumOverExpression is opaque to some legacy distribution routines. If supported by the guard, its children must all pass the same syntax and envelope checks, and the occurrence estimate should sum them conservatively. Opaqueness can leave additional unsupported shapes, which only strengthens refusal. Do not assume the legacy distributor expands a SumOver node merely because the guard evaluated its terms.

Raw terms are checked separately by the baseline. Cancellation between distinct raw terms does not rescue the matcher: it refuses on the first unsupported raw term. Consequently a term-level successful witness is sufficient even if the whole objective's cross terms cancel. This is specifically a property of the inspected matcher, not a claim that the entire objective is nonseparable.

## Bounded traversal and ownership

A memoized iterative postorder evaluator can bound unique nodes, pending edges, and integer sizes. It must detect cycles; a repeated pending occurrence of a shared child is not itself a cycle if that child has not entered the active ancestor chain. Cached summaries are immutable. Sum every child occurrence, including duplicates, when computing parent envelopes/occurrence counts. Do not mutate model nodes, child coefficient maps, variable ordering, or shared expression structures.

Policy gates such as32–128 registered scalar variables, occurrence count at least4096, and a small traversal cap select where work is plausibly saved; they have no proof authority. A guard returning False must retain the legacy path unchanged. Expansion-size saturation should occur before giant integer exponentiation, although the proof grammar already caps exponents at2.

## Targeted independent probe

Command:

    /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/separable-refusal/audit_probe.py

The probe generated300 small random scalar quadratic expression DAGs with exact dyadic coefficients (seed20261027), applying product/square and occasional division by2. Of these,221 had a nonzero four-lane witness under the prior envelope helper. Every one returned None from the baseline expanded matcher; none raised RecursionError. A separate2^-900*x0*x1 probe returned None. This probe checks baseline behavior and does not replace the proof, establish large-expression activation, or review future implementation code.

## Inspected sources

- Baseline python/discopt/_relax/milp_relaxation.py: _expand_integer_powers_for_relaxation around2810; exact univariate parser2900; raw additive flattening3160; monomial matcher3206; affine bound3366; separable matcher3581.
- Baseline python/discopt/_relax/term_classifier.py: _distribute_mul551; distribution budget around820; affine folding1080–1240; _distribute_unbudgeted around1370.
- Idea-only prior: solver_improvements/consolidated/discopt/python/discopt/_relax/separable_refusal.py and report/chapters/17-remaining-variants.tex25–110. The current feature must be written fresh.

## Initial fresh-code spotcheck

Inspected the newly authored helper and gated hook read-only. No mathematical blocker was found in the current degree/occurrence/dyadic summary recurrence, power-of-two division normalization, active-stack cycle handling, shared-child multiplicity, or early returnNone hook.

A second external probe, current_guard_probe.py, generated30 balanced64-term affine products/squares with dyadic coefficients and occasional division by2. All30 were admitted by the fresh guard; every corresponding unmodified baseline expanded matcher returnedNone. The probe imported the fresh helper by file path and the unchanged matcher from the frozen baseline environment, so it did not accidentally compare the new early return against itself.

The guard's variable policy currently counts32–128 registered variable objects, while requiring every referenced variable to be scalar. Documentation should preserve this distinction rather than claim that every registered variable must be scalar.

This design spotcheck does not replace two independent reviews of the final committed feature SHA. The remaining wording caveat about legacy recursion failure versus literal returnNone still applies.
