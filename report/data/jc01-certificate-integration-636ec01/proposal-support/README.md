# Private JC01 report integration proposal

This proposal contains a separate chapter and the complete exact scientific body, with all original packet, source, review and failed-round bytes preserved. All 101 application files are new; no shared source or current report was changed. The current R2 report freeze remains untouched.

Start with `ROOT-APPLY.md`, `ready.json` and `application-manifest.json`. `verify.py` is a read-only document/custody verifier. It does not import or execute any saved scientific or native program. The local eight-page preview is under `preview/build/standalone.pdf`.

The three proposal controls excluded from the payload manifest are `manifest.json`, `ready.json` and `verification.json`; their relationships are explicit in `ready.json`. Original source-packet controls are preserved byte-for-byte through its transport map, not rewritten. Do not rebuild into this sealed proposal tree.
