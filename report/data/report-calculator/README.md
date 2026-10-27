# Independent calculation and report reviews

`report-calculator-review.md` identifies the final calculator hash and independent arithmetic/metadata probes. `final-checks.json` and `energy-subset-noise.json` preserve the checks. The report uses rounded `instances.csv` times; small differences from unrounded server summary SGMs are expected.

`report-data-review*.md` and their JSON preserve independent direct-CSV checks of all four completed Discopt runs. Reproduction scripts are in `../baseline-audit/`. They do not import the report calculator. Raw CSV and workflow metadata remain in each feature's run directory.

`report-math-*.md` review the report derivations separately from solver-code reviews. Each receipt states its exact scope, file hashes where recorded, independent checks and any wording findings. A prior-version receipt does not approve later mathematical changes. These reviews do not choose final defaults or establish feature interactions.
