from pathlib import Path
import hashlib,json
O=Path(__file__).resolve().parent;manifest=O/'PAYLOAD-MANIFEST.json';data=manifest.read_bytes();digest=hashlib.sha256(data).hexdigest();assert (O/'PAYLOAD.sha256').read_text()==digest+'  PAYLOAD-MANIFEST.json\n'
m=json.loads(data);names=set()
for row in m['files']:
 p=O/row['path'];assert p.resolve().is_relative_to(O);b=p.read_bytes();assert len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256'],row['path'];names.add(row['path'])
for p in O.rglob('*'):
 if not p.is_file():continue
 rel=p.relative_to(O)
 if rel.parts[0]=='reviews' or str(rel) in {'PAYLOAD-MANIFEST.json','PAYLOAD.sha256','FINAL-RECEIPT.json'}:continue
 assert str(rel) in names,rel
# Exact accepted antecedent source binding, not live status sentences.
p=O/'inputs/notes/research-20261026-bound-tightening/reviews/inputs/integer-events-r1'
for name,want in json.loads((p/'manifest.json').read_text()).items():assert hashlib.sha256((p/name).read_bytes()).hexdigest()==want,name
assert json.loads((O/'diagnostics/antecedent-check.json').read_text())==json.loads((p/'check-results.json').read_text())
print(json.dumps({'status':'PASS','manifest_sha256':digest,'payload_files':len(names),'antecedent_hashes':5,'antecedent_replay_identical':True}))
