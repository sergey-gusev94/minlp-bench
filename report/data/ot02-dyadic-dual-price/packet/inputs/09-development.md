# OT02: Nuclear-model certified root bounds

The useful deliverable is a certified upper bound on the final reactor eigenvalue, hence a global lower bound on the complete minimized objective. It does not find a reload pattern, provide a feasible point, or close the original problem. The selected source class has a consequential baseline gap. Native implementation and performance measurements are NOT STARTED; `ready_for_code=false` until ROOT integrates, builds, reads back, and independently checks the actual shared report. Mathematical acceptance and native readiness are separate.

## Source and consumer first

Selection is all 18 names in the historical certificate file, before any new observation: va–vf, 14/14a/14b, 25/25a/25b, 49/49a/49b, 10a/10b/104, with the `nuclear` prefix. This is a bounded source investigation within the official 1609-input corpus, not a claim about other source matches or global absence. `source-selection.json` authenticates every selected NL file against its member in the archive whose SHA256 is pinned by `data/minlplib.sha256`. It captures the exact OSiL inputs separately; matching names do not prove identical stored coefficients. Every source file used has captured bytes and a SHA256 in `source-manifest.json`. Notes HEAD does not reproduce mostly untracked research.

The harness calls Discopt `from_nl(path)` and then `model.solve(time_limit=..., threads=1)`. At frozen Discopt 8740242d1688072bd9b444cc106a5b2370ccad86, `modeling/core.py:from_nl` calls the Rust NL parser, builds a model, and retains `_nl_repr`. The owning root preparation is `python/discopt/_relax/presolve_pipeline.py` and the ordinary solver routing in `python/discopt/solver.py`; it already includes elimination, simplification, aggregation, interval propagation, and probing. OT02 should inspect authoritative source before these transformations, then publish through the existing variable-bound authority and retain normal route/reconstruction. No solver source has been changed here.

At SCIP AB5 ab5d7f0d7f94588f9112b5a2800e53da1a855bcf the harness invokes the NL reader then ordinary optimization, with `lp/threads=1` and `parallel/maxnthreads=1`. `reader_nl.cpp` builds product/sum expression trees and nonlinear constraints, sets objective sense/coefficients and bounds; the actual constraint owner is `cons_nonlinear.c`. A proposed native owner would recognize original nonlinear/linear constraints before destructive presolve, check the reload/source relationships, and tighten the original final-lambda upper bound. A Discopt reader observation is not SCIP native-source admission.

`baseline/{discopt,scip}/run.json` binds the retained self-comparison rows to the frozen sources. All 18 BASE rows in each self are limits; their final bounds are missing or much weaker than the historical floor. These are actual default-route final endpoints, not a deliberately weakened relaxation. Missing CSV bound means unreported finite bound, not proof of mathematical unboundedness. Discopt self 40441271447 has the historical 48-worker pinned profile; SCIP self 40779254550 is AB5 with 24 automatic workers. Neither is a new local measurement, a current-profile Discopt noise estimate, or OT02 speed evidence. No full scientific suite or CI was replayed.

The prior-topic wrappers and theory snapshots preserve the current finite-domain/count/assignment/alias methods, including the archived engineering/heuristic wrappers and newer accepted pending theory. Relevant old contracts are Boolean or finite-integer completion/count optimization, affine alias consequences, integral-row rounding, or generic native LP work. Nuclear models have continuous eigenvalue/flux/reactivity states and coupled burn equations. Applying an exact assignment optimizer to only their reload binaries would omit the continuous objective dependence. Alias/linear presolve may simplify copies and ties and remains the existing owner; OT02 uses its own nonnegative-eigenvalue and physical-normalization consequence. The bounded source/contract audit does not establish semantic absence from every frozen code path. In particular, ordinary SCIP nonlinear propagation and Discopt FBBT remain real alternatives; retained default endpoints and the bounded native observation are the strength evidence.

## Complete mathematical contract

All numbers below refer to checked stored coefficients, not corrected physical data. There are N nodes and T steps. Define flux phi, reactivity k, eigenvalue lambda, nonnegative G, positive normalization weights V, common positive burn coefficient a, and peaking caps c_it >= 0. Required source rows, exactly with their sides and constants after justified scaling, are

    lambda_t phi_it = sum_j G_ij phi_jt k_jt,
    k_i,t+1 = k_it - a phi_it k_it,
    sum_i V_i phi_it k_it = 1,
    phi_it k_it <= c_it.

Required sign bounds are phi,k,lambda >= 0. Every used row is bound to its actual variables, node, and time; no name-based admission. The complete original objective in this packet is exactly min(-lambda_T), with zero constant and no other terms. The captured OSiL checker verifies that identity. The native observer checks it on the native DAG. General objective offsets/scales need exact mapping; arbitrary omitted terms need independent floors and are refused by this proposed narrow source grammar. Extra original constraints can only shrink the feasible set and do not invalidate a lower bound derived from a checked subset. They must remain in the original solver. They have not all been verified by a reconstructed feasible point, and no complete-source optimum or attainer is claimed.

The reload structure must establish a uniform fresh-reactivity cap K>0 by one of these three separate arguments:

* F1 has binary one-type-per-node rows, type normalization with the same weights V, beginning-of-cycle k equal to a fresh K or the selected type's kappa, and kappa equal to the V-weighted sum of end-of-cycle k selected by a predecessor type. Copies of binaries require actual equalities, not an assumption that a continuous variable is binary. Every predecessor chain must be acyclic and end at fresh fuel. The selected type weights sum to one. Inducting on age, burn monotonicity and the type average imply each kappa <= K and every k_it <= K. Half-node pairs and their tie rows are preserved. The cap proof needs averages and acyclic predecessors, not an unproved equilibrium uniqueness theorem.
* F2 has one binary source per node, k_i1 = K b_i0 + sum_j b_ij k_jT, and strictly positive burn at every node (a>0, T>=2, phi bounded below strictly above zero, and k bounded below strictly above zero). If max_i k_i1 exceeded K, its source would be some j with k_jT < k_j1 <= max_i k_i1, a contradiction. Strict positivity is essential: a zero-burn reload cycle could otherwise sustain arbitrarily large k. Capacity-at-most-one source rows exist but are not needed for this maximum argument.
* F3 has k_i1 = K b_i0 + sum_j z_ij, z_ij <= K b_ij, nonnegative z and one binary source per node. Thus k_i1 <= K immediately. The original z_ij <= k_jT rows remain present; the cap argument does not require them. Burn monotonicity supplies k_it <= K at later times.

Burn monotonicity follows from phi*k >= 0, regardless of the sign of 1-a*phi; feasibility still requires the subsequent k >= 0. The scripts check the source signs, common positive a, and all N(T-1) burn links. A narrow additional preflight rejects ignored nonzero OSiL row constants and requires injective F2/F3 source-binary links: reusing one binary for multiple reload terms cannot be hidden by converting supports to sets. The F2 counterexample is a refusal boundary, not a valid model reduction.

Use exact decimals for historical OSiL certificates. For example, va has c=.166666666666667, not 1/6; the 104-family burn coefficient is .0849333333333333. Physical-looking labels must not replace data. nuclear104, nuclear10a and nuclear10b retain the G row with entries .4532, 1.0312, .0672, .1066, 1.4042, whose sum is 3.0624. No anomaly is corrected. `checks.json` records each actual a,K,V,c and maximum row sum. All three 104-node inputs have that maximum row sum in the replay; historical row labels are not used as admission.

## Perron and Collatz–Wielandt cap, with proof

Normalization makes phi_T nonzero. Thus lambda_T is an eigenvalue of M=G diag(k_T), a nonnegative matrix. For any positive rational vector w and any proved nonnegative upper vector h >= k_T,

    lambda_T <= rho(M) <= max_i (G diag(h) w)_i / w_i = U_CW.

To prove the second inequality without relying on a numerical eigensolver, scale M by D=diag(w): D^-1 M D has infinity norm max_i (Mw)_i/w_i, so every eigenvalue has modulus at most that norm. Entrywise M<=G diag(h) gives the displayed bound directly by the same row sums. Irreducibility is unnecessary for this upper cap. A computed Perron vector is only a proposal: exact rational evaluation of every row ratio supplies authority. K*max_i sum_j G_ij is the cheaper w=1 fallback; the minimum of independently checked caps remains valid. Never replace a valid current solver bound with a weaker new bound.

For h=K, this is the classical bound used in all 18 historical certificates. The maximum over variable-dependent row forms cannot be exported as if it were one linear inequality. In particular, lambda<=nu and nu>=L_i(k) for every i allow arbitrarily large nu and lambda and impose no cap on lambda in projection. These historical auxiliary rows are harmless as an extended relaxation but do not encode lambda<=max_i L_i(k). `check_packet.py` contains a counterexample. Do not port them as a useful strengthening or count them as evidence of CW activation. The independently certified constant cap, reactivity bounds, and exact aggregate-burn identities remain valid useful candidates.

## Peaking-aware fractional knapsack, with proof

Set p_i=phi_iT*k_iT. The required rows give P={p: V'p=1, 0<=p<=c_T}. Since V>0, it is compact and nonempty for a feasible original point. For y>=0 and h_i>0 define

    A_j = sum_i y_i G_ij, B_i=y_i/h_i,
    m = min_{p in P} B'p.

Require m>0, exactly. It is not sufficient that y be nonzero. In particular, saved nuclearvd/nuclearve certificates have one zero y entry; they are allowed only because the denominator minimum remains positive. Since p_i<=h_i phi_i and lambda>=0,

    lambda_T B'p <= lambda_T y'phi_T = y'G p = A'p.

Thus any beta>=0 satisfying max_{p in P}(A-beta B)'p<=0 is a certified upper cap. No optimum, primal point, or equality of the relaxation is needed.

For any d, maximize d'p on P by sorting d_i/V_i descending, taking p_i=c_i in that order until V'p=1, and taking at most one partial coordinate. The exchange proof transfers a small amount of V-weight from a lower-score coordinate to a higher-score coordinate whenever the latter is not full; this never decreases value. Repetition gives the greedy optimizer. Negative scores must still be filled to equality. Ties can be broken in any deterministic order. The minimum uses ascending order. Feasibility is exactly sum_i V_i c_i >= 1; if it fails, the admitted exact source system is infeasible, although this diagnostic kernel merely refuses. Bounds on p come from product peaking, not from bounding an unrelated unbounded epigraph slack.

A numerical LP/bisection may propose y and beta; neither is trusted. **Adopted cost improvement:** certify a coarse outward rational beta with one residual knapsack plus the denominator minimum. This removes the need to solve the exact fractional program or run repeated LP bisection in the validator. A stronger adopted constant-cost repair uses the same checked m and residual R=max_P(A-beta0 B)'p: beta=beta0+max(0,R)/m. Indeed A'p-beta0 B'p<=R and B'p>=m imply A'p-beta B'p<=R-max(0,R)<=0. This repairs an optimistic nonnegative beta0 with one rational division and no extra sort. A small m can make the repaired cap weak; retaining the minimum with CW prevents weakening the published floor. `peak_repair` implements this exact contract. An exact Dinkelbach proposal loop remains in `ratio` for replay: starting at a vertex ratio, a positive residual yields a strictly larger ratio at another vertex. Finite vertices ensure eventual termination in exact arithmetic, but no strongly polynomial bound is claimed. The packet caps it at 32 passes and publishes nothing on exhaustion. The historical seven-case antecedent has its own bounded proposal loop. A native producer should cap all candidate generation, use the checked residual or its exact repair, and retain the earlier CW floor if peaking fails.

A second adopted simplification eliminates numerical proposal search altogether: choose y_i=V_i*h_i. Then B_i=V_i and B'p=1 on P, so lambda_T<=max_P A'p with A_j=sum_i V_i*h_i*G_ij. This needs one sparse matrix-vector product and one knapsack, with no eigensolver, LP, denominator sort, or Dinkelbach loop. `normalization_cap` and `cheap_caps.py` implement/check this mathematical candidate on all 18 already source-certified OSiL inputs and a nonuniform fixture. It is weaker than the historical optimized certificate on every selected input, but it improves on row-sum in the va–vf and anomalous 104-node group. Larger non-anomalous grid cases prefer row-sum. Keep the minimum of the two cheap automatic caps first; optimized proposals are a conditional later expense. These exact OSiL candidate comparisons do not manufacture an independent SCIP-native source certificate or a native elapsed-time result.

For the exact left Perron vector of G diag(h), A_j=rho(G diag(h))*y_j/h_j, so the ratio is constant on P; peaking can improve this by selecting a different y. Rationalizing that vector need not dominate CW. Always keep the minimum of independently certified caps. With K constant, the 104-family spectral cap is about 1.748 while the peaking cap is about 1.202, illustrating why the peaking variant is worth retaining.

## Certified burn-aware improvement

F1's maximum age Amax and uniform c give the a-priori lower box

    K - a*c*(Amax*(T-1)+t-1) <= k_it <= K.

Each burn step removes at most a*c. Reload is a weighted average, so induction on fuel age proves the lower bound. Require the resulting boxes strictly positive before using Perron equality or dividing by their endpoints. If k_t>0 and G is irreducible, G diag(k_t) is irreducible; its nonzero nonnegative eigenvector phi_t forces lambda_t=rho(G diag(k_t)). The power p_t is the Perron vector of diag(k_t) G, not G diag(k_t).

Given proved boxes l<=k_t<=h, obtain spectral enclosures L<=lambda_t<=H by exact min/max CW ratios of G diag(l), G diag(h). Positivity and irreducibility justify the lower enclosure for the eigenvalue actually used by the original source. Every feasible p_t lies in

    Q={p: V'p=1, 0<=p<=c,
       L*p_i - h_i*(Gp)_i <=0,
       l_i*(Gp)_i - H*p_i <=0 for each i}.

These inequalities follow by substituting lambda*p_i=k_i*(Gp)_i and using all factors' nonnegativity. For any vector d, free rational u and nonnegative rational multipliers mu on Ap<=0, define r=d+A'mu-uV. Then

    d'p = u + r'p - mu'Ap >= u + sum_j min(0,r_j)*c_j.

This proves a coordinate floor for d=e_i and a coordinate ceiling by d=-e_i. Floating LP duals are proposals; clip/check mu>=0 and evaluate the entire formula in exact rationals. Failed LPs, bad duals, or exhausted work give no improvement. Inconsistent boxes are not an infeasibility certificate without validating the contradiction against the original admitted system.

Update l_next<=l-a*p_upper and h_next>=h-a*p_lower with outward rational rounding. Induction preserves every original feasible state. At the root without an assigned pattern there is no additional reload placement information. Sequential propagation through T-1 steps yields a valid final h for CW and peaking. Node-specific reload propagation requires its own scoped ownership; no node implementation is proposed here. Exact aggregate-burn equality V'k_t+1=V'k_t-a follows by summing burn rows weighted by V and subtracting a times the actual normalization. Use the stored common a and weights; unequal burn coefficients require a different identity.

The seven targeted F1 replays capture exact final h and exact B2 rationals in `iep-replay.json`, remedying the historical receipt's missing B2 rational. Saved numerical LP/vector proposals are retained in `iep-proposals.json`; `replay_iep.py --saved` rechecks all seven exact derivations without an LP/eigensolver call. They reproduce the upward six-decimal caps: va 1.182044, vb 1.184036, vc 1.194607, vd 1.193068, ve 1.189370, vf 1.178376, 14 1.196839. These are OSiL-decimal mathematical certificates, not automatic binary-reader certificates or speed results. The old optimistic va 1.182043 and vd 1.193067 are not safe six-decimal caps. Historical B4 aggregate-burn global solves and all historical continuous primals remain floating solver/residual claims, separately labeled; neither is replayed as a new native result here.

## Numerical publication, scope, and failure

A global exact cap U on the final original lambda gives objective lower bound -U. Export lambda upper bound as the smallest available binary64 at least U, established by exact Fraction comparison and `nextafter(+inf)`; negate it for the lower objective bound. Reject overflow/nonfinite output. Do not nearest-round then assume safety. A tighter cap on original lambda can reduce its graph ranges and McCormick envelopes and improve pruning. It does not close a known 3–20% primal gap by itself. No time improvement follows from finite bound improvement alone.

The native Discopt observer expands the authoritative captured DAG algebraically with its stored binary64 constants interpreted exactly as rationals; it does not use float quadratic-form coefficient accumulation as proof authority. Source scaling, binary aliases, signs, objective identity and all required lower-bound rows are checked through the captured antecedent checker. Raw NL decimals, OSiL decimals, and native binary constants are separate contracts. A future SCIP producer must repeat this from SCIP's own authoritative expression/row data, including any simplification coefficient rounding; the Discopt observer supplies no such native authority for SCIP. Solver feasibility tolerances do not turn nearby OSiL coefficients into native identities. Conversely, rational arithmetic on native coefficients is an exact-real statement about the stored expression, not an exact floating-point execution proof of the entire solver.

A proof based only on globally valid rows may publish a global cap; a cap using local bounds is local to that subtree and cannot change a global bound. This packet proposes root-only global publication. No incumbent, reconstruction, optimality, uniqueness, or full infeasibility conclusion is returned. An unsupported source, sign, denominator, objective, copy, reload cycle, multiplier, budget, or coefficient conversion simply leaves the ordinary solver unchanged. No libm or transcendental error assumption is needed.

## Costs and improvement dispositions

Let S be source expression/row size, N nodes, T time steps, E nonzeros of G, B a bound on rational operand bit length, and M(B) the cost of B-bit multiplication. A properly indexed recognizer scans S once and checks source relationships, taking O(S+NT+E) arithmetic/index operations plus bit costs; the retained historical checkers instead repeatedly scan rows and are intentionally diagnostic, not a production cost design. A native implementation must not copy their nested scan cost. Sparse CW validation is O(E+N) rational operations. Peaking validation builds A in O(E), checks the denominator and residual with two O(N log N) exact score sorts and O(N) scans. Store O(S+E+NT) source/index data, O(E+N) for a validated certificate; sparse methods do not require dense N-squared storage. Rational cross-products, not float comparisons, order the scores. Rational denominator/numerator sizes can grow through sums; count bits and reject above a fixed allowance. With every intermediate integer bounded to B bits, gcd-normalized rational arithmetic costs at most O(M(B) log B) per operation, giving O(C(E+N log N) M(B) log B) validation bit work plus indexed-source costs. This is an enforced-budget bound, not a claim that uncontrolled intermediate B is small. With at most C candidates, validation is bounded by C times these costs. Outward rational rounding to a fixed denominator after propagation bounds growth; near ties or very small minimum denominator may need a stricter precision/work refusal. Exact rational output can have large bit length (see IEP records); export one outward binary bound, not a huge symbolic expression in the solver.

Burn-aware propagation needs up to 2N coordinate LP proposals per step, spectral-vector proposals, and their exact sparse dual checks. This is materially more expensive than the base cap. The initial proposed PR should start with reactivity plus the minimum of row-sum and the automatic normalization/peaking cap, with candidate generation strictly capped and no repeated full LP bisection or broad architecture. Retaining zero y entries when the denominator certificate is positive broadens supported useful candidates safely. Residual repair additionally prevents unnecessary rejection of optimistic proposals without another LP or sort. These are substantial cost/coverage improvements to the validated contract; no measured native speedup is claimed. The bounded IEP replay establishes stronger mathematics but does not justify paying all its LP costs by default.

Alternative dispositions:

* Exact w=1 row-sum cap: retain cheap fallback; anomaly makes it much weaker, so not the sole producer.
* Small bounded numerical Perron/power proposals: reasonable source-specific producer, always rechecked; no assumed convergence in a fixed number of iterations or requirement of a small spectral gap. Dense eigendecomposition in the observer is a diagnostic proposal only.
* Automatic y=V*h: adopt as the cheapest peaking candidate; its diagnosed weakness versus optimized y is retained, and minimum with row-sum avoids worsening the cheap bound.
* Peaking y search: retain as bounded proposal source; historical y values are not a hardcoded production name lookup. Single-pass residual certification is preferred to an unbounded validator.
* Root IEP/B2: mathematically supported and replayed on seven F1 cases; defer native cost until cheap base cap shows useful work reduction. No extension to F2/F3 lower boxes without a separate proof.
* Aggregated total-burn linear equalities: valid, but do not assert closure or automatic LP improvement; their native numerical row export needs exact checking/rounding and bounded-variable error accounting. The initial bound-only hook avoids this added row interface.
* Variable-dependent maximum epigraph: reject as a useful cap; the historical encoding is vacuous in projection.
* Full power-variable reformulation: omit from initial scope; it needs lambda>0 explicitly, original lower flux rows, exact inverse phi=Gp/lambda, and every original reload/side row. It is not needed to publish a lower-only bound.
* Pattern enumeration/uniqueness/full closure: unsupported. The historical review corrects the uniqueness domain (a unique peaking-feasible fixed point does not exclude another feasible one when the computed fixed point violates peaking), sampled contraction overclaims, no-bound-pruning versus infeasibility pruning, stored 25-digit versus in-memory 60-digit primal residuals, and B4 representation sensitivity. Those adverse records are preserved, not absorbed into a promise of speed.

No claim of absolute future unimprovability is made.

## Joint decision and exact next scope

The source family and cap theorem justify a narrow lower-bound consumer; they do not justify a dormant generic plugin or a full reload solver. Discopt reader-level applicability and SCIP's own source/cost limitations are reported in `native-findings.md`. Production and measurements stay NOT STARTED. Both code-release flags are false. If ROOT's actual published-report gate releases authors, each solver gets at most one bound-only family PR, starting from its stated frozen source, a default-OFF native switch, original-source recognition, bounded proposal plus exact certification, global lambda cap publication, unchanged nonmatch/OFF behavior, and targeted original-source/numerical tests. SCIP requires an independent native source-map validator before release of a source-qualified implementation. Both require real exact-option activation, deterministic OFF checks, whole-source reviews, prospective structural census, and cost/full-solve qualification. None is performed by this theory packet.

The smallest reopening diagnostic is to bind one F1, one F2, one F3, and the actual anomaly to each solver's original source mapping, compare root lambda bounds before/after ordinary presolve, and price a bounded source-indexed CW/peaking invocation against saved root LP/search work. A source-bound stronger floor is a reason to test, not permission to claim extra completed solves. Failure to find a cheap consequential root pass should close native cost readiness without manufacturing an implementation.

## Reproduction and primary antecedents

Run from this directory with `PYTHONDONTWRITEBYTECODE=1`, `OPENBLAS_NUM_THREADS=1`, and `OMP_NUM_THREADS=1`:

    python check_packet.py
    python cheap_caps.py
    python replay_iep.py
    python replay_iep.py --saved
    /home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python observe_discopt.py
    python observe_scip.py
    python verify_seal.py

`checks.json`, `iep-replay.json/.log`, `discopt-reader.json/.log`, and `scip-observer.json` contain actual outcomes and limitations. Early reader adapter mistakes (method/property, scalar-list and integer-domain API misunderstandings) are retained in `discopt-reader-attempt*.json`; they are observer failures, not solver/source refusals. The final observer corrects them and has fresh exact-source bindings. No earlier failure is silently reported as native success.

Primary literature discovery on 2026-10-30: the reactor-model article preview at https://www.sciencedirect.com/science/article/pii/S0306454998000838 describes algebraic core models and MINLP/local search; the full-text open attempt returned HTTP 403. The journal's primary article https://journals.uwyo.edu/index.php/ela/article/view/189 identifies the classical Collatz inclusion theorem; the EMIS PDF open redirected to an inaccessible endpoint. We do not claim full-paper verification or literature novelty. The self-contained norm/exchange/duality proofs above supply the bound authority, and the original instance rows supply normalization authority. The authors' SIAM tutorial https://ftudisco.github.io/siam-nonlinear-pf-tutorial/ch1/sec1/ was opened for its upper CW formula, not copied as proof; unrelated apparent typos in that tutorial are not relied on. Historical literature searches and timings remain explicitly historical.
