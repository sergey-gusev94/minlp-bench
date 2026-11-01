from pathlib import Path
import json,importlib.util
F=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101"); O=Path("/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/delegated/publish-tooling-ninth-and-two-evidence-reports/output")
P=F/'ROOT-final-source-and-two-accepted-reports-20261101/binary-count-forest-accepted-private-report'
for p in [P/'MANIFEST.json',P/'custody/authority-inputs.json',P/'custody/dependency-graph.json',P/'custody/pdf-coverage-reuse.json',O/'forest-report-edit-01/immutable-source-objects.json',O/'forest-application-01/applied.json',Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')]:
 j=json.loads(p.read_text()); print('SHAPE',p, type(j).__name__);print(json.dumps(j,indent=2)[:3800])
print('LIBS', {m:bool(importlib.util.find_spec(m)) for m in ['pypdf','fitz','PIL']})

