from pathlib import Path
import json
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
refs=json.loads((A/'input-bindings.json').read_text())['references']
for r in refs:
 p=Path(r['path'])
 if '/bt11-current-bound-filter-authority/' in str(p) and p.name=='DEVELOPMENT.md':print('DEVELOPMENT tail from byte 18000');print(p.read_text()[18000:])
 if p.name=='HAND-TRACES.md' or ('/ROOT-bt11-contract-review-' in str(p) and '/review-a/' in str(p)):print('FILE',p);print(p.read_text())
