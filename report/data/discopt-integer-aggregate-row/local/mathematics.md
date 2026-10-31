# Discopt exact integer aggregate constraint rows

The fresh branch `feat/integer-aggregate-row` starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. Its default-off switch is exactly `DISCOPT_INTEGER_AGGREGATE_ROW=1`. The feature is a constraint presolver: it adds affine implications of one integer quadratic row and retains every source constraint and the source objective. It never returns a standalone optimum, feasible point, or independently certified global bound.

## Mathematical derivation

For a normalized upper side, let the actual current expression be

`q(x)=x^T M x+l^T x+c<=0`,

with only explicitly declared integer/binary coordinates in this row. Diagonal entries of `M` are square coefficients; each off-diagonal entry is half the polynomial cross coefficient. A lower side is multiplied by -1. An equality can supply either necessary sublevel side; the original equality remains present.

Choose a positive diagonal pivot `M_pp>0`, and put `r_i=M_pi/M_pp`. Exact coefficient comparisons require

`M_ij=M_pp*r_i*r_j` for every pair and `l_i=l_p*r_i` for every coordinate.

It follows identically that `q(x)=M_pp*(r^T x)^2+l_p*(r^T x)+c`. A rank-two perturbation or linear term not aligned with `r` refuses. The implementation never applies a floating rank tolerance.

Let `L` be the positive LCM of the denominators of the rational `r_i`, and `g` the positive GCD of the integer weights `L*r_i`. Define primitive integer weights `w_i=L*r_i/g` and integer `t=sum_i w_i*x_i`. Then `r^T x=(g/L)t`, and the row is exactly

`A*t^2+B*t+C<=0`, where `A=M_pp*(g/L)^2>0`, `B=l_p*(g/L)`, and `C=c`.

Multiplying by the positive LCM of the denominators of A,B,C gives integers `a>0,b,c`. Put `D=b^2-4ac`. The identity

`4a*(a*t^2+b*t+c)=(2a*t+b)^2-D`

shows that, if `D<0`, no integer t is feasible. Otherwise compute `k=floor(sqrt(D))` by exact integer square root. Since `2a*t+b` is an integer, its squared magnitude is at most D exactly when its magnitude is at most k. Hence the row is equivalent, on integer aggregate values, to

`ceil((-b-k)/(2a))<=t<=floor((-b+k)/(2a))`.

No assumption that every integer aggregate value is attainable is needed. The equivalence on all integer t restricts correctly to the attainable subset. Negative endpoints, irrational roots, repeated roots and empty integer intervals use the same signed floor/ceiling formulas. A reversed interval yields an implied contradictory affine row. A quadratic equality is never replaced by this enclosing interval: its original two-root condition remains enforced.

## Source and model authority

`_integer_aggregate_row.py` captures binary64 constants as exact `Fraction` values and expands the scalar expression polynomial with bounded arithmetic. Supported syntax comprises finite scalar constants, model-owned declared integer/binary scalar references, scalar array indices, unary `neg`, sums, products and powers 0,1,2. A whole variable array may occur under an unambiguous full sum. Parameters, division, functions, vector bodies, noninteger powers and other unsupported forms refuse. Both children are inspected before zero multiplication or a zero power can erase a domain-bearing expression. Negative array indices use the existing verified flat-index resolver. Coordinate order follows model variable order, not memory addresses.

Only the candidate row is restricted. Other rows, continuous variables, objectives, native domain data, decomposition and callbacks remain with the ordinary solver. Because every added row is a feasibility implication, arbitrary extra restrictions cannot invalidate it; the full-cube ownership guards required by objective-fixing methods would add no mathematical protection here.

All primitive weights and exported endpoints must lie within [-2^53,2^53], so each float coefficient and side is exactly representable. Original nonlinear rows remain present. Subsequent solving, feasibility tolerance, bound certification and answer classification retain Discopt's native numerical semantics. An exact rational implication does not promise to preserve points accepted only by the weaker nonlinear feasibility tolerance, and is not an independent rational proof of the final global result.

## Integration and ownership

A shared lazy decorator runs inside the existing solve ownership scopes on both `Model.solve` and direct `solver.solve_model`. Both entrypoints are needed because `Model.solve` can finish in its native convex fast path without calling `solve_model`. The off path reads the environment switch and calls the unchanged function. Enabled recognition and publication finish before the ordinary solve; a context variable prevents duplicate augmentation in nested entries on the same model.

The existing owner restores constraints, variable domains and source state on success and exceptions. All explicitly named route, backend, initial-point, decomposition and callback arguments are forwarded through the original signature; only the solve time limit is reduced by measured feature preprocessing. Both entrypoints add that work to the reported wall/Python totals; a nested same-model entry skips duplicate recognition and deduction. Explicit presolve=False, warm-start duals and explicit sensitivity requests retain the ordinary path because there is no augmented-row mapping for them.

If a row is added, original-row duals, bound duals, terminal KKT, infeasibility certificates, POUNCE solve reports and POUNCE QP iterates are withheld. The primal, original objective, status and native global bound remain ordinary solver results. The statistics identify the number of aggregate intervals applied and that row diagnostics were withheld. With no augmentation, existing diagnostics remain available.

## Limits and refusals

Recognition uses at most 128 distinct row coordinates, 10,000 monomials, expression depth 64, 2,048 bits per accepted integer or rational numerator/denominator, and one million charged operations over the complete model scan. All accepted arithmetic operands and LCM products are checked incrementally. The user's solve deadline backs the work cap; a final deadline check precedes publication. A refused row is left to the ordinary solver, while any earlier valid implications remain valid. There is no whole-objective shortcut, no variable fixing, and no OBBT or continuous coupled-hull feature.

## Local verification

Targeted pytest: 27 tests pass, including 120 independently generated quadratic rows checked at all 121 points of [-5,5]^2. Other contracts cover dyadic signed primitive weights, irrational roots, empty intervals, concave lower sides, equality retention, rank-two and linear-mismatch refusal, unsupported domains even under zero, continuous factors, correct negative array indexing, bit/work/variable/export caps, nested solve ownership, exception restoration, exact named-option forwarding, warm-start/sensitivity refusal, the actual public/direct solve hooks, presolve=False at both entrypoints, and controlled-clock once-only accounting. Targeted Ruff checks and `git diff --check` pass. The pytest environment reports one configuration warning because pytest-timeout is absent; no test is skipped or timed out.

The first extended test pass had 21 successes and two fixture failures: those stubs put warm_start/sensitivity into an undifferentiated **kwargs parameter, unlike the actual APIs' explicit signature. Correcting the fixture to match both owning APIs yields all 23 passes at that revision. The failed fixture log remains `tests-initial-fixture-signature.log`.

Activation uses the exact planned option on three constructed NL files, generated by the separately authored campaign target generator. Each target retains an extra nonlinear row, a linear row and a continuous objective coordinate. Each emits one aggregate interval. Complete solves reach objective values approximately 8,17,-18, matching a separately written integer dynamic program; nodes are 1,1,3. These are correctness/activation checks, not timing measurements.

The off-check repeats baseline and branch-off twice on nvs04, gear, autocorr_bern20-03 and nvs09, with deterministic=True, threads=1, DISCOPT_MILP_CONCURRENT_CROSS=0, max_nodes=1 and time_limit=1000. All four arms agree exactly on status, objective, bound and nodes. Some ordinary routes report three nodes despite the requested single-node setting; this is shared baseline behavior, reproduced exactly, and no time budget binds. Commands and raw logs are preserved by `run_local.py` and `local-results.json`.

An independent source-only census completed all 848 MINLPLib sources whose headers contain a nonlinear row and an explicitly declared integer coordinate. All sources parsed; no source row met the complete recognizer. The declared affected subset is conservatively all 848 header-selected sources, including recognition refusals and overhead, rather than a retrospective selection by run outcomes. The source-only zero count is not a complete runtime activation observation. `affected.json`, `affected.txt` and `source-census.jsonl` retain the declaration and evidence. No solves or result-quality selection were performed in the census. Full and affected-subset decision tables must come from the protocol server run after two independent full reviews, including GPT gpt-6.1-sol. No local speed claim, default promotion, PR publication, server dispatch or merge is made here.

The first code review identified two integration issues in the initial commit: presolve=False still allowed the new presolve, and direct solve_model preprocessing was deducted from the budget but omitted from reported wall/Python totals. The final correction merges the complete signature-bound request, including Model.solve's **kwargs, and charges both entrypoints once. Four new observable regressions pass. A first clock-stub run exhausted its two mocked readings at the legitimate nested entry timestamp; that fixture now provides the third unchanged timestamp. Its retained failure log is `tests-clock-fixture-initial.log`.

## Independent review closeout

Both independent whole-feature reviewers approve exact commit `32625d85c40617f7976871ee53bfb7a08f90db8b`: GPT gpt-6.1-sol and the independent native/Discopt reviewer. They re-derived rank recognition, primitive scaling and integer endpoints, inspected both solve hooks and ownership/diagnostic/time contracts, and independently ran all 27 committed tests. Additional independent oracles cover 400 three-variable models at 1,350,000 grid points and a separate 240 signed-dyadic scalar/2D-array panel with 82,320 comparisons. Actual retained-equality solves, selector-error restoration and final NL activation checks pass. Receipt hashes are bound in manifest.json. These approvals authorize the protocol decision run, not a performance or merge decision.
