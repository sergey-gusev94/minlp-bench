Latest final review: [bounded midpoint extension](review-gpt-6.1-sol-midpoint.md), approved at `a6a7e1078063bbf381527bbad86020be07c19d14`. The predecessor whole-feature review is preserved below and is supplemented by that complete meaning-delta receipt.

# Independent whole-feature review: discopt finite energy cover

Reviewer: GPT gpt-6.1-sol, independent of the implementation author and the other whole-feature reviewer. No production source or committed tests authored or edited by this reviewer.

Verdict: APPROVED as a complete code/mathematics review at `725f4bb22c887c62e1698da3d1cf45f8829afb2e`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. No blocking finding remains. This receipt is not limited to the carrier lemma or the final guard diff: it covers the entire implementation, all routes and their integration. It is preparatory review, not root-ready authorization, publication approval or benchmark dispatch.

## Whole-review scope

Read the complete implementation in `python/discopt/_relax/finite_energy_cover.py` (original 952-line feature plus final publication guard), full baseline-to-feature changes to solver integration, tuning and result provenance, committed tests, mathematical chapter and all three proof notes. Reviewed the initial full feature at `49d633a3` and the complete `49d633a3..725f4bb2` correction. Implementation SHA-256: `a98f12e2f1dea3204ab9ae2fb17826b2c18f27bb8664a008c7ffc56f5575feb5`.

## Independent mathematical conclusions

**Unique integer resource point.** A positive univariate quadratic is minimized on a closed integer interval by its clamped vertex floor/ceiling. Exact ties correctly refuse. Convexity makes a feasible adjacent neighbor the best alternative; missing alternatives mean a singleton interval. If resource slack is smaller than every alternative gap, any changed integer coordinate violates the necessary resource row. The implementation's extra exact 1e-6 margin is conservative. Full original feasibility is still required; failure of the sole point gives no published result.

**Stronger four-cycle threshold.** For an integral balanced displacement, every nonzero support vertex has degree at least two. In a simple bipartite graph a nonempty support with at most five edges must be a C4: two components need at least eight edges; four vertices force K2,2; five vertices with minimum degree two force all six K2,3 edges. On a C4 the balance equations force one common nonzero integer amplitude. Magnitude at least two costs at least 4*E4, while any other support has at least six nonzero edges and costs at least E6. Thus strict B<min(E6,4*E4) leaves exactly the necessary cover of the center and signed unit C4 moves. Infinity conventions, disconnected graphs, distinct-edge weight sums and both strict boundaries are correct. This is a full independent derivation of the stronger 4*E4 threshold.

Exact vertex potentials for the resource gradient annihilate its linear term on every balanced displacement. The center checks, positive diagonal weights and energy computation correctly establish that resource inequality. A stationary integral center or an exactly verified integer box midpoint is sufficient; unsuccessful proposals safely refuse.

**Implicit and explicit optimization.** In the separable case each oriented rectangle separates into two column contributions, with two corresponding energy contributions. Sorting second-column energies gives the full eligible prefix. Because one column ID is forbidden, its two smallest objective entries suffice, including ties. Both orientations and the center are represented. This is a complete necessary-cover lower bound. An original feasible attainer proves global optimality. Otherwise the explicit scan checks all admissible signed rectangles and original rows; it may stop early only upon attaining that already complete lower bound. General quadratic changes use the exact gradient, diagonal terms and all cross terms on the four changed coordinates. Higher feasible values require full scan completion.

**Binary chord cover.** Exact signed row scaling establishes a directed incidence representation with one positive fixed amount per binary edge. Consistency is checked around all cycles. A spanning forest leaves at most eight binary chords. Every feasible assignment appears in exactly one chord choice, and leaf elimination uniquely determines each tree flow. Testing zero/edge-amount values and all component residuals preserves completeness. Parallel edges, directed odd cycles, fixed-flow substitution and disconnected components are valid in this separate route. Full objective evaluation preserves cross-component quadratic interactions and original side constraints.

**Pressure-compatible carrier endpoint.** Independently derived the complete endpoint lemma, not merely equality elimination. With free tau, sole row L<=a*tau+r(x)<=U and objective k*tau+g(x), set z=a*tau+r(x) and rho=s*k/a. Minimizing the effective objective chooses finite L when rho>0 and finite U when rho<0. The resulting tau=(z*-r)/a is the unique optimizing carrier for each independent assignment. For Python's normalized row, <= requires rho<0, >= requires rho>0, and equality supports either sign. Reduced objective g-(k/a)*r and reconstruction are correct for all objective/coefficient signs. Loose inequality-carrier values remain feasible: the cover preserves optimization value and attainment through their endpoint representatives, not every loose original carrier value. Missing improving endpoints, finite carrier boxes, extra appearances and nonlinear carrier dependence correctly refuse.

## Full source, resource, API and publication audit

The early type/domain gate, exact fixed-coordinate substitution, original scalar polynomial capture and complete original row checks support every cover's stated domain. Both children are recognized before algebraic zero cancellation or powers, so an unsupported domain cannot disappear. Builder storage and recorded unrecognized side semantics refuse. Iterative shared-DAG memoization avoids recursive expression traversal; coefficient, term, variable, row, operation, explicit-point and chord caps bound work. All proof phases, imports and final recapture share the soft 50 ms deadline within the whole solve, with late work refused rather than published.

A fresh exact source capture checks coordinate identity/order, bounds/types, all objective and row polynomials, row senses and objective direction. In-place semantic mutation is not accepted through shallow identity. Every original bound/row and the original objective are verified, and every coordinate/objective needs an exact finite binary64 round trip. Final matching primal/dual publication is therefore exact; nonrepresentable endpoints decline. Existing public numerical validation remains active and may downgrade cancellation-sensitive output.

The final guard also refuses `abs(objective)>=SENTINEL_THRESHOLD`. I found that the previous helper accepted 1e30 while SolveResult removed its bound, leaving an unexpected uncertified optimal surface. The final correction uses the owning public-range constant and has both-sign boundary regressions. No mathematical optimum error was involved, and the final API contract is now coherent.

The tuning field is appended and defaults off; prior positional tuning fields retain their order. Disabled mode does not import or recognize the feature. Explicit principal solver/backend choices, callback and excluded algorithm routes retain their ordinary dispatch and validation. The feature supplies exact-search provenance and does not mutate the original model or rely on an unverified native solver bound.

## Independent checks on the final implementation

- Reran the complete final committed suite: **77 passed**, zero failures. The only warning is the existing absent pytest-timeout configuration option.
- Independently authored `review-sol/oracle.py`: **15,600 exact rational support/energy comparisons** on balanced 2x2, 2x3, 3x3 and 2x4 grids verified the stronger threshold. Its **48 complete original network models** and **48 complete signed/weighted binary incidence models** matched separate original-formula exhaustive oracles with no refusal or wrong result. Cases include nonstationary centers, signed carrier pressure, independent quadratic objective remainder, extra quadratic side rows, parallel/odd-cycle graphs and general cross terms.
- Independently authored `review-sol/singleton.py`: **240 scalar minimum/gap cases** gave 227 exact matches and 13 required tie refusals; **48 complete singleton/carrier models** gave 40 exact matches and eight required refusals for empty attainment or wrong improving pressure. These include unbounded integer boxes, fixed continuous cross terms and a free carrier created before the independent variables.
- The earlier independent API probe `review-sol/api_probe.py` exposed the sentinel result issue; the final six committed regressions and all 77 tests verify its repair.
- Inspected refreshed exact-option activations, deterministic four-way off-checks and the full capped source census. All five NL activations remain correct. The census checks 749 sources, skips 860 by fixed dimensions, reports no errors and admits exactly ball_mk2_10 and ball_mk2_30. Local results make no speed claim.

## Proof bindings

- Mathematical chapter SHA-256: `36e9f4956576ce1d5e8046c43eecccb3b5518895b584c88513f51511f05c3705`.
- Stronger threshold proof: `fa80f23b0c3e503262a20066fb01d76b97d3a2fff96177d91aaa0c040766f40c`.
- Singleton proof: `3fc2c46dc759bad85280eaf57dc58625c196896c3f5ceb1204de27e461c1e8af`.
- Complete carrier endpoint proof: `da59e65046ddc0f48c92f96231d8d4fb5000638f45005ea7d3f4d7386362f442`.

The complete final code and all four mathematical routes are approved within the documented admission and resource limits. No native counterpart approval or operational authorization is implied.
