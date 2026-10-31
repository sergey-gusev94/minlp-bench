"""New stdlib-only authority reread; initial checks preceded research."""
from pathlib import Path
import hashlib
import json
out = Path(__file__).resolve().parents[1]
parent = out.parent
expected = {'MINIMAL-CORRECTION-TASK.md':'4923399c1e7cf20b8382eb9da1af7f8f34ad8fd302f04d0fd1daa7da93939c13','AUTHORITY.json':'a334473495b5dc3d6796adfc2fccd2af230087cc08528a479d8545adf9090b27'}
checks = []
for name, wanted in expected.items():
    data = (parent/name).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    assert actual == wanted
    checks.append({'path':str(parent/name),'bytes':len(data),'sha256':actual})
a = json.loads((parent/'AUTHORITY.json').read_bytes())
for name, wanted in a['inputs'].items():
    data=Path(name).read_bytes(); actual=hashlib.sha256(data).hexdigest()
    assert actual==wanted['sha256'] and len(data)==wanted['bytes'],name
    checks.append({'path':name,'bytes':len(data),'sha256':actual})
(out/'checks/authorization-verification.json').write_text(json.dumps({'phase':'post-draft reread; same checks also executed inline before research','checks':checks,'all_match':True},indent=2)+'\n')
print('task, authority and all 15 listed inputs match')
