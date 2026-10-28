# Preserve the entropy domain and its zero endpoint

Candidate `0fa876abf5691d322651b20ba2d281225c8036cd` on `fix/entropy-domain-locks` starts from exact baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Its only production change is in `src/scip/expr_entropy.c`. This is a mandatory correctness repair, without a feature switch. It does not change main, tags, other handlers or server data.

## Exact original problem

The original CIP minimizes `z` subject to `z >= entropy(x+y+1/8)`, with continuous `x,y in [-1,1/16]` and `z in [-200,200]`. Here `entropy(u)=-u log(u)` for positive `u`, and `entropy(0)=0`. Its declared argument range is `[-15/8,1/4]`; feasible arguments lie in `[0,1/4]`. Entropy is nonnegative on that interval. The point `x=y=-1/16,z=0` attains zero, so the exact minimum is zero.

Unchanged baseline Debug aborts in entropy simplification after an invalid domain reduction. Baseline Release falsely reports optimal objective and bound -200. Both outcomes recur with the trivial heuristic disabled. The fixed standalone Debug and Release executables solve the same original CIP, under both settings, with primal and dual values within 1e-6 of zero. These are correctness observations, not timing claims.

## Rounding locks

Entropy is increasing on `[0,1/e]` and decreasing on `[1/e,infinity)`. The old callback reported increasing when the child interval's upper endpoint was at most `1/e`, even when its lower endpoint was negative. That omitted the down-lock needed to prevent a rounding or dual-fixing move outside the entropy domain.

The corrected increasing condition requires the entire enclosing interval to lie in `[0,1/e]`. The existing decreasing condition already ensures a positive interval and remains unchanged. Other intervals return unknown, so existing lock propagation supplies both directions. Zero is allowed for entropy; this differs from the logarithm's strict domain. A loose activity enclosure can suppress a valid reduction, but cannot authorize an invalid one. Generic lock caching and removal are unchanged.

## Initial secants

The full original-model regression exposed a second defect in the same handler: the initial underestimator asserted that its lower endpoint was strictly positive and evaluated `0*log(0)`. Entropy is continuous and concave on `[0,infinity)`, so a finite interval that includes zero admits the ordinary chord using `h(0)=0`.

The initializer intersects the input interval with the entropy domain, initializes its returned-estimate count to zero before refusals, and emits no secant for an empty, fixed or unbounded interval. For a nondegenerate finite interval `[l,u]`, it uses finite endpoint values `h(l),h(u)`, with the zero special case. Its chord is an underestimator by concavity. Existing positive-reference tangents remain global overestimators: `h(x) <= -x*(1+log(r))+r` for `r>0`. Two reversed comments were corrected. The established floating-point coefficient and feasibility conventions remain; this is not a directed-arithmetic claim.

## Committed tests and local qualification

Each of Debug and Release passes 16 groups: the 12-test monotonicity suite, the complete original-model regression, and three entropy-estimation groups. The expanded callback test distinguishes a negative-crossing interval from a valid interval beginning at zero. Direct initializer tests check finite secants, exact endpoint interpolation and underestimation at interior points for three zero/crossing boxes, and refusal on five empty/fixed/unbounded boxes. The original model test checks optimal status, original objective, dual bound, the argument's domain and released memory.

The original-model test linked with the unmodified entropy object fails in both modes as expected. The earlier guard-only candidate failed at the zero-endpoint initializer (Debug assertion; Release LP numerical error); its exact artifacts and failure logs are retained under `guard-only-10dc9d209654/` and are not presented as successful qualification.

The final source is compiled and linked using newly compiled entropy and test translation units with same-mode pinned baseline flags and all other baseline objects unchanged. The estimator test includes `expr_entropy.c` directly, so its executable omits the separate entropy object. The complete executables and tests are incremental relinks, not fresh full-source builds. Both modes bind all 435 original object hashes. Linker dependency-file output is removed to avoid writing to pinned build artifacts. BLAS and OpenMP thread counts are one; CLI reproductions also set one LP thread and one solver thread with a nonbinding 30-second limit.

The commands and exact results are in `0fa876abf5691d322651b20ba2d281225c8036cd/{build-commands.json,tests.json,reproduction.json}`. No server experiment, source publication, tag move, main change or PR merge was performed.

## Upstream inspection

The fresh primary-source lookup retained under `upstream-check/` inspected official master `bde7ec60c23edb143eed0b3ab0270d4a57a183c6`. Its exact entropy source still has both the unguarded monotonicity rule and the initial zero-endpoint formula. The source Git blob is verified. This is a source inspection at that commit, without upstream test or execution claims. Publication and independent final review belong to the parent/root agents.
