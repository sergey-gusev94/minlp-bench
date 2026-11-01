from pathlib import Path
import json,hashlib
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
for r in json.loads((A/'input-bindings.json').read_text())['references']:
 if '/bt11-current-bound-filter-authority/' in r['path']:
  print('FILE',r['path']);print(Path(r['path']).read_text())
