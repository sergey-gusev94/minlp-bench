# Contract for a later native decision

This is an implementation specification for review, not permission to edit either solver. ROOT must first pass actual shared-report integration/build/readback. No production switch, patch, PR, build or benchmark is supplied here. `ready_for_code=false`.

## Accepted outputs

The only successful diagnostic is `STOP_FROZEN_ROUND(epsilon,L,V,b,scope)`: ordinary certified outer endpoints b may be returned, together with the valid objective floor L. The result states `v_h-L<=V-L<=epsilon` for completion of the named continuous original-coordinate frozen round and one rebuild. It does not assert identical baseline output, solve time, infeasibility, an incumbent, all-future bounds, or that skipped variable bounds have no value. The internal A=B(a) MUST NEVER be written to model/node/search variable bounds, solver presolve state, carried auxiliary bounds, an incumbent or a pruning test.

Every refusal or incomplete validation returns UNKNOWN and resumes the unchanged ordinary OBBT policy, subject to its existing budget. A failed optional diagnostic must never discard ordinary bounds already proved. Unsupported source is a normal refusal, not solver error. An upstream invalid certificate is a separate correctness investigation.

## Smallest producer

1. Admit a complete current source: finite original boxes, affine x rows, normalized objective, canonical distinct direct bilinear/square monomials and fixed square policy. Check the *actual generated model*, not just source syntax/header: rows and columns must have exactly the stated meaning, no truncation, extra epigraph lift, dropped constant, hidden product links, aggregation, or dynamically generated row. Natural redundant product bounds are allowed only after proving redundancy for this exact LP family. Initial implementation may decline squares entirely if the builder differs.
2. At an existing root OBBT stage, freeze R0 and cutoff; identify the original-coordinate comparator. Capture exact validated primal coordinate extrema while already available. Do not retain all dense primal vectors. A support point must satisfy the entire frozen LP; solver OPTIMAL or a finite objective does not prove that. Capture/copy/validation is charged. Initial lack of a0 is handled by a single validated candidate point; do not invent finite primal lower bounds.
3. Keep existing validated directional upper support b. Probes must still solve the same feasible set R0. In-sweep bounds are allowed only when certified redundant for every point of R0; adding such bounds preserves the frozen set exactly. Replacing envelopes or silently relying on uncertified/rounded bounds is not allowed. Existing auxiliary probes or presolve operations must not be included in the theorem's comparator without new proof. Certificate execution is call-local; no sibling, cross-round bank or sparse certificate transport.
4. Try BT03-F using a validated frozen candidate and valid frozen floor if already available. Recompute the independent fibers on diagnostic A and check all rows/cutoff exactly. A stale lifted vector is not reused. Alternatively use a cached objective point that passes full rebuilt feasibility and a valid floor by nesting. These cheap variants must not call a solver to acquire the supposedly existing inputs.
5. Only at a declared bounded checkpoint, and only with sufficient pending work to make the cost plausible, optionally rebuild R(B(b)), obtain a candidate and lower certificate, and run BT03-A. One optional checkpoint per round is a conservative initial ceiling; its placement must be fixed prospectively, not tuned to observed benchmark winners. It is not an objective LP after every direction. Failed point recovery, arithmetic budget or cutoff gives UNKNOWN.
6. Return only the ordinary outer b and L on successful stopping. Destroy A at return. Finish other existing solver actions only under their normal authority. Another round, cutoff change, integer rounding, new cuts, source change or rebuild changes scope and needs a fresh decision; no success token persists automatically.

These steps need only small call-local records: source identity, frozen box/cutoff, directional extrema, b, one candidate/floor and the successful check. A general row-transport framework is unnecessary and deferred.

## Actual builder and numerical obligations

The semantic family is the reference for a faithful rebuild. If native variable elimination/fixed products occur, reconstruct the same semantic lifts and prove the emitted rows equivalent; otherwise decline the state. Column index or row-name equality alone is insufficient. Combine monomials before the first frozen source; never merge separate copies after collecting support data. Record optional square nonnegativity. Arbitrary midpoint square tangents do not meet this family merely because they are valid graph cuts.

Use exact rational recovery or certified arithmetic for original affine feasibility, support brackets, candidate fibers, lower floor and objective/cutoff/gap. No arbitrary numerical margin or raw approximate solver primal becomes a proof. Validate transformed/scaled coefficients against the frozen semantics. An enclosure with uncertain equality or cutoff cannot pass. Exact or outward residual weak duality can validate lower certificates as in theory.md; reusing existing baseline rigorous arithmetic is preferred after verifying its contract. Unbounded nonzero residual coordinates decline. With square fibers, a graph-range lower bound may exclude allowed negative LP values and is unsafe for residual support unless nonnegativity was part of the family.

## Discopt consumer

Pinned source is `8740242d1688072bd9b444cc106a5b2370ccad86`. `_PersistentProbeLP` obtains then discards primal vectors. Root `obbt_tighten_root` and its callers own a possible narrow call-local consumer. Existing warm-started sweeps, DBBT, NS safety checks and native Rust OBBT remain baselines; this work does not claim those mechanisms as new. A source proof must distinguish the default factorable builder from legacy bilinear code, and account for its actual objective column, constant, constraint rows, square tangents and semantic products. Shared production checkout belongs exclusively to its existing author.

The frozen read-only trace is baseline evidence only. It has no AF1 switch or native certified primal capture. Numerical checkpoint time and call counts do not prove V, valid supports, checkpoint eligibility, or savings. ROOT should request the finite diagnostic evidence in source-gate before assigning implementation; do not turn an external Python prototype into native activation.

## SCIP consumer

Pinned source is `ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`. `prop_obbt` already filters directions from current LP primals and publishes generalized variable bounds. Its live nonlinear LP includes evolving cuts, aggregation and propagation; a general LP callback is not an AF1 producer. No automatic parity port is specified. A SCIP author would first need a complete admitted direct family, frozen continuous supports, a validated corresponding rebuilt floor/point, and a marginal-work case beyond existing filtering. Otherwise defer this solver independently. Shared checkout belongs exclusively to its existing author.

## Qualification required after a future release

Before any server decision: default-OFF switch with OFF work limited to reading it; exact-option activation and meaningful boundary tests; deterministic nonbinding-budget repeated-baseline/candidate OFF check; two independent whole-source reviews including gpt-6.1-sol bound to committed head; structurally declared official affected subset; immutable packet and source/base identity. No code release, switch string or qualified cohort is invented in this theory packet. A source-header list is not an affected/activated set.

Separate Discopt and SCIP evidence/decisions are required. Standard full/60 experiments and losses/wrong-result investigations remain ROOT's later protocol work. A joint report must retain pending or source/cost-deferred status per solver; neither algorithmic proof nor local process timing supplies an ON/OFF recommendation.
