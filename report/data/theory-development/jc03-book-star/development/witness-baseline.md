# JC03 witness lineage and baseline compatibility

This is independent development work by `/root/witness` (gpt-6.1-sol), not a final whole-report review. Every read of a solver was `git show`, `git ls-tree`, or `git grep` at the required frozen commit. No solver code was edited or executed, and no build or performance experiment ran.

## Exact useful witness and what it establishes

The modest fixed row is

```
q = 7 -19t +13t² +y1² +12y2² +12y3² +y4²
    +(2t-1)y1 +(24t-18)y2 +(12-18t)y3 +(4-5t)y4.
```

It equals `h(1-t,t,y1,2y2,2y3,y4)` for the two-band six-variable copositive form. Thus it is nonnegative at every atom of `[0,1]^5`. Its five square coefficients are positive, so it also defines a valid row after arbitrary upward slack in precisely those square coordinates. It has no leaf–leaf product. Its monomial coefficient L1 norm, including the constant, is 149; its largest absolute coefficient is 24. These values are basis dependent. Neither is a solver efficacy guarantee.

The independent checker in `checks/witness_check.py` uses only `Fraction`, reconstructs the exact bounded clipping cells, verifies the original certificate's full shared 6-by-6 moment matrix by determinant/Sylvester tests, checks all ordered and diagonal full box RLT inequalities, and reconstructs all ten full triple moment matrices from all fifty tetrahedral blocks. It does not import or execute the author checker. The exact result is:

- full matrix positive definite;
- minimum full RLT slack `1/400000`;
- fifty symmetric positive-definite, entrywise-positive DNN4 blocks;
- all ten exact rational identities `M[{0}∪S,{0}∪S] = Σ B_j Z_j B_jᵀ` hold;
- `L_M(q) = -50583631/10000000000`;
- bounded leaf responses never exceed `1/2,3/4,1/4,1/2` respectively;
- the five exact clipped center pieces are nonnegative.

The probability-law implication needs the classical exact identity `DNN4 = CP4`. Every nonnegative rank-one factor `w wᵀ` of a block contributes mass `(Σw)²` at cube atom `Vw/(Σw)`; zero factors contribute nothing. The homogeneous top entry says the masses sum to one. This proves a real probability law for each triple. There is no claim of rational CP factors or rational atoms, and the laws for different triples need not agree on higher moments. The certificate gives a single common degree-two matrix, not a common global atom law.

The witness uses **zero epigraph slack**. Therefore it is simultaneously a compact graph-moment and square-epigraph counterexample to exactness of the stated strong baseline. It proves neither absence of all possible other solver-generated rows nor any native activation or solve-time improvement. The finite checker does not prove `CP4=DNN4`; this antecedent remains an explicit classical input in the report.

Command actually run:

```
python /home/sgusev/work/minlp-theory-speed-20261030/theory/jc03-book-star/checks/witness_check.py
```

It exited 0 and wrote `checks/witness-results.json`, status `PASS`. No project-wide verification or CI inspection was used.

## Exact source lineage and acceptance scopes

All paths in this subsection are relative to `/home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/`.

1. `directions/positive-star-followup/note.md`, SHA256 `5e802c9d72ccc3c1424699916852759de9049d86c09fca9bcfad2e415b627052`, is the older constant-first-hub/Drury scaled-cut and fixed-embedding clipping antecedent. Its Proposition 4 supplies at most five scalar quadratic cells and eleven distinct recovery candidates for a supplied embedding. Its old three-leaf lift status is superseded by the later R15 acceptance. No claim that its old provisional historical header determines present acceptance is made. The exact current nearlinear source-manifest pins this file; the nearlinear acceptance explicitly treats its fixed-book separator as an existing antecedent. I did not find a separate modern `acceptance.json` pinning this older file inside `parent-checks`, so that broader historical acceptance should not be invented.
2. `directions/star4-shor-boundary/report.md`, SHA256 `6d5d87175561d04ce997cdf8f9b4972e562a25d7d2b0308c137df5367c623a59`, is the older Drury shared-full-Shor/RLT plus all ten exact full-triple gap. Its current receipt is `parent-checks/star4-triples-acceptance/acceptance.json`, SHA256 `be23ccf2a897a0dc5d9781d92de4abf4b9fd78290dcc5b4fffd78f67ba9543f6`, decision `ACCEPTED_WITH_DISCLOSED_COORDINATION_DRIFT`. The accepted gap is `3315327881/10^10`; the sole disclosed drift was a historical coordination RESULTS hash, not the scientific report/certificate. The receipt excludes arbitrary finite-lift, family completeness, efficacy and runtime claims.
3. `directions/book6-cone-structure/report.md`, SHA256 `aae1f6b3fc9eabc0fd39b2b77ed6ce2b8db85d211860e7666e8aec9e5c700a98`, supplies the two-band form, elementary full copositivity/non-SPN proofs, bounded row q and the modest-coefficient exact strong-baseline witness. The certificate is `directions/book6-cone-structure/rational-certificate.json`, SHA256 `1e565778343b28f8015d3e313043a2eeb307d25b8f21c3af1151a71da7c8a508`.
4. `directions/star4-flat-band-obstruction/note.md`, SHA256 `bb2b56817a31a400e5a5f807dfc17dc1a0d8a23b8ce20a539d25c50a82b104b7`, independently develops all-even-power non-SOS and finite-SDP-lift obstruction/classification. Its current receipt is `parent-checks/star4-flat-band-acceptance/acceptance.json`, SHA256 `204af9cb458dab6f177100771168d0e027b90a12de82af81d18f8a14a738ce1e`, decision `ACCEPTED`, with three other whole reviewers. The receipt explicitly pins **both** the book6 report and its rational certificate, and accepts the modest row/witness as an R16 extension. Therefore stale provisional author headings do not nullify that current acceptance. The all-power/no-finite-lift results are not needed for JC03 clipping, pricing or row validity and should stay outside its necessary theory.
5. `directions/star3-cheaper-exactness/note.md`, SHA256 `c81b3c29351f4edf356f66ddf701c8f3dffb8f3850dcabf683c188cc342f3960`, and `directions/star3-square-graph-followup/note.md`, SHA256 `1d540afacea89ab019531b1eb3494a437d7c2e948a6d1081d730add35a19b6d0`, are governed by `parent-checks/star3-shor-acceptance/acceptance.json`, SHA256 `4a2f6837584fc697fa0179d40653803cbdf12f51a964009f417b4f99a9fb9143`, decision `ACCEPTED`. Exact scope: retained compact three-leaf-star projection of one shared order-five Shor matrix plus all 28 box RLT rows; epigraph version adds four nonnegative square rays. The hidden leaf–leaf completion need not itself have a joint law. No arbitrary model-row intersection exactness or four-leaf extension is accepted. This is precisely the antecedent needed to deduce that every violated four-role row on the promised full baseline uses four different physical leaves.
6. `directions/nearlinear-book-cut-separation/note.md`, SHA256 `2e886af62342b4d9820b95f038490322c4514192e5cc1ded69f57b570cd95986`, and its `source-manifest.json`, SHA256 `39b3d6a1ed2a56b21b0f8a94fbfc560f8ca3bbe88d1d0e4fde4e0f8047816312`, are governed by `parent-checks/nearlinear-book-acceptance/acceptance.json`, SHA256 `bf0a47151e773a11e4513dc1b082eca5596ff8414b33b89bdb674dd53c781cf1`, decision `ACCEPTED`. It accepts all-scale repeated-role pricing for a supplied rational copositive four-role book, optional leaf/center complements, `O(n log n)` rational/index operations, linear rational words and polynomial total-input bit work. Compact and `b<=0` epigraph modes recover rational rows; generic `b>0` legal-curvature epigraph mode may return algebraic rows. Constant-first-hub rational recovery is an accepted corollary but has no separate prototype interface. Distinctness is a full-shared-baseline promise, not something this sparse algorithm verifies.

The notes repository HEAD observed was `6b3f53d3b11cd1233c3001ea8c206df2af90a301`. `git status --short --untracked-files=all` confirms the nearlinear note, book6 report and certificate are **untracked**. Their exact current bytes and full SHA256 values above identify the sources; the notes HEAD alone does not reproduce them.

## Exact baseline inspection and actual mathematical increment

Discopt baseline: `8740242d1688072bd9b444cc106a5b2370ccad86`.

- `python/discopt/_relax/psd_cuts.py`, SHA256 `312911cac254be04a30547899662c89c889378c59b11708d5801c19175219026`: `_diag_col` accepts a real square carrier from `monomial` or `univariate_square`; an original variable is a diagonal only for a genuine binary. `_moment_blocks_for_set` and `_lifted_cliques` require every pair product to form their dense clique matrices. The separator already generates affine-SOS/eigenvalue cuts. It cannot be described as a solver with only uncoupled McCormick rows.
- `python/discopt/_relax/mccormick_lp.py`, SHA256 `ea5a49a322269f20627e5345caa521dc162690f0f1d8a169e20fdfda222310cc`: existing opt-in PSD and RLT loops, square support and work gates. `_separate_psd` begins near line 3402 and returns immediately if its own switch is off.
- `python/discopt/solver.py`, SHA256 `a92201b77e26fb10b31291039c20b8f851175a450e96df2c968ecde187349c11`: near 18775 constructs the LP McCormick relaxer, with psd and RLT controls, and near 19153 handles an inherited root PSD cut pool. This source route exists but the inspection is **not** proof that the benchmark reader/default models execute it. Native ownership, exact switch reach and eligible cohort remain required later source/activation work.

SCIP corrected AB5 baseline: `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`.

- `src/scip/sepa_interminor.c`, SHA256 `6feb41b8b58ba96a93f60c100d5778758f2ac63aeaf66ffe7eef1923c944444e`: existing principal-minor discovery from nonlinear DAGs. `detectMinors` near 295 recognizes power-two and coefficient-one two-child product expressions, obtains generated auxiliary variables, and maps lifted entries. This is a source/carrier inspection model, not a mathematical proof that arbitrary expression auxiliary variables are exact graph columns.
- `src/scip/sepa_rlt.c`, SHA256 `2135a3f7abea2d7e9d55bf2ca85fb7b2674e9b18c4488fb10eeb423763dc5105`: existing root RLT separator and optional hidden-product support. Its defaults and row families must not be called absent.
- `src/scip/cons_nonlinear.h`, SHA256 `19d76d9307db7b5b46ec2349e08a2dfa0be76058096bd12216142dcfe50e69e1`: bilinear terms distinguish explicit product variables (`nauxexprs=0`) from implicit affine estimator expressions (`nauxexprs>0`). An estimator is not an exact product column. Its under/overestimate flags matter; admission must establish the actual graph-extension authority before exporting a row.

Targeted `git grep` for `drury|book.cut|book.separator|two.band` in Discopt relaxation/Rust sources and SCIP core sources returned no matches at the stated commits. This weak textual negative is consistent with the planned new family but is not a proof of nonredundancy against every existing baseline implication.

The actual supported increment is a valid **four-leaf common-center coupling row using only means, own squares and center–leaf products**, which can separate points satisfying even full shared Shor/RLT and all ten exact full triples. The exact witness proves its mathematical novelty relative to those relaxation families. Dense PSD clique separation requires leaf–leaf carriers that the book row does not use. Neither witness nor source read establishes a native unresolved gap or a useful official affected cohort in either solver. Broader existing cuts or model-specific constraints may imply this particular row, and solver work may rise despite a stronger bound. The plausible whole-solver mechanism is fewer branch nodes or stronger root pruning with a small sparse row; that remains an unmeasured hypothesis.

## Redundancy, repeated roles and scope boundaries

If all center/leaves are binary and their ordinary pair McCormick constraints are present, the retained star pair hull is already exact. For each edge its four pair probabilities are `V_i`, `p−V_i`, `m_i−V_i`, and `1−p−m_i+V_i`, all nonnegative. They share center marginal p. Conditional on center 0 or 1, choose the leaves independently with the corresponding conditional means; when a center mass is zero, its edge masses are zero and its conditional law is irrelevant. This joint Bernoulli law realizes all retained means and star products; binary squares equal their means. Thus every box-valid star row is implied there. Arbitrarily dense external binary interactions are irrelevant to that local implication. All-binary connectivity is not a useful strength target.

Repeated roles are legal for validity because no distinct role product occurs. Repetitions with the same or opposite literal coalesce positive own-square coefficients. On an arbitrary sparse LP query, a negative row may use fewer than four physical leaves; that is sound and distinct-only pricing is not being solved. On the accepted **full shared** Shor/RLT promise, restriction to any ≤3 physical leaves belongs to the R15 exact retained projection, so no such row violates. All nonzero roles of a violated four-role row therefore use distinct physical leaves. Independent edge PSD pages or per-triple completions with inconsistent shared degree-two data do not establish this promise.

Local source bounds support only local rows, and epigraph carriers support only rows with nonnegative coefficients of each independently slack square. A compact graph row with a negative square coefficient cannot be silently applied to upward square slack. The two-band family has positive center-square coefficient `7α²+5αβ+β²`, so this particular sign issue is resolved for all nonnegative scales and complements; the general copositive-book case needs its explicit curvature domain.
