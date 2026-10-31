Closed as **not planned** under the user’s exact-method-only scope. This incumbent-only primal heuristic is preserved in the separate [archive PDF](https://github.com/sergey-gusev94/minlp-bench/blob/f23e41e862bae475ecb9d0a82f1567ed1fc246c1/report/heuristics.pdf) and [LaTeX source](https://github.com/sergey-gusev94/minlp-bench/blob/f23e41e862bae475ecb9d0a82f1567ed1fc246c1/report/heuristics.tex). Its measured source/branch and `rejected/functional-repair` tag are retained. The conditional theorem remains valid; exclusion is a scope decision rather than a correctness finding. The earlier OFF performance record below remains historical evidence. Nothing was merged and the switch remains off.

---

Historical implementation and performance description (before the later scope closure):

Protocol recommendation: **OFF**. The nvs09 gain is retained, but aggregate improvement thresholds fail and the waterno2_02 slowdown remains unexplained after bounded investigation. The method remains available behind its disabled switch; this PR remains open and unmerged.

When a primal repair has no independent continuous degree of freedom, evaluate its unique completion instead of launching a local NLP. The feature handles finite singleton boxes and acyclic scalar auxiliaries created by the factorable lifter. A verified completion supplies a primal point only; every refusal retains the ordinary NLP repair. No node bound, infeasibility, variable reduction or pruning authority is added.

Baseline: `8740242d1688072bd9b444cc106a5b2370ccad86` (frozen `baseline`). Branch: `feat/functional-repair`, created from that baseline. Reviewed candidate: `6bdece656942eb755e4657dfc6ae60424de5ac58`.

Switch: `DISCOPT_FUNCTIONAL_REPAIR=1`; default **off**. Exact decision-run `cand_opts`: `DISCOPT_FUNCTIONAL_REPAIR=1`.

**Leave this PR unmerged, as explicitly requested by the user.** Measurement and a documented default recommendation do not authorize merging it.

## Mathematics and implementation

Fixed independent coordinates and acyclic single-valued definitions `w_j=h_j(z,w_1,...,w_{j-1})` determine at most one completion by induction, provided each evaluation is defined and finite. Additional bounds and constraints can reject the point. A finite singleton box is the zero-definition case; fixed integer coordinates must be exactly integral. This exact-real observation motivates a numerically checked primal proposal, not an exact-real global certificate.

The owning lifter records definitions only when enabled and only on a successful fresh reformulation. Variable layouts, owning equality rows and flat DAG fingerprints are revalidated. Unsupported/custom definition nodes, unknown dependencies, cycles, nonfinite values and incompatible fixed outputs decline. Live parameters are read afresh. Caps are 512 scalar variables, 512 definitions, 1,024 constraint groups and 10,000 nodes/data values per inspected expression. These are size caps, not a hard completion deadline; the existing NLP time option caps only fallback NLP work.

Only the immutable original built-in POUNCE and Ipopt callable identities qualify. Custom, wrapped and publicly replaced backends preserve their calls. Existing option preparation and time-budget comparisons run before the optional shortcut, preserving validation errors. The new tuning field is appended after existing fields to preserve positional construction.

Every completion passes the existing strict heuristic rows, integrality, the current lifted point verifier, a fresh verifier on the immediate pre-factorable-lift source, and finite normalized objective agreement (relative tolerance 1e-9 with unit scale floor). That source may already contain earlier owning reformulations. The helper does **not** independently validate raw NL/ASL semantics across those earlier stages; outer `Model.solve` original-model checks remain responsible. Saved bounds are restored on success, refusal and argument-validation errors.

## Local checks

The Python-only branch uses the matching native extension freshly built from the frozen baseline. No native sources changed. From the feature worktree:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_functional_repair.py python/tests/test_functional_repair_guards.py python/tests/test_functional_repair_singleton.py python/tests/test_subnlp_integer_row_refutation.py
```

**48 passed**, with one existing pytest configuration warning because the timeout plugin is absent. No failures or skips. Targeted Ruff checks/format checks and `git diff --check` passed. These are targeted feature and adjacent integer-row checks, not a project-wide clean-test claim.

Coverage includes nested completion; finite singleton/vector/logic checks; both built-ins; custom/wrapped/replaced backends; row/source/layout mutation; live parameters; nonfinite values; maximization; bound restoration; exact integer singletons; opt-out/typed override; old positional tuning arguments; invalid options/time budgets; shared DAGs and cycle refusal.

### Activation with the exact planned option

The retained script's `harness` mode calls exactly `Model.solve(time_limit=60, threads=1)`, with no deterministic or node-limit override. A DEBUG handler counts successful completion records without replacing feature code or a backend.

```sh
for n in nvs06 nvs09; do
  env PYTHONPATH=/home/sgusev/worktrees/minlp-functional-repair/python DISCOPT_FUNCTIONAL_REPAIR=1 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RUST_LOG=error taskset -c 11 nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/functional-repair/check_instance.py /home/sgusev/minlp-bench-data/minlplib/nl/$n.nl /home/sgusev/work/minlp-campaign/functional-repair/$n-harness-on-final.json harness
done
```

| Instance | Status | Objective | Bound | Nodes | Completed repairs |
| --- | --- | ---: | ---: | ---: | ---: |
| nvs06 | optimal | 1.7703124999998692 | 1.7703124999998692 | 5 | 46 |
| nvs09 | optimal | -43.13433691801566 | -43.134336918036695 | 5 | 128 |

Both objectives agree with MINLPLib within the harness tolerance. These local records support activation and answer checks, **no timing claim**.

### Feature-off check

The script's numeric argument selects `Model.solve(time_limit=600,max_nodes=1,threads=1,deterministic=True)`. The baseline uses Python `-I`; the branch imports its own Python source with the same native extension. Both use sequential MILP cross-checking and single-thread dependency settings.

```sh
for n in nvs06 nvs09 nvs16; do
  for repetition in 1 2; do
    env DISCOPT_FUNCTIONAL_REPAIR=0 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RUST_LOG=error taskset -c 11 nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -I /home/sgusev/work/minlp-campaign/functional-repair/check_instance.py /home/sgusev/minlp-bench-data/minlplib/nl/$n.nl /home/sgusev/work/minlp-campaign/functional-repair/$n-base-$repetition.json 1
    env PYTHONPATH=/home/sgusev/worktrees/minlp-functional-repair/python DISCOPT_FUNCTIONAL_REPAIR=0 DISCOPT_MILP_CONCURRENT_CROSS=0 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 RUST_LOG=error taskset -c 11 nice -n 15 /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/functional-repair/check_instance.py /home/sgusev/minlp-bench-data/minlplib/nl/$n.nl /home/sgusev/work/minlp-campaign/functional-repair/$n-off-$repetition.json 1
  done
done
```

All twelve completed solves reproduced exactly within each build and between builds:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| nvs06 | feasible | 1.7703124999998692 | 1.3000150498906848 | 3 |
| nvs09 | feasible | -37.894799641495474 | -53.676905566460306 | 3 |
| nvs16 | feasible | 0.7031250000002327 | -641579762536.4432 | 3 |

The existing solver checks the node limit after a batch, hence three reported nodes. The 600 s time limit did not determine these stops. The existing nvs09 objective-reconciliation warning was identical in both arms. An expensive initial nvs23 off-check attempt was canceled before producing a result and is excluded from this evidence. The final option-order correction preserves the off path; enabled harness targets were repeated on the final SHA with identical recorded results.

## Independent reviews before the decision run

Both reviews approve the complete mathematics and implementation at **exactly `6bdece656942eb755e4657dfc6ae60424de5ac58`**:

- Independent `discopt_inventory` review: all owning source, numerical authority, fallback, mutable provenance, backend and compatibility contracts checked; final 48 tests independently passed. The initial option-validation ordering finding was fixed and the final two-file correction re-reviewed. Receipt: `review-independent.md`.
- Required independent **GPT gpt-6.1-sol** review (`sol_primal_review`): complete code/proof review, 48 tests independently passed, 36 additional nested repairs across both objective senses and live parameters verified, and new rejecting source-row cases confirmed fallback. Receipt: `review-gpt-6.1-sol.md`.

Neither approval is a speed/default decision. No unresolved correctness, mathematics or API blocker remains in these reviews.

## Prospective affected subsets

These cohorts are declared **before the decision run**, using the frozen MINLPLib metadata intersected with `sets/full.txt`, not observed winners or activation outcomes:

- Affected superset: at most 512 declared variables, at most 1,024 declared constraints, and at least one binary or integer variable: **647 instances**.
- Prespecified pure-integer focus: the same superset with zero declared continuous variables: **112 instances**.

These broad structural cohorts include dormant routes. Later transformations can fix coordinates or change sizes, so the full-set view must retain side effects outside these expected-focus cohorts. Every affected member must appear in the report table, alongside the full-set correctness and loss analysis.

<details>
<summary>All 647 prospective affected instance names</summary>

```text
4stufen
alan
autocorr_bern20-03
autocorr_bern20-05
autocorr_bern20-10
autocorr_bern20-15
autocorr_bern25-03
autocorr_bern25-06
autocorr_bern25-13
autocorr_bern25-19
autocorr_bern25-25
autocorr_bern30-04
autocorr_bern30-08
autocorr_bern30-15
autocorr_bern30-23
autocorr_bern30-30
autocorr_bern35-04
autocorr_bern35-09
autocorr_bern35-18
autocorr_bern35-26
autocorr_bern35-35fix
autocorr_bern40-05
autocorr_bern40-10
autocorr_bern40-20
autocorr_bern40-30
autocorr_bern40-40
autocorr_bern45-05
autocorr_bern45-11
autocorr_bern45-23
autocorr_bern45-34
autocorr_bern45-45
autocorr_bern50-06
autocorr_bern50-13
autocorr_bern50-25
autocorr_bern50-38
autocorr_bern50-50
autocorr_bern55-06
autocorr_bern55-14
autocorr_bern55-28
autocorr_bern55-41
autocorr_bern55-55
autocorr_bern60-08
autocorr_bern60-15
autocorr_bern60-30
autocorr_bern60-45
autocorr_bern60-60
ball_mk2_10
ball_mk2_30
ball_mk3_10
ball_mk3_20
ball_mk3_30
ball_mk4_05
ball_mk4_10
ball_mk4_15
batch
batch0812
batch0812_nc
batch_nc
batchdes
batchs101006m
beuster
blend029
blend146
blend480
blend531
blend718
blend721
blend852
cardqp_iqp
carton7
carton9
casctanks
chimera_mgw-c8-439-onc8-001
chimera_mgw-c8-439-onc8-002
chimera_mgw-c8-507-onc8-01
chimera_mgw-c8-507-onc8-02
chimera_selby-c8-onc8-01
chimera_selby-c8-onc8-02
clay0203hfsg
clay0203m
clay0204hfsg
clay0204m
clay0205hfsg
clay0205m
clay0303hfsg
clay0303m
clay0304hfsg
clay0304m
clay0305hfsg
clay0305m
color_lab2_4x0
color_lab3_3x0
color_lab3_4x0
color_lab6b_4x20
contvar
crossdock_15x7
crossdock_15x8
crudeoil_li01
crudeoil_pooling_ct1
crudeoil_pooling_ct2
csched1
csched1a
csched2
csched2a
cvxnonsep_normcon20
cvxnonsep_normcon20r
cvxnonsep_normcon30
cvxnonsep_normcon30r
cvxnonsep_normcon40
cvxnonsep_normcon40r
cvxnonsep_nsig20
cvxnonsep_nsig20r
cvxnonsep_nsig30
cvxnonsep_nsig30r
cvxnonsep_nsig40
cvxnonsep_nsig40r
cvxnonsep_pcon20
cvxnonsep_pcon20r
cvxnonsep_pcon30
cvxnonsep_pcon30r
cvxnonsep_pcon40
cvxnonsep_pcon40r
cvxnonsep_psig20
cvxnonsep_psig20r
cvxnonsep_psig30
cvxnonsep_psig30r
cvxnonsep_psig40
cvxnonsep_psig40r
deb10
deb6
du-opt
du-opt5
edgecross10-010
edgecross10-020
edgecross10-030
edgecross10-040
edgecross10-050
edgecross10-060
edgecross10-070
edgecross10-080
edgecross10-090
eg_all_s
eg_disc2_s
eg_disc_s
eg_int_s
elf
eniplac
enpro48pb
enpro56pb
ex1221
ex1222
ex1223
ex1223a
ex1223b
ex1224
ex1225
ex1226
ex1233
ex1243
ex1244
ex1252
ex1252a
ex1263
ex1263a
ex1264
ex1264a
ex1265
ex1265a
ex1266
ex1266a
ex3pb
ex4
fac1
fac2
fac3
feedtray
feedtray2
flay02h
flay02m
flay03h
flay03m
flay04h
flay04m
flay05h
flay05m
flay06m
fo7
fo7_2
fo7_ar25_1
fo7_ar2_1
fo7_ar3_1
fo7_ar4_1
fo7_ar5_1
fo8
fo8_ar25_1
fo8_ar2_1
fo8_ar3_1
fo8_ar4_1
fo8_ar5_1
fo9
fo9_ar25_1
fo9_ar2_1
fo9_ar3_1
fo9_ar4_1
fo9_ar5_1
forest
fuel
gabriel01
gabriel02
gabriel04
gasnet
gasprod_sarawak01
gastrans
gastrans040
gbd
gear
gear2
gear3
gear4
genpooling_lee1
genpooling_lee2
genpooling_meyer04
genpooling_meyer10
ghg_1veh
ghg_2veh
ghg_3veh
gkocis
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
hadamard_4
hadamard_5
hadamard_6
hadamard_7
hadamard_8
hadamard_9
heatexch_gen1
heatexch_gen2
heatexch_spec1
heatexch_spec2
heatexch_spec3
heatexch_trigen
hmittelman
hybriddynamic_fixed
hybriddynamic_var
hydroenergy1
ising2_5-300_5555
jit1
johnall
kan_peaks_h1_n2_g3
kport20
kport40
lip
m3
m6
m7
m7_ar25_1
m7_ar2_1
m7_ar3_1
m7_ar4_1
m7_ar5_1
mbtd
meanvarx
mpbp_06
multiplants_mtg1a
multiplants_mtg1b
multiplants_mtg1c
multiplants_mtg2
multiplants_mtg5
multiplants_mtg6
multiplants_stg1
multiplants_stg1a
multiplants_stg1b
multiplants_stg1c
multiplants_stg5
netmod_kar1
no7_ar25_1
no7_ar2_1
no7_ar3_1
no7_ar4_1
no7_ar5_1
nous1
nous2
nuclearva
nuclearvb
nuclearvc
nuclearvd
nuclearve
nuclearvf
nvs01
nvs02
nvs03
nvs04
nvs05
nvs06
nvs07
nvs08
nvs09
nvs10
nvs11
nvs12
nvs13
nvs14
nvs15
nvs16
nvs17
nvs18
nvs19
nvs20
nvs21
nvs22
nvs23
nvs24
o7
o7_2
o7_ar25_1
o7_ar2_1
o7_ar3_1
o7_ar4_1
o7_ar5_1
o8_ar4_1
o9_ar4_1
oaer
ortez
p_ball_10b_5p_2d_h
p_ball_10b_5p_2d_m
p_ball_10b_5p_3d_h
p_ball_10b_5p_3d_m
p_ball_10b_5p_4d_h
p_ball_10b_5p_4d_m
p_ball_10b_7p_3d_h
p_ball_10b_7p_3d_m
p_ball_15b_5p_2d_h
p_ball_15b_5p_2d_m
p_ball_20b_5p_2d_h
p_ball_20b_5p_2d_m
p_ball_20b_5p_3d_h
p_ball_20b_5p_3d_m
p_ball_30b_10p_2d_m
p_ball_30b_5p_2d_h
p_ball_30b_5p_2d_m
p_ball_30b_5p_3d_m
p_ball_30b_7p_2d_m
p_ball_40b_5p_3d_m
p_ball_40b_5p_4d_m
parallel
pedigree_ex485
pedigree_ex485_2
pedigree_sim400
pedigree_sp_top4_350tr
pooling_epa1
pooling_epa2
portfol_buyin
portfol_card
portfol_classical050_1
portfol_robust050_34
portfol_robust100_09
portfol_roundlot
portfol_shortfall050_68
portfol_shortfall100_04
primary
prob02
prob03
prob10
procsel
qap
qapw
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
qspp_0_13_0_1_10_1
qspp_0_14_0_1_10_1
qspp_0_15_0_1_10_1
ravempb
ringpack_10_1
ringpack_10_2
risk2bpb
rsyn0805hfsg
rsyn0805m
rsyn0805m02m
rsyn0810hfsg
rsyn0810m
rsyn0810m02m
rsyn0815hfsg
rsyn0815m
rsyn0815m02m
rsyn0820hfsg
rsyn0820m
rsyn0830hfsg
rsyn0830m
rsyn0840m
sep1
sfacloc1_2_90
sfacloc1_2_95
sfacloc1_3_90
sfacloc1_3_95
sfacloc1_4_90
sfacloc1_4_95
sfacloc2_2_90
sfacloc2_2_95
sfacloc2_3_90
sfacloc2_3_95
sfacloc2_4_90
sfacloc2_4_95
slay04h
slay04m
slay05h
slay05m
slay06h
slay06m
slay07h
slay07m
slay08m
slay09m
slay10m
smallinvDAXr1b010-011
smallinvDAXr1b020-022
smallinvDAXr1b050-055
smallinvDAXr1b100-110
smallinvDAXr1b150-165
smallinvDAXr1b200-220
smallinvDAXr2b010-011
smallinvDAXr2b020-022
smallinvDAXr2b050-055
smallinvDAXr2b100-110
smallinvDAXr2b150-165
smallinvDAXr2b200-220
smallinvDAXr3b010-011
smallinvDAXr3b020-022
smallinvDAXr3b050-055
smallinvDAXr3b100-110
smallinvDAXr3b150-165
smallinvDAXr3b200-220
smallinvDAXr4b010-011
smallinvDAXr4b020-022
smallinvDAXr4b050-055
smallinvDAXr4b100-110
smallinvDAXr4b150-165
smallinvDAXr4b200-220
smallinvDAXr5b010-011
smallinvDAXr5b020-022
smallinvDAXr5b050-055
smallinvDAXr5b100-110
smallinvDAXr5b150-165
smallinvDAXr5b200-220
sonet22v5
sonet23v4
sonet24v5
sonet25v6
sonetgr17
space25a
spectra2
sporttournament06
sporttournament08
sporttournament10
sporttournament12
sporttournament14
sporttournament16
sporttournament18
sporttournament20
sporttournament22
sporttournament24
sporttournament26
sporttournament28
sporttournament30
sporttournament32
spring
squfl010-025
squfl010-025persp
squfl010-040
sssd08-04
sssd08-04persp
sssd12-05
sssd12-05persp
sssd15-04
sssd15-04persp
sssd15-06
sssd15-06persp
sssd15-08
sssd15-08persp
sssd16-07
sssd16-07persp
sssd18-06
sssd18-06persp
sssd18-08
sssd18-08persp
sssd20-04
sssd20-04persp
sssd20-08
sssd20-08persp
sssd22-08
sssd22-08persp
sssd25-04
sssd25-04persp
sssd25-08
sssd25-08persp
st_e13
st_e14
st_e15
st_e27
st_e29
st_e31
st_e32
st_e35
st_e36
st_e38
st_e40
st_miqp1
st_miqp2
st_miqp3
st_miqp4
st_miqp5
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
stockcycle
supplychain
supplychainp1_020306
supplychainp1_030510
supplychainr1_020306
supplychainr1_030510
syn05hfsg
syn05m
syn05m02hfsg
syn05m02m
syn05m03hfsg
syn05m03m
syn05m04hfsg
syn05m04m
syn10hfsg
syn10m
syn10m02hfsg
syn10m02m
syn10m03hfsg
syn10m03m
syn10m04hfsg
syn10m04m
syn15hfsg
syn15m
syn15m02hfsg
syn15m02m
syn15m03hfsg
syn15m03m
syn15m04m
syn20hfsg
syn20m
syn20m02hfsg
syn20m02m
syn20m03m
syn30hfsg
syn30m
syn30m02m
syn40hfsg
syn40m
syn40m02m
synheat
synthes1
synthes2
synthes3
tanksize
tln12
tln2
tln4
tln5
tln6
tln7
tloss
tls2
tls4
tls5
tls6
tls7
tltr
toroidal2g20_5555
toroidal3g7_6666
transswitch0009p
transswitch0009r
transswitch0014p
transswitch0014r
transswitch0030p
transswitch0030r
transswitch0039p
transswitch0039r
tspn05
tspn08
tspn10
tspn12
tspn15
util
wager
wastepaper3
wastepaper4
wastepaper5
wastepaper6
water3
water4
watercontamination0202r
watercontamination0303r
waternd1
waternd2
waterno2_01
waterno2_02
waterno2_03
waters
watersbp
watersym1
watersym2
watertreatnd_conc
watertreatnd_flow
waterx
waterz
windfac
```

</details>

<details>
<summary>All 112 prespecified pure-integer focus names</summary>

```text
ball_mk2_10
ball_mk2_30
ball_mk3_10
ball_mk3_20
ball_mk3_30
ball_mk4_05
ball_mk4_10
ball_mk4_15
cardqp_iqp
chimera_mgw-c8-439-onc8-001
chimera_mgw-c8-439-onc8-002
chimera_mgw-c8-507-onc8-01
chimera_mgw-c8-507-onc8-02
chimera_selby-c8-onc8-01
chimera_selby-c8-onc8-02
color_lab2_4x0
color_lab3_3x0
color_lab3_4x0
color_lab6b_4x20
crossdock_15x7
crossdock_15x8
ex1263a
ex1264a
ex1265a
ex1266a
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
hmittelman
ising2_5-300_5555
nvs03
nvs04
nvs06
nvs07
nvs09
nvs10
nvs11
nvs12
nvs13
nvs15
nvs16
nvs17
nvs18
nvs19
nvs23
nvs24
prob02
prob03
qap
qspp_0_10_0_1_10_1
qspp_0_11_0_1_10_1
qspp_0_12_0_1_10_1
qspp_0_13_0_1_10_1
qspp_0_14_0_1_10_1
qspp_0_15_0_1_10_1
sonet22v5
sonet23v4
sonet24v5
sonet25v6
sonetgr17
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
tln12
tln2
tln4
tln5
tln6
tln7
tloss
tltr
toroidal2g20_5555
toroidal3g7_6666
```

</details>

## Decision measurement and retained evidence

The accepted recommendation is **OFF**, agreeing with the numerical default. The [decision run 40571357218](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40571357218) measured exact `6bdece656942eb755e4657dfc6ae60424de5ac58` using `solver=discopt`, `candidate=feat/functional-repair`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_FUNCTIONAL_REPAIR=1`, and all other defaults: 48 workers, no base options and no `fresh_base`. Stored baseline 40441271447 was reused with identical base CSV fields.

All 1,609 completion classes are unchanged: 604 verified solves, one unverified result and 1,004 limits. There are no wrong results, errors or new process anomalies. Original one-second-shift time SGM ratios are 1.000160 full-set, 1.000239 on the 647-member affected set, and 0.992165 on the separately prespecified 112-member focus. Common-finished ratios are 1.000504, 1.000549 and 0.985727 respectively; the last is not substituted for the all-instance timing rule. Every 647-case affected row and the separate 112-case focus remain reported, including refusals and adverse outcomes.

The useful `nvs09` speed gain remains part of this negative recommendation: 9.93→3.62 seconds and 31→5 nodes, supported by separate local activation checks. It does not establish a corpus-wide improvement. The sole severe slowdown is also retained:

| Instance | Baseline seconds / nodes | Candidate seconds / nodes |
| --- | ---: | ---: |
| `waterno2_02` | 25.96 / 193 | 53.25 / 353 |

Its actual-wall increase is 27.293 seconds. Bounded source/caller review found free continuous coordinates that prevent unique completion while they remain free, but transformations can change eligibility; the artifact supplies no activation/refusal or search trace. Neither successful proposals nor enabled-guard overhead interacting with timed heuristics is established as the cause. The slowdown remains unresolved; it is not labeled noise, proven nonactivation or an implementation bug. No simple justified source fix or extra run was identified.

Among 1,004 paired-limit cases there are seven better/eight worse incumbent outcomes and 47 stronger/39 weaker bounds. Affected and focus mean gaps worsen, so quality does not justify an ON override. These adverse quality rows remain visible alongside favorable observations. Root independently checked metadata, baseline identity, arithmetic and the raw/source investigation; the [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the full evidence.

The mathematically valid, verified primal shortcut remains a useful narrow method. No global certificate, uniform improvement or combined-feature claim is made. Local packet and all prior records remain under `/home/sgusev/work/minlp-campaign/functional-repair/`; local times are not performance evidence. No further run or source revision is authorized. The earlier performance recommendation retained the switch off. The subsequent scope closure stated above controls the current closed disposition; no merge was performed.
