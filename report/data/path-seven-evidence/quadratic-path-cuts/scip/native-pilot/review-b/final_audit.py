from pathlib import Path
import json,hashlib,subprocess,re
P=Path(__file__).resolve().parent.parent;D=P/'review-b';S=Path('/home/sgusev/repo/scip-dev');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest();m=json.loads((P/'qualification-manifest.json').read_text());assert sha(P/'qualification-manifest.json')=='f32c3fd76ad3ee115c102e398161da979f2daf811abf1d6808f999e44318bc67';assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=S,text=True).strip()==m['head'];assert not subprocess.check_output(['git','status','--porcelain'],cwd=S,text=True)
for n,h in m['source_files'].items():assert sha(S/n)==h,n
for n,r in m['files'].items():assert sha(P/n)==r['sha256'],n
for n,h in m['external'].items():assert sha(n)==h,n
objects={}
for mode in ['release','debug']:
 r=json.loads((P/mode/'receipt.json').read_text());assert r['head']==m['head'];assert sha(P/mode/'scip')==r['binary_sha256']
 # The build script deliberately accumulates receipts across modes: debug binds both maps.
 assert len(r['reused_objects'])==({'release':433,'debug':866}[mode])
 for n,h in r['reused_objects'].items():assert sha(n)==h,n;objects[n]=h
 for n,h in r['source'].items():assert sha(n)==h,n
 assert sha(P/mode/'version/scip/githash.c')==r['generated_version_sha256']
 # Inspect the actual per-mode effective link, not merely the cumulative object map.
 link=r['commands'][-1];linked=[x for x in link if x.endswith('.o')];assert len(linked)==436
 reused=[x for x in linked if x in r['reused_objects']];assert len(reused)==433
 assert all(('/'+mode+'/src/') in x for x in reused)
 for n in ['nvs17','nvs19','nvs24']:
  if mode=='release':assert 'GitHash: 9db9517c01' in (P/(n+'-on.log')).read_text()
# Freshly parse repeated final OFF logs, independently from author's signature function.
rows=[];q=json.loads((P/'off-check.json').read_text())
for r in q['results']:
 p=P/r['log'];assert sha(p)==r['log_sha256'];t=p.read_text();lp={}
 for n in ['primal LP','dual LP','lex dual LP','barrier LP','diving/probing LP','strong branching']:
  ss=re.findall(r'^  '+re.escape(n)+r'\s*:(.*)$',t,re.M)
  if ss:lp[n]=ss[-1].split()[1:3]
 sig={'status':re.findall(r'^SCIP Status\s*:(.*)$',t,re.M)[-1].strip(),'primal':re.findall(r'^  Primal Bound\s*:\s*(\S+)',t,re.M)[-1],'dual':re.findall(r'^  Dual Bound\s*:\s*(\S+)',t,re.M)[-1],'nodes':re.findall(r'^Solving Nodes\s*:(.*)$',t,re.M)[-1].strip(),'LP':lp};assert 'time limit' not in sig['status'];assert 'pathcuts: certified' not in t
 rows.append({'name':r['name'],'arm':r['arm'],'repeat':r['repeat'],'signature':sig})
for n in {r['name'] for r in rows}:
 ss=[r['signature'] for r in rows if r['name']==n];assert len(ss)==6 and all(s==ss[0] for s in ss)
(D/'off-parser.results.json').write_text(json.dumps({'PASS':True,'solves':len(rows),'rows':rows},indent=2)+'\n')
# Rerun the unchanged minor suite using the existing already-built binary only.
r=subprocess.run([str(P/'debug/test-minor'),'--verbose','--jobs=1'],text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(D/'minor-rerun.log').write_text(r.stdout);assert r.returncode==0
(D/'final-hash-audit.json').write_text(json.dumps({'PASS':True,'head':m['head'],'source_files':len(m['source_files']),'payload_files':len(m['files']),'external_bindings':len(m['external']),'unique_reused_objects_rehashed':len(objects),'final_manifest_sha256':sha(P/'qualification-manifest.json'),'final_candidate_release':sha(P/'release/scip'),'final_candidate_debug':sha(P/'debug/scip'),'minor_exit':r.returncode,'checker_sha256':sha(__file__)},indent=2)+'\n');print('PASS final manifest/source/objects/version/OFF/minor audit')
