# DC02 sealed packet

Read development.md for the complete conditional model, derivations, exact bounds, algorithm costs and independent solver gates. report-ready.tex is an integration fragment; standalone.tex compiles it to render/standalone.pdf. model-map.md and checker/models.json contain every original synthetic fixture coefficient. checker/check.py is a new bounded stdlib exact diagnostic; it is not a native solver or a general QP/SFM producer. See checker/results.json and retained failure logs/history.

The final content-manifest.json binds the primary packet and all frozen used originals. Independent non-author reviews reviews/A/final-review.md and reviews/B/final-review.md bind its same SHA256. Reviewer prep/checks and prior candidates are retained; packet-manifest.json indexes all packet files except itself and seal.json. seal.json binds the manifests and the final reviews. Verify hashes rather than inferring readiness from filenames.

ready_for_code=false
report_integration_pending=true
native_speed_established=false

Selected immutable source authenticity passes for Discopt and SCIP separately. A complete original-model consumer, accepted exact certificate path and total native payoff are unestablished for both. Existing propagation, cliques/implications, fixed-label convex/LP solves and small enumeration remain the cheaper candidate baselines. Both production feature comparison holds remain. No PR, merge, solver code change, shared report edit or experiment was performed. ROOT owns later report integration and release decisions.
