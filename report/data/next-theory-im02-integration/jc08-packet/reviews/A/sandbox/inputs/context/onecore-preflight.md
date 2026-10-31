# JC08 one-core optimizer: rapid read-only implementation preflight

Date: 2026-10-29 America/New_York. No repository files, checkouts, solver code, PRs, benchmarks or solver results changed. Temporary source-only probe/memo files were written under /tmp. No children were spawned.

## Recommendation

**Defer an unconditional JC08 implementation in both solvers. Permit only a source-admission-gated investigation, and create no dormant empty-class feature PR.** The exact mathematical kernel is unusually clear, but this preflight has not established a new difficult MINLPLib source case beyond the existing Boolean topic. The report's initial "strong first experiment" interest should not be read as native coverage evidence.

The quickest useful next work is an original-source recognizer/census for a bounded one-core class, including objective-carrier elimination, followed by a check of whether any recognized original row set admits the exact unconstrained attainer or a distinctly useful lower-bound consumer. If no consequential case appears, leave this topic out of the active solver-speed campaign and prioritize path/book cuts or certificate transport instead.

## What is mathematically available

Source: /home/sgusev/repo/minlp-notes/research-20261026-joint-convexification/directions/one-core-submodular-oracle/report.md, sections 1–7. The author header still says provisional/zero votes. Current authority is parent-checks/one-core-submodular-oracle-acceptance/acceptance.json: ACCEPTED_QUALIFIED, three fresh whole independent mathematical reviews, qualified algorithmic extension within R24. Read the acceptance limits, not only the stale author header.

For core x and leaves z_i in [0,1], minimize

f(x,z)=r*x^2+v*x+c+sum(a_i*z_i+d_i*z_i^2)+sum(c_ij*z_i*z_j)-2*(s0+s1*x)*sum(w_i*z_i),

with d_i<=0,c_ij<=0,w_i>=0. There are no arbitrary side constraints; supplied leaf precedences are a separately proved extension. Leaf concavity supplies a Boolean optimum. An exact parametric min-cut chain gives <=2n+1 maximal cuts and <=n+1 scalar quadratics, including coupled zero-weight leaves, both core parameter directions, r<=0, constant parameter and ties. Optional precedence uses common-threshold rounding plus an explicit finite penalty.

This is exact global optimization for the supported box or ordered box. It is NOT dense moment-hull membership/separation, SOS/Gram recovery, a generic extra-row algorithm, or a two-core method. A coefficient-space validity oracle is not automatically an inequality separator at a native LP point.

## Actual source reach investigated

Available local data:

- /home/sgusev/minlp-bench-data/minlplib/nl/ contains the .nl models.
- /home/sgusev/minlp-bench-data/minlplib/instancedata.csv contains current instance metadata.
- /home/sgusev/repo/minlp-bench/sets/full.txt selects the 1609-instance full set.

I ran a source-only probe using the existing campaign Boolean source expander, monkeypatching its solve_polynomial entry to capture the exact expanded objective and raise BEFORE optimization. Probe: /tmp/minlp-onecore-sign-scan.py; output /tmp/minlp-onecore-sign-scan.json and .log. It examines full-set entries with <=512 original variables, <=1 continuous variable and at least one quadratic function. It successfully captured 70 quadratic Boolean expansions. A deterministic parity traversal checks whether off-diagonal signs can be made all nonpositive by variable complementation. This is a static source signature, not native activation, mathematical implementation qualification, a complete source census, or solver timing.

Nine captured sources have the switchable-attractive signature:

| Instance | Variables | Original rows | Relevant boundary |
|---|---:|---:|---|
| autocorr_bern20-03 | 21 | 1 | Binary quadratic plus objective carrier; already covered by measured Boolean topic. |
| autocorr_bern25-03 | 26 | 1 | Same overlap. |
| crossdock_15x7 | 210 | 44 | All rows linear, but genuine assignment coupling; cannot drop them and claim an optimum. |
| crossdock_15x8 | 240 | 46 | Same boundary. |
| sonet22v5 | 252 | 252 | Extra original linear/nonlinear feasibility rows outside isolated-box theorem. |
| sonet23v4 | 275 | 275 | Same boundary. |
| sonet24v5 | 299 | 299 | Same boundary. |
| sonet25v6 | 324 | 324 | Same boundary. |
| sonetgr17 | 152 | 152 | Same boundary. |

The two autocorr cases do not justify counting a fresh theoretical coverage gain: when all leaves and core are binary, this is ordinary signed/submodular min-cut, not the new continuous-core parametric advantage. It could still improve a particular implementation, but needs a distinct measured payoff rather than duplicate feature count.

For the other seven, an unconstrained optimum supplies a valid lower bound, but not original feasible attainment. A future global-floor consumer is possible, or exact original-row verification could accept a rare attainer. Neither was shown here. The rows are not known to be all eligible precedence orders; recognition of those would be a separate exact test.

Metadata screening of <=512-variable entries with >1 continuous variable, <=1 row and a quadratic function leaves only ex2_1_1, ex2_1_9, ex4_1_8, hs62, sporttournament14, st_bsj3, st_e01 and st_e09. These are candidates to inspect, not admitted one-core sources. No direct box-only continuous quadratic family appeared under this narrow metadata filter. Important limitations: objective carriers, side-row attainments, >512 dimensions, nonlinear syntax and nonlinear defining substitutions can change reach; this is not proof that no useful source exists.

## Narrow first feature design, if a real target is found

1. Fresh, bounded source scanner for exact rational polynomial degree <=2 over original scalar variables. Traverse all source subexpressions before cancellation; reject unsupported logs/divisors/powers even under zero coefficients.
2. Allow one bounded continuous core, independently bounded continuous/Boolean leaves, optional fixed variables, and at most one freely eliminable linear objective carrier whose row orientation is provably binding. Initially refuse all other side rows except explicitly recognized leaf precedence. General original rows can only be accepted if a separately valid box optimum is attained by a point checked against EVERY original row and domain; this is a sufficient attainer route, not general constrained optimization.
3. Normalize rational finite intervals exactly. Continuous leaves need nonpositive normalized own-square coefficients; binary own squares may fold into affine cost. Core/leaf edge signs must be globally alignable under a justified complementation map, and every residual leaf pair must be nonpositive. Do not accept merely approximately nonpositive coefficients.
4. Fresh exact max-flow/min-cut and chord engine. Use common integer scaling per query, recompute F(S),W(S) from original coefficients, and include strict source/work/bit/storage/time caps that cause refusal.
5. Independently verify each used flow/cut, maximal cut, chord split and scalar optimum. Reconstruct a complete original-model witness and check objective and every original domain/row. Exact rational results are not necessarily binary64-representable; any published objective bound needs safe direction, and a rounded primal requires independent validity. Refuse if the claimed optimum/attainer publication contract cannot be met.
6. Default-off switch, e.g. DISCOPT_ONE_CORE_CUT=1 / presolving/onecorecut/enabled=TRUE. With switch off do no capture/import/allocation or heuristic calls beyond reading it. Include a decisive activated source test through the exact planned benchmark option.

Avoid starting a new general cut/decomposition framework. Start with one owning root source consumer; do not build both solver ports before a useful class is established.

## Critical correctness traps to put in report proofs and tests

- Greatest minimum-cut source side is the COMPLEMENT of vertices that can REACH the sink in the completed positive residual graph. Ordinary source reachability returns the smallest side and can break chord stopping with ties/zero weights.
- Zero-weight leaves remain coupled. Do not peel them, assume strictly positive weights, force empty/all endpoint sets, or add arbitrary floating perturbations.
- Chord denominators must be strictly positive; ties at parameter endpoints and equal endpoint sets need exact treatment. Use a stack or bounded recursion.
- Core scalar minimization uses endpoints and the stationary point only when r>0 and it lies in the interval. For a discrete core, a separate proven integer rounding argument is required.
- Every candidate pattern may be minimized over the entire core interval: all such points are feasible, while the pattern chain represents the exact lower envelope. Do not claim a globally lexicographically smallest subset witness; the accepted tie promise is weaker.
- The saved research verify_trace.py also exhaustively enumerates Boolean assignments. Its implemented arbitrary-n runtime is exponential, despite a polynomial-size/polynomial-local-check trace theorem. Do not copy this verifier as the production large-n verifier.
- Exact arithmetic needs caps and query-local scaling. Copying Fraction prototype code is prohibited by protocol; derive a fresh implementation and tests from the proof.
- A lower optimum of a relaxed box is not infeasibility, fixing, or original attainment. Native hidden restrictions and objective carrier bounds remain binding.

## Existing solver hooks and build facilities

Discopt source baseline: /home/sgusev/repo/discopt-dev baseline^{}=8740242d1688072bd9b444cc106a5b2370ccad86. Existing feature pattern in /home/sgusev/worktrees/minlp-discopt-boolean/python/discopt/solver.py around15662–15684 and solvers/boolean_exact.py: gated root probe before ordinary route selection; exact original model capture and sufficient attaining-point verification. The existing Boolean branch is reference for ownership/contracts, not code to paste or a base to stack on. New feature branches must start frozen baseline. The default HiGHS pure-MILP route bypasses some Rust consumers, so a Rust-only hook may never execute for source BQPs/linearized inputs.

Usable local baseline Python:
/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python

The source-only scan command actually run:
PYTHONPATH=/home/sgusev/worktrees/minlp-discopt-boolean/python /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python /tmp/minlp-onecore-sign-scan.py

SCIP source baseline: /home/sgusev/repo/scip-dev baseline^{}=ab5d7f0d7f94588f9112b5a2800e53da1a855bcf. New feature PR base is baseline/corrected-20261028, not historical main a767. Existing source-hook example is /home/sgusev/worktrees/minlp-scip-fixed-ab5/boolean-lowreach/src/scip/presol_booleanlowreach.cpp and its internal exact header. It uses a high-priority default-off FAST root presolver before transformations, validates original/live variable identities, refuses holes/implications/VLBs/VUBs/cliques/pricers/Benders/sub-SCIPs and checks current and original solutions before publishing a valid objective-carrier bound. A new core feature needs its OWN complete admission, not merely SCIPcheckSol (which does not check all hidden stores).

SCIP local build examples under /home/sgusev/build-scip/minlp-campaign-20261027/, e.g. scip-constrained-counts/bin/scip and existing libraries/CMake configurations. Do not silently use a feature build as an AB5 off-check baseline; verify its build source identity first. Both solvers have existing targeted activation/off-check patterns in /home/sgusev/work/minlp-campaign/. No build or solver execution was performed here.

## Next admission commands/outputs

- Read the 8 continuous metadata candidates through authoritative .nl source capture and list each exact normalized quadratic, bound domain, original rows, objective carrier and positive continuous own-curvature count. A generic 150-instance symbolic quadratic extraction exists in Discopt _relax/problem_classifier.py, but its floating coefficients are reconnaissance only, not the new exact proof authority.
- Extend source-only census to bounded continuous leaves/mixed binary leaves, respecting original rows and possible objective carrier. Record each refusal and source hash; retain the full structural cohort before comparing outcomes.
- For admitted side-row models, separately verify whether rows are pure precedence and whether an exact original attaining point is available. Otherwise test whether a lower-only native consumer has a materially stronger baseline gap; do not fabricate completion evidence.
- Only after a useful difficult native witness: delegate separate fresh solver implementations from baseline, obtain two independent whole math/code reviews including gpt-6.1-sol, committed targeted regressions, exact-option activation and deterministic off-checks, then declare cohort and queue full/60s default-profile runs. No new freeze is needed merely to add a feature; preserve AB5/Discopt baselines and no-merge defaults.

This preflight does not recommend queuing any JC08 solver experiment yet. It identifies a credible kernel and a source-reach gate, not an already-qualified feature.
