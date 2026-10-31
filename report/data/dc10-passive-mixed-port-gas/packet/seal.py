"""New stdlib content freeze and final seal; excludes only explicit integrity wrappers."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
terminal={'content-manifest.json','review-target.json','manifest.json','SEAL.json'}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def record(p):return dict(path=str(p.relative_to(P)),bytes=p.stat().st_size,sha256=sha(p))
def files():return sorted((p for p in P.rglob('*') if p.is_file()),key=lambda p:str(p.relative_to(P)))
def content():return [record(p) for p in files() if str(p.relative_to(P)) not in terminal and p.relative_to(P).parts[0]!='reviews']
def read(name):return json.loads((P/name).read_text())
def write(name,data):(P/name).write_text(json.dumps(data,indent=2)+'\n')
def check_target():
 assert content()==read('content-manifest.json')['files'],'content changed or extra unreviewed content'
 assert sha(P/'content-manifest.json')==read('review-target.json')['content_manifest_sha256']
mode=sys.argv[1]
if mode=='target':
 assert not (P/'content-manifest.json').exists(),'preserve old target before refreeze'
 write('content-manifest.json',dict(family='DC10',files=content()))
 write('review-target.json',dict(family='DC10',content_manifest_sha256=sha(P/'content-manifest.json'),primary=[record(P/s) for s in ['development.md','source-map.md','improvement-dispositions.md','solver-dispositions.md','checker.py','fixtures.json','report-ready.tex','report-ready.pdf']],review_scope='new DC10 theory/checker, affected owner/export contracts, both solver source-cost gates, complete PDF readback; no whole accumulated report',ready_for_code=False,report_integration_pending=True))
 print(json.dumps(dict(status='FROZEN',target_sha256=sha(P/'review-target.json'))))
elif mode=='seal':
 check_target();target=sha(P/'review-target.json')
 for name in ['A','B']:
  r=read('reviews/'+name+'/review.json')
  assert r['verdict']=='ACCEPT' and r['review_target_sha256']==target
  assert r['independent_non_author'] is True and r['complete_scoped_review'] is True
 write('manifest.json',dict(family='DC10',files=[record(p) for p in files() if p.name not in {'manifest.json','SEAL.json'}]))
 write('SEAL.json',dict(family='DC10',manifest_sha256=sha(P/'manifest.json'),review_target_sha256=target,reviews={k:sha(P/('reviews/'+k+'/review.json')) for k in ['A','B']},ready_for_code=False,report_integration_pending=True,native_speed_established=False))
 print(json.dumps(dict(status='SEALED',seal_sha256=sha(P/'SEAL.json'))))
elif mode=='verify':
 check_target()
 assert sha(P/'manifest.json')==read('SEAL.json')['manifest_sha256']
 for r in read('manifest.json')['files']:
  assert record(P/r['path'])==r,r['path']
 assert {r['path'] for r in read('manifest.json')['files']}=={str(p.relative_to(P)) for p in files() if p.name not in {'manifest.json','SEAL.json'}}
 print(json.dumps(dict(status='PASS',files=len(read('manifest.json')['files']),seal_sha256=sha(P/'SEAL.json'),ready_for_code=False)))
else:raise ValueError(mode)
