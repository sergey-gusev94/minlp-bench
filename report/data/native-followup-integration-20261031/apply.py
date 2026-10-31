from pathlib import Path
import hashlib,json,shutil,subprocess,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'report-discopt-native-followups-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'native-followup-integration-20261031';N=R/'report/data/native-followup-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
seal=json.loads((P/'SEAL.json').read_text());assert h(P/'APPLICATION-MANIFEST.json')==seal['application_manifest']['sha256'];assert h(P/'PROPOSAL-MANIFEST.json')==seal['proposal_manifest']['sha256']
m=json.loads((P/'PROPOSAL-MANIFEST.json').read_text())
for n,v in m['files'].items():assert h(P/n)==v['sha256'] and (P/n).stat().st_size==v['bytes'],n
a=json.loads((P/'APPLICATION-MANIFEST.json').read_text());existing=a['existing_file_changes'];new=a['new_files'];assert len(existing)==6 and len(new)==220
for x in existing:
 p=R/x['path'];assert h(p)==x['preimage']['sha256'] and p.read_bytes()==(P/x['preimage_path']).read_bytes(),x['path']
 q=P/x['postimage_path'];assert h(q)==x['postimage']['sha256'] and q.stat().st_size==x['postimage']['bytes']
 if x['action']=='append':assert q.read_bytes()==p.read_bytes()+(P/x['append_path']).read_bytes()
 else:
  t=p.read_text()
  for change in x['guarded_exact_replacements']:assert t.count(change['before'])==1;t=t.replace(change['before'],change['after'])
  assert t.encode()==q.read_bytes()
for x in new:assert not (R/x['path']).exists() and h(P/x['postimage_path'])==x['postimage']['sha256'] and (P/x['postimage_path']).stat().st_size==x['postimage']['bytes'],x['path']
g=json.loads((P/'unchanged-authority-guards.json').read_text())['files']
for n,v in g.items():assert h(R/n)==v['sha256'] and (R/n).stat().st_size==v['bytes'],n
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged,n
for x in existing:
 q=D/'preimages'/x['path'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/x['path'],q)
for x in existing+new:
 q=R/x['path'];q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(P/x['postimage_path'],q);assert h(q)==x['postimage']['sha256']
bridges=[]
def bridge(name,old,new,meaning):
 p=R/name;before=p.read_bytes();assert before.count(old)==1
 save=D/'before-display-bridges'/name;save.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,save)
 p.write_bytes(before.replace(old,new));bridges.append({'path':name,'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':h(p),'scope':meaning})
label=b'\\label{sec:discopt-cheap-quadratic-native-20261031}\n'
bridge('report/chapters/native-cheap-quadratic.tex',label,b'','Remove label after grouped input: that placement refers to the restored prior section.')
heading=b'\\section{Cheap quadratic cuts: native consumer qualification deferred}\n'
bridge('report/chapters/evidence/discopt-cheap-quadratic-native-20261031.tex',heading,heading+label,'Insert label directly after its actual section heading; no scientific text/numbers changed. Exact sealed source remains under packet/report-ready.tex.')
bridge('report/chapters/jc01-cardinality-anchors.tex',b'Its inherited four-operation limit category covers numerical/constructor\noperations, with 284 structural getter/property accesses disclosed separately.',b'The recorded count is four numerical/constructor operations, with\n284 structural getter/property accesses disclosed separately.','Correct count-versus-limit wording: recorded4 numerical operations; cap16 has separately disclosed structural-access caveat.')
bridge('report/chapters/evidence/root-native-followup-context-20261031.tex',b'No baseline, tag, head, runtime default or merge is changed',b'No solver baseline, tag, source head, runtime default or merge is changed','Clarify solver source heads; report publication will change its own HEAD.')
for n,v in g.items():assert h(R/n)==v['sha256']
for n,v in pro.items():assert h(R/n)==v
receipt={'schema':1,'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'APPLIED_PENDING_ACTUAL_AFFECTED_REVIEW','proposal_seal_sha256':h(P/'SEAL.json'),'application_manifest_sha256':h(P/'APPLICATION-MANIFEST.json'),'initial_exact_postimages':226,'unchanged_authorities':len(g),'protected_exact_UNSTAGED':476,'declared_display_context_bridges':bridges,'final_postimages':[{'path':x['path'],'bytes':(R/x['path']).stat().st_size,'sha256':h(R/x['path'])} for x in existing+new],'actual_report_integration_reviewed':False,'new_SOURCE_DATA_admission_or_speed_vote':False,'whole_report_reviews_required':False}
dump(D/'application.json',receipt);dump(N/'application.json',receipt);shutil.copy2(Path(__file__),N/'apply.py');print(json.dumps({'applied':226,'bridges':len(bridges),'unchanged_authorities':len(g),'application_sha256':h(D/'application.json')}))
