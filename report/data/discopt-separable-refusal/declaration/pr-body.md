## Change

Add a default-off exact guard that avoids distributing a quadratic raw term when its expanded separable-bound matcher cannot produce an accepted bound. The check evaluates one exact four-point mixed difference and a conservative dyadic coefficient envelope. It does not produce a bound or modify the model; the ordinary solver continues with its existing fallback.

- Branch: `feat/separable-refusal`.
- Frozen baseline and branch parent: `8740242d1688072bd9b444cc106a5b2370ccad86`.
- Candidate commit: `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1`.
- Switch: `DISCOPT_SEPARABLE_REFUSAL`, default `0` (off).
- Exact planned `cand_opts`: `DISCOPT_SEPARABLE_REFUSAL=1`.

## Proof and owning behavior

For a quadratic `f` and disjointly supported vectors `a,b`, the mixed difference `f(a+b)-f(a)-f(b)+f(0)` equals `a^T H b`. A nonzero exact difference proves a surviving mixed coefficient. The guard uses even/odd registered-variable indices with zero/one entries. A zero probe is inconclusive.

Source capture admits only owned scalar variables, finite dyadic constants, additive operations, multiplication, negation, powers zero through two, and division by literal signed powers of two, with syntactic degree at most two. It validates children before cancellation, rejects cycles, memoizes shared nodes, and checks graph/edge/storage caps before queuing. Every node carries four exact signed-integer value lanes and an absolute coefficient envelope `N/2^d`. Requiring `N < 2^53` and `d <= 900` ensures the existing coefficient folding and distribution cannot round away the witness. Zero subexpressions retain a positive computational envelope.

The hook runs only after successful exact-univariate recognition has failed and only in `expand_powers` mode. Accepted source syntax contains no transcendental or variable-denominator special atom; a surviving mixed quadratic monomial fails both affine and univariate matching. If the legacy traversal completes, it returns `None`; on some deep inputs it can instead fail before returning. The guard returns the same optional-attempt refusal early.

An upper expansion allowance is essential: the estimate must lie between 4096 and the existing distribution cap `2^20`. Above that cap the old code can retain an unexpanded square and validly bound it through the even-power path, so nonseparability alone must not skip it. Unexpanded mode and the earlier exact-univariate path remain unchanged. Raw terms are matched independently; cancellation between separate raw terms cannot rescue the old matcher.

Source capture caps are 2048 distinct nodes, 4096 child edges and 4096 pending frames. The policy considers models with 32 through 128 registered variables. There are no new dependencies, tuning fields, solver routes, bound changes, or model mutations. The off path reads its switch without importing the optional capture module.

## Prospective affected subset

Declared before measurement: all **313** `full` models with 32 through 128 original scalar coordinates. This size-based footprint includes unsupported/no-refusal controls and is independent of timing, gains, optimizer results or attainer feasibility. Actual callers still apply the narrower grammar, coefficient and expansion checks. Full-set comparison also retains all overhead and effects outside this footprint after solve-time transformations.

The structural list was generated from the frozen MINLPLib metadata. A separate original-DAG scan performed no optimization: it found **zero admitted original objective/row terms**, and six inputs encountered an earlier additive-flattening recursion failure. Those failures are outside this guard and are preserved in `source-census.json`; neither is presented as activation or a repaired solve. Constructed cases establish the mechanism. Public solver benefit remains a measurement question.

<details>
<summary>All 313 prospectively declared instances</summary>

```text
ann_compressor_exp
ann_compressor_tanh
ann_peaks_exp
ann_peaks_tanh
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
batch
batch0812
batch0812_nc
batch_nc
bayes2_20
bayes2_30
bayes2_50
blend029
cardqp_iqp
chain50
chakra
chenery
clay0203hfsg
clay0204m
clay0205m
clay0303hfsg
clay0303m
clay0304m
clay0305m
csched1
cvxnonsep_normcon20r
cvxnonsep_normcon30r
cvxnonsep_normcon40
cvxnonsep_normcon40r
cvxnonsep_nsig20r
cvxnonsep_nsig30r
cvxnonsep_nsig40
cvxnonsep_nsig40r
cvxnonsep_pcon20r
cvxnonsep_pcon30r
cvxnonsep_pcon40
cvxnonsep_pcon40r
cvxnonsep_psig20r
cvxnonsep_psig30r
cvxnonsep_psig40
cvxnonsep_psig40r
demo7
edgecross10-010
edgecross10-020
edgecross10-030
edgecross10-040
edgecross10-050
edgecross10-060
edgecross10-070
edgecross10-080
edgecross10-090
elec25
elf
enpro56pb
etamac
ex1233
ex1243
ex1244
ex1252
ex1263
ex1264
ex1265a
ex1266a
ex3pb
ex4
ex5_2_5
ex5_3_3
ex8_2_1b
ex8_2_4b
ex8_3_13
ex8_3_2
ex8_3_3
ex8_3_4
ex8_3_5
ex8_3_7
ex8_3_8
ex8_3_9
ex8_4_3
ex8_4_7
ex8_4_8_bnd
ex8_6_1
fac2
fac3
feedtray
feedtray2
flay02h
flay03h
flay04m
flay05m
flay06m
fo7
fo7_2
fo7_ar25_1
fo7_ar2_1
fo7_ar3_1
fo7_ar4_1
fo7_ar5_1
gasnet
gastrans
genpooling_lee1
genpooling_lee2
genpooling_meyer04
ghg_2veh
ghg_3veh
graphpart_2g-0044-1601
graphpart_2g-0055-0062
graphpart_2g-0066-0066
graphpart_2pm-0044-0044
graphpart_2pm-0055-0055
graphpart_2pm-0066-0066
graphpart_3g-0234-0234
graphpart_3g-0244-0244
graphpart_3g-0333-0333
graphpart_3g-0334-0334
graphpart_3pm-0234-0234
graphpart_3pm-0244-0244
graphpart_3pm-0333-0333
graphpart_3pm-0334-0334
graphpart_clique-20
graphpart_clique-30
graphpart_clique-40
gsg_0001
hadamard_6
hadamard_7
hadamard_8
hadamard_9
heatexch_gen1
heatexch_spec1
heatexch_spec2
hybriddynamic_fixed
hybriddynamic_fixedcc
hybriddynamic_var
kall_circlespolygons_c1p11
kall_circlespolygons_c1p12
kall_circlespolygons_c1p13
kall_circlesrectangles_c1r11
kall_circlesrectangles_c1r12
kall_circlesrectangles_c1r13
kall_ellipsoids_tc02b
knp3-12
knp4-24
korcns
kport20
kriging_peaks-full020
kriging_peaks-full030
kriging_peaks-full050
lakes
launch
lip
m6
m7
m7_ar25_1
m7_ar2_1
m7_ar3_1
m7_ar4_1
m7_ar5_1
meanvarx
minlphi
no7_ar25_1
no7_ar2_1
no7_ar3_1
no7_ar4_1
no7_ar5_1
nous1
nous2
o7
o7_2
o7_ar25_1
o7_ar2_1
o7_ar3_1
o7_ar4_1
o7_ar5_1
ortez
orth_d3m6_pl
orth_d4m6_pl
otpop
p_ball_10b_5p_2d_m
p_ball_10b_5p_3d_m
p_ball_10b_5p_4d_m
p_ball_15b_5p_2d_m
pindyck
polygon25
polygon50
pooling_adhya1pq
pooling_adhya1stp
pooling_adhya1tp
pooling_adhya2pq
pooling_adhya2stp
pooling_adhya2tp
pooling_adhya3pq
pooling_adhya3stp
pooling_adhya3tp
pooling_adhya4pq
pooling_adhya4stp
pooling_adhya4tp
pooling_bental5pq
pooling_bental5stp
pooling_bental5tp
pooling_foulds2pq
pooling_foulds2stp
pooling_foulds2tp
pooling_rt2pq
pooling_rt2stp
pooling_rt2tp
powerflow0009p
powerflow0009r
powerflow0014p
powerflow0014r
pricing050
primary
qp3
ramsey
ravempb
ringpack_10_1
ringpack_10_2
slay04m
slay05m
slay06m
spectra2
sporttournament10
sporttournament12
sporttournament14
sporttournament16
sssd08-04
sssd08-04persp
sssd12-05
sssd12-05persp
sssd15-04
sssd15-04persp
sssd20-04
sssd20-04persp
sssd25-04
sssd25-04persp
st_e31
st_e32
st_e35
st_rv8
st_rv9
supplychainr1_020306
syn05hfsg
syn05m02hfsg
syn05m02m
syn05m03m
syn05m04m
syn10hfsg
syn10m
syn10m02m
syn15hfsg
syn15m
syn20m
syn30m
synheat
tanksize
tln5
tln6
tln7
tloss
tls2
tls4
tltr
transswitch0009p
transswitch0009r
tspn08
tspn10
tspn12
wastepaper3
wastepaper4
wastepaper5
wastewater02m2
wastewater04m2
wastewater05m1
wastewater11m1
wastewater14m1
wastewater15m1
water
waternd1
waterund01
waterund08
waterund11
waterund14
waterund17
waterund18
waterund25
waterx
```

</details>

## Local checks

From `/home/sgusev/worktrees/minlp-separable-refusal`:

```sh
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_separable_refusal.py
PYTHONPATH=python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python -m pytest -q python/tests/test_issue_1542_shift_cancellation.py -m correctness -k "separable_floor_is_valid_and_tight_under_large_shifts or exact_polynomial_is_exact or polynomial_floor_never_exceeds_true_minimum"
ruff check python/discopt/_relax/milp_relaxation.py python/discopt/_relax/separable_refusal.py python/tests/test_separable_refusal.py
git diff --check
```

Results: 20 feature tests passed. They include 60 independently computed exact dyadic mixed-difference comparisons, unchanged legacy matcher refusals, unexpanded-square preservation, exact-univariate priority, coefficient extremes, unsupported hidden domains, foreign/array variables, cyclic/shared graphs, default-off imports, and the expansion upper limit. Two selected existing exact polynomial-floor tests passed, one was skipped and seven were deselected by repository gates. Ruff and whitespace checks passed. The only pytest warning is the unavailable timeout configuration option.

Protocol checks used:

```sh
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /home/sgusev/work/minlp-campaign/separable-refusal/check_local.py
```

Each off-check instance was solved twice per build in fresh processes: frozen baseline via `python -I`, and candidate via its Python worktree with the identical baseline native extension. Settings were deterministic mode (`deterministic=True`, `DISCOPT_DETERMINISTIC=1`), one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, five nodes and a nonbinding 600-second limit. Every within-build and cross-build status, objective, bound and node count matched exactly:

| Instance | Status | Objective | Bound | Nodes |
| --- | --- | ---: | ---: | ---: |
| nvs03 | optimal | 16.0 | 16.0 | 3 |
| nvs08 | optimal | 23.449727356690495 | 23.449727347181057 | 5 |
| autocorr_bern20-03 | optimal | -72.0 | -72.0 | 1 |
| synthetic64 | optimal | -4096.0 | -4096.000000000084 | 3 |

Every returned point passed original-model `verify_point`.

Actual whole-solver activation used the exact planned `DISCOPT_SEPARABLE_REFUSAL=1`. Three constructed negative-square models—64 variables, 80 variables, and the 64-variable objective divided by two—each recorded three guard refusals. The normal solver returned verified optima `-4096`, `-6400` and `-2048`, respectively. The 64-variable enabled result also matched its baseline/off status, objective, bound and node count. These checks support activation and unchanged mathematical results, and make **no local timing claim**.

The report source, command logs, tuple records and census are retained under `/home/sgusev/work/minlp-campaign/separable-refusal/` in `manifest.json`, `mathematics.tex`, `local-checks.json`, `source-census.json`, `affected.txt` and `design-audit.md`.

## Reviews and decision run

Two complete independent code and mathematical reviews approve candidate `a53059b274ba2b2a35736de4f7e5a3e5ec11d4c1` with no unresolved finding:

1. **GPT gpt-6.1-sol**, receipt `review-gpt-6.1-sol.md`: 20 feature tests, two selected existing contracts (one skipped), 72 independent exact coefficient-map lane checks, 71 actual guard admissions all rejected by the frozen legacy matcher, and five accepted-bound preservation controls. It independently replayed the repeated baseline/off checks and all three constructed exact-option activations.
2. **Independent code/mathematical reviewer**, receipt `review-independent.md`: 20 feature tests, 120 independent exact/legacy quadratic comparisons, 12 preservation controls, and ten fresh-process whole solves with identical baseline/off tuples and verified original points.

The required-model reviewer also independently confirmed that an oversized shared-DAG square retains its accepted legacy bound zero and is not refused by the new guard. Both receipts bind the final clean candidate above; neither reviewer changed feature source or makes a timing claim.

Planned protocol Benchmark inputs: `solver=discopt`, `candidate=feat/separable-refusal`, `base=baseline`, `set=full`, `time_limit=60`, `cand_opts=DISCOPT_SEPARABLE_REFUSAL=1`; all other settings retain defaults, including 48 workers, no base options and no `fresh_base`. Full results must determine whether any speed benefit justifies recognition overhead and maintenance; old source measurements do not qualify this implementation.

Keep this PR **unmerged**, as the user requested.

