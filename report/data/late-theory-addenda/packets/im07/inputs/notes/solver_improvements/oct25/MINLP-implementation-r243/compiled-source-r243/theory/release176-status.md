R177 amendment: R104 exact min-cost flow and its hybrid with sorting are now implemented, independently certified and measured. R105/R106/R107 remain derived only. See release177-status.md.

# R176: exact throughput balances and a sorting-based conditional oracle

All features remain OFF. Production and all 646 frozen v79 files are unchanged.

R102 is implemented for one exact positive-weight throughput equality, equal effective weighted capacities, positive concave power activity costs, shared-state products and at-most cardinality. The conditional vertex reduction has full, partial, empty-on and off categories. A finite count DP is checked independently with a suffix recursion; original balance rows and rational witnesses are verified. Unequal weighted capacities, convex activity costs, state-dependent or extra coupling rows are rejected.

R103 removes the on-count dimension when no empty activation is allowed, or when the number of negative empty choices fits in the remaining activation allowance. In that regime, sorting full increments and scanning one exceptional partial activity replaces the DP. Otherwise it retains the full count DP. Negative-charge empty-on choices and interval lower/upper paths remain explicit.

Two campaigns contain 414 measured calls and 138 warmups. Every group qualifies six of six times. Independent audits verify 168 original certificates and 8448 conditional blocks, with no invalid result. Initial fractional-throughput8 improves from native 371 ms to 8 ms; the full DP is slow on larger cases and regresses on some simple cases. The matched sorting ablation improves nonnegative32 from full-DP188 ms to17 ms (native190 ms), and weighted nonnegative32 from184 ms to17 ms (native159 ms). It also improves full-throughput16 from20.5 ms to8.5 ms (native12.4 ms). Zero-throughput remains slower than native, and a binding negative-charge case retains full-DP cost plus a small gate overhead.

103 new tests cover exhaustive category enumeration, interval paths, negative charges, original Model/NL balances, weighted capacities, exact/fractional/zero/full throughput, native comparisons, row rescaling/permutation, guards, corrupted certificates and mutation.

R104 min-cost-flow assignment structure is derived only at this snapshot. It may replace the expensive full-DP fallback when negative empty choices bind, but no implementation or performance claim is made yet. Interval resource budgets in R102, R96 convex reformulation, R99 full search and earlier unimplemented directions remain theory only. R99 root-bound prototype remains tested but untimed.

Only source, tests, generators and aggregate status are included. No new raw logs, generated models/manifests, per-run results or rational/interval witnesses are uploaded. No universal no-overhead or default-safe deployment claim is made.
