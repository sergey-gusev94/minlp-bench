Enable exact binary endpoint aliases and strict quadratic domination behind `presolving/binaryaliases/enabled` (default `FALSE`). Endpoint equalities establish binary equalities/complements; strict Ising field/bond domination reduces unconstrained quadratic binary objectives through SCIP's native fixing and aggregation APIs. This is a fresh implementation from the mathematical rules, not a prototype port.

Candidate commit: `ada5977a9a83b4dfdf7958ef98eda272444d1eee`. Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b` (`baseline`), from which `feat/binary-aliases` was created. Measured candidate options planned: `presolving/binaryaliases/enabled=TRUE`.

The proof tests use outward SCIP intervals and strict comparisons. The endpoint rule additionally requires exact activity/constant alignment. Objective domination checks the live transformed variables, objective, and sole nonlinear constraint, with a free objective carrier without implied integrality and no side constraints. It refuses inactive fixed/aggregate owners whose retained bounds can restrict the cube, and requires local/global bounds to coincide. Retained original and current syntax must be polynomial; unsupported domains remain refusals even under zero coefficients. Inactive/disabled/deleted/modifiable/local/unenforced/unchecked rows, weakly implied continuous columns, active pricing or Benders, missing interval rounding control, exact-solving mode, and unsupported/budget-exhausted sources decline. The objective route also refuses hidden native cliques, implications, variable bounds, original/global/local domain holes, unsupported no-constraint-object handlers and active counting mode. Strong-dual permission is respected. With the feature off, execution returns before inspecting the model.

Validation:

- `cmake --build /home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases --target scip unittest-presol-binaryaliases -j 4`.
- `LD_LIBRARY_PATH=/home/sgusev/minlp-bench-data/conda/scip-deps/lib /home/sgusev/build-scip/minlp-campaign-20261027/binary-aliases/tests/presol/unittest-presol-binaryaliases --verbose`: 28 contracts pass, including 112 exhaustive small minimization/maximization quadratic problems; carrier/side-row/domain/pricing/modifiable-row/inactive-owner refusals; endpoint and complement relations; strict ties; and default-off behavior.
- Exact option activation with single-thread settings on `chimera_k64ising-01`, `chimera_k64ising-02`, `ising2_5-300_5555`: 1,007, 1,042, 263 aggregations respectively. Two complete Chimera checks reach reference optimum 24.3 (3 and 112 nodes). Node-limited activation values are consistent with MINLPLib references.
- `python3 /home/sgusev/work/minlp-campaign/binary-aliases/run_local.py`: baseline and feature-off each repeated twice on `nvs04`, `gear`, `autocorr_bern20-03`, `nvs09`, using `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=1`, `limits/time=1000`. Status, objective, bound, nodes, and every printed LP iteration count are identical in all arms. No time budget binds. These local runs support no timing claims.

Declared affected subset before the decision run: the entire unconstrained full-binary quadratic objective family with at most 2,048 original variables (23 MINLPLib instances), plus models within the native 2,049-variable polynomial scope containing a full-binary affine endpoint equality satisfying the two-extrema theorem (34 source-census instances). The combined 57-name list and source-only census are recorded in the campaign report data. The census reads/transforms models without solving or consulting results. It inspected 783 structurally selected headers, including 111 additional declared-integer-only models, which added no matches. The census attempted 783 imports; `fuzzy` failed in the reader with return code -2 and is recorded as unsupported, rather than claimed as an admitted model. All remaining `full` instances are retained for side-effect analysis.

Both independent pre-server reviews approve exact candidate `ada5977a9a83b4dfdf7958ef98eda272444d1eee`: GPT gpt-6.1-sol and a separate native-code/mathematical reviewer. Receipts are `review-gpt-6.1-sol.md` and `review-independent.md`; their exact hashes are recorded in the campaign manifest. Independent checks pass all 28 committed contracts in Release and Debug, plus 29 scratch contracts covering 176 exhaustive quadratic models. Earlier approved candidates are preserved under `superseded-d9dcaac1/` and `superseded-7a9e750b/`. Decision configuration: SCIP, `base=baseline`, `candidate=feat/binary-aliases`, `set=full`, 60 s, candidate options above, all other inputs default. Decision and report links will be added after that run. This PR will remain unmerged as requested.

Objective reductions explicitly refuse unknown handlers that can enforce hidden feasibility without constraint objects, and active counting mode. The legal-API regression installs a hidden feasibility restriction with correct downward variable locks, verifies that SCIP rejects the source optimum, and confirms the corrected solve reaches objective 6. An additional legal earlier-presolver regression replaces z in [0,0.25] by 0.25*x0+0.25*x1 and retains its hidden bound through the standard fixedvar handler; the feature declines and SCIP reaches the correct optimum -6. Feasibility-implied endpoint identities retain their separate proof authority.

<details><summary>Declared 57-instance structural subset</summary>

```text
chimera_k64ising-01
chimera_k64ising-02
chimera_k64maxcut-01
chimera_k64maxcut-02
chimera_lga-01
chimera_lga-02
chimera_mgw-c16-2031-01
chimera_mgw-c16-2031-02
chimera_mgw-c8-439-onc8-001
chimera_mgw-c8-439-onc8-002
chimera_mgw-c8-507-onc8-01
chimera_mgw-c8-507-onc8-02
chimera_mis-01
chimera_mis-02
chimera_rfr-01
chimera_rfr-02
chimera_selby-c16-01
chimera_selby-c16-02
chimera_selby-c8-onc8-01
chimera_selby-c8-onc8-02
clay0203m
clay0204m
clay0205m
crudeoil_pooling_ct1
crudeoil_pooling_ct2
crudeoil_pooling_ct3
crudeoil_pooling_ct4
forest
gasprod_sarawak01
gasprod_sarawak16
ising2_5-300_5555
multiplants_mtg5
netmod_dol2
nuclearva
nuclearvb
nuclearvc
nuclearvd
nuclearve
nuclearvf
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
qspp_0_13_0_1_10_1
qspp_0_14_0_1_10_1
qspp_0_15_0_1_10_1
sfacloc2_2_80
sfacloc2_2_90
sfacloc2_2_95
sonet22v5
sonet23v4
sonet24v5
sonet25v6
sonetgr17
st_e31
toroidal2g20_5555
toroidal3g7_6666
util
```

</details>

