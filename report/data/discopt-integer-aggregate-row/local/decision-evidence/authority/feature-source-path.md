# Bounded source-path assessment of the aggregate-row gains

Scope: read-only assessment of existing source and evidence for Discopt run `40623523333`, exact candidate `32625d85c40617f7976871ee53bfb7a08f90db8b`. Reviewer: `/root/scip_boolean/math_design`. The candidate worktree was clean. No solver, test, probe, source edit, variant, additional experiment or remote action was performed. This note does not reopen qualification or recommend an outcome. Source/input/evidence hashes and saved record anchors are bound in `bounded-source-path-gains-provenance.json`.

**The zero-admission original-source census does not establish runtime inactivity.** The source has entry hooks before ordinary lowering, a same-model reentry guard, and possible new-model recursive calls. No helper-route/added-row trace is available for these three server solves, so the observed gains cannot be attributed to an aggregate cut from the available records. The specific source paths inspected below do not reveal an obvious matching aggregate row in these models.

## What the retained measurements establish

The immutable metric input `../decision-root-metrics-prejudgment.json` remains SHA-256 `df75cfda2310226bd406fefe83c3ebed610d84681507a531653e30a02df8b4c6`. The existing independent classification note supplies these full-precision saved-record observations; I did not recompute statistics:

| Original model | Retained observation | Base / candidate raw line |
| --- | --- | --- |
| `maxcsp-geo50-20-d4-75-36` | No base incumbent or bound, time limit at 61.248663177 s and zero nodes; candidate optimal at 44.873690388 s, one node, objective 0 and bound -1.007105427357608e-12. Clear finish gain. | 90 / 1697 |
| `ortez` | Same incumbent -9532.039052964714; base bound -9564.043506574411, candidate bound -9532.039149088097; nodes 117→113, candidate finishes at 56.937088632 s. Borderline finish. | 1428 / 3036 |
| `util` | Incumbent 1000.7242316556276→999.5787503299025, bound 999.553899046543→999.5538990471599; nodes 239→505, candidate finishes at 60.392366880 s. Borderline finish, including ordinary return beyond the nominal 60 s wall time. | 720 / 2330 |

These are raw solver outcomes and checker classifications, not fresh original-point proofs or activation evidence. Node counts and finish changes alone do not identify a route or certificate producer.

## Original inputs and census roles

The prospective header screen covered 848 original sources having at least one nonlinear constraint and a declared integer coordinate. Existing source recognition reported no cuts. The screen is a conservative declaration, not an activation set.

- `maxcsp-geo50-20-d4-75-36` is outside that screen because its original NL header has **zero nonlinear constraint rows**. It has 1,000 declared integer objective-only nonlinear coordinates, each bounded [0,1], 50 linear equality rows, and one nonlinear objective. All `C0` through `C49` nonlinear pieces are the literal zero; their Jacobian rows supply the linear exactly-one equations. The objective begins at NL line 1163 and is an expanded sum with 33,837 summands. The aggregate helper examines constraint bodies, not the objective, so the original model supplies no quadratic constraint to recognize. The 1,000-variable total is not itself a proof of feature refusal: `_MAX_VARIABLES=128` limits coordinates captured in **one row**, while `derive_rows` first indexes all model variables.
- `ortez` is inside the 848 declaration. Its original header has 87 variables, 74 rows, 27 nonlinear constraints and a linear objective. The 33 nonlinear coordinates are continuous; the 18 binary variables are linear-only. The 27 nonlinear source expressions include fractional powers on continuous coordinates and continuous bilinear products (NL lines 181 onward). The integer-only capture refuses a row containing any continuous coordinate, and the fractional powers are outside its grammar as well. The saved census entry at `source-census.jsonl:453` records 74 scanned, 74 refused, work 650, and zero cuts.
- `util` is inside the declaration. Its original header has 145 variables, 167 rows, four nonlinear constraints and a linear objective. Its seven nonlinear coordinates are continuous; its 28 binaries are linear-only. The nonlinear rows at NL lines 335–354 are products `x3*x0+x2*x1`, `x3*x4`, `x3*x5` and `x3*x6`, all involving those continuous coordinates. The saved census entry at line 817 records 167 scanned, 167 refused, work 1332, and zero cuts.

These literal original-source facts explain the lack of original recognition. They do not classify every transformed or recursive runtime model.

## Entry hooks and ownership

`modeling/core.py:9452` places `_with_integer_aggregate_rows` inside the public solve ownership wrapper and outside the `Model.solve` body. `solver.py:13475` similarly decorates direct `solve_model` before its body. The switch wrapper is at `core.py:6178`.

The actual entry helper (`_integer_aggregate_row.py:298`) binds the request and skips sensitivity, warm starts, explicit `presolve=False`, and an already active model ID. Otherwise it calls `derive_rows` **before** invoking the ordinary function. `_Capture.coordinate` at line 114 requires an actual model-owned declared integer/binary variable; even a fixed continuous variable is not accepted as an integer coordinate. `_recognize` at line 194 requires a positive quadratic diagonal pivot plus exact rank-one and linear-alignment identities. A linear row cannot qualify.

The helper sets `_ACTIVE` to include the current model ID around the entire ordinary call. Consequently public `Model.solve` does not scan the same object again when it reaches decorated `solve_model`, and recursive calls on that same object also skip. This guard is per context and per object, not a global claim that all later models are inactive. A newly allocated model passed into a decorated solve can be scanned unless another skip condition applies.

The source also charges import/recognition elapsed time and subtracts it from the ordinary `time_limit` even when no cut is added (`_integer_aggregate_row.py:334`). Therefore zero original cuts is not byte-identical enabled behavior or zero enabled cost. This static fact does not establish that the timing charge caused any particular measured gain or loss.

## Objective epigraph and lowering lifecycle

1. **NL reading preserves the objective as an objective.** `model_from_repr` (`core.py:13916`, especially 13964 onward) reconstructs the source objective and calls `minimize`/`maximize`, then reconstructs the source rows. It does not create a general objective epigraph variable or objective constraint.

2. **The named objective-epigraph pass relaxes an existing defining equality; it does not manufacture a row from an arbitrary objective.** `_relax/objective_epigraph.py:414` requires that the objective already be exactly a single scalar variable (line 431), with a sole affine occurrence in a curved defining equality and appropriate bounds. It replaces that equality's sense on a shallow model copy (lines 501–510). `_convexity_rewrites` invokes it inside `solve_model` after the aggregate entry hook (`solver.py:15979`). Thus the large direct nonlinear objective in maxcsp does not become an aggregate constraint merely because this pass is called. A returned shallow copy has a distinct model ID, but assigning it to a local `model` does not invoke the aggregate hook again automatically.

3. **Binary multilinear lowering uses a new model and affine extended rows.** The ordinary solver invokes this pass after the entry hook (`solver.py:16119–16237`). It may replace eligible binary monomials by continuous auxiliaries and Fortet inequalities, and eligible squares by a continuous aggregate carrier plus affine secants (`binary_multilinear_reform.py:1163–1245`). Those generated rows are affine; the source quadratic diagonal pivot needed by the aggregate recognizer is absent. The returned model is adopted by local assignment and the ordinary solver proceeds; this is not itself a decorated solve reentry. Adoption also sets local `presolve=False`, a skip condition if that value is forwarded to a later decorated call. This describes a possible static route, not a claim that maxcsp took it on the server.

4. **Factorable lowering can create objective-dependent auxiliary rows, but normally with continuous coordinates.** It constructs a new model (`factorable_reform.py:2574`), rebuilds rows and objective (`2610–2673`), and prepends auxiliary defining equalities (`2591–2593`). Monomial auxiliaries are declared continuous (`718`); general expression auxiliaries are continuous unless an explicitly integer-valued affine lift requests integer type (`764`). Rows containing a continuous auxiliary fail this feature's integer-coordinate condition even if that auxiliary is mathematically dependent on integers. This transformation therefore does not, on its own, provide an obvious aggregate-recognition path for the gained models. Their original nonlinear continuous variables do not become declared integer variables through a mere bound restriction.

## Recursive calls: possibility and limits

The ordinary source contains nested `solve_model` calls. The integer-product cheap-first probe (`solver.py:10915`) and lift race (`11275`) reuse their supplied model arguments. When that argument is the currently active original model, the ID guard suppresses a second aggregate scan. A distinct transformed argument is a different case and can be scanned, subject to its options and model structure.

RENS's nested full solve is at `solver.py:28029`. Its producer in `primal_heuristics.py:3195` temporarily restricts integer bounds on the **same** model and invokes the callback without constructing an objective epigraph or substituting continuous variables out. On the original active model the aggregate hook skips. If the enclosing ordinary solver has adopted a distinct lowered model, that new ID need not be in the outer active set; the nested solve can scan its current rows. Even then, the rows must satisfy the same declared-integer, polynomial and rank-one conditions, and a forwarded `presolve=False` skips recognition. The examined lowering outputs above do not show an immediate eligible row for these three cases.

`model_from_repr` documents support for reduced representations, but in the inspected Python source its actual call site is the NL reader (`core.py:14068`); this comment is not evidence of an executed automatic reduced-model rescan. This bounded assessment does not claim exhaustive coverage of every decomposition, callback, backend, or Rust-internal path.

## What remains unknown

There is no saved server helper-route, per-model scan trace, added-row identity, or internal-call timing in the ordinary solve records used here. Thus neither “the clear maxcsp gain was caused by aggregate cuts” nor “the feature could not run anywhere” is established. Original refusal and the inspected static paths leave recognition on distinct recursive models possible in general, while providing no concrete activation explanation for these gains. Timing, budget-sensitive ordinary routing and run-to-run differences also cannot be assigned causal credit from one arm each.

No concrete material source defect or simple justified change follows from this bounded assessment. Existing source, cohort, measurements, classifications and independent qualification remain unchanged. The clear full-set gain and the two borderline flips remain reported as observed outcomes with mechanism unestablished.
