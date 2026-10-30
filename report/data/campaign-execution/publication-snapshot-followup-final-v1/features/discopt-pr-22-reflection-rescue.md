Protocol recommendation: **ON**. Five additional official instances complete, all inside the six-instance prospective cohort, with no losses or new wrong results. The switch remains off and this PR remains unmerged.

Some Boolean objectives have an exact coordinate section that fits a complete window dynamic program even when the existing bounded Boolean route refuses their original reach or frontier. This adds an optional original-model solver: it proves the full Fourier reflection group, verifies a full-rank zero-coordinate section, searches that section completely, and rechecks an attaining original point and the unchanged original source. No partial computation supplies a bound or result.

The branch starts from frozen baseline `8740242d1688072bd9b444cc106a5b2370ccad86` and targets `main`. Final reviewed commit: `2c4d7c3d83949621a95a27d0ed74a74a676c83a2`. `DISCOPT_REFLECTION_RESCUE=1` enables the feature; its default remains off. The disabled path reads only that switch. The proof, implementation contract and deliberate limits are in `docs/dev/reflection-rescue.md`.

The pre-run affected structure is 25–36 full scalar binary coordinates and an integer degree-at-most-four objective, with no side rows or only its sole affine unit/free continuous objective carrier. Source reach must exceed 16, exact reflection dimension must be one to three, and a verified coordinate section must have reach at most 24. The source absolute coefficient mass is below `2^30`, making the complete int32 DP exact. Its forecast arrays and traceback must fit 160 MiB. Fixed source, work, arithmetic and wall limits decline without changing the model. Explicit starts, tuning, alternative backends, callbacks and consumed nondefault named solver controls preserve the ordinary route.

The source-only census inspects all 1,609 headers, parses 26 within the fixed dimension/row gate without reader errors, and admits six before any DP, reference answer, timing or solve outcome: `autocorr_bern25-19`, `autocorr_bern25-25`, `autocorr_bern30-23`, `autocorr_bern35-18`, `autocorr_bern35-26`, and `sporttournament08`. This declares the affected subset; admission is not server activation or a measured speed gain.

Local validation:

- `PYTHONPATH=python DISCOPT_MILP_CONCURRENT_CROSS=0 <matching-baseline-python> -m pytest -q python/tests/test_reflection_rescue.py python/tests/test_1244_bound_valid.py`: 59 passed (44 new feature cases and 15 bound contracts), 49 deselected. Ruff and `git diff --check` pass.
- Two independent whole-code and mathematical reviews accept the final commit, including GPT gpt-6.1-sol. Independent checks include 404 original-assignment/group/carrier comparisons plus nine boundary challenges; the other review includes 210 exact kernels/53,064 original masks, 158 full-stabilizer truth checks and 280 window cases/310,696 masks. These counts are validation workloads, not performance samples.
- Four actual NL inputs activate with exactly `DISCOPT_REFLECTION_RESCUE=1`, returning matching exact primal/dual values and zero nodes: `autocorr_bern35-26` at -55,288, `autocorr_bern25-19` at -14,644, maximizing `sporttournament08` at 24 and a constructed 25-bit cycle at -25. A separately loaded Boolean source reader replays every complete original polynomial at its returned point. The main target chooses pivots 16 and 17 and reach 24; its forecast DP payload is 119,537,664 bytes. No local timing claim is made.
- Two baseline and two final disabled-candidate processes agree exactly on status, objective, bound, nodes, route and certificate flags for `autocorr_bern20-03`, `nvs01`, `nvs03` and the constructed cycle. Settings: deterministic mode, concurrent cross-check disabled, one thread, one node and a nonbinding 600-second time limit. Baseline batching reports three nodes for `nvs01`/`nvs03` identically.
- Required adversarial checks pass all 19 cases in an isolated matching-baseline environment. The final smoke run passes 4,051 tests, with 50 skipped and 16,554 deselected. The superseded initial source's smoke run was intentionally interrupted for source/API review corrections and is retained without a clean-suite claim. The final successor to the corrective commit changes proof wording only; production and test blobs remain unchanged.

## Protocol decision: ON

The [full-set decision run 40544625075](https://github.com/sergey-gusev94/minlp-bench/actions/runs/40544625075) tested the reviewed candidate above with `solver=discopt`, `candidate=feat/reflection-rescue`, `base=baseline`, `set=full`, `time_limit=60`, and `cand_opts=DISCOPT_REFLECTION_RESCUE=1`. All other workflow inputs retained their defaults, including 48 workers and no base options or `fresh_base`. The frozen baseline was reused from run 40441271447; its CSV values match the stored reference.

The accepted recommendation is **ON**. Verified solves increased from 604 to 609, with one unverified result unchanged. All five clear gains belong to the six-instance prospective cohort, which increased from one to six verified solves. No losses, wrong results, errors, borderline class changes, or instance slowdowns exceeding both 2x and five seconds were found.

| Newly completed instance | Candidate seconds | Objective and bound | Nodes |
| --- | ---: | ---: | ---: |
| `autocorr_bern25-19` | 1.32 | -14644 | 0 |
| `autocorr_bern25-25` | 1.52 | -10664 | 0 |
| `autocorr_bern30-23` | 2.07 | -30460 | 0 |
| `autocorr_bern35-18` | 1.82 | -31168 | 0 |
| `autocorr_bern35-26` | 4.37 | -55288 | 0 |

Candidate/baseline time SGM ratios with a one-second shift were 0.990667 on the full set and 0.0528974 on the declared cohort, whose unchanged-baseline self-comparison ratio was 1.0. The common-finished ratio was 1.000993, so this is a target-completion improvement rather than a claim of broad speedup. Baseline wall overruns of roughly 67–105 seconds remain visible in the CSV; protocol means charge unfinished cases the 60-second limit. Root independently checked the run metadata, baseline identity and arithmetic. The [campaign report](https://github.com/sergey-gusev94/minlp-bench/pull/1) retains the evidence and limitations.

These are isolated-feature results; interactions and combined gains have not been measured. Keep this PR **unmerged** and leave its feature switch disabled by default. Evidence, exact commands, final reviews and chapter drafts remain under `/home/sgusev/work/minlp-campaign/reflection-rescue/discopt/`.
