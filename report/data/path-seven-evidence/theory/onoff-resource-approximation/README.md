# DC08 packet

Read `development.md` for the self-contained method, source audit, improvements, numerical contract and decision; `report.tex` contains the complete report-ready exposition. `results/report-wrapper.pdf` is an eight-page local build with text readback. `decision.json` separates mathematical acceptance from native-source/cost readiness.

`content-manifest.json` binds the complete review membership, including all captured sources and evidence. The two fresh independent final reviews must bind its identical SHA256. `seal.json` records their identities, exact review hashes and final acceptance. Files under `reviews/` and `seal.json` are sealing records, outside the content they review; this avoids circular hashes.

The bounded official source investigation authenticated 1,609 inputs, screened 47 and completely decoded five (117 variables, 94 rows). It found no admitted whole-model target or diagnosed useful lower-only consumer in those five. The other 42 candidates remain unexamined semantically. Both solver implementations and measurements are NOT STARTED, and `ready_for_code=false`.

Targeted verification: `python checks/verify_packet.py`. This replays the new mathematical/source controls and checks captured and historical acceptance identities. It neither runs a native solver nor repeats historical numerical suites or CI. The capture script is preserved for provenance and is not part of post-seal verification.
