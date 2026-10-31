# Independent whole-code and mathematics review: Discopt binary count forest

Reviewer: GPT gpt-6.1-sol, independent of implementation authors and the other reviewer. No production source or committed tests edited.

Verdict: APPROVED at `a153e65970b4efbbc4879a59fcd1a76bfe98cc06`, against frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86`. No blocking finding remains. This covers every production/test/documentation change, integration and all mathematical claims, including the final fanout corrections. No publication, benchmark dispatch, default change, baseline movement or merge authorization is inferred. Any assembled empirical chapter requires separate source/data review.

## Complete mathematical derivation

Exact Boolean reduction preserves every admitted source polynomial on the full declared integer domain {0,1}. Shared additive subgraphs are processed in reverse postorder so every parent contributes its coefficient before an additive child is expanded. Nonadditive operands are captured independently and cached. Both operands are validated before cancellation, including zero coefficients and zero powers. This preserves hidden domain restrictions rather than erasing them through algebra. A common positive rational denominator converts the full signed objective to an equivalent integer recurrence.

Two interaction twins agree on all external edges, excluding their mutual pair. The relation is transitive: equality at an outside vertex composes, and comparisons among three distinct vertices force their three mutual weights equal. Internal class pairs and all cross-class pairs thus have fixed weights. The code independently verifies the entire pair identity, including zero edges, after proposing groups. For a fixed class count, quadratic contributions are fixed; the cheapest unequal unary members attain that class's sorted prefix minimum. Therefore original binary minimization equals count minimization, with arbitrary signs and interior counts supported.

On the quotient forest, conditioning on a parent's count leaves only one cross interaction to a child subtree. Minimizing the child's table plus w*k*l gives its exact message. Induction over reverse traversal proves the tables; root minima plus the constant give the global cube minimum. Stored argmins and cheapest members reconstruct an attainer whose original polynomial value is checked exactly. Ordinary interaction forests use singleton types and need no eight-type compression limit. No continuous hull, convexity or monotone-matrix-search assumption is used.

The complete cube minimum is a lower bound for the constrained model. Every captured original row must accept that exact binary attainer; otherwise the feature declines without a bound or infeasibility claim. It does not optimize constrained counts or search alternative ties. Fresh full source recapture verifies that variable identity/order, names, types, original bounds, objective sense/polynomial and every row/sense remain the same. Semantic equality, rather than object identity alone, supports the unchanged witness.

## Full implementation and API review

Read the entire module, all solver/result integration changes, all 24 final tests and full method document. Only scalar coordinates whose effective original integer domain is exactly {0,1} are admitted. Continuous/array/parameter/custom/domain operators, unsupported powers, logical rows, GDP, complementarity and builder-resident constraints/objectives decline. Builder objective placeholders are explicitly excluded. Bounds, finite literals, quadratic Boolean monomials, row senses and both objective directions are treated exactly. The parser checks every source child before Boolean cancellation, and supports shared DAGs without retaining a polynomial at every additive prefix.

The source, grouping, count tables, reconstruction, original-row checks and recapture share one 262144-operation allowance and a deadline of at most 0.5 seconds within the caller's remaining solve time. Arithmetic component sizes are checked at 4096 bits. Exhaustion refuses the whole attempt without a partial bound. Successful publication outward-rounds the objective and global bound in opposite sense-correct directions, refuses nonfinite/sentinel-range values, and checks the caller's absolute-or-relative gap contract. The original binary point is exactly representable. The ordinary solve wrapper still applies the existing published-gap and floating objective-resolution guards, which may conservatively downgrade a helper certificate.

Default-off execution only reads the environment switch. A successful enabled source hook reports the explicit binary-count-forest route, exact_search provenance and closure statistics. Signature-based route admission refuses nondefault principal algorithm/backend options, callback requests, unknown kwargs and explicit tuning kwargs; ordinary validation handles those requests. Time, gap, deterministic, thread and node controls remain compatible with an exact zero-node root result. The whole-solve clock charges import and failed recognition before the ordinary solver proceeds. No model mutation or optional arithmetic dependency is introduced.

## Resource findings and their repair

The initial source walk copied and scheduled a SumOverExpression's complete fanout before admitting its size. A one-bit source with 250000 repeated references and Work limit one therefore allocated about 18 MB extra before refusal. I reported this concrete resource-bound gap. The author added charge_fanout before tuple copying and before scheduling either graph walk. The other independent reviewer then found that list subclasses could underreport their length; final code admits exact builtin list/tuple term containers only, avoiding untrusted iterator callbacks. I reviewed both complete corrective diffs and their distinct budget/subclass regressions. The mathematical capture and DP are unchanged for admitted work.

The same independent 250000-reference probe now refuses with about 3 KB extra traced allocation. These local memory observations demonstrate the corrected order of admission; they are not performance measurements or a hard preemption guarantee. Soft time limits still cannot interrupt a running bounded Python operation.

## Independent final verification

- Full final targeted suite: **24 passed**, zero failures. Only the existing unavailable pytest-timeout configuration warning appeared. Tests cover exact DP, dense unequal-unary interior counts, cyclic/type-cap refusal, original rows, hidden domains, shared DAGs, fanout/callback refusal, fresh source mutation, outward reporting, actual NL public activation, invalid options/tuning and disabled import behavior.
- Independently authored **280 exact rational forest cases** with 1-12 original bits, mixed signs, unequal unary costs, disconnected components, random vertex permutations and denominators 1/3/4/7. Separate integer-formula enumeration over original binary assignments matched all 280 kernel optima and witnesses, with no refusal.
- Built **96 complete original-source models** using separate dyadic formulas, original side rows and both objective senses. There were **89 exact original-feasible optimum matches and seven conservative refusals**. No wrong result occurred; every accepted point belonged to the independently filtered original feasible set. Reran these checks against final a153 source.
- Independently checked outward publication for a nonrepresentable minimum and maximum: each exact value lies between the appropriate reported objective and bound. Both refuse zero-gap private-helper requests. Three invalid public selectors still raise ValueError, and a valid direct public solve activates the intended hook.
- Inspected final source-only census and actual planned-option NL activation records: four structurally affected original inputs, constructed clique32/clique64 plus st_test1 activate at zero nodes with exact_search provenance. Independently compared raw repeated off-check records: five inputs, baseline twice and candidate-off twice have identical status/objective/bound/node tuples. No local timing claim is made.

Final source tree and diff whitespace checks are clean. All proof, publication and resource claims in the method document agree with the final implementation. The independent native review is separate and cannot be inferred from this Python receipt.

## Exact evidence bindings

- `/home/sgusev/worktrees/minlp-discopt-binary-count-forest/python/discopt/_relax/binary_count_forest.py`: `4fcc22f9331806befa9a5ebd3ae5e5f300c3835f7a361f4849f5682a03dc4cbc`.
- `/home/sgusev/worktrees/minlp-discopt-binary-count-forest/python/discopt/solver.py`: `5778d291d201441e7204a823d11dc1c5a68960b1c93f948b8f352b105b24b471`.
- `/home/sgusev/worktrees/minlp-discopt-binary-count-forest/python/discopt/modeling/core.py`: `5fba6f8021f872194a1548913443e301fb4d1607046375760faa55a5c266c4a5`.
- `/home/sgusev/worktrees/minlp-discopt-binary-count-forest/docs/dev/binary-count-forest.md`: `14b154942a2eb85f06e0e1d3881704ef9f255479cb6ae8f924fd2a28b0ffccee`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/oracle.py`: `6e0fcfc6d5739000312fa2bc0c6abc456d0c64a51f60f897e89629f914d63955`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/python-final-oracle.log`: `af09d4173d0145f4e103bc2d5b5508394b621741326de3d76a8b1b3d6ca563ad`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/python-tests.log`: `e1706a17d9233b08a10be68d85a523c4ed1f84fa3325c83adb5363c3277f009e`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/fanout-before.json`: `f65023d589340ab87d23553e2595c3bc8dcb18d998dcb4cd9cab2eaa37fe0ea1`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/fanout-after.json`: `cf012be330e0708fba23b0661176612a77b29e4907725e8fd4a819f9972ec32f`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/publication.py`: `26c3dcd8adb94db5672314603d1bd18b004beac5d6277ad7175fc0d83f542c07`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/review-sol/publication.json`: `c9afdff0780ac03ee44246b9cddc53b436a36975c25e2c237d36fd1fe2e6a266`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/discopt/activation.jsonl`: `b4de3ffb87de4e58b4c8db147d1b07bece67982a32d11862b78b627b9cb0cff6`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/discopt/off-baseline.jsonl`: `bf8e5c800e45d04405e61907a2f70c8e41eb377a6e1ef5f7acec116816d04896`.
- `/home/sgusev/work/minlp-campaign/binary-count-forest/discopt/off-feature.jsonl`: `bf8e5c800e45d04405e61907a2f70c8e41eb377a6e1ef5f7acec116816d04896`.
