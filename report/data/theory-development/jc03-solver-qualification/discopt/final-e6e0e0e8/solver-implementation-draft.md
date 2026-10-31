# Discopt JC03 implementation and local evidence

The native spatial root can retain relaxation points that violate valid book/star couplings after its existing convex quadratic cuts. This adds one bounded, independently checked rational separation pass on existing square/product columns. `DISCOPT_BOOK_CUTS=1` enables it; the actual default stays **OFF**. No other flag is enabled. No merge or default change is authorized.

Base ref `main`, exact frozen base `8740242d1688072bd9b444cc106a5b2370ccad86`. Branch `feat/book-star-cuts`, exact head `e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c`. This PR isolates one solver implementation from that base.

The mathematical authority is Chapter 27 of report PR https://github.com/sergey-gusev94/minlp-bench/pull/1 at commit `87540072a075ece5241246e21cc3614d4f0de0bf`. Published JC03 theory SHA256 `b638ad75ca29bcf2aed3a90192b6965c89a9e812e2dc6f94812bdaba2f3e32fe`; current root integration gate SHA256 `dec6b01cd647ee9aff9bf8a3362c17f539dac3eb4563a704720d6a6924cf8e71` is PASS/ready_for_code. The frozen author receipt predates integration. The report checkpoint is immutable; the live report may later gain other chapters.

The implemented subset uses three proved movable-band forms, thresholds (1,2,3,4), (1,2,4,6), (1,3,4,6), W=1. It searches both hub families, center reversals, literal complements and repeated roles. Nine exact rational sampled assignments propose embeddings; each accepted positive-square embedding is repriced over all nonnegative scales by rational clipping. The sample/menu/caps and refusal of nonpositive literal query squares give no global no-cut certificate. Continuous form optimization, radical envelopes and arbitrary books are outside the code. The finite movable-band menu and exact sampled ranking offer bounded discovery beyond the old seed without adding global algebraic machinery.

The actual owning route is `_try_native_spatial_kernel`, after the final root/cutoff-box spec is chosen. Only that native call receives the callback. OFF imports/scans no feature data and creates no Python feature callback. The Rust callback-presence guard precedes new clock/status work. Native seed, coverage, cutoff probes and Python/MILP routes receive no callback.

Admission requires finite nonfixed original bounds and disjoint native output ownership: bare power-two descriptors and unit/zero-offset/single-original BLF products. No estimator, missing carrier, affine product guess or binary-square surrogate is promoted to equality. A center needs four square-bearing neighbors; entirely binary unit-box stars are screened. The native baseline does not impose the selected exact four-leaf hull plus shared PSD that would imply this family. No new lifting infrastructure is added.

Finite stored binary64 inputs become exact dyadics. Exact affine expansion and coalescing precede conversion. Export uses an exact graph-box conversion-error reserve, downward >= RHS rounding, nonnegative physical square coefficients and a strict scaled violation reserve; monotonicity extends graph validity to upward square rays. Nonfinite inputs, bit/output/range/time failures refuse without a consequence. Query copying is bounded to structural columns.

Rows belong to one spec root box and its descendants, including when incumbent-cutoff OBBT supplied that box. They never escape to a global fallback. Rust owns the row vectors and Rc cut pool; only binding rows are inherited. An undecided re-solve drops new rows and keeps the old decided node. The ordinary safe-bound/Farkas paths retain validity authority. Callback failures propagate. Native observer x is diagnostic; its historical matrix view still omits separated rows.

Caps: 32 originals, 1024 columns/descriptors, eight centers, sixteen leaves per center, 256 fixed-embedding repricings, eight rows, 4096 rational bits, one soft discovery second and the caller's outer deadline. Checks occur between bounded samples. Export requires nonzero scaled coefficients >=1e-10 and violation >1e-5*(1+absolute query activity). These limits may miss useful rows.

Local qualification at the exact head:

- Committed mathematical/export/source/native regressions plus targeted existing checks: **55 passed, 2 deselected**. Command: `PYTHONPATH=python /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python -B -m pytest python/tests/test_book_cuts.py python/tests/test_spatial_native_kernel.py python/tests/test_1236_native_kernel_root_metrics.py python/tests/test_native_kernel_vector_vars.py -q`. Ruff, format checks, cargo fmt and git diff checks passed.
- Exact `cand_opts=DISCOPT_BOOK_CUTS=1`: actual default native solves of `nvs13`, `nvs18`, `st_iqpbk1` each exported and accepted eight root rows; no manually changed route or unrelated feature option. Settings: threads=1, deterministic=True, max_nodes=1, time_limit=600, DISCOPT_MILP_CONCURRENT_CROSS=0. Available returned original points independently passed source feasibility/objective checks, and root bounds were below pinned reference optima. `nvs13` retains a degenerate root objective face despite removing its old LP point. This establishes activation and relaxation increment, with no timing or node-saving claim.
- OFF: `nvs13`, `nvs03`, `nvs04`, `gear`, twice per baseline/candidate, same deterministic settings. Status/objective/bound/node count identical within and between builds; feature module never imported. Outer time did not bind. Native tree node budget and reported whole-solve node count differ because existing exit polish performs extra work; the packet retains both.
- Candidate Rust release build and baseline source/binary/config identities are bound in `build-receipt.json`: Rust compiler/profile/features/flags/config match the frozen-source facility. No other-feature binary was used as baseline.

Prospective structural declaration: all **1609** full-set inputs are conservatively included because default presolve/reformulation may change carrier reach. A separate bounded raw-source scan identifies **41** syntactic nonbinary-star leads (924 size refusals, zero scan errors); these are not an activation list or exhaustive native census. Every official name and input hash, scanner/caps/refusals and both list hashes are retained. A finite scan is not proof of absence.

Two independent **entire current production-and-test-source** reviews, including GPT gpt-6.1-sol, PASS at this exact head. They cover mathematics, numerical export, actual native carrier readout, ownership/lifetime/cutoff scope, OFF, cost, tests and improvement choices. Initial OFF clock-check and new re-solve work-accounting findings were fixed, followed by renewed reviews and qualification. The inherited ordinary convex-cut loop's diagnostic pivot/OBBT work counters remain imperfect and unchanged; they must not be treated as exact cost measurements. No baseline mathematical/branch/node-count correctness defect was identified.

- Whole review receipt: `/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/reviews/whole-a-e6e0e0e8.json`, SHA256 `114cb4214a134e2e2fd320cb2f6df8a21d576d0c830af380772484cbe0a167b9`; six final file hashes and head bound.
- Whole review receipt: `/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/reviews/whole-b-e6e0e0e8.json`, SHA256 `f70152eebf1712067f5a2195c3a5cdfb4270d307fe1539cc688a1e547e0574d7`; six final file hashes and head bound.

Exact immutable local evidence packet: `/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/final-e6e0e0e8`. Qualification SHA256 `adc3314fbf21aa7d094de5330a1d66978bc4270c85dd78d40f9b7ce572bf5889`; build receipt SHA256 `2b7a6eb887ecc1647156e38e43d902e8e1fc55033c642a3aa1dcb8218d5fb07a`; OFF receipt SHA256 `6f48cc1f200d20f69b56eb992e121a75d7a2afd77c1bb83d717dccdf685ed0c7`. Structural census `/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072/structural-census.json` SHA256 `d9ec327986385a006d9edb18bb8594e1a2c909156472818af34dfa69d2f87ebc`; full affected-list SHA256 `db359b6ee0538402923ce951dd3120eeb6590a5eeac95e9e148472b47bfb2c0a`; raw-lead-list SHA256 `dfe2337c967782c3c61d158334f86744527c2de57da37a95703e054f14db9da9`. Commands, inputs, binary/config/source hashes, all adverse observations and superseded local checks are preserved under the release directory. Production contract and report draft are in `docs/dev/book-star-cuts.md` and the handoff packet.

Root alone dispatches qualified isolated experiments and edits the shared report/ledger/PDF. No workflow has been dispatched by this author; native prevalence and speed remain unmeasured. Freeze this head while queued; do not infer integration or combined-feature behavior.

# JC03 native root book cuts

`DISCOPT_BOOK_CUTS=1` enables one bounded separation pass at the actual native
spatial root, after its ordinary convex quadratic cuts. The default is OFF.
OFF reads the environment switch without importing the module, reading carrier
maps, allocating a callback or pricing rows. Python-tree solves, MILP routes,
and native seed/coverage/cutoff probes receive no book callback.

The release theory is Chapter 27 of minlp-bench report commit
87540072a075ece5241246e21cc3614d4f0de0bf. Its published component SHA256 is
b638ad75ca29bcf2aed3a90192b6965c89a9e812e2dc6f94812bdaba2f3e32fe.
The current integration receipt passed and released production work; the frozen
author packet's earlier ready_for_code=false is historical.

## Mathematical subset

Use the proved movable-band forms at thresholds (1,2,3,4), (1,2,4,6),
(1,3,4,6), with W=1. The first is the seed's all-scale family. Both hub
families, both center orientations, and both leaf literals are searched.
Repeated physical roles are allowed. At each of nine rational samples j/8,
choose independently each role's greatest clipped rational squared gain.
Each distinct proposed assignment is repriced over all nonnegative scales,
using the complete five-cell rational quadratic minimization for strictly
positive query literal squares. All stored finite binary64 data become exact
dyadic rationals before normalization, scoring, repricing or row construction.
There is no numerical proposal authority or radical arithmetic.

Copositivity follows from the movable-band weighted second-moment identity
and five-cell proof, including r=0. Every substituted argument is nonnegative
at graph points. All physical square coefficients are nonnegative, including
after complements, repetitions, affine expansion and column coalescing.
The adopted books have b<0, so complementary hubs have legal center curvature
at every nonnegative scale. Constant hubs also have nonnegative curvature.

The sampled proposer, caps and refusal of nonpositive literal query squares
lose global completeness. No no-cut, hull-membership or infeasibility
certificate is published. Unbounded form-parameter optimization, generic b>0
books, and full radical envelopes are outside this code.

## Source and row ownership

Only an accepted native SpatialKernelSpec is read, after any incumbent-cutoff
OBBT has selected its final box. Original columns need finite, nonfixed bounds.
A bare Monomial power-two descriptor supplies a square; a BLF descriptor with
one original per factor, unit coefficients and zero constants supplies a
product. Output ownership is disjoint. Missing or ambiguous carriers refuse.
Affine square descriptors, scaled/offset/compound products, implicit estimators,
binary-square surrogates and source-polynomial guesses are not admitted.

A center needs at least four square-bearing neighbors. Entirely binary stars
on [0,1] are screened because their edge McCormick marginals already give an
exact retained hull. The native baseline has convex-form OA; it does not impose
the full selected four-leaf quadratic hull plus shared PSD screen. The code
adds no product or square columns and enables no other feature.

The callback receives only structural columns, bounding its copied query memory
independently of the LP slack count. It captures its own exact maps and box. It is called only once at
the root, after ordinary root cuts. Root-box rows remain valid at descendants,
even if the box came from an incumbent cutoff; they never escape that native
solve to a global fallback. Rust owns row vectors and inherited cut pools via
Rc. Python callback storage is dropped when the native call returns. Only
binding rows are inherited under the existing cut-pool policy.

After exact affine expansion/coalescing, divide a row by its largest absolute
coefficient (including constant). Convert coefficients to binary64 and compute
exactly the minimum conversion error over finite underlying graph ranges.
Round the >= RHS downward after adding that reserve, then negate to native <=.
Verify nonnegative exported square coefficients and a strict exported
violation greater than 1e-5 times (1+absolute query activity). A graph proof
with these square signs extends to upward square rays; no finite observed
slack bound is used. Rows with nonzero coefficient below 1e-10 after scaling
refuse. Overflow, NaNs and excess bit lengths refuse.

Rust checks returned row shape, sorted unique columns, finiteness and caps.
A warm re-solve uses the ordinary safe-bound and verified-Farkas paths. An
undecided re-solve drops the new rows and preserves the prior decided node.
Callback exceptions propagate; they never authorize a row or cutoff.
The observer's x field is diagnostic and has no proof/publication authority.
Its historical matrix view still omits separated rows; x is the actual final
node point, while that matrix must not be advertised as its full final LP.

## Costs and supported choices

Limits: 32 originals, 1024 columns/descriptors, eight centers, sixteen leaves
per center, 256 distinct fixed-embedding repricings, eight retained rows,
4096-bit rational numerator/denominator, one second of soft discovery time,
and the caller's outer deadline. Deadline checks occur between bounded
samples; an individual bounded arithmetic operation is not interruptible.
Rows are ranked by exported relative violation; earlier rows remain valid if
later work refuses. Finite menus and bounded sampled assignments avoid a
large algebraic stack. Movable bands cost only a constant number of proposals;
no native dominance over the seed is claimed. Exact sampled ranking removes
winner-rounding errors cheaply. Small-star exhaustive discovery and global
envelopes remain alternatives if a concrete missed-cut/cost case warrants
more code. Extra rounds are deferred: a first pass must earn its LP/proof cost.

The actual nvs13 native root after 30 ordinary cut rounds has complete graph
carriers and admits violated book rows. It has a degenerate objective face:
these rows remove its old LP point without improving that one root objective.
This is a strict relaxation increment and native activation, not a timing or
node-saving result. Whole-solver speed, further cuts and native prevalence
remain empirical questions.

## Local validation and publication

Focused tests cover the band proof boundary, rational interior pricing,
repetitions, affine boxes, exact directed export on graph atoms and unbounded
square rays, source/bit/time refusal, single-call lifetime, actual native
post-convex-cut activation, and binding failures. Existing native-kernel,
root-metrics and vector-layout tests are also relevant. Tests and local runs
make no timing claim.

Before experiment dispatch, bind exact source/build hashes, exact-option
activation, deterministic repeated baseline/candidate OFF comparisons,
prospective structural cohort and two independent whole-source reviews in
the release evidence packet. An all-full-set conservative cohort is needed
because default presolve can alter original carriers and static bounded scans
are not exhaustive. All solver PRs remain unmerged; OFF remains the default.

The inherited ordinary convex-cut loop has a diagnostic work-accounting issue:
its successful rounds can count the replacement's pivots twice and omit the
prior final solve's pivots (and similarly OBBT work when enabled). This feature
does not change that baseline path. The new book re-solve accounts its own old
and replacement work separately, with a distinct regression. Total inherited
pivot counters must not be used as an exact cost measurement; the issue does
not alter solves, certified bounds, branch decisions or node counts.
