# BT01 development: sparse residual transport across matched rebuilds

The derivations are complete within the stated contract; final theory_ready remains false pending fresh paired review of the corrected R2 bytes. Code readiness remains false. The useful consequence is omission of a particular current signed endpoint LP whose full feasible set has a checked primal/dual bracket. A lower dual error, sparse arithmetic count, old notes acceptance or built PDF alone proves no speed result. This is a theory/source packet for ROOT to judge and integrate, not an actual-report gate receipt.

Only this directory was written. The governing release is `inputs/release/launch-release.json`, published report commit `9b332a9fed93a04c11213296581c923cbefb78e5`. User AGENTS instructions were supplied in the task; notes AGENTS and the published report PROTOCOL are captured. No solver checkout, shared report, source, registry, workflow, PR, branch, baseline, tag or default was changed. No solver imports, builds, native runs or project-wide checks were performed. The only children permitted are the two fresh final reviewers; their task identities and byte bindings belong in the seal.

## Self-contained model and proof

Use exact rational coefficients, or declared exact dyadic interpretations of finite native floats. At epoch t the **complete intended LP** is

`R_t = {z : A_t z <= b_t, L_t <= z <= H_t}`.

Include all original constraints represented by the relaxation, generated rows, current cuts, equalities (split into two inequalities), cutoff and actual bounds. Every row carries its source meaning, positive normalization, validity domain, node ancestry and lifetime. The supplied support box must contain the LP relaxation, not only nonlinear graph points. Finite boxes are the main contract. An exactly zero dual residual needs no finite support bound for that coordinate, but primal feasibility still checks the actual LP's bounds. A failed witness or support evaluation means UNKNOWN, never infeasible.

For endpoint direction `c = s e_i`, `s = +/-1`, and any exact nonnegative multipliers lambda, define

`s0 = lambda^T b`, `q = c - A^T lambda`,

`D = s0 + sum_j max(q_j L_j, q_j H_j)`.

For every feasible z, `c^T z = lambda^T A z + q^T z <= lambda^T b + q^T z <= D`. A current fully checked LP witness p gives `c^T p <= h(c) <= D`. Optimality, basis stability, strict complementarity and exact stationarity are unnecessary. If old stationarity holds and changes affect only original columns, auxiliary residuals stay exactly zero. Generally, residual support is contained in initial residual support, changed objective coordinates, and changed columns of nonzero-weight rows. Removing a weighted row can introduce residuals on any column in that row. Tiny residuals on infinite bounds cannot be rounded to zero.

For fixed weights and semantic columns, simultaneous changes satisfy

`scalar' = scalar + sum_r lambda_r Delta b_r`,

`q'_j = q_j + Delta c_j - sum_r lambda_r Delta a_rj`,

`slack'_rv = slack_rv + Delta b_r - Delta a_r^T p_v`.

These follow by expanding the definitions. Recompute each touched support term at the **final** residual and interval; this covers zero creation, sign changes, cancellation and first finite bounds. Fixed-witness row and bound slacks plus a count of negative slacks determine complete feasibility; zero is feasible. Induction proves the incremental state equals direct reevaluation. Added rows have zero old weights but require every witness test. Delete or invalidate a weighted row by subtracting its whole contribution, equivalently replace it by `0 <= 0` before dropping its weight/record; remove its slack too. New infinite residual support can then force refusal.

Column identity is a model identity or a normalized recursive expression/lift identity, including copies. Row identity includes source constraint/lift occurrence, LL/UU/LU/UL corner, normalization, scope and generation. Matrix dimensions, names, pointers, positions or coefficient hashes cannot prove identity or scope. Permutations are inverted before use. For a positive row scaling `(a,b) -> rho(a,b)`, transform lambda to `lambda/rho`. An affine coordinate change `z=T v+o` requires all rows `AT v <= b-Ao`, objective `T^T c` with constant `c^T o`, witnesses `T^-1(p-o)` and a justified transformed support domain. A general transformed box is not rectangular. Missing/merged/fixed columns require a separately proved complete mapping or refusal. No cross-sibling authority follows from matching bytes.

### Exact matched gain, including nonstationary proposals

For original-factor product `w_e=x_i x_j`, a corner row is

`s_e (beta_e x_i + alpha_e x_j - w_e) <= s_e alpha_e beta_e`.

LL/UU have sign +1, LU/UL sign -1, with endpoints selected by those labels. Rebuild on a nested box while keeping labels and canonical row scale. Squares combine coefficients on the same original column, but keep the two incidences separate in the following derivation. Let `da=alpha'-alpha0`, `db=beta'-beta0`. The residual increments are `-lambda s db` on i and `-lambda s da` on j. With `H_[l,u](v)=max(vl,vu)`,

`s alpha' beta' + H_i'(-s db) + H_j'(-s da) = s alpha0 beta0 - |da db|`.

For LL, da/db are nonnegative and both supports use the new lower endpoints; expansion leaves `alpha0 beta0-da db`. For UU both changes are nonpositive and the upper endpoints give the same expression. For LU, da>=0, db<=0 and sign=-1; the expression is `-alpha0 beta0+da db`. UL exchanges factors. These establish all signs and ties, even for signed boxes. Two aliased square incidences remain separate until aggregation.

For incidences with positive sum P and negative magnitude N,

`sum_k H(v_k)-H(sum_k v_k) = (u-l) min(P,N)`.

The first term is `uP-lN`; the second is `u(P-N)` when P>=N, otherwise `l(P-N)`. Include each initial original residual q0_i as an extra incidence. With its resulting totals P_i,N_i, nested full support boxes Z0,Z', cutoff weight eta and explicit bound-row weights mu-/mu+,

`D' = D0 + eta(U'-U0) - Gbox - sum_e lambda_e |da_e db_e|`

`     - (H_Z0(q0)-H_Z'(q0)) - sum_i (u'_i-l'_i) min(P_i,N_i)`,

where `Gbox=sum_j [mu-_j(L'_j-L0_j)+mu+_j(H0_j-H'_j)]` includes explicit auxiliary bound rows if present. Auxiliary residuals are constant in this original-factor family; their support shrink is included in the H difference. This identity follows by summing the single-corner formula and applying the cancellation identity. When U'<=U0 every subtracted term is nonnegative. Strict improvement holds exactly when at least one such gain (including eta(U0-U')) is positive. Applying the identity from every current epoch proves monotonicity for any finite prefix, even after original residual stationarity is lost.

A square secant's sharp single-row gain is `d e + v min(d,e) = min(d(u-l-d),e(u-l-e))`, with lower/upper displacements d/e and new width v, obtained by evaluating its affine slack difference at both new endpoints. This is supporting mathematics already developed by the owners. It evaluates the existing corrected bound, not a stronger dual bound.

Arbitrary extra fixed rows are allowed. Changing cutoff normals, original objective/offset/sense, arbitrary cuts or endpoint objective uses the general transport equations but loses this monotonicity conclusion. Expansions and nonnested auxiliary domains also lose it. Composite-factor products need correctly nested auxiliary factor/support domains. Adding rows with zero weights preserves the bound but not witnesses.

### Exact omitted-call set, ties and rounded endpoints

For a currently pending signed endpoint d, cap D by the current signed box endpoint and any independently retained valid old bound. Let Dbar be an outward upper enclosure of that minimum and Punder a rigorous lower enclosure of `c^T p` for a witness proved feasible in the entire current LP. Omit d **only** if all semantic, scope, complete-row, finite-support, numerical and caller-side-effect contracts pass and

`Dbar-Punder <= epsilon_d`.

Then `0 <= Dbar-h_t(c) <= epsilon_d`, since `Punder<=h_t(c)<=Dbar`. For s=+1 publish Dbar; for s=-1 publish -Dbar. Zero tolerance reproduces exact current support. Positive tolerance explicitly trades at most epsilon current endpoint tightening for that call. It gives no bound on future rebuilt rounds, cut learning, basis state, search effort or completion time. If the native call is also needed for separation, generalized bounds or other side effects, this support theorem does not replace those consequences. An initial call has no free old certificate.

Equality passes a weak <= policy, and fails an explicitly strict < policy. Exact residual zero, multiplier zero and singleton domains are allowed. For an integer original variable, identical floors at Dbar and Punder certify the same ideal rounded upper endpoint as exact LP support; identical ceilings at -Dbar and -Punder certify the lower endpoint. Fractional LP witnesses suffice to bracket that rounded support. To reproduce solver tolerance-adjusted rounding, use its actual documented monotone rule on both ends, rigorously. An arbitrary epsilon is not proof.

For a fixed pair (lambda,p), each original-factor row normal is affine and its RHS quadratic in endpoints; cutoff U is affine. On each residual sign cell, the support and witness inequalities therefore have degree at most two. Their union is precisely this pair's success region relative to the external scope domain. It need not equal the set of all small true gaps, be convex or contain a neighborhood. It is semialgebraic only with a suitable domain description. Online membership needs actual signs, not exponential sign-cell enumeration. Checking only vertices cannot certify a general quadratic over a region: `t(1-t)<=0` fails inside [0,1].

### Adopted extension: exact one-column witness repair

Choose one lifted column j and fix every other coordinate to p_k. First check their bounds. Each complete current row becomes `a_rj v <= beta_r`, with `beta_r = b_r-sum_(k!=j) a_rk p_k = slack_r+a_rj p_j`. Intersect the actual j interval with every upper bound beta/a for a>0 and lower bound beta/a for a<0; require beta>=0 for a=0. The slice contains a feasible witness iff all zero-row tests pass and the final interval [a,b] is nonempty. Necessity is immediate from each constraint; any v in that interval satisfies every row and bound, proving sufficiency. Clamp the old p_j into [a,b]. If c_j=0 the endpoint objective stays unchanged; otherwise choose the appropriate endpoint and recompute its objective.

With current cached slacks, complete column incidence and a negative count excluding incident rows, this costs O(1+deg(j)) arithmetic plus paid source validation. Without caches charge a full pass. Multiple columns can be clamped independently only if each row contains at most one moving column; coupling otherwise needs simultaneous recourse or full revalidation. Failure proves only that fixed-coordinate slice empty, not LP infeasibility. This elementary interval elimination is a useful simplification, not a novelty claim for general feasible recourse.

The complete square LP contains all four endpoint McCormick rows, `0<=x<=u`, `-4<=w<=4`, `w<=1`. At u0=2, use 1/4 on the upper-endpoint tangent and 1/4 on the cutoff. At u=5/4, D=71/64, exact reference support=41/40. Witness (1,1) closes the gap at 7/64; slightly smaller tolerance fails for that pair. Old point (1,0) fails the new tangent but slice repair yields (1,15/16). Adding w<=1/2 makes this slice empty; independent-fiber repair would be wrong. These are complete mathematical fixtures with no native activation authority.

## Cost and alternatives

Let M=m+d+nnz(A) including semantic metadata, K records, W witnesses, S_lambda stored nonzero weights, reverse indices I_r={records with nonzero lambda_r} and J_j={records with nonzero q_j}. A validated supplied delta feed permits arithmetic work

`O(1+delta_input + sum_(changed RHS r)|I_r| + sum_(changed coeff (r,j))|I_r| + changed objective entries + sum_(changed bound j)|J_j final| + requested outputs)`.

Charge constant-time indexed memberships/handles; scans or ordered trees add actual costs. Batch repeated record-coordinate changes. Witness updates cost at most W times the changed-row/RHS/coefficient/bound input plus full added-row evaluations. New zero-weight rows do not require a K-record update, but witnesses still need them. Discovering deltas from a full rebuilt matrix costs a full scan; coefficient incidence cannot hide that work. Domain/identity validation, bound production and output are paid.

Initialization costs `O(M+S_lambda+sum_k sum_(weighted r) nnz(a_r)+Kd)` plus `O(W(nnz(A)+m+d))` witness work. Storage is `O(M+S_lambda+Kd+W(m+d))`. Aggregate queries need paid scans/heaps. Lazy replay visits only demanded records but pays accumulated deltas and log retention/compaction. Moving a witness costs its affected column incidences. Record acquisition includes any original LP solve that would not otherwise have been paid.

With represented product degree Delta, bounded facet/copy multiplicity and reverse row occupancy kappa, r endpoint changes cost `O(r(1+Delta)kappa+|I_cutoff|)` for row contributions. Residual-bound, witness, validation and output work remain. A star can have one changed parameter and update rank m (leaf block delta I_m). A common cutoff or row can touch every record; bounded graph degree does not bound reverse occupancy. Dense incidence erases update savings. Counting K outputs costs at least K.

For B-bit current rational inputs/weights/witnesses, current scalars are sums of N constant-depth products and have common-denominator representations of O(NB+log(N+2)) bits. Reduced arithmetic has polynomial operand cost, not constant bit time. Generated endpoints need not have uniformly bounded B. Normalize and charge compaction/recomputation rather than store unreduced history chains.

The first comparator is an old scalar bound under proved unchanged-direction containment R' subset R; matched nesting supplies containment in the common semantic space by pointwise slack domination. It can be weaker but already sufficient for a gap. Domain expansion, invalid local rows or changed objective breaks that authority without another implication proof. The second comparator is direct one-record residual reevaluation, costing weighted rows, their nonzeros and relevant support columns, plus complete witness/source checks. The third is the same incidence rule with K=1. Warm native endpoint LPs and existing filters remain operational comparators. Banks, pair mixtures, region enumeration, basis sessions and elaborate controllers need specific demand and cost evidence before adding complexity. We adopt these comparisons and one-column repair, rather than claim banks are necessary.

## Numerical and invalidation contract

Bind an atomic epoch to all rows, bounds, objective, cutoff, source scope, mappings and coefficient interpretation. Stage complete updates before publishing. Truncation, interrupted deltas, stale IDs, removed/invalid rows, remapped/fixed lifts, sibling changes, changed objective/cutoff/offset and support loss require full processing or UNKNOWN. An invalid zero-weight row still matters to complete LP semantics and witness tests. Preserve earlier proved bounds only under their own retained scope. No tentative result may leak on failure.

Exact rational arithmetic is the checker reference. An implementation can use sound outward interval products/sums/residuals/support maxima, checking both endpoint products when the residual sign is uncertain. A nonzero or uncertain residual on an unbounded side needs a proved support or refusal. Verify p exactly or with sufficient interval inequalities and exact fallback at ties; numerical feasibility tolerances do not prove exact witness feasibility. A negative gap signals inconsistency, not permission to clip it to zero. Negative/nonfinite weights are refused in this interface; changing the proposal requires recomputation.

Round exported upper endpoints upward, lower endpoints downward, and recheck the gap against the exported values. Overflow/NaN/unknown arithmetic gives refusal. Subnormals and signed zero obey the same rule. The ideal rational McCormick LP and its rounded native LP need not coincide; certify the native LP or prove a complete bridge before claiming its endpoint. Cutoff source and transformed objective space must agree. Discopt's optional heuristic residual snap is not adopted as this exact export contract.

## Source ownership and evidence

`input-inventory.json` binds all 341 captured source/context/archive files by SHA-256 and length. It records notes HEAD only as context and independently marks tracked/untracked state. Local untracked notes bytes are preserved; HEAD does not publish them. `capture.py` reproduces capture from immutable solver/report objects and named local notes; frozen snapshots, not a future rerun over changing notes, are authoritative here. Published report roadmap BT01 remains an original45 pilot; current development status contains no completed BT01 implementation. Full primary owners, linked source comparisons, scoped acceptance reviews and improvement owners are captured. Their historical failures remain verbatim, including r1 storage/initialization and missing-checker objections, r2 normalization/domain/copy-count corrections, stale author-time review labels, dual-fusion value objections and scalar-cache-closure limitations. We do not inherit their acceptance as this packet's proof review or native implementation.

Discopt is frozen at `8740242d1688072bd9b444cc106a5b2370ccad86`, SCIP at `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. Only `git show`, `git ls-tree` and object identity reads were used for solver sources. Discopt live ownership remains with the seed-deadline author; SCIP with JC04. Full file snapshots and Git blob IDs permit independent reproduction without touching live source.

Discopt `obbt.py:60-207` already has residual-corrected min bounds and the ordinary rigorous standard-form cap; the optional snap arm is explicitly heuristic. `279-397` owns persistent warm probes, discarding `_x_full` at 364. `1071-1394` owns guarded directional solves, `1946-2380` repeated root rebuilds/DBBT; `2150-2195` and `2499-2523` carry auxiliary bounds semantically and decline truncated/ambiguous layouts. `mccormick_lp.py:80-190` has inherited-cut identity guards. `solver.py:18065-18193` supplies a real statically eligible default root path and three-round budget. Native `obbt_sweep.rs:54-113` already warms min/max LPs. These establish mechanism/ownership, not captured model activation or useful BT01 state. Source-comment instance names remain diagnostic leads only.

SCIP `prop_obbt.c:523-735` owns root generalized variable bounds and cutoff/reduced-cost conditions. `1803-2015` owns probing, bound learning, propagation and current-point filtering. Execution gates near `3230-3358` require the intended relaxation/all columns and proper solve state. `prop_genvbounds.c:175-205,1242-1510` owns cutoff transformation, dependency ordering and bound events. BT01 must add complete coefficient-changing row semantics and witness transport, not duplicate these mechanisms or assume a sidecar matches the live LP. These bounded source scans prove no global absence.

A complete historical native-callback campaign is preserved under `inputs/notes/research-20261003-adaptive-obbt/experiments`: all 120 raw outcomes/logs, frozen 20-model inputs, source/configuration, summaries and adverse evidence. `check_evidence.py` authenticates the 246 archived raw/log/source hashes, campaign/source/manifest/model bindings and all scheduled raw records, then independently totals recorded calls/screens/time. The campaign used SCIP 10.0.2/PySCIPOpt 6.2.1, with no proved AB5 executable identity. The sidecar owns a reconstructed quadratic LP with retained square tangents and witness screening, not a mapped complete frozen native LP. Stored callbacks are real demand, but not BT01 endpoint-rebuild evidence. Its 2172 fixed versus 1719 adaptive directional LPs, two witness screens, 19.530 versus 23.123 seconds of sidecar time demonstrate why fewer calls alone is insufficient; this is historical data, no new timing or reclassification. Raw validation is numerical, not an exact full-solve proof. All comparisons retain source/workload ownership.

## Failed proposals and improvement dispositions

- Arbitrary replacement monotonicity fails: on [0,1], x<=1 -> 0x<=1 with weight one changes D from 1 to 2 while support stays 1. Rescaling x<=1 to x/2<=1/2 on [0,2] without weight transformation gives 3/2. We require matched normalization or general reevaluation.
- Old witness persistence fails: (5/4,1) violates the new square tangent at u=5/4. Adopt full slack checks and optional complete one-column repair, preserving its empty-coupling counterexample.
- Added-row gap retention fails: x<=0 destroys the witness at 1 on [0,1], although old D=1 remains an upper bound. Adopt complete new-row point checks.
- A stalled zero-weight cache on [0,2] with x<=1 is not an exact OBBT fixed point. Refuse all-future stopping and gap contraction claims.
- A square endpoint LP permits (0,-1) on [-1,1]. Do not silently use graph-only square bounds as LP support intervals.
- Adopt nonstationary sign-checked proposals, exact cancellation/sharp square gains, arbitrary objective/row delta algebra, explicit tie/integer predicates and simple one-record/lazy alternatives. None is a new general duality principle.
- Pair fusion is deferred: it is classical dual optimization and a prior scalar repair specialization, with paid pair selection. The full dual-fusion owner preserves its three-way-versus-pairs counterexample, the fixed-factor presolve objection and the nonfixed graph family's duplication of interval propagation. A no-mixing-gain witness does not close true OBBT.
- Woodbury/basis sessions are deferred under the star-rank obstruction and paid feasibility/dual validation. Parameter count cannot replace incidence/rank.
- A forest residual oracle offers no improvement when residuals are original-only: every original box point has an exact product lift, so McCormick-only support equals box support. Extra coupling or auxiliary residuals needs a separately costed oracle.
- Sign-region enumeration is unnecessary for current membership and can be exponential. Region tests are relative to externally valid scope, not universal future coverage.
- Native bank/source/cost admission is deferred in both solvers. No complete current model map, pending repeat endpoint, surviving useful gap and marginal total-cost evidence were found in this bounded supplied evidence set. No global absence or future impossibility is claimed.

Each substantial identified extension is adopted with proof, rejected by counterexample, or deferred for the stated concrete missing source/cost premise. No production experiment was performed to chase speculative bank complexity.

## Verification and handoff

Targeted commands: `python -B check_packet.py`, `python -B check_evidence.py`, two passes of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`, `pdftotext -layout main.pdf main.txt`, `pdfinfo main.pdf`, and manifest/readback checks. Results are preserved in `checker-results.json`, `evidence-results.json`, `build-output.txt` and `readback.json`. The mathematical checker uses independent exact rational vertex enumeration (including lower-dimensional faces), not a native LP solver or implementation-mirroring expected values: 600 signed endpoint LP comparisons, 600 threshold acceptance/refusal pairs, 240 matched/nonstationary/square gain cases, 150 general row/RHS/objective/support events, 42 exact sliced reference LPs and 14 boundary groups. Event counters are weighted arithmetic visits, not total work or a sparse runtime measurement. Evidence verification reads archived data only. The PDF and extracted text are final review artifacts; the report component is `theory.tex`.

The smallest useful next diagnostic requires separate ROOT release: capture one actual default-route repeated signed endpoint across two complete rebuilds, with all semantic rows/columns/scopes/native numeric bytes, existing filters, paid primal/dual state and ordinary warm-probe demand. Compare retained old scalar, direct reevaluation, single-record incidence and optional one-column repair. Record every failure/refusal and acquisition/source-validation/export cost; require a useful complete gap before considering a bank. Missing such a case means honest source/cost deferral. ROOT must pass the actual integrated report gate and separately release source/cost work before code or feature PR. No native measurements means no speed claim.

`entry-replacement.json`, `roadmap-replacement.tex` and `development-status-proposal.tex` are complete local replacement/addition proposals for ROOT, not edits to shared files. The identical final candidate is bound by `content-manifest.json`; both independent whole-final receipts must PASS that binding before `ready.json` reports theory_ready. Receipt identities, failed-review retention rules and the final outer binding are in `sealed-manifest.json`. Ready_for_code remains false pending ROOT regardless of theory review outcome.

R1 final review: A FAIL on incomplete seal/integrity enforcement, B PASS; both found the malformed sum labels. `review-resolution.md` records exact corrections, retained R1 files, regression checks and the exhausted reviewer cap. No R1 PASS transfers to R2, and no seal has been issued.
