# OT04 sealed theory/source packet: ray normalization

Positive ray scaling preserves the exact intersection row after dividing its new coefficient by the scale. The rejection test is representation dependent, but this packet establishes **zero recovered native rows and no solver speed benefit**. Frozen AB5 defaults to disabled intersection cuts, and the saved BASE harness does not enable them. SCIP development and a Discopt port are deferred independently.

The report-ready development is [tex/body.tex](tex/body.tex). Its contained standalone build is [tex/main.pdf](tex/main.pdf), with [PDF text readback](tex/readback.txt). It proves the cone inequality, both-piece/switch covariance, balancing and irreducibility, safe positive-coefficient weakening and export compensation, and the existing Case4 completion baseline. It states the minrep, monoidal, numerical and current-route limits explicitly. It includes depth/convergence conditions, adverse history, total cost, separate solver dispositions and bounded future acquisition/refusal contracts.

New exact checks cover eight complete historical records: the first numerical abort of each of the seven task seeds and the first generated nvs14 control. All 371 retained per-ray entries and applicable pieces are included. Four first-abort rays pass the bounded all-piece dynamism test; three have irreducible ratio failures. These are diagnostic observations, not recovered rays/rows. Missing switches, uncomputed later rays, nonexit, non-norm/interiority refusals, recorded unsafe residuals and missing final-row authority are retained. No final activity was invented for missing LP coordinates.

The exact sources and results are in `checks/`. Run only the newly written `exact_packet.py` and `verify_inputs.py` for mathematical/metadata corroboration; never execute `checks/exact_packet-initial.py` or any source under `evidence/`, which are retained historical/failure artifacts. Replaying the current checker rewrites its own results and elapsed-time receipt, so verify the seal first and use a copy for a fresh replay after sealing.

- `evidence/input-manifest.json`: original paths, hashes, byte sizes and copy paths. `source-read-scopes.json` separates semantic reading from whole-byte preservation.
- `checks/declaration.json`: exact selectors, arithmetic and resource bounds, created before raw parsing by the checker. It was not an independently timestamped prospective experiment declaration; the seven names were adaptive task seeds.
- `checks/raw-observations.json`: complete seven-stream metadata, byte/line costs and counter records.
- `checks/exact-results.json`: every retained ray's 129-exponent diagnostic, four-candidate result, irreducible-ratio witness flags, exact piece brackets, switch tests, recorded-step signs, reciprocal and original-quadratic residuals, spectral residuals and export refusals.
- `checks/summary.json`, `checks/numerical-tally.json`: scoped counts; no native timing or recovered cut count.
- `checks/input-verification.json`: copied-input hashes, AB5 manifest binding and compact companion membership validation. Metadata is not scientific replay.
- `failures.md`: this packet's errors/corrections and read limits; old failed searches/reviews remain in the copied companion archive and historical files.
- `payload-manifest.json`: noncircular review payload inventory, including prior failed rounds. Only final review receipts, their new scratch directories and seal files are excluded to avoid cycles. Two fresh independent whole-final reviews must bind this identical digest. `seal.json` inventories the payload and review evidence after completion and is not included in its own hash list.

`ready_for_code=false`; `report_integration_pending=true`. The packet stops at its seal. ROOT owns actual shared-report integration, build/readback, two new whole-actual-report reviews, publication and any separate implementation/experiment release.
