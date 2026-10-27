# SCIP constrained assignment counts

Candidate: `1d1bd4258cb81e6adbca544c73f96ac8a8924f71`, branch `feat/constrained-counts`, from frozen baseline `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.

This feature exactly solves a bounded discrete assignment class with count quotas or nonuniform Monge unary costs. It extends the unconstrained uniform-cost grid-count mechanism. It is default off under `presolving/constrainedcounts/enabled`; exact decision options are `presolving/constrainedcounts/enabled=TRUE`.

## Derivation and implementation

See `theory.md` for the complete fresh derivation. At fixed group counts, monotone pair-distance profiles give a lower bound attained by consecutive blocks. Monge uncrossing minimizes the linear costs at those same blocks. Extra rows must be exactly count-only after item potentials are removed. Per-group count bounds use an exact dynamic program; general coupled rows use complete count enumeration, declining if the fixed work cap is exceeded. Signed profiles are allowed without any convexity assumption.

The native source admits integer coefficients and everywhere-defined sum/monomial quadratic syntax, with checked arithmetic bounded by 2^40. An integer-column linear objective outside the objective epigraph is included in the optimized cost; the epigraph point is reconstructed separately. Original objective offsets stay in SCIP. Source recognition verifies every original coefficient, side and domain. Publication checks complete original/live source identity, explicit transformed integer domains, and full original/live point feasibility. Source rows must remain active and enabled. Individually tautological count rows are ignored and cannot authorize this extension of a uniform unconstrained grid. Active column pricing and Benders semantics decline. The native clique store, fixed/aggregated extras, variable lower/upper bound stores, both implication lists and original/global/local holes must also be empty on every mapped column, including the epigraph; this is rechecked after point callbacks. No feature source work occurs on the disabled execution path.

The code was written fresh from the derivation. Earlier R201–204 prototypes were a source of ideas only. Missing choices, disconnected/zero-edge group recognition, all-constant distance profiles with no strict anchor, arbitrary item couplings, unsupported expression syntax and cases beyond the fixed caps decline. No floating LP proof generator or extra dependency was introduced.

## Local checks

The CMake SCIP executable and the targeted Criterion executable were built using existing local SoPlex, PaPILO, IPOPT and Criterion dependencies. The local C/C++ compiler is GCC 13.3; the existing frozen baseline executable uses its recorded benchmark build. The deterministic off-check below matches them exactly; these checks make no timing claim.

```sh
cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts --target scip unittest-presol-constrainedcounts -j 2
/home/sgusev/build-scip/minlp-campaign-20261027/scip-constrained-counts/tests/presol/unittest-presol-constrainedcounts --verbose
```

All 25 targeted tests passed. They include independent complete original-assignment oracles for per-group bounds, coupled signed quotas, item-potential quotienting and Monge costs; distinct native objective/epigraph attainment; objective offset preservation; non-Monge/non-Toeplitz/item-coupling refusals; incomplete enumeration without authority; default-off behavior; changed live objectives, added/weakened live rows and weakly implied continuous domains; active pricers/Benders; and domain-restricted operands under zero scales. See `unit-tests.log`. UBSan instruments this new producer and its tests separately; see `unit-ubsan.log` for that result.

An early test fixture attempted to initialize a zero-subproblem default Benders decomposition and failed in the existing Benders lifecycle. It was corrected to exercise the callback's early active-Benders refusal before that unsupported lifecycle; all substantive feature guards remain. Initial build setup lacked a Boost include path and an allocation macro name was corrected before the successful builds. These were local setup/development failures, not accepted solver outcomes.

Generate the constructed NL instances and run activation/off-checks:

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/constrained-counts/scip/generate-local.py
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/constrained-counts/scip/check-local.py
```

The script converts the exact planned `cand_opts` string into SCIP settings, so misspelled options would fail the check. All three nine-item, three-group NL instances activate and return exact original-oracle optima: bounded 66, coupled budget 241, signed profile −377. Each uses zero branch-and-bound nodes and zero LP iterations. The independent oracle enumerates the original 3^9 assignments, not the reduced count states. This is activation/correctness evidence, not a timing improvement claim.

The off-check compares the baseline executable `/home/sgusev/build-scip/fix-244-245/release/build/bin/scip` with the candidate, feature off, on `bounded.nl`, `nvs01`, `nvs02` and `ex4_1_1`. Both builds are run twice. Settings are `lp/threads=1`, `parallel/maxnthreads=1`, node limit 1 and nonbinding time limit 1000 seconds; BLAS/OpenMP thread environment variables are one. Status, objective, bound, node count and every reported LP-iteration category are identical across all four observations of every instance. Results and complete logs are in `local-results.json` and the `.base*/.off*` files.

## Declared affected subset

The subset is defined by source structure before any server measurement: full binary assignment with at least three common ordered positions, two to eight complete nonzero within-group pair cliques, nondecreasing Toeplitz profiles and at least one strict ordering anchor, exact Monge unary costs, and only affine count rows modulo item potentials. At least one genuine count row or nonuniform unary cost is required. All fixed code caps apply: at most 257 total columns, 64 items, 8 groups, 96 rows, 24 count rows, checked 2^40 integer arithmetic, and the deterministic count/work caps.

A source-only census read all 1,609 NL headers. The fixed variable/row gate selected 715 and skipped 894. Native source parsing succeeded on 713 selected files and the exact producer accepted none. `ann_compressor_tanh` and `ann_fermentation_tanh` failed in the ordinary native NL reader; their status is recorded separately rather than counted as declines. No solver optimization or elapsed deadline was used. This supports no new affected official-family claim. `affected.txt` is empty among successfully parsed source cases; `census.json`, `census-inputs.txt`, `source-census.c` and `census-output.log` retain the complete evidence. The first header-reading script was changed from text to binary reads to handle binary NL payloads; the input gate itself was unchanged.

## Status and limits

Earlier approvals at `7a7d8a9a` were superseded after a later native metadata counterexample. Both whole-code reviewers now approve exact final safety fix `1d1bd4258cb81e6adbca544c73f96ac8a8924f71`. Each independently reran all 25 committed tests. GPT gpt-6.1-sol also repeated 100 actual native models against 138,432 original assignments and eight metadata probes under UBSan, including a bounded inactive multiaggregated owner whose rows/active columns and algebraic source still matched. The fixed-extra guard refused that owner. All prior approvals were explicitly superseded. The prior receipts are preserved under `superseded-7a7d8a9a/`. No PR, push, server decision run, decision ledger row or merge has been performed by this agent. The user forbids merges.

The full-set source screen found no accepted official input. Therefore constructed-class gains cannot establish usefulness on this benchmark, and the feature may produce a neutral/negative protocol decision. No historical speed ratio or smaller state space is being promoted as a new solver-speed result. If the campaign proceeds, the full 60-second decision and correctness/loss analysis remain required; an affected-subset table must reflect the actual declared data and this empty coverage finding, not selected improving instances.

A later crosscut review demonstrated that `SCIPcheckSol` can accept a proposed point while hidden native clique/implication metadata conflicts with subsequent fixing. Our new clique regression reproduced the old failure before the fix; the corrected producer refuses those native stores and preserves the ordinary solve. The first implication fixture mistakenly treated inference metadata as an independently enforced row: ordinary OFF and corrected ON both return 9, while that stronger artificial oracle expected 13. Its comparison logs are retained; the selected regression instead checks refusal and zero producer fixings at presolve. No source guard or solver tolerance was weakened.
