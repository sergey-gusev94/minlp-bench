"""Freeze scientific/source/local-qualification bytes before independent reviews."""
from pathlib import Path
import hashlib,json,subprocess
O=Path(__file__).parent
excluded={'reviews','test-deps','test-deps312','test-extras'}
controls={'CONTENT.json','ready.json','SEAL.json','pr-body-publish.md','remote-readback.json','checkout-restoration.json','publication.json','verify-final.json','post-review.json'}
files=[]
for p in sorted(O.rglob('*')):
 rel=p.relative_to(O)
 if not p.is_file() or rel.parts[0] in excluded or str(rel) in controls:continue
 b=p.read_bytes();files.append({'path':str(rel),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)})
head=json.loads((O/'source.json').read_text())['head']
(O/'CONTENT.json').write_text(json.dumps({'schema':1,'head':head,'base':'8740242d1688072bd9b444cc106a5b2370ccad86','scope':'Whole final source, proof/primal/numerical/result/lifetime/cost, actual local qualification, reports and preserved failures. New review/publication/restoration controls are noncircular closeout. Physical test dependencies are bound separately through test-dependency-inventory.json.','files':files},indent=2)+'\n')
print(head,len(files),hashlib.sha256((O/'CONTENT.json').read_bytes()).hexdigest())
