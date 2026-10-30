from pathlib import Path
import json,hashlib
P=Path.cwd(); ident=json.loads((P/'source-identities.json').read_text())
for name in ['optcdeg2_primal.py','optcdeg2_common.py']:
 src=Path('/home/sgusev/repo/minlp-notes/research-20260929/open-instances')/name
 b=src.read_bytes();dst=Path('inputs/notes/research-20260929/open-instances')/name;(P/dst).parent.mkdir(parents=True,exist_ok=True);(P/dst).write_bytes(b)
 ident['files'].append(dict(source=str(src),retained=str(dst),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),kind='notes source read only, not executed'))
(P/'source-identities.json').write_text(json.dumps(ident,indent=2)+'\n')
scopes={
 'notes/AGENTS.md':'whole instruction read',
 'notes/paper-control-certificates/README.md':'whole',
 'notes/paper-control-certificates/evidence/COVERAGE.md':'whole',
 'notes/paper-control-certificates/sections/02-foundations.tex':'lines 1-290, telescope/domain/windows/affine scope; later quadratic and transfer text not used',
 'notes/research-20260929/theory-calibration/scouting.md':'Sections 2 and 3 entire (346-962), corrections 10-11.1 (1681-1891); other sections not used for theorem transfer',
 'notes/research-20260929/theory-bangbang/report.md':'Sections 5.1-5.8 and 6 (571-753), corrections 9.1-9.3 (845-end; one combined display truncated final unrelated transfer corrections); only source-specific Section 5 and Part A checker sources used mathematically',
 'notes/research-20260929/reviews/bangbang-verification/verification-report.md':'Part A.1-A.5 and summary (1-157); Part B not used',
 'notes/research-20260929/reviews/bangbang-verification/v_model.py':'whole source, never executed',
 'notes/research-20260929/reviews/bangbang-verification/v_states.py':'whole source, never executed',
 'notes/research-20260929/reviews/bangbang-verification/v_qcal_exact.py':'whole source, never executed',
 'notes/research-20260929/reviews/bangbang-verification/v_primal.py':'whole source, never executed',
 'notes/research-20260929/theory-bangbang/optcdeg2_qcal_certify.py':'whole source, never executed',
 'notes/research-20260929/theory-bangbang/optcdeg2_refine_primal.py':'whole source, never executed',
 'notes/research-20260929/theory-bangbang/optcdeg2_explore.py':'whole source, never executed',
 'notes/research-20260929/open-instances/optcdeg2_primal.py':'whole source, never executed; imported native evaluators not relied on',
 'notes/research-20260929/open-instances/optcdeg2_common.py':'whole source, never executed; MINLPLib loader not invoked or relied on',
 'original/optcdeg2.osil':'whole exact-byte hash plus complete independent structural parse and all-variable/row/term/domain audit; human inspection is metadata and explicit equations, not 23 MB line-by-line visual reading',
 'discopt/python/discopt/_relax/presolve_pipeline.py':'lines1-115 root sequencing/API',
 'discopt/python/discopt/solver.py':'11720-11900 named root LP consumers and validity/sentinel rules',
 'discopt/crates/discopt-core/src/nl_parser.rs':'parse_f64 171-190; objective read 995-1038; defined variable handling and linear expression reconstruction 1285-1375; bounded name/index search only elsewhere',
 'discopt/python/discopt/__init__.py':'1-200 import/environment context, not imported',
 'discopt/python/discopt/_relax/term_classifier.py':'bounded immutable optcdeg2/name search only, no semantic absence claim',
 'discopt/docs/dev/data/1978-1982-panels/scan1982_free_sign.txt':'whole short saved scan log, not end-to-end solve',
 'discopt/docs/dev/data/serialize-full-corpus-2026-10-19.jsonl':'only optcdeg2 record via immutable grep; other entries not used',
 'scip/src/scip/reader_osil.c':'readVariables/readObjective/createConstraint 120-565; linear parsing coefficient sites via rg; complete readQuadraticCoefs1250-1405; import/objective epigraph2400-2480',
 'scip/src/scip/type_relax.h':'55-155 complete lifecycle/RELAXEXEC consumer contract',
 'scip/src/scip/nlhdlr_quadratic.c':'1-85 owner/defaults and bounded name search; not whole handler, no semantic absence claim',
 'scip/src/scip/prob.c':'2508-2600 external/internal objective conversion',
 'scip/src/scip/scip_prob.c':'bounded objective offset/scale accessor search; not a runtime map',
 'report/report/data/theory-roadmap/older-audit.md':'OT05 section55-66',
 'report/report/chapters/theory-roadmap.tex':'OT05 paragraph354-358',
 'report/report/data/theory-roadmap/candidates.json':'OT05 register search and context only',
 'report/report/data/next-theory-im02-integration/work-remaining.json':'family inventory/context only; no other-family work'
}
for e in ident['files']:
 f=e['retained'].removeprefix('inputs/')
 if f not in scopes:
  scopes[f]='whole small saved JSON/context read if displayed; NPZ presence/hash/copy only, no decoding; authority files whole read. No proof claim from undiscussed content.'
(P/'read-scopes.json').write_text(json.dumps(scopes,indent=2)+'\n')
gates=dict(family='OT05',source='literal optcdeg2 exact-decimal original audit passed; historical input identity unknown',ready_for_code=False,report_integration_pending=True,implementation_or_speed_approved=False,
 Discopt=dict(disposition='source-and-cost-deferral',source_bridge='actual NL input/expression coefficients and original-to-transformed map unavailable',consumer='solver.py _admissible_probe_bound/_root_relaxation_lower_bound are specific existing LP consumers; new arbitrary certificate admission not established',presolve_owner='python/discopt/_relax/presolve_pipeline.py',acquisition='cheap useful native incumbent and schedule unestablished',baseline='saved root-box scan timeout and serialization record are not authenticated end-to-end current solve traces',publication='deferred, no native bound published'),
 SCIP=dict(disposition='independent-native-and-cost-deferral',source_bridge='OSiL strtod and epigraph route derived; actual runtime parsing/transform/column/objective map unavailable',consumer='SCIP_DECL_RELAXEXEC current-node lowerbound; column-only contract',presolve_owner='SCIP original/transformed problem mapping and quadratic/nonlinear handlers; no new plugin owned',acquisition='cheap useful native incumbent and schedule unestablished',baseline='no authenticated current native end-to-end optcdeg2 solve trace identified',publication='deferred, no native bound published'),
 return_contract=dict(success='certified floor plus exact source/domain/coefficient/map/objective/schedule/precision identity; lower-only absent independently valid native incumbent',failure='unknown/refusal, never infeasible',global_reuse='source-global bound valid on subset feasible sets with same objective; node-only never globally promoted'),
 release='ROOT actual report integration/read/review gate and separate code release required')
(P/'source-and-consumer-gates.json').write_text(json.dumps(gates,indent=2)+'\n')
