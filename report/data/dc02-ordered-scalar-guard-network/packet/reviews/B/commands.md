# Commands actually run by reviewer B

- `sha256sum .../parallel-theory-next-20261031/DC02-TASK.md` and complete task read: match.
- New inline stdlib source payload hash checker across all ten selected files: pass; source-authentication.json.
- Complete reads of Discopt propagate.py and quadratic_form.py; targeted named contexts in larger files retained in source-contexts.txt.
- Initial exploratory displayed source screen/context output was truncated by the tool at approximately 10k/15k tokens. These outputs supplied bounded leads only. Exact context originals are retained in source-contexts.txt and complete source files; missing semantic parts were reread in smaller named contexts. No negative global inference follows.
- `python reviews/B/check_contracts.py`: pass; 6 systems, 150 tuples, 98 compatible, 3000 threshold tests, 81 submodular checks. This is a newly authored stdlib exact checker, not archive code.
- Independent inline Git authentication: `git -C <repo> show <fixed-commit>:<source-path>` for each of ten files, compare every byte to frozen payload and recompute Git blob SHA1 and SHA256: pass; independent-source-authentication.json.

No native program, archived checker, solver import, build, server, benchmark, CI/experiment query, or mutable solver source read occurred. No source failures were encountered. Inspection and finite checks do not establish a universal absence result or native speed.

Second-stage review commands:
- Complete new development.md, model-map.md, report-ready.tex, checker/check.py, make_models.py, models.json/result reads; original captured fixture declarations at lines 179–203 compared directly.
- `python reviews/B/check_scc.py`: PASS, all 64 directed 3-bit graphs and 27 forced masks each.
- `python reviews/B/replay-primary.py > reviews/B/replay-primary.stdout`: PASS; only root/output destination changed from primary program; compared complete JSON excluding harness's changed own-file digest and found exact equality.
- New runpy-only KKT malformed-dimension reproduction: accepted invalid x=() on min(-x), x in [0,1]; evidence kkt-dimension-finding.json; no primary writes. This executes only the NEW checker definitions, never archived programs.
- Targeted frozen GLS 6.4.9 and 6.5.15 and Kozlov exact rational output/height passages inspected. An initial broad text screen was truncated and used only for navigation; exact named GLS passages reread directly.

Affected repair recheck:
- Read repaired kkt() and exact malformed-dimension regression. Independent runpy invocation on NEW checker definitions confirms empty and oversized primal dimensions are refused and valid exact boundary KKT still accepted. dimension-recheck.json binds repaired checker.
- `python reviews/B/replay-final.py > reviews/B/replay-final.stdout`: full final NEW checker replay, changing only root/output paths. Compared all results excluding harness own-file digest: exact match, including malformed_KKT_dimension_refused=1. Previous replay and failure evidence remain retained.
- Read revised dominance paragraph: explicitly states original-index reconstruction in bounded diagnostic and no deleted-label substitution-map export. This resolves the earlier wording discrepancy without changing theory.

Final binding/readback:
- Verified content-manifest.json SHA256 `4eb026fbc607781278438204bc79475fadf32a7d5fc4ee2adc1f9f6785263bdc` and every byte count/hash across all 141 entries. final-binding-verification.json records key hashes.
- Read complete final render/full-readback.txt and final HANDOFF.md. Inspected render/page-1.png through page-7.png with local view_image; no clipping or overlap observed. No browser, server, or screenshot creation was used by reviewer.
- Wrote final-review.md and final-review.json binding that content manifest. All writes remained within reviews/B.
