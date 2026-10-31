# Independent JC02 native-route source audit

Reviewer/analyst: `/root/source_route_audit`, GPT gpt-6.1-sol. This is an independent read-only source/admission diagnostic, not final production review. No checkout, solver source, build, branch, tag, PR, workflow or shared report was changed. All source references below are frozen Discopt commit `8740242d1688072bd9b444cc106a5b2370ccad86`.

There is a plausible useful native source. The accepted baseline native `SpatialKernelSpec` has authenticated quadratic carriers on observed nonbinary problems and lacks a full shared moment PSD or exact four-variable hull closure. A saved authentic post-OA nvs13 query has strongly violated JC02 U3 rows. A fresh source-bound query and exact final exported row remain required; cached-data success is neither production activation nor a speed measurement.

## Owning route and baseline strengthening

The harness ordinary route loads NL and invokes `Model.solve`; frozen `python/discopt/solver.py:18253` attempts `_try_native_spatial_kernel` before constructing the Python McCormick relaxer. A successful accepted native result returns early. Therefore `_relax/psd_cuts.py` and Python McCormick maps are not proof that a new separator runs on ordinary native inputs.

`solver.py:2171–2510` owns the native spec, incumbent seeding, optional cutoff-OBBT spec rebuild, options and final native call. Any separator must capture maps from the final selected spec, after the possible replacement at about2318. The incumbent-cutoff box is scoped to that native solve. Never export its normalized rows to the unrelated ordinary fallback/root relaxation.

`solver.py:11424–11473` enables ordinary certified convex-quadratic OA by default and selects root30/node3 rounds; the call forwards these at2470. `crates/discopt-core/src/bnb/spatial_tree.rs:1013–1040` first solves the node, then applies this OA loop. Query after this loop establishes an increment beyond ordinary strengthening. Existing OA derives convex forms from objective/fixed rows (`convex_quad_cuts.rs:1–170`); it is not a full dense PSD screen or exact four-variable quadratic hull. Complete product connectivity alone says nothing about closure.

A root callback can sit after the ordinary OA loop, before verdict, root-bound recording and branching. Prefer final successful root status only, once, using at most structural columns. This avoids copying every LP slack into Python. A primal/seed/probe callback would be the wrong owner and could silently price a different query. New callback option must be absent with OFF; no imports/maps/proposals/extra LPs should occur then.

## Carrier/source admission

`python/discopt/_relax/spatial_producer.py:280–475` validates descriptor ownership and transfers the actual accepted relaxation. It emits bare powers (`term_kind=1`, power2), affine squares (`term_kind=2`) and affine products in CSR BLF arrays. Each claimed descriptor owns its output. Output identities do not follow from a quadratic coefficient in the original NL alone.

The simplest safe subset is: four distinct finite nonfixed original columns; one bare power-two output for each; and existing zero-offset, unit-coefficient one-original-per-factor BLFs for three path edges. Both factor orders are equivalent. Verify output columns are disjoint from originals and from each other; refuse missing/duplicate/ambiguous ownership. No added columns are necessary. Scaled or offset affine products, compound factors, intermediate columns and affine-square inversion are outside this subset and need a new explicit mapping rather than guessed semantics.

Native `SpatialKernelSpec`, `FixedRow` and `SpatialNodeResult` are defined in `spatial_kernel.rs:34–255`. `assemble_node_lp_with_cuts:270–335` appends cut rows and regenerates envelopes at each box. Auxiliary range tightening is legitimate for graph LP construction, but finite observed square bounds cannot justify a negative physical square coefficient under the stronger upward-epigraph claim. The final exported physical square action must stay nonnegative, independently of LP query values or auxiliary box caps. Products have graph semantics with no free upward slack.

Native default sources already observed in the prior JC03 source audit include nvs13 (5 bare-square originals/all10 pairs) and nvs17 (7/all21). These are nonbinary bounded integer boxes; the all-binary tree-marginal redundancy screen does not exclude them. Preserve that screen for genuinely binary paths with complete pair marginals. Do not require a nonbinary-only path to contain four continuous variables: bounded nonbinary integer coordinates still permit the containing interval fan inequality.

## Query capture and cached independent lead

The frozen observer binding at `crates/discopt-python/src/spatial_bindings.rs:479–526` does not expose `SpatialNodeResult.x`. Its reconstructed `assemble_node_lp` omits separated cut rows. Thus its matrix cannot recover the final post-OA point; final basis sizes can exceed that matrix. A diagnostic extension adding the already-held `r.x` to the observer is a coherent read-only capture route. Bind its exact source diff, extension hash, Python source hash and config separately from the frozen baseline build. Label its matrix incomplete; use actual `r.x` only as query data.

I independently repriced saved data from the prior observer+x diagnostic, not the book production build. `cached_uniform_probe.py` and `cached-uniform.json` retain the exact input hash, diagnostic identity and all tested count. The input explicitly says that the observer adds x only, alters no search option and is not the frozen baseline binary. All 120 ordered distinct four-vertex paths and16 role reflections of nvs13's complete5-vertex graph were tested,1920 embeddings. Exact binary64-to-rational normalization and exact scalar pricing gave:

* U3 at path `(2,1,4,3)`, role reflections `(false,true,true,false)`, value `-27674810883676739433/7084162213853790208` (about -3.906575).
* Capped uniform U in[0,16] attained its smallest raw value at U16, path `(1,4,0,2)`, reflections `(true,false,false,false)`, value `-52873664455374213157/478947265059225600` (about -110.395587).

This strong cached-data lead supports bounded production work but does not qualify it. It establishes neither final exported strict separation nor fresh official activation nor a root-bound increase. Exact source maps, reserve conversion and current live route must be checked again. Raw gap ranking can overfavor U16's coefficient norm; rank surviving exported rows if needed.

## Numerical and mathematical contract

All finite stored binary64 inputs become exact dyadic rationals. The generic31 simplex oracle is valid on arbitrary finite queries. Four2x2 compact sign pricing needs exact compact node and edge PSD/RLT checks, not residual tolerances; one2x2 additionally needs exact consecutive triple laws. The observed native OA does not prove either promise. In particular, a negative uniform curvature A is allowed at native epigraph queries and invalidates the compact-only global premise; capped scalar pricing still works by checking interval endpoints and an interior vertex only for A>0.

The fan identities prove nonnegative graph values for every nonnegative scale, including zero and degeneracies. Reflections alter constants and means, not just product signs. Fixed distinct path physical squares have scale-squared coefficients. Normalize each accepted original variable over its exact finite selected box; refuse zero width and nonfinite/untrusted bounds. Expand into actual columns, combine duplicates and constants exactly, then convert. Directed graph-range reserve plus downward RHS and nonnegative final physical square action proves whole-epigraph validity. Strict exported activity must exceed the solver acceptance tolerance with explicit margin. Failure/refusal never establishes no family cut.

## Lifetimes and cost

`spatial_tree.rs:1023–1065` holds node cuts in `Rc<Vec<FixedRow>>`; ordinary undecided re-solves truncate proposed rows and retain the last decided node. The unpropagated retry resets cuts to inherited rows. Root normalization based on spec bounds is valid at descendants, even if their boxes shrink. A callback based on live narrower `lo/hi` must not leak globally. Keep owned Rust vectors; Python callback state must die at the end of that one native call.

`separation_loop:2074–2151` shows existing append/warm-resolve behavior. `binding_cuts:2157+` filters inherited cut pools by nonbasic slack; new rows should participate in this ordinary policy. The baseline successful-loop diagnostic pivot accounting can double-count replacement work and omit old work, as retained in the book audit. It is a diagnostic limitation, not proof of changed solver math. Count new callback/re-solve work correctly and do not advertise inherited counters as precise total cost.

For a simple first native port, cap originals/descriptors, ordered paths/reflections, exact repricings/bit work, rows and soft elapsed time. Uniform U3 plus exact capped scalar stage is cheap; fixed-embedding generic31 can reprice selected candidates without assuming compact laws. Full quartic path enumeration or a radical/contact global stack is unjustified before native cost evidence. A bounded proposal cannot publish no-cut completeness. Deduplicate reverse paths where the implementation proves its reflection mapping; otherwise harmless duplicated search is simpler than unverified coupling.

No absence claim follows from a finite capped scan. Failure on nvs13 or another lead should retain query/caps/refusal reason and try a bounded set of genuinely different native sources, not build a plugin that silently refuses everywhere.
