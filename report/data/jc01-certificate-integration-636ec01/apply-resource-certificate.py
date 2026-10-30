from pathlib import Path
import json,hashlib,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'report-jc01-integration-636ec01';N=R/'report/data/jc01-certificate-integration-636ec01';P=B/'report-jc01-resource-certificate-proposal'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
assert sha(P/'manifest.json')=='ef35c4d19616306da65caf57b5af0fec994e65de7e626e2478c5a5d825f7073e';app=json.loads((P/'application-manifest.json').read_text());paths=set(json.loads((D/'publication-paths.json').read_text()))
for e in app['files']:
 dst=R/e['path'];assert sha(P/e['source'])==e['sha256']
 if e['action']=='ADD':assert not dst.exists()
 else:assert e['action']=='APPEND' and sha(dst)==e['preimage']['sha256'] and (P/e['source']).read_bytes()==dst.read_bytes()+(P/e['append']['path']).read_bytes()
for e in app['files']:
 dst=R/e['path'];dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes((P/e['source']).read_bytes());paths.add(e['path'])
p=R/'report/chapters/development-status.tex';s=p.read_text();a='''The full source-certificate follow-up remains a separate research diagnostic
until its own reviews and this report's final gate are complete.''';b='''The later source diagnostic and both independent whole-final reviews now
certify a complete source optimum using an untrusted price proposal455,
exact dual checks and a complete attaining original point. Sweep and dynamic
programming are independent controls. Literal and conditional binary64 source
models remain separate; no native reader, primal, objective-unit, stopping or
cost qualification follows. A bounded Discopt source-certificate pilot is the
current hypothesis after this report's final gate and a separate release.''';assert a in s;s=s.replace(a,b).replace('proposal455','proposal 455');p.write_text(s)
p=N/'work-remaining.json';j=json.loads(p.read_text());f=next(x for x in j['families'] if x['family']=='JC01');f['report_followups']=[{'path':'report/chapters/evidence/jc01-exact-resource-certificate.tex','sha256':sha(R/'report/chapters/evidence/jc01-exact-resource-certificate.tex')}];j['JC01_resource_followup']='Completed reviewed mathematical source certificate; price455is only an untrusted policy. Both native source/consumer/cost and speed remain unqualified; no new family, first port or measurement.';dump(p,j)
copies=[]
for f in P.rglob('*'):
 if not f.is_file() or f.is_relative_to(P/'proposed'):continue
 dst=N/'resource-proposal-support'/f.relative_to(P);dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,dst);paths.add(str(dst.relative_to(R)));copies.append({'path':str(dst.relative_to(R)),'sha256':sha(dst)})
script=N/'apply-resource-certificate.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)));p=N/'ROOT-resource-application.json';dump(p,{'status':'APPLIED_PENDING_WHOLE_ACTUAL_GATE','proposal_manifest_sha256':sha(P/'manifest.json'),'application_files':len(app['files']),'source_outer_seal_sha256':sha(R/'report/data/jc01-exact-resource-certificate/packet/SEAL.json'),'exact_author_leaf_sha256':sha(R/'report/chapters/evidence/jc01-exact-resource-certificate.tex'),'existing_family_JC01_not_new_family':True,'source_optimality_not_native_qualification':True,'ready_for_code':False,'support':copies});paths.add(str(p.relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert not paths&set(protected) and all(sha(R/p)==v for p,v in protected.items());dump(D/'publication-paths.json',sorted(paths));print(json.dumps({'status':'RESOURCE_CERTIFICATE_APPLIED','owned':len(paths),'source_body_unchanged':True,'family_count':26,'native_code_released':False}))
