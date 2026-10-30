Read `development.md` for the result, contracts, resource bounds, adverse history and next gate. `report-ready.tex` is an output-local include for ROOT. Code readiness is false; no production, consumer, PR or experiment is released.

Evidence: `source-check.json`, `checks.json`, `seven-exact-price-check.json`, `provenance.json`, `published-gate-verification.json`, and complete `raw/` logs. `source.tape`/`source.shadow` pair every exact native source operation with its Fraction result. `dyadic-fixtures*` and `directed*` retain full bounded input and shadow fixtures. `commands.json` binds argv, input/output hashes, process limits and failures. `input-manifest.json` and `antecedent-custody.json` preserve copied and referenced originals.

Run `python verify.py` for read-only custody checks. Do not rerun `prepare.py`: the authorized single original-read was already consumed. `check_source.py` and `fixtures.py` are evidence-generation tools and write outputs, so do not rerun them after sealing. No old scientific program was executed.

`payload-manifest.json` excludes only itself, `ready.json`, Python bytecode and the disjoint `reviews/` tree. Both whole-final review receipts must bind its identical SHA256. `ready.json` separately binds both receipts; review receipts in turn bind their report files.
