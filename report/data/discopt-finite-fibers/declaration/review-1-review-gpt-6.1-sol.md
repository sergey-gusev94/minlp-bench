# Independent review by GPT gpt-6.1-sol

Final reviewed commit: `dc4d20007c040d7a93cf1a84fdac92c63e50f671`.
Initial reviewed commit: `ef66030c3296309759d355aa3a3c8082d2bbf083`.
Frozen baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.
Reviewer worktree: `/home/sgusev/worktrees/minlp-discopt-finite-fibers`.
Protocol: `/home/sgusev/repo/minlp-bench/PROTOCOL.md`, section 3.4.

Final verdict: **approved for the protocol decision run** at `dc4d20007c040d7a93cf1a84fdac92c63e50f671`; no remaining blockers found. The initial two wrong-answer blockers and the later resource blocker below are fixed. No solver code was edited by this reviewer.

The following sections retain the review findings and their resolution history.

## Blocker 1: decoding drops a retained denominator restriction

Original model:

```python
m = dm.Model()
y = m.continuous('y', lb=-3, ub=3)
z = m.integer('z', lb=-3, ub=3)
m.subject_to(y == z)
m.minimize(y*y + 0/z)
```

The true optimum is 1, attained at `(y,z)=(1,1)` or `(-1,-1)`. The original denominator excludes zero even though its coefficient is zero.

At the reviewed commit, `prove` returned `(sign=1, value=Fraction(9,1), point=(Fraction(3,1), Fraction(3,1)), method='rational-fibers', fibers=1, work=85)`. Calling the feature's public-result construction returned `status='optimal'`, `objective=9.0`, `bound=9.0`, and a certified zero gap.

`_decode_images` removes `z` after examining uses only in normalized objective and rows. Its occurrence in `source.domains` survives but is not translated to the new image coordinate `y`. The analytic fiber optimizer tests the box endpoints and objective vertex, rejects the invalid vertex at zero, and misses the feasible neighbors at ±1. Checking the chosen witness establishes feasibility, not global optimality after incomplete candidate selection.

Required correction: account for denominator uses when deciding which columns are private, or preserve and correctly transform all domain restrictions into the compressed problem. Include regressions for integer copies and binary encoding children with canceled denominator uses.

## Blocker 2: successive decoders overwrite an existing image domain

Original model:

```python
m = dm.Model()
y = m.continuous('y', lb=0, ub=10)
z = m.integer('z', lb=0, ub=3)
w = m.integer('w', lb=0, ub=10)
m.subject_to(y == z)
m.subject_to(y == w)
m.minimize((y-5)**2)
```

The true optimum is 4 at `(3,3,3)`. At the reviewed commit, `prove` returned `(sign=1, value=Fraction(25,1), point=(Fraction(0,1), Fraction(0,1), Fraction(0,1)), method='rational-fibers', fibers=1, work=139)`. The feature's result construction published optimal objective and bound 25.0.

The first equality compresses `y` to 0..3. The second replaces that domain with 0..10, using only the original continuous bounds rather than intersecting the already established image domain. Both equalities are removed. The analytic fiber optimizer tests 0, 5 and 10; 5 and 10 violate the original `z` bound, leaving 0 and the wrong certificate.

Required correction: intersect every decoder's image with the current image domain, or decline successive compression of the same image column. Add an original-model regression with overlapping decoders and unequal child bounds.

## Scope and evidence checked

I read the full new solver module, the dispatch and bound-source changes, all committed feature tests, the mathematical derivation, manifest, and protocol. I independently executed both adversarial models above before the author's fixes. Execution used:

```text
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python
```

The row interval contraction is conservative: exact termwise intervals overapproximate the row range, so discarded coordinate values cannot occur in a feasible assignment. The quadratic interval algorithm correctly separates the integer extremum and uses monotone binary searches. The nearest-image argument is valid for signed finite images as well: after fixing the right factor, the objective is quadratic in the left image, and the exact vertex or endpoints suffice. Rational triangular completion is complete when each enumerated core fiber is either uniquely forced or the entire proof declines.

The blockers arise where private decoding breaks the premise that every analytically generated candidate set covers the constrained fiber optimum. Original-point checking alone does not restore that premise.

The switch is off by default, the module import is inside its enabled branch, and explicit global solver families, MILP backends, NLP-BB, callbacks and residual kwargs are gated out. Selector and budget validation precede the hook. Source parsing eagerly visits children and retains denominator restrictions before simplification. Sparse degree, expression depth, work, rational bit and wall-time caps lead to refusal; partial searches and infeasibility are not published. Directed conversion and representability checks are appropriately conservative once the exact optimum is correct.

The provided 22-test log and activation/off-check artifacts support the author's local evidence, but do not cover the two counterexamples. A replacement exact SHA requires a fresh review verdict and regression execution before any server decision run.

## Re-review of `aaa93c7f7a5acdd9b2813c71d9153f3f01112269`

Both wrong-answer blockers above are corrected. Decoder privacy includes retained source denominators, each projected image has one decoder owner, and generic fibers restart from original domains and rows after any product-image refusal. This last change keeps the projection proof separate from the constrained analytic-fiber proof. I reviewed the complete delta. All 26 committed feature tests passed independently (one pre-existing unknown pytest `timeout` configuration warning).

I also ran `reviewer_adversarial.py`: 360 independent original-grid models covering intersecting private copies, private binary encodings, canceled child denominators, quadratic constraints, signed objectives and both objective senses. All 352 returned proofs matched the exhaustive optimum; eight models safely declined.

Verdict for this SHA remains **blocked**, for a newly reproduced resource-cap defect. `_Polynomial.from_rationals` forms an unchecked common denominator using `math.lcm` and then scales every integer coefficient. Individually accepted rational coefficients can have largely coprime denominators, making this common scale much larger than the documented 4096-bit cap. Neither the LCM computation nor coefficient scaling is charged or checked.

`reviewer_scale_stress.py` builds 512 distinct square-free variable monomials divided by pairwise-coprime 52-bit constants raised to the 64th power, with nine bounded integer columns and 32 shared identical rows. Each normalized rational coefficient is below 4096 bits; the shared integer encoding accumulates roughly 1.6 million denominator bits. `prove(deadline=start+2.0)` returned `None` only after **6.604 seconds**. A smaller 128-term model with a 0.05-second deadline took 0.415 seconds. These local measurements establish a cap failure, not a solver speed claim.

Required correction: cap intermediate common scales and integer-scaled coefficients while constructing the polynomial representation, with budget checks during that construction. An incremental checked LCM avoids constructing the full oversized common denominator before refusal. Re-run this independent stress case and the feature suite on the replacement exact SHA.


## Final re-review of `dc4d20007c040d7a93cf1a84fdac92c63e50f671`

Verdict: **approved for the protocol decision run**, with no remaining blockers found. This is a correctness and implementation review; it makes no performance recommendation or merge decision.

The final delta constructs common polynomial scales incrementally, checks each scale before further growth, and checks every integer-scaled coefficient under the shared budget. Image, interval, substitution and quadratic arithmetic receive additional checked rational operations. The two decoder corrections remain in place, and generic constrained fibers use original uncompressed domains and rows. I inspected this delta against the complete earlier code and mathematical derivation. I verified that the worktree was clean and HEAD matched the exact final SHA.

Independent execution on this exact SHA:

- All **28 committed feature tests passed**, with one existing unknown pytest `timeout` configuration warning.
- **360 original-grid models** were checked by `reviewer_adversarial.py`; all **352 completed proofs** matched exhaustive original optima, and eight cases safely declined.
- The independently constructed 512-term coprime-denominator stress model safely declined in **0.062 seconds** with a two-second deadline. The oversized shared scale is now rejected before materialization.
- **14 additional checks** passed: directed min/max bounds for positive, negative, tiny and large coefficient values; refusal of an insufficient zero gap request; and invalid solver/NLP/MILP selector rejection with `DISCOPT_FINITE_FIBERS=1` enabled. The imported feature path was asserted to belong to the reviewed worktree.

The mathematical acceptance is conditional on the deliberately narrow recognizer: exact finite image tables cover every admitted product image; nearest-image lookup minimizes the normalized quadratic; original constrained fibers enumerate a complete integer core or remove one exactly quadratic coordinate through exact row interval unions; and continuous lifts must be uniquely rational and triangular. Unsupported domains, incomplete lifts, nonrepresentable publication points and resource exhaustion refuse. The original source is captured again before proof issuance, exact original feasibility is checked, and public numerical verification plus outward bound conversion protect transport. The disabled hook remains a switch read followed by ordinary dispatch.

The author's refreshed activation and off-check evidence remains required protocol evidence before benchmarking. The independent review approves this exact implementation SHA, not a later unreviewed tip.
