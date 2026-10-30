from pathlib import Path
import json,hashlib
ROOT=Path(__file__).parent;FINAL=ROOT/'final-194824b5'
q=json.loads((FINAL/'qualification.json').read_text());rev=q['reviews']
body=f'''This adds optional JC02 quadratic path cuts to the ordinary native spatial root, after its existing convex quadratic OA. It excludes some four-variable moment points using existing square and three path-product columns. The feature defaults OFF and is independent of book-star cuts.

Enable only with `DISCOPT_QUADRATIC_PATH_CUTS=1`. OFF reads the switch without importing the feature, scanning carriers or constructing paths. No other setting changes.

Base: `{q['base']}` (`main`). Candidate: `{q['head']}` (`feat/quadratic-path-cuts`). Released theory: report commit `35233f68b69e303a26577f5b8527fabdb91b3cc6`, component SHA256 `71a7704d404c4259f1ef9cf5bd25b5d19b1d125ab4cab8063179f34642675770`, root-gate SHA256 `a4d4cc06bfa81c0b9fc630f13abdfde266da2bd436e6b49ed193825601924915` (PASS).

The implementation uses the proved nonnegative fan with independent literal reflections and exact uniform-scale pricing over U in [0,8]. Endpoints and a feasible positive-curvature vertex cover arbitrary finite stored LP queries, including nonpositive and degenerate cases; no compact PSD/RLT or triple-law promise is assumed. It admits bare original square carriers and unit, zero-offset original BLF products. Finite spec-root bounds define the row scope, and rows stay in this tree and its descendants. Fixed/unbounded/aliased/unsupported sources refuse.

Physical affine expansion and coalescing are exact before conversion. A directed graph-range reserve rounds the RHS outward; the final physical square recession coefficients preserve validity for the whole upward square epigraph. Product slack is not licensed. A row must remain strictly violated after export. Caps are32 originals,1024 columns/descriptors,128 paths,16 reflections per visited path,32 retained export proposals,8 rows,4096-bit results and a soft one-second callback budget. The last visited path may temporarily bring proposals to47; only32 are retained for export. Early nonbinary-role pruning avoids enumerating out-of-scope binary paths, including binary components in mixed graphs. A cold root re-solve accepts decided results only, retains existing safe bounds/tightenings and discards undecided new consequences while counting their work.

Local validation on this exact source:

- Matching release build and baseline source/binary/config receipts;47 targeted tests passed,2 deselected. Command: `PYTHONPATH=python /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python -B -m pytest python/tests/test_path_cuts.py python/tests/test_spatial_native_kernel.py python/tests/test_1236_native_kernel_root_metrics.py python/tests/test_native_kernel_vector_vars.py -q`.
- Exact-option ordinary `Model.solve` activation on pinned official `nvs13` and `nvs18`:8 accepted rows each after30 ordinary OA rounds; original returned points/objectives verified and root bounds below known feasible references. Root bounds were unchanged on these degenerate faces. This establishes accepted native separation, not a speed gain.
- Two baseline and two candidate-OFF observations each for `nvs13`, `nvs03`, `nvs04`, `gear`: identical status/objective/bound/nodes, no feature import. Deterministic mode, one thread, `DISCOPT_MILP_CONCURRENT_CROSS=0`, max_nodes=1,600-second nonbinding outer limit. Default internal deterministic caps and fallback/total node counts are retained in receipts.
- All1609 local input hashes match the pinned archive. Prospective affected cohort conservatively includes all1609 official names, with list SHA256 `{q['cohort']['affected_list']['sha256']}`. A bounded syntactic scan found45 leads,924 size refusals and no errors; these do not define activation or exclude unscanned sources.

Two fresh independent whole production/test, mathematical and improvement reviews passed at this exact head. ReviewerA `{rev[0]['reviewer']}` ({rev[0]['model']}), receipt SHA256 `{rev[0]['sha256']}`; reviewerB `{rev[1]['reviewer']}` ({rev[1]['model']}), receipt SHA256 `{rev[1]['sha256']}`. Both bind all six current changed-file hashes. Earlier reviews identified the binary source discovery costs; their findings and fixes are retained, and current whole reviews supersede them.

Complete source contracts/proof/limits are in `docs/dev/quadratic-path-cuts.md`. Independent-scale31-support, compact four/one-system and full global PLQ pricing are deferred on concrete promise and cost grounds: scalar rows already activate; arbitrary native epigraph queries lack the compact/triple promises, and exact global contacts need additional infrastructure. Discovery remains bounded and incomplete. Binary-tree redundancy requires exact binary diagonals and pair marginals; deliberate binary-role refusal does not prove absence of useful rows on arbitrary binary-square LP queries.

Release packet: `{FINAL}`; qualification SHA256 `{hashlib.sha256((FINAL/'qualification.json').read_bytes()).hexdigest()}`. It contains the complete implementation report draft, affected names/census, source/theory/gate hashes, full reviews, build/tests, actual native queries/rows, point/reference checks, repeated OFF controls and local work receipts. No whole-solver speed claim is made.

No merge, default/tag change, workflow dispatch or watch is requested or performed. Root owns server dispatch and report integration. Keep this candidate head frozen while queued or running.
'''
(FINAL/'pr-body.txt').write_text(body)
print('Prepared',FINAL/'pr-body.txt')
