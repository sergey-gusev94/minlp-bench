"""Freeze scientific content before fresh reviews; current receipts/seals excluded; prior rounds preserved."""
from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).resolve().parent
files=['README.md','report.tex','source-manifest.json','source-audit.json','live-frozen.diff','SOURCE-BINDING.md','source-gates.json','check_exact.py','check-results.json','VERIFICATION.md','NUMERICAL-CONTRACT.md','IMPROVEMENTS.md','HANDOFF.md','audit_sources.py','make_manifest.py','checks/wrapper.tex','checks/wrapper.pdf','checks/latex-build.txt','checks/latex-result.json','checks/report-readback.txt','REVIEW-RESOLUTION.md']
files += [e['path'] for e in json.loads((p/'source-manifest.json').read_text())['files']]
files += [str(f.relative_to(p)) for root in [p/'superseded/r1',p/'reviews/a-r1',p/'reviews/b-r1'] for f in sorted(root.rglob('*')) if f.is_file()]
data={'schema':1,'family':'BT02','scope':'complete immutable scientific/report/source/check/improvement packet; prior-round packet/reviews included; current final reviews and derived readiness separately bound to avoid cycles','files':[{'path':f,'sha256':sha256((p/f).read_bytes()).hexdigest(),'bytes':(p/f).stat().st_size} for f in sorted(files)]}
(p/'content-manifest.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'files':len(files),'manifest_sha256':sha256((p/'content-manifest.json').read_bytes()).hexdigest(),'report_sha256':sha256((p/'report.tex').read_bytes()).hexdigest()}))
