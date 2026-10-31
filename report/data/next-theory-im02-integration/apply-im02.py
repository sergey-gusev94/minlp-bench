"""Apply only the reviewed-format unaccepted IM02 results proposal."""
from pathlib import Path
import hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent
P=B/'native-pilots/discopt-im02/benchmark-41036228871/report-proposal'
O=R/'report/data/next-theory-im02-integration';O.mkdir(parents=True,exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode().strip()=='9b332a9fed93a04c11213296581c923cbefb78e5'
protected=json.loads((B/'preserved-worktree.json').read_text())['files']
assert all(sha(R/p)==h for p,h in protected.items())
assert sha(P/'packet-manifest.json')=='b3abb82186dd143ef2aa798a02372e3a5af79fafbe519a2cf1090b1e21b80109'
assert sha(P/'application-manifest.json')=='be9103c457488a5106f1939cb5d9bebc102f9da7b544bd9960ee11b4901adf4d'
m=json.loads((P/'application-manifest.json').read_text());paths=set();copies=[]
for item in m['files']:
    src=P/item['source'];dst=R/item['destination'];assert sha(src)==item['sha256']
    assert item['destination'] not in protected
    if item['action']=='append-exact-section-to-existing-owner':
        assert sha(dst)==item['preimage_sha256']
        assert src.read_bytes().startswith(dst.read_bytes())
    else:
        assert item['action']=='add-new-file'
        assert not dst.exists() or dst.read_bytes()==src.read_bytes()
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    paths.add(item['destination']);copies.append({'source':str(src),'destination':item['destination'],'sha256':sha(dst)})
for src in sorted(P.rglob('*')):
    if not src.is_file() or src.relative_to(P).parts[0]=='proposed':continue
    dst=O/'proposal-support/im02'/src.relative_to(P)
    assert not dst.exists() or dst.read_bytes()==src.read_bytes()
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    paths.add(str(dst.relative_to(R)));copies.append({'source':str(src),'destination':str(dst.relative_to(R)),'sha256':sha(dst)})
record={'schema':1,'role':'Applied unaccepted IM02 result report only; actual integration reviews pending.','source':'90d0dd45e64262ca1977cc7a8eaf3004b34b5200','run':'41036228871','official_DATA_accepted':False,'ROOT_judgment':None,'copies':copies}
f=O/'im02-application.json';f.write_text(json.dumps(record,indent=2)+'\n');paths.add(str(f.relative_to(R)))
shutil.copyfile(Path(__file__),O/'apply-im02.py');paths.add(str((O/'apply-im02.py').relative_to(R)))
assert all(sha(R/p)==h for p,h in protected.items())
(D/'publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'IM02_APPLIED_UNACCEPTED','files':len(paths),'proposal_records':len(copies),'protected_unchanged':476}))
