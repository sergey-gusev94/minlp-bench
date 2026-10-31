# JC08 sealed theory/source handoff

Owner: this directory only. All solver objects are immutable snapshots. No implementation or measurement is authorized. See development.md for the complete mathematics, source evidence and decision; standalone.pdf is the built/read-back report version. `packet.tex` is the report-ready fragment (requires standard amsmath/amssymb/hyperref/url support).

Targeted reproduction before review: `python -B build.py` builds the exact fixtures, literal-source checks, LaTeX and PDF read-back. After final reviews, do not rebuild the PDF in place: PDF metadata can change. Read-only final verification: `python -B verify_seal.py`.

`content-manifest.json` hashes every final payload except itself, reviews, `sealed-manifest.json` and `readiness-receipt.json`. Reviewers bind that same digest. The enclosing seal hashes content and reviewer receipts without recursive hashes. A PASS is required from both fresh whole-final reviewers; old notes reviews are historical evidence only. No receipt promotes ready_for_code.

The next diagnostic and its caps are proposals requiring ROOT's actual-report gate and a separate source/cost release. This packet does not change report/index/solver/PR/workflow/default/tag/baseline state.
