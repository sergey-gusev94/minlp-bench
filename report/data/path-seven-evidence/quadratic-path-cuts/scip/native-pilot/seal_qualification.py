from pathlib import Path
import subprocess,json,hashlib,datetime
P=Path(__file__).resolve().parent;S=Path('/home/sgusev/repo/scip-dev');R=P.parents[2];sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=S,text=True).strip();base='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert head=='9db9517c01fca08d866fc548565f6a3dfd37fe5e';assert not subprocess.check_output(['git','status','--porcelain'],cwd=S,text=True)
changed=subprocess.check_output(['git','diff','--name-only',base,head],cwd=S,text=True).splitlines();sources={name:sha(S/name) for name in changed}
for mode in ['release','debug']:
 r=json.loads((P/mode/'receipt.json').read_text());assert r['head']==head and r['binary_sha256']==sha(P/mode/'scip')
 for name,h in r['source'].items():assert sha(name)==h
assert json.loads((P/'off-check.json').read_text())['PASS'];assert json.loads((P/'native-certificate.json').read_text())['PASS'];assert 'Passing: 7 | Failing: 0 | Crashing: 0' in (P/'tests.log').read_text()
qualification={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'solver':'scip','feature':'quadratic-path-cuts','base':base,'head':head,'branch':'feat/quadratic-path-cuts','base_ref':'baseline/corrected-20261028','cand_opts':'separating/pathcuts/enabled=TRUE','default':False,'local_validation':'PASS','ready_for_PR':'PENDING_TWO_FINAL_WHOLE_REVIEWS','accepted_native_principal':['nvs17','nvs19','nvs24'],'additional_accepted':'nvs13','official_callback_not_reached':['arki0005','nvs05'],'official_limited':'elec25 external30s timeout; no complete result inferred','focused_tests':7,'existing_minor_tests':4,'OFF_solves':24,'debug_descendant_checks':'nvs17/nvs24 nodes5 pass; one earlier postsolve statistics clock assertion is preserved, attribution unresolved','baseline_binary_sha256':sha('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/release/bin/scip'),'candidate_release_sha256':sha(P/'release/scip'),'candidate_debug_sha256':sha(P/'debug/scip'),'theory_sha256':sha(R/'theory/jc02/report-theory.tex'),'root_gate':'PASS','prior_deferral_immutable':True,'speed_claim':False,'dispatch_performed':False,'merge_default_tag_main_or_report_change':False,'source_hashes':sources}
(P/'qualification.json').write_text(json.dumps(qualification,indent=2)+'\n')
# Corpus/hash identity checked for every official name, independent of outcomes.
old=json.loads((P.parent/'release-35233f68/census.json').read_text());n=0
for r in old['instances']:
 assert sha('/home/sgusev/minlp-bench-data/minlplib/nl/'+r['name']+'.nl')==r['nl_sha256'];n+=1
(P/'corpus-verification.json').write_text(json.dumps({'verified_count':n,'pinned_census_sha256':sha(P.parent/'release-35233f68/census.json'),'full_list_sha256':sha('/home/sgusev/repo/minlp-bench/sets/full.txt'),'prospective_sha256':sha(P/'prospective.txt')},indent=2)+'\n')
external=[R/'handoffs/jc02-scip-native-pilot.md',R/'jc02-scip-native-pilot-release.json',R/'jc02-implementation-release.json',R/'root-authorization.json',R/'protocol-preflight.md',R/'theory/jc02/report-theory.tex',R/'theory/jc02/packet.json',P.parent/'release-35233f68/evidence-manifest.json',P.parent/'release-35233f68/ready.json',Path('/home/sgusev/worktrees/minlp-campaign-report/PROTOCOL.md'),Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/theory-development/jc02-integration.json')]
files={}
for f in sorted(P.rglob('*')):
 if not f.is_file():continue
 rel=str(f.relative_to(P))
 if any(x.startswith('review-') or x=='__pycache__' for x in f.relative_to(P).parts):continue
 if rel in ['qualification-manifest.json','ready.json','ready.sha256','release-manifest.json','publication.json']:continue
 files[rel]={'sha256':sha(f),'bytes':f.stat().st_size}
manifest={'scope':'Entire final production/test/build source and current local qualification, scripts, historical retained adverse evidence; excludes independent review outputs and later publication/release wrapper','head':head,'base':base,'source_files':sources,'files':files,'external':{str(f):sha(f) for f in external}}
(P/'qualification-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n');print('qualification manifest',len(files),'files',sha(P/'qualification-manifest.json'))
