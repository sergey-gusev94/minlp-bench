from pathlib import Path
import hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'theory/discopt-certified-affine-correction';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'affine-observer-next-intake-20261031/root'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def check(p,rec):assert p.stat().st_size==rec['bytes'] and h(p)==rec['sha256'],str(p)
ready=json.loads((P/'ready.json').read_text())
for key in ['manifest','subject','seal']:check(P/ready[key]['path'],ready[key])
m=json.loads((P/'MANIFEST.json').read_text())
for x in m['files']:check(P/x['path'],x)
physical={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()};assert physical=={x['path'] for x in m['files']}|{'MANIFEST.json','SEAL.json','ready.json'}
sub=json.loads((P/'SUBJECT.json').read_text())
for x in sub['files']:check(P/x['path'],x)
for entry in ready['reviews']:
 for k in ['review','receipt']:check(P/entry[k]['path'],entry[k])
 q=json.loads((P/entry['receipt']['path']).read_text());assert q['verdict']=='PASS' and not q['conditions'] and not q['required_findings'] and q['subject_sha256']==h(P/'SUBJECT.json') and q['ready_for_code'] is False
sources=json.loads((P/'inputs/source-manifest.json').read_text())
for x in sources:
 p=Path(x['path']);check(p,x);data=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',x['commit']+':'+x['source']]);assert data==p.read_bytes()
refs=0
for packet in json.loads((P/'reuse.json').read_text()):
 for x in packet['files']:check(Path(packet['root'])/x['path'],x);refs+=1
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():assert h(R/n)==v and n not in staged,n
x={'status':'ROOT_ACCEPTS_BOUNDED_THEORY_AND_AFFECTED_SOURCE_CONTRACT','physical_files':len(physical),'subject_payloads':len(sub['files']),'immutable_source_files':len(sources),'reused_antecedent_references':refs,'subject_sha256':h(P/'SUBJECT.json'),'manifest_sha256':h(P/'MANIFEST.json'),'ready_sha256':h(P/'ready.json'),'two_independent_theory_reviews':'PASS same final subject; complete review texts read by ROOT','protected_exact_UNSTAGED':len(pro),'production_scope_tradeoff':'Accept conservative exact-or-refuse safety design for separate implementation qualification. Suspending unqualified optimizations may reduce coverage/speed; whole-solve refusal alone is not successful correction qualification or an acceptable automatic baseline transition. Require meaningful ordinary solve and coverage/cost evidence before source readiness.','report_integration_pending':True,'ready_for_code':False,'new_SOURCE_DATA_or_speed_vote':False,'archived_programs_executed':False}
(D/'theory-intake.json').write_text(json.dumps(x,indent=2)+'\n');print(json.dumps(x))
