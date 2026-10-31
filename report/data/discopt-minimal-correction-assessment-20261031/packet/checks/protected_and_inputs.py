"""New stdlib-only custody verifier. Never imports project/archive code."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys
out = Path(__file__).resolve().parents[1]
phase = sys.argv[1]
assert phase in ('before', 'after')
failures = []
for name, entry in json.loads((out / 'input-bindings.json').read_bytes()).items():
    frozen = (out / name).read_bytes()
    actual = Path(entry['source']).read_bytes()
    if frozen != actual or len(frozen) != entry['bytes'] or hashlib.sha256(frozen).hexdigest() != entry['sha256']:
        failures.append(name)
protected = json.loads((out / 'inputs/authority-listed/05/preserved-worktree.json').read_bytes())
root = Path(protected['root'])
staged = set(subprocess.check_output(['git','-C',str(root),'diff','--cached','--name-only','-z']).decode().split('\0'))
rows = []
for name, expected in protected['files'].items():
    digest = hashlib.sha256((root / name).read_bytes()).hexdigest()
    rows.append({'path':name,'sha256':digest,'unstaged':name not in staged})
    if digest != expected or name in staged:
        failures.append(name)
result = {'scope':'copied input identity, protected bytes and unstaged names only','count':len(rows),'files':rows,'failures':failures,'pass':not failures}
(out / f'checks/verified-{phase}.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'phase':phase,'protected':len(rows),'inputs':len(json.loads((out/'input-bindings.json').read_bytes())),'failures':failures}))
assert not failures
