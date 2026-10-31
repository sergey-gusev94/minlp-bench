"""Bounded artifact integrity/seal tool. No source/solver execution or external writes."""
from pathlib import Path
from hashlib import sha256,sha1
import json,sys
R=Path(__file__).resolve().parent
EXCLUDE={'content-manifest.json','packet-manifest.json','seal.json','final-integrity.json'}
def digest(p):return sha256(p.read_bytes()).hexdigest()
def dump(p,obj):(R/p).write_text(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def entries(content):
 out=[]
 for p in sorted(R.rglob('*')):
  if p.is_symlink():raise ValueError('Symlink refused: '+str(p))
  if not p.is_file():continue
  rel=p.relative_to(R).as_posix()
  if rel in {'packet-manifest.json','seal.json'}:continue
  if content and (rel in EXCLUDE or rel.startswith('reviews/')):continue
  out.append(dict(path=rel,bytes=p.stat().st_size,sha256=digest(p)))
 return out

def verify_content():
 obj=json.loads((R/'content-manifest.json').read_text())
 assert obj['files']==entries(True),'content drift or missing/extra file'
 for name in ['capture-index.json','source-index.json']:
  for row in json.loads((R/'inputs'/name).read_text()):
   p=R/row['path'];assert digest(p)==row['sha256'] and p.stat().st_size==row['bytes']
   if 'blob' in row:
    b=p.read_bytes();assert sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==row['blob']
 result=json.loads((R/'checker/results.json').read_text())
 assert result['status']=='PASS'
 assert digest(R/'checker/check.py')==result['checker_sha256']
 assert digest(R/'checker/models.json')==result['models_sha256']
 assert (R/'logs/check-dimension-repair.stdout').read_bytes()==(R/'checker/results.json').read_bytes()
 assert digest(R/'inputs/DC02-TASK.md')=='2083672d7b0cbe95f94517590b9822cb03f012a32fc03c14bcd7c1459ee3af4a'
 log=(R/'render/standalone.log').read_text()
 assert not any(x in log for x in ['Overfull','Undefined','Error','Warning'])
 assert len(list((R/'render').glob('page-*.png')))==7
 return digest(R/'content-manifest.json')

def main():
 mode=sys.argv[1]
 if mode=='content':
  dump('content-manifest.json',dict(family='DC02',ready_for_code=False,report_integration_pending=True,native_speed_established=False,scope='Final primary DC02 packet; review preparation and outer seal excluded to prevent circular hashes.',files=entries(True)))
  print(verify_content())
 elif mode=='verify':
  print(verify_content())
 elif mode=='seal':
  h=verify_content();reviews={}
  for who in ['A','B']:
   p=R/f'reviews/{who}/final-review.json';j=json.loads(p.read_text())
   assert j['status']=='PASS' and j['content_manifest_sha256']==h
   md=R/f'reviews/{who}/final-review.md';assert h in md.read_text()
   reviews[who]=dict(json_sha256=digest(p),markdown_sha256=digest(md))
  dump('final-integrity.json',dict(status='PASS',family='DC02',content_manifest_sha256=h,reviews=reviews,checker_status='PASS',pdf_pages=7,scope='All content hashes, captured origins, source blobs, checker bindings, task hash, final review bindings, PDF log/pages. No native execution.'))
  dump('packet-manifest.json',dict(family='DC02',files=entries(False)))
  dump('seal.json',dict(status='SEALED',family='DC02',ready_for_code=False,report_integration_pending=True,native_speed_established=False,content_manifest_sha256=h,packet_manifest_sha256=digest(R/'packet-manifest.json'),reviews=reviews))
  packet=json.loads((R/'packet-manifest.json').read_text());assert packet['files']==entries(False)
  print((R/'seal.json').read_text());print('seal_sha256',digest(R/'seal.json'))
 else:raise ValueError(mode)
if __name__=='__main__':main()
