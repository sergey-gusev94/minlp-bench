# Independent roadmap review, 2026-10-29

Scope: read-only review of `report/chapters/theory-roadmap.tex`, `report/data/theory-roadmap/candidates.json`, source excerpts, supporting audit accounts and selected primary local theory. Read `/home/sgusev/repo/minlp-notes/AGENTS.md`. No repository edits, solver execution, benchmarks, project-wide tests, CI queries or subagents.

## Findings

1. **Medium: imported-source root is omitted in the PDF.** The introduction says relative research paths are rooted at `minlp-notes`, and BT/JC/DC subsections explicitly name their roots. The imported subsection prints `report/chapters/...`, `features/onoff_star/...` and `work/oct25-consolidation/...` without saying that its root is `solver_improvements/consolidated/`. The JSON paths are correct, but the PDF locators are misleading. Add the explicit root before the IM entries.

2. **Medium: make BT02's budget prerequisite explicit.** The 27–54 engineer-week eight-method estimate assumes an exact affordable repair oracle for face-first discovery. BT02's entry acknowledges this dependency, but the sequence/budget does not explicitly exclude building BT06 if that becomes necessary. State that the shortlist estimate assumes an existing qualified cheap oracle, and defer/rebudget BT02 if the forest backend must be built. The aggregate estimates are judgments and already appropriately caveated; no arithmetic error was found.

3. **Medium wording: prospective saving can read as an empirical result.** In the first-four recommendation, “Residual transport tests saved LP work” is ambiguous and may be read as a claim that tests already demonstrated savings. Replace with “Residual transport would test whether LP work can be saved” or equivalent.

4. **Low: explicitly label the on/off-star implementation unreviewed.** `solver_improvements/consolidated/features/onoff_star/README.md` calls its kernel a candidate for independent review and says tests have not run. IM10 says a pure kernel and unrun tests exist but omits the pending review status. Add “unreviewed prototype” to make its maturity unmistakable. The standard weak-duality/attainment mechanism itself does not need to be portrayed as uncertain new mathematics.

## Accounting and scope assessment

The 45-family count is defensible as a clearly marked editorial planning partition, not an intrinsic theorem count or ready backlog. There are exactly 12 BT, 10 JC, 10 DC, eight IM and five residual OT records. Eight have `stage=pilot`. A possible first scoped implementation per solver gives the stated conditional 45/45, while the text correctly says additional variants can require more PRs and failed admission can remove candidates. Shared backends/consumers are distinguished and effort is not mechanically summed. The 20-topic/40-implementation campaign and 13 ON/27 OFF historical recommendations remain separate. No new protocol-qualified speed result or integration authorization is claimed.

The largest deliberate grouping choices are documented: older curve hulls under JC04, five optional conic targets under JC10, many mode/grid refinements under DC03 and flow extensions under DC09. IM03 vs IM04 retain different source/output contracts, as do convex on/off attainment, concave-leaf min-cut and PSD/SFM indicator classes. No blocking duplicate family found in the reviewed material. The inventory is explicitly not exhaustive proof review or a finite upper bound on future algorithms.

## Primary-source spotchecks

- AF1 source agrees with the restricted objective-only quadratic/bilinear producer and one-frozen-round limit. It requires validated feasible LP point and lower certificate; broad all-future guarantees are separately scoped.
- Face-first source agrees with exact repair/empty-slice oracle, at most 2nk oracle calls, failed-heuristic restriction and model-fixed monotonicity.
- JC08 current acceptance receipt resolves stale author-time zero-vote header, accepts the exact maximal-mincut algorithm and explicitly excludes ordinary moment-hull membership, arbitrary added rows, general mixed signs and measured solver benefit.
- On/off-star README confirms exact floor/attainment authority, source omissions/row binding, sufficient proposal only, no native owner, and unrun/unreviewed prototype status.

## Targeted verification actually run

Read-only Python inspection checked all 45 candidate source paths exist; verified 12/10/10/8/5 group counts and eight pilots. A second read-only script verified all 89 full-file SHA256 hashes, exact excerpt line ranges/text against current local source bytes, and inclusion of every candidate source in the excerpt packet: PASS. No mathematical programs or solver tests were executed. These checks establish current captured-byte consistency, not proof validity or runtime benefit.
