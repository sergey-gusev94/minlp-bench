# BT01 packet

Start with [development.md](development.md), the self-contained theory/source account. [main.pdf](main.pdf) is the standalone built report; [theory.tex](theory.tex) is the report component. The complete local registry replacement is `entry-replacement.json`; TeX proposals are `roadmap-replacement.tex` and `development-status-proposal.tex`. Applying them is ROOT's action, not authorized here.

Reproduce the targeted checks from this directory:

```sh
python -B check_packet.py
python -B check_evidence.py
python -B integrity.py
python -B check_seal_guards.py
```

The math checker uses exact rational reference LP optimization and synthetic boundary fixtures. The evidence checker only reads preserved inputs and old native outcomes. Neither imports or executes a solver. To rebuild a separate PDF copy, copy `main.tex` and `theory.tex` into a scratch subdirectory and run pdflatex twice, then pdftotext; do not overwrite the reviewed PDF after its manifest is frozen.

`input-inventory.json` authenticates 341 full snapshots, including untracked notes bytes, immutable solver/report Git objects and the complete older native-callback campaign. `source-map.md` states each authority and its limits. The preserved campaign's sidecar does not prove a complete current AB5 LP map or BT01 native speed.

The final candidate is frozen in `content-manifest.json`. Each whole-final reviewer authenticates that same manifest and writes its own independent receipt under `reviews/A/` or `reviews/B/`. No failed review is overwritten or excluded. A rejection leaves the packet unsealed; renewed review requires a fresh delegate and must respect the two-reviewer cap. `sealed-manifest.json` binds the final content manifest, review receipts and launch identities. `ready.json` then points to that seal and states theory_ready separately from ready_for_code=false. ROOT's actual-report gate and a separate source/cost release remain required.

R1 had A FAIL/B PASS. Corrected R2 is frozen but unsealed. See `review-resolution.md`. Additional fresh whole-final reviews require a new explicit release because the two-reviewer allowance is exhausted. If released, new receipts go under `reviews/final/A` and `reviews/final/B`; preserve the original reviews/A and reviews/B.
