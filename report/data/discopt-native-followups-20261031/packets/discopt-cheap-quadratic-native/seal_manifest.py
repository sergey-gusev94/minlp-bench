"""New metadata-only manifest writer. No scientific code imports."""
import hashlib,json,pathlib
O=pathlib.Path(__file__).resolve().parent
files={}
for p in sorted(O.rglob('*')):
 n=p.relative_to(O).as_posix()
 if not p.is_file() or n.startswith('reviews/') or n in ['review-target.json','completion.json','receipt.json']:continue
 b=p.read_bytes();files[n]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
d={'schema':1,'role':'Only new diagnostic author artifacts, raw observations and referenced unchanged inputs/source; no unchanged whole-packet review requested','ready_for_code':False,'files':files,'excluded':['review-target.json (self)','reviews/ (independent records)','completion.json','receipt.json']}
p=O/'review-target.json';p.write_text(json.dumps(d,indent=2)+'\n');print('target',hashlib.sha256(p.read_bytes()).hexdigest(),'files',len(files))
