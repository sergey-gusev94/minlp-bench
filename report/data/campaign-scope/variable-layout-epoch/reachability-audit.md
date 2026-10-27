# Variable-layout epoch: current solver reachability audit

Disposition: do not create a solver feature PR from the narrower epoch refinement. At frozen Discopt baseline `8740242d1688072bd9b444cc106a5b2370ccad86`, the primary layout memo already removes the repeated whole-arena scan. No current solver path was found that appends a node into an arena after its layout has been queried. The historical whole-solver evidence compares a primary cache against a scan on every query; it does not isolate the remaining epoch refinement against this frozen baseline. A native API microbenchmark would not establish the solver-speed benefit required by the user.

This conclusion concerns current solver reachability. The refinement is valid for a mutable `ExprArena` used directly by Rust callers: appending only non-variable nodes leaves the layout unchanged. The source API permits such a caller. That possibility alone is not evidence that the current solver does the work or that another full benchmark run would measure a benefit.

## Frozen source provenance

The following references are to exact baseline source, not the abandoned draft. `source-references.json` records their line numbers mechanically.

- `crates/discopt-core/src/expr.rs:428`: `VarOffsetCache` already owns a mutex-protected optional `(arena length, Arc<offset map>)`.
- `expr.rs:1096`: `var_offset_map` returns the same Arc when arena length is unchanged; otherwise it rebuilds via `compute_var_offset_map` at line 1113.
- `expr.rs:433`: arena clones reset the memo. Nodes are private and append-only; `add` is the sole node mutator.
- The complete `crates/**/*.rs` call-site search has only two production `.quadratic_form(...)` calls: `crates/discopt-python/src/expr_bindings.rs:260` and `:284`. Every core call is in the expression test module. `var_offset_map` is private and its production consumer is `quadratic_form`.
- Both production calls are immutable `PyModelRepr` methods, `objective_quadratic_form` at line 254 and `constraint_quadratic_form` at line 270. The wrapper's `inner: ModelRepr` at line 24 is private. Repeated calls cannot append expression nodes.
- The live wrapper's mutating `tighten_var_bounds` method at line 178 changes only the variable metadata bounds, not its expression arena. Other wrapper methods read the model or return a new representation.
- `model_to_repr` at line 1598 either constructs a new arena or clones a builder arena at line 1614, which resets the memo. It appends variables, parameters, objective and all constraint expressions before returning the wrapper. It does not call quadratic extraction during conversion. Subsequent builder appends act on the builder, not on that cloned representation.
- `eliminate_variables` at line 878, `reformulate_polynomial` at line 906, `presolve` at line 1176 and `substitute` at line 1410 read their source and return a new model wrapper. Core passes may append to or rebuild their working arena, but no core production pass calls `quadratic_form`. Therefore its first extraction query occurs only after the transform completes, with an empty cache. Returning an unchanged clone also starts empty.
- NL loading likewise builds the full arena before exposing its model. NL export, expanded tapes, row inspection and evaluators do not call quadratic extraction while appending to that same arena.

The decisive operation sequence is thus construction/transform, then immutable extraction queries. Both the baseline arena-length key and a variable-epoch key build the layout once and reuse it for all subsequent queries in that sequence. A parameter snapshot, new model conversion or transformation creates a separate arena and cannot reuse either cache across that boundary. The epoch refinement does not address those costs.

Reproduction searches, from the baseline checkout:

```sh
rg -n '\.quadratic_form\(' crates --glob '*.rs'
rg -n 'var_offset_map\(|var_offsets|nodes\.(push|extend|insert|remove|truncate|clear)' crates/discopt-core/src/expr.rs
rg -n '^    fn |^pub fn |^impl ' crates/discopt-python/src/expr_bindings.rs
```

## What the archived comparison establishes

Archive root: `/home/sgusev/repo/minlp-notes/solver_improvements/unpacked/discopt-latest/discopt/docs/performance-research/evidence/quadratic-layout-cache/evidence.tar.xz.unpacked/`.

`README.md` records old source baseline `9af4885c582af8c3632f8d08ffdac0d144ce7f36`, candidate `087506c83e8bceefb637a7a40f667801264deeca`, with native identities beginning `141aa054` and `297cd1cf`. These are different from the current frozen baseline. The old Git commits are not present in the local current solver repository, so this audit does not claim to have inspected their complete source delta.

The capsule's `THEORY.md`, in “Bottleneck and retained semantics”, explicitly describes the old implementation as rebuilding the layout for every query; “Cost” states the comparison as `C*(N+V log V)` versus one construction for a fully built arena. That is the primary cache improvement already present in frozen baseline #1712. Its complete-solve results, including 42 certificates per arm on 14 constructed models and the essentially neutral 40-model public panel, cannot be attributed specifically to changing arena-length invalidation into variable-only invalidation. The epoch rule is a valid part of that older combined implementation, but the evidence is not a current-baseline comparison of that rule alone.

## Work preserved and checks

A minimal optional epoch draft was written, then stopped when the call graph exposed this limitation. The entire uncommitted draft is preserved as `uncommitted-draft.patch` beside this audit. Only that agent-owned source edit was restored. Worktree `/home/sgusev/worktrees/minlp-variable-layout-epoch`, branch `feat/variable-layout-epoch`, is clean at the frozen baseline with no added commits. No native build, solver tests, performance measurements, push, pull request or server run was performed for this draft. The scope owner should record the current reachable optimization as already covered by the primary baseline cache, with no established additional solver-speed delta.
