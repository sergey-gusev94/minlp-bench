"""Retain complete discovery-only physical originals; never execute their code."""
from pathlib import Path
import json,hashlib
P=Path(__file__).resolve().parent
r=json.loads((P/'inputs/receipts.json').read_text())
paths=[
'/home/sgusev/repo/minlp-notes/research-20261026-decomposition/audit/network-native-applicability.md',
'/home/sgusev/repo/minlp-notes/research-20261026-decomposition/audit/continuation-native-applicability.md',
'/home/sgusev/work/minlp-theory-speed-20261030/theory/jc05-pump-localizers/development.md',
'/home/sgusev/repo/minlp-bench/README.md']
for i,src in enumerate(paths):
 b=Path(src).read_bytes();dst='inputs/context/discovery-'+str(i)+'-'+Path(src).name
 (P/dst).write_bytes(b)
 r.append(dict(origin=src,copy=dst,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b),role='discovery-only bounded text search, no mathematical dependency'))
(P/'inputs/receipts.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(dict(discovery_originals=len(paths))))
