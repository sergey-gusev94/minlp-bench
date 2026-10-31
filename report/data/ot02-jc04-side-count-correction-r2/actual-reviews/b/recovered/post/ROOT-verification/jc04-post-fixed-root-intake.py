"""ROOT sealed-packet metadata and custody verification only."""
from pathlib import Path,PurePosixPath
import hashlib,json
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');P=B/'diagnostics/jc04-post-fixed-native-checkpoint';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'jc04-post-fixed-root-intake';D.mkdir(exist_ok=False)
def j(p):return json.loads(p.read_bytes())
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
assert sha(P/'seal.json')=='f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1'
s=j(P/'seal.json');assert sha(P/'content-manifest.json')==s['manifest_sha256']=='03086dcda97daf2a7451bb89ab3fddcb9819100dde00af60af11fd85bddcbf23'
manifest=j(P/'content-manifest.json');assert len(manifest)==s['payload_members']==20049
records=manifest+s['review_members'];names=[x['path'] for x in records];assert len(set(names))==len(names)
for x in records:
 p=PurePosixPath(x['path']);assert not p.is_absolute() and '..' not in p.parts
 q=P/x['path'];assert q.is_file() and q.stat().st_size==x['bytes'] and sha(q)==x['sha256'],x['path']
actual={p.relative_to(P).as_posix() for p in P.rglob('*') if p.is_file()};controls={'content-manifest.json','closure-after.json','seal.json'};assert actual==set(names)|controls,(actual-(set(names)|controls),(set(names)|controls)-actual)
assert sha(P/'closure-after.json')==s['closure_after_sha256'];closure=j(P/'closure-after.json');assert closure['payload_files_unchanged']==20049 and closure['original_prior_files_unchanged']==16475
reviews=[]
for ref in s['reviews']:
 p=P/ref['path'];assert sha(p)==ref['sha256'];v=j(p);assert v['status']=='PASS' and v['whole_final'] and not v['blocking_findings'] and not v.get('conditions',[]) and v['manifest_sha256']==s['manifest_sha256'] and v['identity']==ref['identity']
 assert not v['ready_for_code'] and v['report_integration_pending'];reviews.append({'role':ref['role'],'identity':v['identity'],'receipt_sha256':ref['sha256'],'verdict':'PASS'})
assert len(reviews)==2 and len({v['identity'] for v in reviews})==2
current=R/'report/data/three-component-integration-b883/ROOT-draft-checkpoint.json';c=j(current);assert sha(current)=='5cf41add67c5fbc29912438e358937d217922c334133157b299dc80c9a195670'
for p,h in c['owned_files_except_this_control'].items():assert (R/p).stat().st_size==h['bytes'] and sha(R/p)==h['sha256'],p
protected=j(B/'preserved-worktree.json')['files'];assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items())
out={'status':'PASS_PACKET_HASH_MEMBERSHIP_AND_REVIEW_BINDINGS','scope':'Metadata/custody only; no saved scientific/native producer, build, solver or mathematical checker executed. Existing two whole-final packet reviews are not actual shared-report votes or native centered speed qualification.','seal_sha256':sha(P/'seal.json'),'manifest_sha256':sha(P/'content-manifest.json'),'payload_files':20049,'review_files':len(s['review_members']),'all_physical_files':len(actual),'logical_bytes_read':sum(x['bytes'] for x in records),'final_reviews':reviews,'fixed_source_R1':'8cb_OFF_NO_OVERRIDE_UNCHANGED','ready_for_code':False,'actual_report_integration_pending':True,'source_family_count_changed':False,'shared_report_and_all511draft_bindings_unchanged':True,'protected476_unchanged':True,'report_leaf':{'path':str(P/'report.tex'),'bytes':(P/'report.tex').stat().st_size,'sha256':sha(P/'report.tex')},'next':'Separate report proposal and independent next-step audit; ROOT actual report gate before any code release.'}
(D/'receipt.json').write_text(json.dumps(out,indent=2)+'\n');(D/'input-identities.json').write_text(json.dumps({x['path']:{'bytes':x['bytes'],'sha256':x['sha256']} for x in records},indent=2)+'\n');print(json.dumps(out,indent=2))
