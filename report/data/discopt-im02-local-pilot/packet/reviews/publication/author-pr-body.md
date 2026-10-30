The native spatial LP can reach the fractional one-of floor while missing the capacity-based integer strengthening. This pilot recognizes the complete loaded one-of line-distance objective and adds one globally integer-valid objective row, behind `DISCOPT_ONEHOT_TRANSPORT_FLOOR=1` (default OFF). It preserves ordinary reading, source rows, objective, incumbent checks and search. No transport reformulation, RLT/presolve switch, merge, default change or tag move is included.

Base: `main`, frozen `8740242d1688072bd9b444cc106a5b2370ccad86`.
Head: `90d0dd45e64262ca1977cc7a8eaf3004b34b5200`.
Exact candidate option: `DISCOPT_ONEHOT_TRANSPORT_FLOOR=1`.

The recognizer uses exact stored coefficients/domains/rows, checks every pair table and global label orientation, derives capacity occupancy and a source-bound spanning tree, then independently expands the complete native carrier. It refuses residual objective terms, unsupported semantics/domains, wider-than-binary64 floating storage, nonrepresentable aggregate coefficients and resource/ownership failures. Only minimized sign+1/offset0 direct-product carriers qualify. The fixed-row RHS rounds the certified floor downward, and the stored row is read back. OFF imports no floor module and does no new traversal. Explicit publication/source/bit/work/deadline caps bound the pilot.

On the completely authenticated crossdock source (NL SHA256 `4fbd777d98bd85cb1093f3017c45264ce13ee5e330e6cfd5fe597e5ea8cda419`), the fractional floor remains **12992**; capacities/tree prove the distinct integer floor **13092**. Neither is claimed to be the original optimum. Default `from_nl` / `Model.solve` instrumentation verifies the actual 2793-nonzero row with RHS-13092 reaches Rust. A final-source limited solve returns numerical root bound13091.9999999851. The long baseline returns12991.999999986823. These are not speed measurements or nonbinding OFF controls: both target probes overrun time budgets and find no incumbent. The extra row increases LP work; completed-solve benefit is unknown. The initial five-second probe delivers the row but leaves the LP undecided with no useful floor bound.

Validation:

- 36 local tests pass: focused source/coefficient/domain/capacity/permutation/ownership/rounding/refusal cases, native producer regressions and flag-audit contracts. Ruff and diff checks pass. The runner's missing pytest-timeout warning is retained.
- Two baseline and two OFF observations each on nvs03,nvs04,gear match status/objective/bound/nodes exactly. Final native-route OFF controls repeat baseline/OFF twice each on official nvs13 and a small continuous bilinear source; status/objective/bound/nodes/root bound match exactly, actual seed/NLP budgets do not bind, and the feature module is absent.
- An unchanged deterministic baseline helper confuses a remaining duration with an absolute seed deadline. Earlier600-second native observations skip seeding and their nonbinding claim is explicitly retracted. Final qualification uses a fixed1e9 declared budget under an external90s watchdog, reads actual future internal horizons, and verifies complete finite seed/NLP work. No baseline source fix is included.
- Python feature source reuses the exact unchanged Rust baseline facility SHA256 `8c9aad637ac0822321f21d049c2e28d9f04c0e5907e0297dec24ce2d81589224`; all140 Rust/build Git blobs equal frozen baseline. This is not an independent wheel-build reproduction.
- Two independent entire-final source/packet reviews bind this exact head and packet manifest `908e06cd04268f452c75792f68f970c3d92e75644759f5bb145945dca58b280b`. Review-discovered wider-float and test-boundary defects were fixed; their original reproductions/source/results remain preserved.

The prospective expected set is the103 prior-census fully discrete affine-header candidates below, fixed before any full results. Admission examines the current model after ordinary transformations; this is not a proof that the raw-header set covers every possible activation. Full1609 must retain unexpected activations, nonmatches/refusals and side effects. The second-crossdock work refusal and adverse color formulation cost remain history. No solver name/value hardcoding admits a source.

<details><summary>Fixed prior-census expected set (103 names)</summary>

```text
cardqp_iqp
celar6-sub0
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
color_lab2_4x0
color_lab3_3x0
color_lab3_4x0
color_lab6b_4x20
crossdock_15x7
crossdock_15x8
gams03
gear
graphpart_2g-0044-1601
graphpart_2g-0055-0062
graphpart_2g-0066-0066
graphpart_2g-0077-0077
graphpart_2g-0088-0088
graphpart_2g-0099-9211
graphpart_2g-1010-0824
graphpart_2pm-0044-0044
graphpart_2pm-0055-0055
graphpart_2pm-0066-0066
graphpart_2pm-0077-0777
graphpart_2pm-0088-0888
graphpart_2pm-0099-0999
graphpart_3g-0234-0234
graphpart_3g-0244-0244
graphpart_3g-0333-0333
graphpart_3g-0334-0334
graphpart_3g-0344-0344
graphpart_3g-0444-0444
graphpart_3pm-0234-0234
graphpart_3pm-0244-0244
graphpart_3pm-0333-0333
graphpart_3pm-0334-0334
graphpart_3pm-0344-0344
graphpart_3pm-0444-0444
graphpart_clique-20
graphpart_clique-30
graphpart_clique-40
graphpart_clique-50
graphpart_clique-60
graphpart_clique-70
ising2_5-300_5555
maxcsp-ehi-85-297-12
maxcsp-ehi-85-297-36
maxcsp-ehi-85-297-71
maxcsp-ehi-90-315-70
maxcsp-geo50-20-d4-75-36
maxcsp-langford-3-11
nvs04
nvs06
nvs09
nvs15
nvs16
pb302035
pb302055
pb302075
pb302095
pb351535
pb351555
pb351575
pb351595
qap
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
qspp_0_13_0_1_10_1
qspp_0_14_0_1_10_1
qspp_0_15_0_1_10_1
st_miqp1
st_miqp2
st_miqp3
st_test1
st_test2
st_test3
st_test4
st_test5
st_test6
st_test8
st_testgr1
st_testgr3
st_testph4
toroidal2g20_5555
toroidal3g7_6666
```

</details>

All historical negative evidence is retained, including nonrepresentable aggregates, missing sidecars/parser dependency, cap refusals,84 capped native outcomes,65 rounded feasible points,7 raw residual vectors,19 missing incumbents, weaker historical duals and incomplete timing/arm balance. Local integer proofs and fixtures establish no speed or general completeness.

Server activation is **pending**: this patch has no persistent production activation marker in SolveResult. Local actual-Rust readback cannot make a future standard worker emit activated.txt. ROOT must obtain separately qualified server activation evidence before attributing server outcomes. Mathematical acceptance, local native qualification, shared-report publication, DATA acceptance and speed judgment are separate. ROOT alone decides whether to release full1609/60s/24-auto with empty baseline options and no fresh base. No dispatch/watch/merge is performed here.

Source contract: `docs/dev/onehot-transport-floor.md`. Full local packet: `/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/` (`ready.json`, exact manifests, complete logs, failures, two review receipts, implementation-draft.md and report-ready implementation.tex). ROOT owns shared-report integration.
