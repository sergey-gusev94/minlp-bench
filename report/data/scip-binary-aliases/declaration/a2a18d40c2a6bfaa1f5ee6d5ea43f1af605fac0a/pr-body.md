This revision narrows binary alias publication to multiway endpoint equalities and bond relations whose eliminated vertex has more than one stored adjacency entry. It keeps every internal proof substitution, field fixing, coefficient calculation, work limit and selection order. The switch remains off by default. Please leave this PR unmerged.

Candidate: `a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a` on `feat/binary-aliases`; frozen baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`. Exact candidate option: `presolving/binaryaliases/enabled=TRUE`.

### Mathematical and native scope

Endpoint participation is counted after exact duplicate-coefficient combination, excluding zero entries. An equality needs at least three distinct nonzero participants for this plugin's endpoint inference. SCIP's linear handler retains ownership of direct two-variable equalities through its existing aggregation path.

For strict quadratic domination, every internal fixing or bond identity holds at every minimizer of the captured current binary-cube objective at the start of the proof sequence. A stored-degree-one bond remains an internal lemma and is substituted into the proof graph, but is omitted from the native publication list. Every later identity still holds at all those minimizers, so publishing the subset retains an optimum of the current native problem. Omitted variables remain ordinary SCIP variables. Stored zero/uncertain adjacency entries retain their existing semantics; the filter is not an exact graph-core computation.

The existing interval, polynomial grammar, full-cube ownership, native metadata and source-row guards remain in force. Endpoint identities preserve every feasible point; objective identities require permitted strong dual reductions and the complete admitted unconstrained objective. Ordinary plugin/problem copying can enable the feature subject to the same guards. No copied-instance exclusion or whole-solve zero-overhead claim is added.

### Qualification

- All 33 final Criterion contracts pass. New contracts cover ordinary/padded pair refusal, retained multiway admission, isolated bond refusal, interacting-bond admission, and unpublished leaf lemmas enabling later published bonds and field fixings. The existing exhaustive signed/scaled min/max checks and source-authority regressions remain.
- Five exact-options native activations record 1,037/1,081 aggregations on the two maxcut gains, 263 on Ising2, and 1,007/1,042 on the existing Chimera Ising controls. The revised node-limited MIS01/MIS02/pooling-ct2 checks record zero feature reductions. These are local behavior checks, not timing or recovery claims.
- Four controls each run twice on baseline and twice with the revised switch OFF. All 16 records agree on status, objective, bound, nodes, every printed LP call/iteration count and zero-iteration call count. LP/search/BLAS threads are one, the node limit is one, and the 1,000-second time limit does not bind.
- Renewed independent whole-source and mathematics receipts, including an explicit GPT gpt-6.1-sol review, accompany the final qualification manifest. A compiled theory/report draft documents the publication-subset argument and exact native scope.

### Retained initial measurement

[Initial run 40574992593](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40574992593) measured `ada5977a9a83b4dfdf7958ef98eda272444d1eee` and remains **USED**. It is not a measurement of this revision, and no mathematical wrong answer is inferred from its performance losses.

| Initial outcome | Instances | Base → initial candidate |
| --- | --- | --- |
| Clear gains | `chimera_k64maxcut-01`, `chimera_k64maxcut-02`, `ising2_5-300_5555` | limits → 7.13 s, 6.78 s, 2.27 s |
| Clear losses | `chimera_mis-01`, `chimera_mis-02`, `crudeoil_pooling_ct2` | 8.78 s, 10.59 s, 44.49 s → limits |
| Borderline losses | `crudeoil_lee2_09`, `crudeoil_lee3_05` | near-cutoff proofs → limits |

The initial full set changes 796→794 solved, with the same five wrong and seven error cases. The declared subset remains 16→16 solved through three gains and three different clear losses. Both MIS losses exceed the actual 2×-and-5-second slowdown rule and have worse incumbents and open upper bounds. Pooling also loses incumbent quality. Broader paired-limit deterioration, including missing incumbents, remains in the retained report; the baseline control does not reproduce these three new clear losses.

The bounded diagnostic found only degree-one MIS bond proposals and a direct two-binary pooling equality, while all three gained chains used stored degree at least two. It executed read/transform/recognition only. That supported this one structural restriction; it did not establish the server's applied relations, a unique adverse mechanism or that the revision recovers those solves. The fresh candidate is **unmeasured** and has no ON recommendation until its authorized decision run.

The original 57-name affected declaration is unchanged, SHA256 `df67b0f0f40eb08f6dfa363adf05953c6011c5013621908ecbead69a7264fb65`. Full-library losses, severe slowdowns and quality changes must still be inspected; the cohort will not be selected again from favorable outcomes.

<details>
<summary>Unchanged affected declaration: 57 instances</summary>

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

