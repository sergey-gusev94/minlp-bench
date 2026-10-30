# IM10 source and native applicability

The mathematical certificate applies to an authentic official input, but a practical speed benefit is unqualified. Native implementation and measurements are NOT STARTED in both solvers. This is a source/cost deferral, with a concrete reopening diagnostic, not rejection of the mathematics or a source-absence claim.

## Input and selection authority

`inputs/harness/sets/full.txt` supplies 1609 official names. `evidence/source-scan.json` records every name, exact local NL SHA256, size, header and selection outcome. The archive and metadata match `inputs/harness/data/minlplib.sha256`: archive `c3716f63097060b0c393a88ec09ff64f551bdf696d27abc7c8e39a393ab3b4fa`, metadata `0ec2cb1e766f6ee04b5d7e1aa8deee91c5eaab5b2eeb9c7fbaa45bc28dcc8283`. Each of the seven selected NL files is byte-identical to its member in that archive (`evidence/corpus-identities.json`). No favorable solver outcome was used to select them.

Before execution, the screen was specified as ASCII NL, 4–256 variables, 1–5000 rows, a nonempty linear binary suffix and no other integers, nonlinear objective on the full continuous prefix, no nonlinear constraints/common expressions and at most 4 MiB. The exact parser has a 100000-expression-node cap. This bounded contract deliberately misses equivalent epigraph models, larger models, other orderings, shared selectors and embedded subblocks. No conclusion about their absence follows. The old historical recognizer is used only for candidate discovery; its assertions and limited dependency contracts are not native admission authority. The independently replayed source below is the only positive original certificate in this packet.

| Input | Result of this screen |
|---|---|
| fac1, fac2 | Exact parser refuses unsupported powers; not an infeasibility or no-star conclusion. |
| gear2 | Refuses nonconstant/zero-division schema; not an absence conclusion. |
| fac3 | Fully parsed, 54 continuous and 12 binary variables, dense cross quadratic terms and shared group restrictions; fails independent one-selector diagonal schema. |
| gbd | Fully parsed, one continuous variable with positive lower bound 1/5 and three binaries; no independent 3-block star. |
| st_e27 | Fully parsed, two continuous/two binary variables, but curvature −1 in both continuous coordinates. This is outside the convex-active-cost class; do not transfer JC08's concave-leaf method. |
| st_miqp4 | One complete 3-block candidate; exact original replay succeeds. |

All original rows/domains/objective polynomials of the four successfully parsed cases, not just star fragments, are in the census. Rejected nonlinear parser cases retain raw hashes and failure reasons rather than an invented model.

## Complete positive source

`st_miqp4.nl` SHA256 is `502937b1adfddce85bd696df818d3e6c3f72b428492e62bd15d2f7b1fbbb1225`. Its six original variables are continuous x0,x1,x2 in [0,10^15] and binary x3,x4,x5. There are exactly four rows:

- x0+x1−x2≥0;
- x0−5x3≤0;
- x1−10x4≤0;
- x2−30x5≤0.

The complete objective is 5x0²+2x0+5x1²+3x1+10x2²−500x2+10x3−4x4+5x5. Offset is zero. Thus feeds are (5,2,10,5,1),(5,3,−4,10,1), sink (10,−500,5,30), d=0. The activation rows tighten the continuous intervals legitimately; no original row is dropped for attainment. There is no unaccounted variable, cost term or hidden original carrier. Integers in this input, including 10^15, are exactly representable in binary64. The bounded literal parser is not a generic proof of native DAG equivalence. Discopt's printed model/variables expose this objective, the domains and the four-row count, but not the four native row bodies. SCIP's `scip-original.cip` supplies the complete objective/domain/row readback. A complete Discopt native row audit remains a readiness gap; the exact original-NL certificate below does not acquire native publication authority from a row count.

At λ=200, feed minima are −855 and −1474, sink minimum −2245, hence L=−4574. The original point (5,10,15,1,1,1) has row activities (0,0,0,−15) and objective −4574. `checks/run_math.py` separately enumerates every selector/coordinate face for this small star and confirms that optimum. This is an exact source result, not an inference from either solver's numerical status.

## Discopt 8740242d

Frozen source is `8740242d1688072bd9b444cc106a5b2370ccad86`. The matching installed package has all 377 tracked Python files byte-identical to that Git object; its Rust extension matches the preserved baseline wheel. Wheel and extension hashes and the executable are in `native-identities.json`. No ignored candidate extension or other lane's current files were loaded. These checks authenticate the provided baseline facility; they are not a new independent Rust rebuild.

The real harness imports `discopt.modeling.from_nl` and calls `model.solve`. Frozen `modeling/core.py:14016` uses the Rust NL parser and retains a source-byte digest. The observed route is `miqp-bb: discopt convex MIQP branch and bound`; frozen `solver.py:17638–17680` owns the convex-MIQP dispatch, using node QPs. The observer passes deterministic=True, max_nodes=1000, time_limit=60 and threads=1, with DISCOPT_MILP_CONCURRENT_CROSS=0. Limits do not bind. Actual observation: optimal, numerical objective −4573.999999999842, bound −4574.000000000333, 3 nodes, root bound −4576.500000000024, internal wall 0.105933 s; outer solve call 0.309407 s. These are one baseline observation, not paired measurements or a speed prediction. The 2.5-unit root gap already closes cheaply.

Frozen `_relax/perspective.py` detects the three square/selector pairs on this actual model; OA strengthening and disaggregation switches default ON. Its OA consumer is in `solvers/oa.py:1449`. **Detection and ON defaults do not show OA executed:** this input takes convex MIQP B&B. We claim no perspective activation for this route. A future certificate belongs before this dispatch with complete original source ownership, or in the MIQP owner, not in a dormant OA-only plugin. Existing convex QP/node bounds are the relevant measured baseline consequences. Production source recognition, publication and default-OFF switch remain unimplemented.

## SCIP AB5

Frozen source is `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, not historical a767. The existing immutable release binary hashes to `b5cef6077b523e2267f1e41590571dba1ae358b08e6ea572699bfaf6fbbdb006`, matching its snapshot receipt. The run prints AB5, SCIP10.1.0/SoPlex8.1.0 and linked libraries. `scip-command.json` records exact binary/settings/environment. One numerical-library thread, lp/threads=1 and parallel/maxnthreads=1 were used, with the same nonbinding node/time limits. No presolve or route change was made.

Frozen `reader_nl.cpp:1601–1624` converts this nonlinear objective into an unbounded continuous `nlobjvar` plus `objcons`; fixed charges remain original objective terms. The actual original CIP readback has 7 native variables and 5 constraints, faithfully representing six NL coordinates and four NL rows plus that epigraph. `nlobjvar` is an inequality epigraph, not a graph equality or bounded square slack. Its optimal reconstructible value is the nonlinear part −4585 at the exact original point. Do not infer finite bounds for an arbitrary positive epigraph slack.

The default nonlinear owner includes convex, quadratic and perspective handlers (`scipdefplugins.c:45–50`). Native statistics show the perspective handler with 2 detected expressions, 2 detection calls, and 4 enforcement calls, with zero interval-evaluation/reverse-propagation calls and zero cuts in that row. We do not credit all root progress to that handler. With default presolve and cuts, SCIP reports optimal at 1 node, 31 progress-display LP iterations and 0.01 s internal solve time. Its displayed numerical objective/bound is −4574.00001813608. The printed continuous point slightly exceeds activation capacities, at the solver's feasibility tolerance; it is not an exact rational attainer. Exact original source replay above remains distinct. No new candidate wrong result is at issue because no candidate exists.

The first CLI observation used an invalid `write origproblem` subcommand. It returned exit 0 while stuck in the write menu and did not optimize. `scip-initial-*` preserves this failure; only the corrected `write problem` observation supplies solve evidence. Neither process overlaps another native observer in this lane.

## Lower-only consumer and marginal opportunity

The positive source gives a real global lower bound, with all original objective terms included. L(0)=−6249 and L(200)=−4574; comparing only against L(0) would misrepresent the actual baselines above. A checked exact floor could avoid Discopt's three-node completion; SCIP's baseline already finishes at the root. That suggests only a small call-local shortcut opportunity on this case, not a practical campaign-wide speed claim.

For an embedded star, a valid full-objective floor requires an exact decomposition F=C+Q_star+R, original-domain implication of every block restriction, and a separately proved floor ρ for R on a containing original domain. Then C+L_star+ρ is lower-only even with omitted constraints. Shared cost terms/selectors must not be counted repeatedly. fac3's cross terms/group selectors do not meet the current independent-block contract; gbd and st_e27 cannot be forced into it. Dropping known nonnegative residual terms can be safe but supplies no diagnosed improvement over their existing convex/linear relaxations. No native lower-only consumer is qualified here; inability to close a complete original point is not by itself grounds to reject a future valid lower-only consumer.

## Reopening diagnostic and conditional implementation scope

Retain this exact source, baseline receipts and a structural affected set defined by the full schema, including failures. After root's actual published-report integration/build/readback gate, first compare the **complete** call-local recognition + validation + exact floor + native publication cost against the work of st_miqp4's ordinary route. Add a hard embedded or larger independent-selector source only by audited structure, before outcomes. If no substantial solve-work benefit remains, stop with the cost deferral; do not build a generic presolver just to count a port.

Discopt's conditional one-PR scope is original model extraction before convex MIQP dispatch, exact rational or directed floor, complete original/native witness mapping, truthful bound/result provenance, existing final guard and default-OFF DISCOPT_ONOFF_STAR_CERTIFICATE. SCIP's independent conditional one-PR scope is original nonlinear/linear objective capture including nlobjvar relation, optional bounded presolve or objective-floor consumer, exact/native original witness reconstruction, existing solution and dual-bound publication APIs, and default-OFF presolving/onoffstar/enabled. These are proposed identifiers, not implemented options or owner release. Either solver can remain deferred independently. Exact activation/OFF checks, two whole-source reviews, qualified measurements and all production work remain NOT STARTED. No PR, dispatch, merge or default/tag move occurred.
