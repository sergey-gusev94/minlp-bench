# Bounded Potts fallback opportunity check

Reviewer `/root/numerical_summary`, 2026-10-27. Exactly four requested models were probed. Frozen producer `f8c8cc074c73e9b658a073ad2ddd51303da1d866`, PR4, its retained measurement and ON recommendation are unchanged. No source worktree, solver library, ready record, report checkout, server run, test suite, commit or PR action was changed.

**Result: no concrete small robust change has been demonstrated that unlocks a substantial gain within the existing method’s caps.** All four original callbacks reach the already implemented label-permutation quotient and first refuse on complete separator state/width growth. No first refusal is a capture deadline, parser-work failure, ignored symmetry branch, storage-bookkeeping failure, or a swallowed publication error. Keep the existing fallback and stop this check; do not raise caps or start an ordering/theory search from these observations.

The external `pinned/scip/` snapshots exactly equal the four named Git objects. `instrumented/scip/` adds logging only; `logging-only.diff` preserves every algorithm and cap. The instrumented producer and headers were compiled into a separate executable. Default-plugin registration is standard `SCIPincludeDefaultPlugins`; a separate `LD_DEBUG=bindings` preflight confirms the library resolves `SCIPincludePresolPottselimination` to this executable. The four model probes run without loader debugging, use the real local benchmark NL inputs, one LP/solver thread, the exact enabled option and `limits/nodes=0`. Other plugins retain their normal settings. Every case enters the named original callback once at depth zero in round zero, processes zero B&B nodes, publishes no Potts bound/fixing, exits successfully and frees all block memory. Later status is node limit, not a proof outcome. No local timing/performance claim is drawn from these probes.

| Model | Captured groups / labels / nonzero edges | Exact first refusal | Step / chosen separator | Charged transitions at refusal | Charged cells before new patterns |
| --- | --- | --- | --- | ---: | ---: |
| `graphpart_2g-0066-0066` | 36 / 3 / 72 | `canonical state limit` | 22 / 12 | 92,507 | 10,510 |
| `graphpart_3g-0444-0444` | 64 / 3 / 192 | `canonical state limit` | 32 / 15 | 185,459 | 8,316 |
| `graphpart_3pm-0334-0334` | 36 / 3 / 108 | `canonical state limit` | 12 / 13 | 185,863 | 19,185 |
| `graphpart_clique-40` | 40 / 3 / 780 | `canonical separator width` | 0 / 39 | 29,644 | 1,562 |

All four have label-independent unary costs, so `symmetric` selects `eliminateCanonical` as intended. For the first three, pattern enumeration reaches the allowed 16,384 entries and throws before completing the chosen frontier. The clique case refuses the width-39 frontier before enumeration because the current canonical representation supports width at most 16. The recorded transition totals include ordering work and partial pattern enumeration; they are not counts of complete solved states or time estimates.

For three labels, the complete quotient contains all set partitions of the separator into at most three classes. At width k≥1 the count is `(3^k+3)/6`:

| Chosen width | Complete quotient patterns | Existing state cap | Pattern + cost + traceback charged cells, including recorded prior cells |
| --- | ---: | ---: | ---: |
| 12 | 88,574 | 16,384 | 276,232 |
| 13 | 265,721 | 16,384 | 816,348 |
| 15 | 2,391,485 | 16,384 | 7,182,771 |
| 39 | 675,425,858,836,496,045 | 16,384 | 2,026,277,576,509,489,697 (formal count only; current encoding already refuses) |

The canonical code charges one pattern-cache entry, one cost entry and one retained traceback entry per pattern at this new frontier, against a 262,144-cell contract. Even ignoring every prior cell, width 12 requires 265,722 charged cells, already above that contract. Width 15 additionally has more completed patterns than the entire two-million-unit work allowance; each pattern leaf alone incurs work before any factor transitions. Thus increasing only the 16,384 state cap cannot unlock the 64-group case under the remaining existing contract. The clique has all 780 pairs among 40 groups, so any first eliminated vertex has 39 remaining neighbors; changing its tie-breaking order cannot reduce that first separator.

These are statements about the observed graph, complete representation and current chosen order. No minimum-width theorem is asserted for the three grid orders. A different order or a larger representation/budget could change a future implementation’s behavior; neither an affordable successful alternative nor its full proof has been demonstrated here. Larger caps alone are outside this bounded proposal and are not recommended.

The two smaller solved cases cannot meet the requested material-gain filter on this retained decision run even if their fallback search were eliminated entirely: their baseline CSV times are 0.41 seconds (`2g-0066`) and 2.47 seconds (`3pm-0334`). The 64-group `3g-0444` is material at 14.09→13.94 seconds and 532 nodes in both arms, but its observed width-15 quotient requires multi-million complete states plus other tables/work, so no small budget/bookkeeping correction makes its proof fit the present inexpensive contract. `clique-40` is limited and could in principle supply an extra completion, but its complete-graph width-39 representation is far beyond the existing method. No new special-case mathematics is introduced.

The disjoint read-only source inspection found that `cells` conservatively charges cumulative allocations rather than subtracting erased factor costs, and projection indexes are recomputed during factor evaluation. These are possible implementation-cost topics in other evidence, not demonstrated opportunities in these four cases. None first fails on storage or deadline, and correcting such bookkeeping or a hash/vector constant does not reduce the complete frontier count. The existing quotient already caches patterns by width. Do not turn these general observations into a speculative patch or a new qualification campaign.

The current modest six-case 1.84-second aggregate CSV saving remains valid; this check neither improves nor withdraws it. It supplies a bounded limitation receipt for the report, not a reason to change the frozen head, add a hold, delay the server queue or rerun whole qualifications.

`receipt.json` binds the exact source/header snapshots, instrumented files, logging-only diff, producer/driver objects, executable, retained runtime library, build arguments, separate registration binding, all four NL inputs and complete logs. Main identities:

- `src/scip/presol_pottselimination.cpp`: `3a9e90cae8ef4f07784f1f803ac7e6589045ee82910004dfcaf59b3d13f4f79d`.
- `src/scip/presol_pottselimination.h`: `fc8ae50257023cb3f7bd416e5b4a9bc91ad2708b01c8024a7e7afd445ffa0dbe`.
- `src/scip/pottselimination_internal.hpp`: `f41f04c01d7e1d2112a8992344c8d06971bffabaa7b1a0450be4f3fa0677586d`.
- `src/scip/pottscanonical_internal.hpp`: `1246af428289c48d6485acb4dfc53d791623bd536385de846cfbf320d380843e`.

Object/executable identities:

- `producer.o`: `0c848869f3800f433cfc1bca814f1b758936cb893e45055469589755b483d68d`.
- `probe.o`: `101b28e0af0c67be24a1f3d65a719b3cff77e59d1830c2b0247b764145336573`.
- `probe`: `99d7957d2beef026075e8356a0bab2fd2c558ad4ef1f022d994f32ab5fcd4a08`.

This is the pinned producer and headers plus a preserved log-only derivative against the retained generic runtime, not a complete fresh solver build. No more cases, cap variants, order variants, local timing experiments or source changes are requested. Stop here.
