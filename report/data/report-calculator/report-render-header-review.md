# Narrow affected-table TeX header review

PASS. Reviewed current `report/tools/analyze_run.py` SHA256 `212012527145f2e880fb690f6e55134307aa218d9b70adf728033f53555d0168` against immutable commit `0dad40abd5b07dc0d8706b65ec9188f829a4fb65`, whose tool SHA256 is `a8adda75d8965210987d7b2de744bbaae95819ac4fa753569666f7fc992ee72d`. The complete source diff only creates a shared grouped header row, changes `Time` to `Time (s)` in that row, and includes it in both first-page and continuation heads. Row formatting and numerical calculations are unchanged.

All seven existing affected tables listed by `report/data/report-calculator/render-header-change.json` have identical first-page and continuation header blocks from top rule through midrule. Each has the grouped Class, Time (s), Gap, Nodes row exactly twice. The column layout is nine columns: one Instance column and four Base/Cand. pairs. The multicolumn spans total nine, the ordinary header has nine entries, and every data row has nine entries. No header-column mismatch was found.

After removing the first-page and continuation head blocks, each current file is byte-identical to its counterpart in immutable commit 0dad40a. This retains the preamble/caption, footer, all data rows and closing markup in the comparison. All seven `analysis.json` files and all seven `summary.tex` files are also byte-identical to that commit and match the hashes in the render-change receipt. No statistical calculation, solver, test suite or TeX compiler was run. No shared file was edited. This verifies generated TeX structure, not a newly rendered PDF.

| Affected table under `report/features/generated` | Rows | Current SHA256 |
|---|---:|---|
| discopt-diagonal-attainment/affected.tex | 1 | fb091fa6085e231dc4dd6f1ca7ff5a2cf3f2e898a49872afb37fabcd5905b998 |
| discopt-grid-counts/affected.tex | 6 | f88106ae3b9b2be41604b40d5306efa7e363f6252cb4630153b6f48243c4944e |
| discopt-highs-node-lp-v2/affected.tex | 1609 | acec53905027e2c56c5bc2f243f782a586a3ade6f69f751d1d92a95ca95f31e5 |
| discopt-integer-energy/affected.tex | 6 | 790ad26cf92d7cf49b7a3034d98a38ff941c6e30b0061081e3a9adb2d46a27cf |
| discopt-integer-quadratic/affected.tex | 15 | 46ca70c33b627b271341f450a47162ec5d1a6e1917e295673c39e5396c6a6614 |
| scip-boolean-lowreach/affected.tex | 55 | 87b919e1b17b7412bd1af3d941c4d7c452a41b499a52eb889f2ca5e99c9af0e8 |
| scip-grid-counts/affected.tex | 6 | 0509ca69a75654a3a8f0c70701ead3519abbde5d47b562b61a074d83e286e14d |

The earlier numerical-review receipt remains bound to old tool hash `a8adda75d8965210987d7b2de744bbaae95819ac4fa753569666f7fc992ee72d`. This narrow review binds new hash `212012527145f2e880fb690f6e55134307aa218d9b70adf728033f53555d0168` only as the rendering successor. It is not a new statistical recomputation or a relabeled numerical-review execution. An independent second static check confirms that all bytes outside `affected_table` are identical, its row-loop AST and footer/return are unchanged, and every affected table is exactly the old file plus the documented heading edits. Machine-readable before/current hashes and checks for all 21 generated files are saved in `report-render-header-review.json`. All 1,698 declared-instance rows are unchanged.
