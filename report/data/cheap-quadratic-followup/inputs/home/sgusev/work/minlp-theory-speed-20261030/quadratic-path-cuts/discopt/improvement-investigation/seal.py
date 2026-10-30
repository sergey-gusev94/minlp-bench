"""Seal author deliverables for two independent whole-diagnostic reviews."""
import hashlib
import json
from pathlib import Path

out=Path(__file__).resolve().parent
files={}
for p in sorted(out.rglob('*')):
    if not p.is_file() or 'reviews' in p.relative_to(out).parts:continue
    if p.name in ['review-target.json','completion.json']:continue
    files[str(p.relative_to(out))]={'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
record={'schema':1,'scope':'entire author diagnostic, immutable code, exact offline evidence/checkers and disposition',
        'ready_for_code':False,'files':files,'review_outputs_excluded_to_avoid_self_reference':True}
p=out/'review-target.json';p.write_text(json.dumps(record,indent=2)+'\n')
print(hashlib.sha256(p.read_bytes()).hexdigest())
