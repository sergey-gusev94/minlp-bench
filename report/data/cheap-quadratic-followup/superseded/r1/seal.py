"""Seal author target and reviews separately; never mutate a reviewed author file."""
from pathlib import Path
import hashlib,json,sys
O=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def files():
 return {str(p.relative_to(O)):{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size} for p in sorted(O.rglob('*')) if p.is_file() and p.relative_to(O).parts[0] not in ['reviews','superseded'] and p.name not in ['review-target.json','completion.json'] and '__pycache__' not in p.parts}
def target():
 r={'schema':1,'role':'Entire final author packet, captured immutable sources and prior evidence; reviewer files and completion excluded to avoid circularity','ready_for_code':False,'files':files()}
 (O/'review-target.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'sha256':sha((O/'review-target.json').read_bytes()),'files':len(r['files'])}))
def verify():
 r=json.loads((O/'review-target.json').read_text());assert files()==r['files']
 if (O/'completion.json').exists():
  c=json.loads((O/'completion.json').read_text());h=sha((O/'review-target.json').read_bytes());assert c['review_target_sha256']==h
  for v in c['reviews']:
   p=O/v['receipt'];assert sha(p.read_bytes())==v['receipt_sha256'];assert json.loads(p.read_text())['target_sha256']==h
  for p,r in c['review_files'].items():assert sha((O/p).read_bytes())==r['sha256'] and (O/p).stat().st_size==r['bytes']
 print('PASS author target and available completion seal')
if __name__=='__main__':target() if len(sys.argv)==1 or sys.argv[1]=='target' else verify()
