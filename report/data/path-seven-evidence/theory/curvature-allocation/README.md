# IM04 sealed research packet

Start with development.md and report.tex. The report-ready fragment has a standalone PDF and text readback under evidence/. The substantive improvement is a direct exact count primitive for the square-root subclass, with a guarded radical enclosure and rational witness. Both solvers remain at source/cost deferral; ready_for_code=false.

content-manifest.json fixes the complete authored/source/evidence payload. Two fresh independent whole-packet review receipts live in reviews/ and bind its identical SHA256. seal.json closes the packet after those reviews; it is outside that content hash to avoid circular bindings. No production/shared-report edits, PRs or dispatches occurred.

Reproduce targeted mathematics with `python checks/check_oracle.py` and `python checks/subdivision.py`. Verify sealed content with `python checks/verify_packet.py`. The read-only source observer requires the recorded immutable baseline Python, corpus paths and numerical-library thread limits one; the existing evidence is sufficient for reviewing the packet without rerunning native readers. Do not import the captured historical modules as native features.
