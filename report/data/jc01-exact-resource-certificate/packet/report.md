# JC01 exact resource control

**Prefer an independently checked fixed-price source certificate before adding a finite-choice LP row.** On this complete saved stockcycle source, the cheaper resource sweep is integral and attains exactly the same value as the full DP. More simply, proposing integer price 455 and checking all 432 reduced-cost inequalities plus a complete original point proves the source optimum. No sorting, DP, generic LP or new row is needed for that final certificate.

This is a mathematical source result. Both native implementations, loaded reader/objective maps, original native feasibility and stopping policies, lifetime and full cost remain deferred. `ready_for_code=false`; `report_integration_pending=true`. No native/scientific predecessor code, solver, build, benchmark, remote action or shared file was run or changed. The full proofs, numerical contracts, algorithms, results, caveats and source/solver dispositions are in `report-ready.tex`; no TeX build was performed here.

## Source authority

The single original is saved `stockcycle.nl`, 14,155 bytes, SHA256 `eef9b17a44178a1465376c08238acfb9c3354654ba155786bddc9ca1dcfa8a97`. The independently authored `diagnostic.py` consumes all 2,565 lines: ten header records, 480 boxes and the type partition, 48 starts, 97 rows, 145 objective AST nodes, 960 Jacobian entries, 479 column counts and 48 zero gradient entries. It establishes 48 direct one-hot groups with nine choices D=(3,6,9,12,18,36,52,78,156), positive costs c_r/x_r and budget 300, with no other original rows, objective terms or offset. A second authored program `verify.py` independently reconstructs every source record from a different closed-fixture layout. It is intentionally not a general NL reader or native recognizer; fixed source layout in this diagnostic is not a proposed native admission rule.

`input-identities.json` binds the sole source and complete 97-file antecedent packet. All 95 outer-seal antecedent bindings and both fresh final review bindings were checked. The original JC01 packet remains byte-identical. Its GMS conditional include remains unexpanded; the saved closed NL owns the complete-model result. Native source snapshots are retained antecedent bytes, not a fresh runtime or full native audit. No saved checker was imported or executed.

Two distinct mathematical interpretations are retained: exact decimal-token costs, and exact dyadics from Python binary64 conversion of those tokens. The conditional dyadic model is not authentication of a particular running native reader, rewriting/normalization or live columns. Their optima differ exactly; they are never equated by a tolerance.

## Certificate and proof

For one selected choice per group, any exact lambda>=0 yields

`h_r=min_k(q_rk+lambda*D_rk)` and `L=sum_r h_r-lambda*B`.

Every feasible selection has cost at least L: each reduced group cost is at least h_r, and subtracting lambda times its resource is no smaller than subtracting lambda*B. This works with arbitrary signed finite costs. A complete original feasible selection attaining L proves optimality. Nonattainment, missing coordinates or failed feasibility mean lower-only/refusal, never infeasibility. Extra original restrictions retain the lower bound but can invalidate the proposed winner; every original row still must be checked. A native candidate also needs its original nonlinear objective and actual units checked.

The integer 455 is an untrusted policy proposal selected on this seen source. It does not admit a source or supply a hardcoded optimum. A producer can scan 432 vertices at that price, propose minimizers and the resulting bound, then rely on independent source/point/dual checks. Arbitrary other prices may fail attainment. The generic fractional one-group example D=(1,3), c=3, B=2 has LP value 2 and integer optimum 3, so the report does not assume integral sweeps generally.

The two actual source optimal selections agree. Zero-based groups 0–26 choose 3; 27–35 choose 6; 36–40 choose 9; 41 chooses 12; 42–47 choose 18. These use resource 300. Complete 480-coordinate points are retained and independently checked against all 97 original rows, every box/binary domain and the direct reciprocal objective.

| Interpretation | Exact optimum and sweep bound | Fixed price | Fixed-price arithmetic |
|---|---|---|---|
| Literal decimal | `71969213/600` | 455 | common scale 31,200, largest formed vertex 32 bits, sum of reduced minima 33 bits |
| Conditional dyadic | `101287662765296205629/844424930131968` | 455 | common scale 131,730,289,100,587,008, largest formed vertex 74 bits, sum of reduced minima 75 bits |

The exact difference between optima is `11509/21110623253299200`. These are generated solely from source coefficients and checked certificates, without using an external reference optimum or saved solver endpoint.

The support interval for the selected original point is `[1364/3,172601/360]` in the literal model and `[1364/3,3558315121233101/7421703487488]` in the conditional model. Price 455 lies strictly inside both. The full 432 inequalities are checked directly; the interval is explanatory, not trusted admission. Raw preferred certificates are `literal_decimal-integer-price-certificate.json` and `conditional_binary64_coefficients-integer-price-certificate.json`.

## Stronger and cheaper controls

The continuous local-hull resource sweep sorts 384 adjacent reciprocal chord segments by savings. Their within-group order is consistent by convexity. Exact primal/dual equality proves its LP result. It took 2,637 sorting comparisons and 46 complete segments; all 48 positive selector weights are one. The generic minimum-resource boundary uses a supporting largest saving; an unused-budget final state uses zero. All this source's original constraints are preserved.

The exact resource DP is a stronger general control. It retains 301 capacity states over 49 layers and uses common-denominator integer costs. It makes 129,600 transition tests, 55,083 finite additions/comparisons and has 7,954 reachable cells in each interpretation. Full certificate tables contain 14,749 value cells and 14,448 predecessor cells; value-only storage could use 602 entries. The actual DP files occupy 369,492/475,508 bytes. The largest formed cost integers are 34/76 bits; exact cost scales 15/57 bits. A separate verifier checks every Bellman lower inequality and attaining edge/unreachable state, then checks the original full source point. It does not trust the printed optimum. Here DP adds no bound over the simpler integral sweep or checked fixed price, so it is not the first proposed native algorithm.

These are research operation/bit/certificate counts, not native timings, RSS, allocation bounds or proof that a checked 128-bit native implementation is safe. Source parsing, gcd/denominator construction, all operations/allocations and actual clock/cutoff/lifetime remain charged. Source values alone cannot qualify a generic native arithmetic path.

The advisory lower/upper binary64 enclosures of both optima are adjacent values `0x1.d48cb0369d036p+16` and `0x1.d48cb0369d037p+16`, displayed 119948.68833333332/119948.68833333334. They are exact-real conversions, not issued native bounds/incumbents. Exact rational comparison checks their direction. Negative underflow, overflow and sentinel refusal are checked; native flushing/rounding/residual/feasibility/units remain separate gates.

## Checks and preserved failures

`checks-final.log` records 331 distinct checks: 120 complete small signed/zero/duplicate DP comparisons; 100 independent fractional-vertex/sweep/dual comparisons; fractional-last-segment/tie/unused-budget cases; 50 arbitrary-price lower bounds and conditional attainment; every numeric header-record mutation and other original-source premises; export and state/transition/bit/type/scope refusals; and forged source, point, dual, scale and Bellman cells. Both full source DP tables, sweep certificates and preferred 455 certificates pass `verify.py`.

Only authored standard-library programs ran. `checks.py` imports only these two authored modules. The input parser caps source size/lines/tokenbits, and the DP caps states/transitions/scaledintegerbits. There is no inherited native deadline or native resource qualification here; no task-level budget is renewed across a native phase. All native deadline requirements remain prospective.

Calculation r1 stopped on an undefined loop variable in a sweep-input assertion. The first generic check run then exposed price zero at an exactly minimum-resource budget; it failed dual equality. The boundary price was corrected and all 331 checks pass. Earlier script versions and failed logs remain. The actual target source certificates were unchanged by the boundary repair. No failed output was accepted as native or benchmark evidence.

## Decision

After ROOT integrates this full material, builds/readsback the actual report and obtains two fresh whole-actual reviews, one bounded Discopt native source-certificate pilot is justified as a hypothesis. It must authenticate the entire actual loaded objective/source subsystem, preserve all original rows, construct and check a complete original point, validate exact objective and native gap/cutoff/solution-pool semantics, handle copies/resets/mutations and refuse safely. If those contracts qualify, a complete source optimum certificate avoids needing a whole LP solely to prove a proposed row is absent. This is a prospective simplification, not a qualified current interface or speed claim.

SCIP remains independently deferred: no new native source/consumer evidence is acquired, and its separately saved subsecond endpoint weakens payoff. No symmetric port is forced. Both source results remain neither native incumbents nor speed measurements. No PR, dispatch, merge/default/baseline/tag change follows. Two fresh independent whole-final mathematical/source/certificate/report/improvement reviews must bind identical final bytes; the outer seal will record their actual outcomes. ROOT controls subsequent integration/publication and separate code release.
