This correction qualifies the released regular/buffer error contract, its ignored-result migrations and selected active direct capacity owners, together with the ordinary LP coefficient/caller/event owners. It does not certify global allocation-failure recovery.

Exact current-source broader boundaries found while classifying callers:

* src/lpi/lpi_qso.c ensureTab/column/row scratch helpers publish tbsz/colspace/rowspace before checked resizes. This LPI is not selected (the authenticated build uses lpi_spx.cpp).
* src/lpiexact/lpiexact_qsoex.c ensureColMem publishes colspace before its two checked resizes. This backend is not selected (lpiexact_none is built; exact solving is disabled in this configuration).
* src/scip/debug.c solution-name/value reserve groups publish capacities before checked resizes; these paths require WITH_DEBUG_SOLUTION, absent from the current configuration.
* src/scip/reopt.c ensureRunSize mixes several destructive block reallocations before a checked regular objs resize. Its block-owner failure transaction is a distinct reoptimization owner, not the released LP row/column coefficient owner. reoptimization/enable defaults FALSE. No global fix, alternate configuration qualification or allocation-refusal causal attribution is supplied for it.

The exact source archive, current regular-context inventory and build configuration bind these facts. These gates describe source exposure and current qualification scope; they are not a performance exemption or permission to run new feature comparisons. ROOT retains acceptance of the complete relevant correction set and any further separately necessary scope. No finite audit establishes global solver allocation safety.
