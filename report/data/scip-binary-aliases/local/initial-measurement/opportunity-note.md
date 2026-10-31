# Native binary aliases: bounded structural opportunity check

Measured source is `ada5977a9a83b4dfdf7958ef98eda272444d1eee`, run `40574992593`. There is one coherent small revision worth considering: retain the existing exact domination calculation but omit publication of stored-degree-one bond relations, and leave ordinary two-effective-variable affine equalities to SCIP's linear handler. This is a proposed scope restriction, not a correctness repair or a demonstrated performance improvement. No source has been changed and no revised result is claimed.

The present measured candidate has three clear gains and three new clear losses inside its unchanged 57-case declaration. The two MIS losses are also severe slowdowns. They cannot be dismissed using the baseline control, which solves these same MIS and pooling cases with essentially the original times, optimal values and node counts. Any recommendation on ada must retain that evidence. Root owns both its current decision and whether to authorize the single revision below.

## Evidence and execution boundary

`opportunity-probe/measured-six.json` binds the six original NL files, measured raw records/line anchors, CSV rows, references and run metadata. Root's immutable predecision metrics are `decision-root-metrics-prejudgment.json`, SHA256 `6a33462a32e6c182e0d14d0da7bb9e54e97ebd79b9def34af7a3734ec3f6879c`. The independent full measurement investigation is `decision-investigation.md`; its all-3,218-record audit, process/correctness findings, paired-limit quality and all losses remain authoritative and are not replaced by this narrower opportunity check.

Existing local activation evidence covers `ising2_5-300_5555` (263 aggregations) and two different Chimera Ising controls (1,007/1,042). It does not retain route/application traces for the two measured maxcut gains, either MIS loss, or pooling ct2. The successful server records contain final scalar fields, not presolver relation or root-LP histories. Mathematical admissibility and terminal node counts therefore cannot identify which relations native aggregation accepted on the server.

Root authorized exactly one fixed-six diagnostic after receiving the initial read-only source assessment. `opportunity-probe/recognize.cpp` includes the byte-identical ada producer and links against the existing assertion-enabled Debug frozen-baseline library. Its only model lifecycle operations are read, transform and free. It calls the unmodified `endpointAliases`, `polynomialModel` and `quadraticDominance` functions; it never calls `applyRelations`, presolve or solve. A separate descriptive replay follows the returned relations without choosing or changing them. There are no timings, policy trials, extra models, cap/order searches or optimization results from this probe.

The baseline Debug source is clean `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Producer SHA256 is `417ff3869afdfdbef2e47d17fc4fafba4becc29a2550b82f14bfe68a82053956`; library SHA256 is `7980fa0391fcef272447d0681a8c8b44257ea517e035f0883eae589500067a86`. Compile/run commands, headers/configuration identities, executable identity, exit-zero record, raw TSV and structured results are preserved under `opportunity-probe/`. The secondary agent inspected the harness before execution and the proof/interpretation afterward. The frozen feature branch, build and ready files were not changed.

## Supported routes and graph observations

All six sources maximize. Maxcut, Ising and MIS have no original constraint rows and a binary quadratic objective. Their native imports add one free objective carrier and one nonlinear row. They share the domination route. Pooling ct2 has 403 variables, including 108 binaries and 295 continuous variables, and 732 original rows; its main source cannot enter the full-cube domination contract and instead has an endpoint match.

| Source | Measured base → ada | Diagnostic proposals | Abstract binary vertices | Stored objective edges |
| --- | --- | ---: | ---: | ---: |
| `chimera_k64maxcut-01` | limit 60.07 s → optimal 7.13 s | 1,037 bonds | 1,101 → 64 | 1,370 → 333 |
| `chimera_k64maxcut-02` | limit 60.07 s → optimal 6.78 s | 1,081 bonds | 1,145 → 64 | 1,414 → 333 |
| `ising2_5-300_5555` | limit 60.17 s → optimal 2.27 s | 263 bonds | 300 → 37 | 34,576 → 645 |
| `chimera_mis-01` | optimal 8.78 s → limit 60.11 s | 61 bonds | 2,032 → 1,971 | 4,411 → 4,350 |
| `chimera_mis-02` | optimal 10.59 s → limit 60.14 s | 37 bonds | 2,032 → 1,995 | 4,465 → 4,428 |
| `crudeoil_pooling_ct2` | optimal 44.49 s → limit 60.08 s | one endpoint complement | not a cube contraction | not applicable |

There are no fixing proposals in the five domination chains. Every MIS proposal identifies a stored-degree-one vertex with the same hub, `t_i2031`, using positive spin sign. Both chains create **zero** new adjacency entries. Their initial maximum degrees are 1,511 and 1,493; after the leaf removals they are 1,450 and 1,456. Fill growth is therefore not a supported explanation of those losses.

The maxcut chains eliminate vertices of stored degree 2–9. They create 3,675/4,049 target adjacency entries over the complete replay, while total stored edge count never exceeds its initial value; both finish with maximum degree 17. Ising removes stored degrees 33–288, creates 6,075 target entries and performs 3,305 updates whose resulting interval is exactly zero. It ends with 645 stored edges, of which 617 are potentially nonzero. Its peak stored edge count also does not exceed the initial count.

These are representation statistics, not total solver work or native application counts. The producer deliberately retains zero and uncertain interval adjacency entries. Consequently stored degree is not certified exact nonzero graph degree. The replay's field-upper-absolute counts also do not prove nonzero fields; this packet does not establish that the MIS leaf eliminations contribute only a constant. No such claim is needed for the proposed filter.

## Pooling's exact owner and ordinary native handling

The observed endpoint relation is `t_b355+t_b361=1`, with owner candidate `lc386`. This is more than a coefficient-summary inference: the immutable NL source has nonlinear component `C386: n0`, linear Jacobian component `J386 2` with entries `(355,1)` and `(361,1)`, and row bound `r[386] = 4 1`, an equality to one. Both columns have explicit binary declarations and bounds `[0,1]`. The transformed recognizer finds exactly the same two-term affine equality; both variables are distinct and their coefficients are nonzero. There is no hidden nonlinear part in this owning row.

The frozen native linear handler already owns this operation. `cons_linear.c:10416–10455` dispatches a two-variable equality to `convertBinaryEquality`; `9461–9516` calls `SCIPaggregateVars` with the actual row coefficients and deletes the row if redundant. The presolver invokes this equality conversion at `16503–16506`. This establishes an existing direct native aggregation path, not that baseline actually takes an identical target/order at a particular time. The custom plugin's priority 200,000,000 can preempt that ordinary handler with its own variable order.

The retained endpoint census reports one proposal per matched source, including pooling ct2. This does not show that those models have no later multiway match: that census stops at the first recognized row. Skipping ordinary pairs should not be described as removing a useless route.

## Endpoint timing benefits and negative evidence

`opportunity-probe/endpoint-stratum.json` preserves a descriptive view of the already declared 34 endpoint cases; it is not a new affected cohort or adjusted official result. They change from eleven to ten solved, with no newly solved case and the clear pooling loss. Ten common-solved cases have SGM 4.047049684 → 3.867628282 seconds, ratio 0.955666123.

Some individual timings are useful: `gasprod_sarawak01` improves 1.92 → 0.92 seconds and 184 → 111 nodes, while `sfacloc2_2_90` improves 6.13 → 3.82 seconds and 473 → 362 nodes. The separate baseline control remains at 1.92 seconds/184 nodes and 6.03 seconds/473 nodes, respectively. `forest` improves 20.61 → 19.60 seconds but uses more nodes; other endpoint cases worsen, including `sfacloc2_2_80` at 34.03 → 43.38 seconds. No server trace isolates how much of any timing difference comes from a particular endpoint aggregation or copied solve.

Thus the proposed arity restriction may forfeit beneficial early handling of some ordinary pairs. Its rationale is ownership and reduced intervention, not absence of endpoint benefits. It retains the feature's distinct multiway extremal-equality inference while deferring the direct two-variable case to an existing native operation.

The independent audit also retains broader adverse quality outcomes: candidate paired-limit incumbents worsen on twenty cases, improve on twenty-eight, and two fewer paired limits retain an incumbent. Large cohort deteriorations include other Chimera cases, pooling ct3, sonet24v5 and a missing nuclearvb incumbent. The proposed guards are not proved to remedy those cases, and this check imports none of those extra models. A later judgment must retain that full view rather than consider only six selected outcomes.

## At most one proposed combined revision

I recommend only the following small scope experiment if root chooses to continue:

1. In `endpointAliases`, count distinct exact nonzero coefficient entries after duplicate combination and the singleton checks around `presol_binaryaliases.cpp:255–263`. Skip rows with fewer than three effective participants before selector recognition. Raw padded array length and map size including canceled zeros are insufficient. This leaves ordinary direct binary equalities to the native handler and keeps the existing many-variable theorem.
2. At the proposal append around `presol_binaryaliases.cpp:530`, omit only bond proposals (`target>=0`) whose selected vertex has exactly one **stored** adjacency entry. Keep all internal active-state, field and edge substitutions, interval arithmetic, zero entries, charges, caps, selection and order at lines 531 onward unchanged. Field-fixing proposals are unchanged. This is a publication filter on the existing proof sequence, not a new graph-core algorithm or a different greedy search.

The second point has a simple correctness argument. Existing induction proves every generated relation for **every original minimizer**, including identities used only as internal lemmas. Publishing a subset still preserves all original minimizers. An omitted variable remains ordinary and live in the original SCIP model; it needs no reconstruction record from this plugin. Later relations retain their original variable pointers and remain valid even if an earlier lemma was not aggregated. The existing implementation already tolerates native aggregation declining an individual proposal. This argument requires retaining every internal substitution; skipping proof updates would be a different change.

On exactly the saved just-transformed six-source trace, this filter removes all 61/37 MIS proposals and no proposal from any of the three gained chains. Since their computation remains identical and no selected stored degree there is one, the gain-case proposal pointers, signs and order would be unchanged by induction. This is a source-trace counterfactual, not a new execution or a guarantee of the server's presolve state, actual aggregations or solve time. It avoids a new size threshold, family name test, cap or order policy. Degree-one reductions are valid and sometimes beneficial; choosing not to publish them is a performance scope tradeoff.

The endpoint guard would reject the observed pooling pair, but may then reach a later multiway row that the old first-match census never inspected. Supported copies still receive this plugin and can enable it through copied parameters. Neither the fixed-six probe nor these structural rules establishes absence of later/copy reductions, zero overhead, recovery of every lost solve or retention of all gains. A main-only restriction is not part of this proposal; it would not by itself remove the demonstrated eligible main-source relations.

The original 57-name affected declaration must remain unchanged, with full-library results still examined. Run `40574992593` and its clear losses, severe cases, useful gains and quality tradeoffs remain USED measured history. This diagnostic is not a basis for changing those counts or publishing an ON claim. If root authorizes implementation, the one combined revision needs its normal local checks, fresh exact-head reviews and an authorized protocol measurement before any new performance judgment. No alternate cap/order/threshold exploration is proposed.

## Current disposition

This check identifies a concrete limited opportunity and no mathematical correctness defect. It does not justify enabling the measured ada implementation despite its new clear losses. Root may either keep it OFF with the full measured report, or authorize the single structural revision above. There has been no feature edit, extra test/solve, new server request, shared-report edit, remote action, ready/head/default change or merge.
