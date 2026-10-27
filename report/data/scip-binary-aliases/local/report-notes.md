# SCIP binary aliases and strict quadratic domination

Implementation: `/home/sgusev/worktrees/minlp-scip-aliases`, branch `feat/binary-aliases`, baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`, implementation commit `ada5977a9a83b4dfdf7958ef98eda272444d1eee`. Default-off candidate options: `presolving/binaryaliases/enabled=TRUE`. No PR or server run has been started by the author.

## Scope and relation to prior notes

This is a fresh native implementation of two rules that expose binary identities to SCIP's existing variable aggregation and reconstruction. It uses the R237–239 extremal-alias idea and the strong-bond mathematics from the Oct25 Discopt report, without copying their code. It does not implement the separate R226–236 finite network energy-cover algorithm, OBBT, parent-dual repair, flow witness repair, continuous coupled hulls, or quotient enumeration. Ordinary SCIP solves the reduced original model. No independent global bound is published by the plugin.

The two rules share the same binary-identity publication interface. Feasibility-implied endpoint identities can use additional original polynomial rows. Objective domination requires a complete unconstrained binary objective, including the live transformed objective and constraints. The polynomial restriction prevents the unsafe general nonlinear aggregation route identified in the old notes from entering this feature.

## Endpoint equality proof

Consider the original affine equality

`a_s x_s + Σ_(i!=s) a_i x_i = b`, with each participating `x_i ∈ {0,1}`.

For the non-selector sum define `L=Σ min(0,a_i)` and `U=Σ max(0,a_i)`. Suppose `L<U` and the two targets `b` and `b-a_s` equal `L` and `U` in some order. A sum can attain `L` only when every nonzero positive coefficient uses `x_i=0` and every nonzero negative coefficient uses `x_i=1`; attaining `U` reverses those endpoints. Hence every participating nonzero variable equals `x_s` or `1-x_s`, with the orientation determined by the coefficient sign and target order. These identities hold at every feasible point, regardless of the objective or additional constraints.

The code requires exact singleton interval activity sums and exact target alignment. The cheap necessary gate `2|a_s|=Σ_all i |a_i|`, whose sum includes the selector, only selects candidates; it does not establish the theorem without the constant alignment. Duplicate variable coefficients are combined with enclosing arithmetic; an inexact sum declines. Explicit binary/integer declarations, global full binary boxes, and active, enabled, nondeleted, enforced, checked, nonmodifiable global source rows are required. Weakly implied continuous columns do not satisfy the discrete source contract.

## Strict objective domination proof

Let

`F(x)=c+Σ a_i x_i+Σ_(i<j) q_ij x_i x_j`, `x_i ∈ {0,1}`.

Set `s_i=2x_i-1`. Expanding gives

`4F = K+Σ H_i s_i+Σ_(i<j) q_ij s_i s_j`, where `H_i=2a_i+Σ_(j!=i)q_ij`.

Holding all spins except `s_i` fixed, its entire nonconstant contribution is `s_i(H_i+Σ q_ij s_j)`.

1. If `|H_i|>Σ_j|q_ij|`, the bracket has the sign of `H_i` for every other assignment. Every minimum therefore has `s_i=-sign(H_i)`.
2. If `|q_ij|>|H_i|+Σ_(k!=i,j)|q_ik|`, the bracket has the sign of `q_ij s_j` for every other assignment. Every minimum therefore has `s_i=-sign(q_ij)s_j`.

Both conclusions follow by a strictly improving single-spin flip when the relation is violated. Equality in either comparison proves nothing and is declined.

Substitute a proved fixing `s_i=t` by adding `t*q_ik` to each remaining field. Substitute a proved relation `s_i=t*s_j` by adding `t*H_i` to `H_j` and `t*q_ik` to each `q_jk`; the `q_ij` term becomes an irrelevant constant. Repeat on the reduced graph. Induction shows that every original minimizer obeys every generated identity. The native aggregation API publishes `x_i=x_j` or `x_i+x_j=1`; the fixing API publishes `x_i=0` or `1`. SCIP retains all original rows and owns solution reconstruction.

All coefficient extraction and substitutions use outward SCIP intervals. A fixing uses the lower absolute bound on its field and an upper bound on the sum of absolute edge weights. A bond uses the lower absolute bound on that edge and an upper bound on the remaining incident weights and field. Therefore every published strict inequality holds for the exact binary64 source coefficients despite extraction or substitution rounding. Correlations lost by interval arithmetic only make the tests more conservative.

## Objective-carrier and source contract

SCIP has a linear objective. The plugin recognizes a single current nonlinear row `p(x)+a*w` and a free continuous carrier `w` with nonzero transformed objective coefficient `c_w`. Every other current variable has the full binary box. The row must either be an equality or a correctly oriented one-sided epigraph/hypograph. The normalized minimized binary objective is `(-c_w/a)*p(x)+Σ c_i*x_i`, up to an irrelevant constant. The transformed objective is already minimized, including maximization sign conversion; direct binary objective coefficients are included.

The carrier must have no implied-integrality annotation and both global bounds infinite in SCIP's model semantics. This prevents a finite carrier bound from making a nominally unconstrained flip infeasible. The row must be enforced, checked, global and nonmodifiable. Fixed, aggregated, multiaggregated or negated variable owners decline this route because the standard fixedvar handler can retain their bounds outside the explicit rows. Local and global bounds must coincide. More than one current constraint declines this route, so a new transformed side constraint cannot be ignored. Active pricing, active Benders, unavailable interval rounding control, exact-solving mode, disabled aggregation, stopped solves, and disallowed strong dual reductions decline where relevant. The unconstrained objective route also refuses unknown no-constraint-object handlers and active counting mode, in addition to native cliques, implications, variable lower/upper bounds and original/global/local domain holes: these can restrict the cube without appearing as explicit constraints. The source guard checks both retained original and current expression syntax. Supported operators are values, variables, finite sums/products and nonnegative integer powers; polynomial degree is limited to three for alias scope, and quadratic binary expansion for strong bonds. A child is validated before zero-coefficient or zero-power simplification. Unsupported logs, division, negative or fractional powers and hidden domains decline.

Limits: at most 2,049 current variables, 60,000 captured monomials, a four-million operation charge and recursion depth 128. Exhaustion or uncertain arithmetic returns to ordinary SCIP before any identities are published. A full binary cube is the essential condition for objective flips; endpoint identities have separate feasibility authority.

## Local validation

Targeted native build and tests:

```
cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases --target scip unittest-presol-binaryaliases -j 4
LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib /home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases/tests/presol/unittest-presol-binaryaliases --verbose
python3 /home/sgusev/work/minlp-campaign/binary-aliases/run_local.py
```

The Criterion suite has 28 contracts, including 112 exhaustive three-bit quadratic minimization/maximization cases, direct binary objective terms and a scaled carrier, endpoint equality and complement identities, exact constant alignment, tied dominance, extra original and transformed side constraints, finite carrier bounds, unsupported nonlinear syntax and a domain under a zero multiplier, active pricing, modifiable rows, custom no-constraint-object handlers with correct variable locks, counting mode, bounded inactive aggregate owners, implied-integral carriers, maximization orientation and feature-off behavior. All pass on the final reviewed source; `inactive-owner-criterion.log` records the 28-contract run.

The local runner uses `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1` and nonbinding `limits/time=1000`. It repeats each build twice and compares status, objective, bound, nodes and every printed LP iteration count. `nvs04`, `gear`, `autocorr_bern20-03` and `nvs09` reproduce identically across all four arms. Raw logs and structured values are in `local-results.json`. Only the candidate setting differs; the baseline settings file omits the feature's unknown parameter.

The exact planned candidate option activates on `chimera_k64ising-01`, `chimera_k64ising-02` and `ising2_5-300_5555`, with 1,007, 1,042 and 263 native aggregations. All three activation targets maximize their original objective, so the printed primal bounds are below their optima and dual bounds above them. One-node partial results have bounds and objectives consistent with MINLPLib references. Two further complete local runs of the Chimera cases attain the reference optimum 24.3, with 3 and 112 nodes. Complete-run settings use the same candidate option, both thread settings, node limit 100,000 and nonbinding time limit 1,000. These local runs establish activation and correctness only; no timing claims are drawn from them.

## Affected subset declaration

Declare before the decision run:

- Original unconstrained binary quadratic objectives represented by the single free native objective carrier, within the plugin's size/source limits. Include the entire 23-model metadata family whether or not a particular model has a dominant field or bond.
- Models within the size and polynomial-source limits containing a full-binary affine endpoint equality meeting the stated two-extrema theorem. A source-only census, with no optimization or result inspection, identifies these models before the decision run.

`affected.txt` and `affected.json` combine these structural lists. The census attempts source imports and transformations only; it does not solve models or select based on outcomes. It attempted 783 structurally selected imports; `fuzzy` failed in the reader with return code -2 and remains documented as unsupported, rather than claimed as an admitted model. All other full-set instances remain part of the side-effect view.

## Limitations

The strict rules are sufficient and need not find every useful binary relation. Interval uncertainty, unsupported polynomial representations, source/work limits and native aggregation restrictions can cause refusals. Endpoint equality aliases can duplicate reductions that ordinary SCIP eventually finds. The single-row domination route intentionally declines constrained objectives. Dynamic pricing/Benders, custom no-constraint-object handlers, counting-mode objective reductions, and exact-rational SCIP solving are outside scope. Unsupported handler ownership is explicitly refused rather than inferred from an empty constraint array. Component and local target results do not establish a whole-library speed gain; only the protocol decision run does. Interactions with other feature branches have not been measured.

A corrective owner-admission check supersedes implementation `d9dcaac10e269d251754b2542e6caa703174b857`: a legal custom `NeedsCons=FALSE` handler can require `x0+x1>=1`, install correct downward locks, and reject the unconstrained source optimum despite having no constraint objects. The prior branch still fixed both variables to zero. The committed regression preserves this counterexample and now verifies refusal plus the correct optimum 6. The earlier approved receipts are retained under `superseded-d9dcaac1/`; the subsequent metadata correction below supersedes that candidate too.

A second legal-API regression supersedes `7a9e750b134c45e718e8239c9491a3fbf0a2e193`. A valid earlier presolver replaces a bounded source variable `z in [0,1]` using its equality `z=x0+x1` and deletes the redundant defining row. The standard fixedvar handler retains `x0+x1<=1` through the inactive multiaggregated variable. The prior objective route nevertheless fixed both binaries to one for `F=-6*x0-6*x1+x0*x1`. The final route refuses inactive owners; the committed regression uses the equivalent scaling `z=0.25*x0+0.25*x1`, `z in [0,0.25]` and verifies no alias reductions and the correct optimum -6. The scaling keeps ordinary SCIP Debug bound checks within their accepted violation range; the production guard is unchanged. Original/global/local holes, local-bound differences and all-variable native metadata, including carrier metadata and implied integrality, are also refused. The exact original failure is preserved in `review-bounded-extra.c` and `review-bounded-extra.log`. The earlier approved packet is retained under `superseded-7a9e750b/`.

Final independent receipts `review-gpt-6.1-sol.md` and `review-independent.md` both approve exact `ada5977a9a83b4dfdf7958ef98eda272444d1eee`. Independent Release and Debug runs pass all 28 committed tests; the GPT reviewer also passes 29 scratch contracts including 176 exhaustive quadratic models and reruns the preserved unscaled bounded-owner probe, which now yields zero reductions. `manifest.json` binds their exact receipt hashes. The author has made no remote writes, workflow submissions or merges.
