"""Read-only final target/seal verification. Does not replay a native observer."""
from pathlib import Path
import hashlib,json,sys
P=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def verify(target_only=False):
 manifest=json.loads((P/'manifest.json').read_text())
 for f,h in manifest['files'].items():assert sha(P/f)==h,f
 auth=json.loads((P/'authentication.json').read_text());theory=P.parent.parent/'theory/nuclear-root-bounds'
 for f,h in auth['sealed_before'].items():assert sha(theory/f)==h,('sealed theory changed',f)
 assert json.loads((P/'decision.json').read_text())['ready_for_code'] is False
 if not target_only:
  seal=json.loads((P/'seal.json').read_text());assert seal['manifest_sha256']==sha(P/'manifest.json')
  for f,h in seal['reviews'].items():assert sha(P/f)==h,f
  for r in ['a','b']:
   review=json.loads((P/f'reviews/reviewer-{r}.json').read_text())
   assert review['verdict']=='PASS' and review['manifest_sha256']==sha(P/'manifest.json')
  assert seal['ready_for_code'] is False
 return {'status':'PASS','target_files':len(manifest['files']),'manifest_sha256':sha(P/'manifest.json'),'target_only':target_only,'sealed_theory_unchanged':True,'ready_for_code':False}
if __name__=='__main__':print(json.dumps(verify('--target-only' in sys.argv),indent=2))
