# IM03, JC06 and later JC07 report proposal

This is an isolated, append-only application proposal. Nothing has been applied to the shared report. The author LaTeX leaves are byte-identical to the sealed packets. ROOT must inspect the exact files, apply them, build and read back the actual report, and obtain two fresh whole-actual-report reviews before claiming integration. Any implementation release remains a separate explicit decision. All three packets retain `ready_for_code=false`.

The intake is bound to published report commit `9b332a9fed93a04c11213296581c923cbefb78e5`, PR https://github.com/sergey-gusev94/minlp-bench/pull/1. The published PDF has 1,028 pages and SHA256 `6699a9d44cbc333aa184ebf4031d51420ec325d883062ed56c6c08b4b4e60a68`. Its actual integration gate is `52615f7c0f2b4204ce9185bdd920a1d27992cbc4d9e442833e5c8f68d59df741`; its custody closeout is `6477c1119bc28ebcbad39bf061e74e681bf946df4b6e1430bdbd7e3c15da8c92`. All three were checked directly against the published Git objects. Original leaves retain their older checkpoint wording; the new wrappers explain its date and scope.

## Files to apply

Copy every file under `proposed/` to the same repository-relative path. All are new owned paths, confined to three chapter wrappers and `report/data/im03-jc06-jc07-theory/`. Do not replace an existing new-path destination without inspecting the difference. `application-manifest.json` enumerates the exact new application bytes; its two self-excluded files are explicitly listed for staging as well.

The three wrappers are:

- `report/chapters/concave-resource-projections.tex`: the new full IM03 chapter, with the unchanged IM03 `report-theory.tex` leaf.
- `report/chapters/low-resource-rank-products.tex`: the new full JC06 chapter, with the unchanged JC06 leaf.
- `report/chapters/late-jc07-diagonal-acquisition.tex`: a later diagnostic input belonging to the existing budget-star chapter. It includes only the new diagnostic leaf, leaving the earlier generic budget-star theory in place.

Apply the two exact edits in `insertions.json`. It contains complete needles/appends, preimage SHA256 values and expected postimage SHA256 values. `preimages/` preserves the exact original bytes from the published commit. If another ROOT task changes either preimage, reconcile the insertion explicitly; do not overwrite its work or treat this proposal's postimage hash as current authority.

| Existing file | Required preimage SHA256 | Edit |
| --- | --- | --- |
| `report/main.tex` | `634068e54930549b43cc9abc44f7b5c2a87b57c9c643a5c6fe95da1f8096acd0` | Insert the IM03 and JC06 chapter includes immediately after `pending-book-r2` and before `\appendix`; retain every existing byte around the insertion. |
| `report/chapters/budget-star-support.tex` | `b95e47ecc36d8adfe37ba735b134c1505cbd748bcd45f23ebb92261cc66d0893` | Append the later diagnostic input after the existing group; retain the whole existing chapter and old theory unchanged. |

There is no automatic shared-path application script. Rerunning the supplied preparation, verification or preview scripts cannot apply the proposal to the report or write to a solver, original packet or remote. The preparation script is scoped to this exact owned output directory. The preview script keeps earlier builds and refuses to reuse its final build directory.

## Decisions and accounting for ROOT

`pending-entry-proposals.json` supplies these exact stable pending entries; it is a proposal, not a descriptor mutation:

```json
{"topic_id":"im03-concave-resource-projections","solvers":{"discopt":"deferred","scip":"deferred"}}
{"topic_id":"jc06-low-resource-rank-products","solvers":{"discopt":"deferred","scip":"deferred"}}
```

Retain the existing `jc07-budget-star-support` entry for both solvers. The diagnostic adds no family and no additional pending entry. IM03 and JC06 complete two existing families of the unchanged 45-family inventory. After actual integration, full current packets become 19 and remaining families become 26. These are packet-completion counts, not a ready-for-code count. Main measured totals remain 22 topics, 43 implementations, 13 ON and 30 OFF. No R2 admission, performance decision, matrix row or ledger event is supplied.

ROOT alone updates the tranche, descriptor pin, planning tables and current status/README wording. The exact earlier tranche, checker pin, work-remaining table and planning JSON are retained under `preimages/`. Update the live current statements to 19/26 and add the two pending entries through the existing authority flow, while retaining dated 17/28 history and every older checkpoint. Reconcile other contemporaneous ROOT work rather than replacing its metadata. No checker threshold, historical authority, solver index, default, baseline or tag change is proposed here.

IM03 proves heterogeneous capped minima and guarded safe interval projections for its exact continuous lower-only grammar. The 1,609-entry bounded identity screen fully parsed 19 refused models and qualified no official source. Its incomplete lexical screen and caps do not prove absence. Coordinate/subset hulls can lose every useful hole. Authentic native FBBT/OBBT owners are identified statically; source reach, incremental work and publication costs remain unqualified separately in each solver.

JC06 retains the complete uncapped two-row forest support proof, including disconnected supports, rational stationary-face enumeration, singular/rank-degenerate cases and final-column numerical authority. Of 124 retained resource rows, 120 have no induced objective products; all four nonzero directions contain triangles. No qualifying native query was acquired. This finite failed screen leaves other directions and transformed sources unknown. Both source/cost gates stay deferred.

The later JC07 diagnostic proves row-1 support 6387 over its containing slice, using 32 endpoint patterns and eight distinct vertices, and retains the exact epigraph alternative. The 5967 lifted value belongs to the saved early query. Discopt's inspected observer lacks current LP primals and matching generated cuts; the installed SCIP binding lacks AB5 authentication and the inspected CLI does not expose the requested complete query. No native solve was started. `ACQUISITION_DEFERRED` supports no redundancy, absence, final violation, original optimum/infeasibility or speed conclusion.

Every topic's complete authored mathematics, explanation, speed hypothesis, improvement dispositions, per-solver source/numerical/cost evidence, joint decision and adverse unknowns remain in the unchanged leaf and complete original packet. The wrappers add publication ownership and dated-checkpoint context only. The proposal author has authenticated the earlier six final reviews and has not supplied an independent review of this proposal.

## Complete custody and publication closure

The complete packet manifests cover **all 825 original files / 40,893,556 original bytes**: IM03 168, JC06 275 and the later JC07 diagnostic 382. There are **no omissions**, including compile products, bytecode, historical variants, failed observations, initial review findings, both final whole-packet reviews and build/readback receipts. There are 266 new physical copies and 559 immutable published-reference records, using 319 distinct Git paths at `9b332a9`. Every reconstructed original byte was checked against its SHA256 and size. References may name an identity blob or deterministic archived gzip whose decompressed bytes match the original. A local path is explicitly labeled local intake/custody and never treated as a published Git reference.

The following files are the entrypoints under `report/data/im03-jc06-jc07-theory/`:

- `complete-packet-index.json`: packet totals and all three complete manifest identities.
- `IM03-complete-packet-manifest.json`, `JC06-complete-packet-manifest.json`, `JC07-diagnostic-complete-packet-manifest.json`: an entry for every original file, its uncompressed identity and precise new-copy or immutable published storage.
- `original-authentication.json`: all seven original payload/final/input manifest checks and six exact sealed final whole-packet review receipts. Its unlisted-file lists record original manifest exclusions; the complete manifests cover those excluded files too.
- `current-publication.json`: independently checked prior Git-object bindings.
- `custody/preserved-worktree.json` and custody receipts: the 476 protected local report bytes, with inventory SHA256 `3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4`. They are a custody role; they are not all published Git references and must remain unchanged and unstaged.
- `proposal-support/`: exact proposal instructions, scripts, preimages, verification output, failed/superseded/final preview builds, PDF readbacks and visual inspection receipt.

Large newly copied text uses deterministic gzip where recorded (zero mtime, uncompressed hash and length retained). To reconstruct any original file, read its storage object, decompress only when `encoding` is `gzip`, then require the original entry's SHA256 and size. A `published-git-reference` reads `git show <commit>:<path>`; its repository and published commit are explicit. Do not rerun frozen checkers or captures merely to reconstruct them. The supplied `tools/verify_bundle.py` performs this read-only reconstruction check in memory.

`support-manifest.json` inventories the complete physical staged source/support closure, excluding only itself, `application-manifest.json` and `ready_for_root_inspection.json` to avoid circular hashes. `application-manifest.json` then binds that support manifest and every staged file except itself and the readiness receipt. The readiness receipt binds the application and support manifest hashes. `support-self-exclusions.json` records this order and every excluded path, including the mandatory staging paths. These administrative exclusions do not omit any original packet file.

Stage **every** file listed by the application manifest plus both explicitly self-excluded staging paths. Some retained `.aux`, `.log`, `.out`, `.pyc` and PDF evidence match repository ignore rules: use an explicit path list with `git add -f --pathspec-from-file=... --pathspec-file-nul` when needed. Do not use a broad worktree add; preserve the 476 local protected files. Also stage ROOT's two actual insertion edits, reviewed metadata changes and resulting main PDF through ROOT's own exact list. Verify all new and referenced publication objects after committing; local hashes alone do not prove publication.

## Validation and remaining ROOT gates

The final standalone preview is `preview/build-r3/standalone.pdf`: **16 pages**, SHA256 `5ba3db6d9b11527c565209ef3d789f0919af35d12d001b247277250f041e589c`. Three pdflatex passes report zero undefined references, overfull boxes, duplicate labels or duplicate PDF destinations. All 16 page rasters and full text were read back by the proposal author; the dense proof/equation and final disposition pages were also inspected individually. This is a component preview, not the actual 1,028-page report with insertions.

The first preview failed because the isolated output directory lacked the include auxiliary directory and its title/contents page numbering reused a destination. Its source, command and failed logs remain under `preview/build-r1/`. Build r2 succeeded with 17 pages and no warnings; a one-line final JC06 spill page prompted shortening only its wrapper foreword. Its complete PDF/log/readback/rasters are retained. The final r3 leaves are unchanged, the spill page is gone, and all final warnings remain zero. Earlier scientific failures and original authors' corrections are also retained; no frozen checker, source capture or native solve was rerun.

ROOT must apply and reconcile the proposal, update the allowed metadata/pin, run its actual complete report checker and build, read back the actual PDF with zero new undefined/overfull/duplicate findings, and obtain two fresh independent whole-actual-report integration reviews bound to the same final bytes. Preserve all original and new failures and the prior published history/custody checks. Any publication, later acquisition or code release requires its own actual ROOT record; this proposal author has made no PR, workflow, measurement, remote, code, merge, default, baseline or tag change.
