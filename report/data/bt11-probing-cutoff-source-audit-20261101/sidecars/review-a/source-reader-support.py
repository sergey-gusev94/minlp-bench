from pathlib import Path
import json,hashlib
A=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/bt11-probing-cutoff-source-audit')
def ranges(spec):
 allowed={Path(r['source_path']).name for r in json.loads((A/'source-bindings.json').read_text())['files']}
 for name,lo,hi in spec:
  assert name in allowed
  p=A/'sources'/name;b=p.read_bytes();print('SOURCE',name,'SHA256',hashlib.sha256(b).hexdigest(),'LINES',lo,hi)
  for i,l in enumerate(b.decode().splitlines()[lo-1:hi],lo):print(str(i)+': '+l)
