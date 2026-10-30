# IM02 compact threshold theory/source-cost packet

Read `development.md` and `source-cost.md` together. `report.tex` contains both complete expositions; `standalone.tex` is an unbuilt local wrapper. ROOT must integrate, build, read back and independently review the actual report before any separate code release.

The exact ordered-distance epigraph is already owned by prior IM02/notes. This packet independently authenticates one original and derives the actual default Discopt equality-RLT baseline. The native replacement and cost gates are deferred independently for Discopt and SCIP. There is no new measurement, ON recommendation or code readiness. Original scalarfloor DATA and ROOT's OFF/no-override judgment are preserved.

`content-manifest.json` binds every payload except `reviews/**`, itself and `seal.json`. Each whole-final reviewer must bind its exact SHA256 and verify every listed payload. `seal.json` binds the final content manifest and two fresh independent whole-final reviews. Failed development attempts remain payloads; failed/superseded review rounds, if any, remain under reviews. No circular self-hash is used.

Replay only authored standard-library checks, redirecting stdout to a private review directory:

    python -B programs/check.py > reviews/YOUR_ROLE/check.json
    python -B -O programs/check.py > reviews/YOUR_ROLE/check-optimized.json
    python -B programs/evidence.py > reviews/YOUR_ROLE/evidence.json

No captured owner/scientific program is imported or executed. Do not rerun `capture.py` or `render_tex.py` in a frozen packet, because they write payloads. No native solver, build, benchmark or report build is needed or authorized here. Exact source paths/hashes and immutable Git refs are in `source-manifest.json`. The evidence checker reads the old sealed packet and origins only to verify their continued identity; it does not change them.
