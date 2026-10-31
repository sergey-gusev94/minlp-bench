"""Append the sealed native diagnostics and separate engineering component."""
from pathlib import Path
import hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent;P=B/'report-im06-ot02-clock-followups';O=R/'report/data/next-theory-im02-integration'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(P/'proposal-manifest.json')=='106010bcd03b543787f7ede66098ea20b3f0888c481c7a7e7f31f4b073364501'
assert sha(P/'ready_for_root_inspection.json')=='4671d4727b64394b14b21b22c414c11aea88d6f45cbb7ee4b12dd43c74036ff8'
m=json.loads((P/'application-manifest.json').read_text());s=json.loads((P/'support-manifest.json').read_text())
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==h for p,h in prot.items())
paths=set(json.loads((D/'publication-paths.json').read_text()));records=[]
for row in m['new_files']+s['files']+s['self_excluded_controls']:
    src=P/row['source'];rel=row['destination'];dst=R/rel;assert rel not in prot
    if 'sha256' in row:assert sha(src)==row['sha256']
    assert not dst.exists() or src.read_bytes()==dst.read_bytes(),rel
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(rel)
    records.append({'source':str(src),'destination':rel,'sha256':sha(dst)})
for row in m['append_splices']:
    p=R/row['target'];src=P/row['append'];assert sha(p)==row['preimage_sha256'];assert sha(src)==row['append_sha256']
    p.write_bytes(p.read_bytes()+src.read_bytes());assert sha(p)==row['expected_result_sha256_if_exact_preimage'];paths.add(row['target'])
f=O/'followups-application.json';f.write_text(json.dumps({'schema':1,'actual_ROOT_reviews':'PENDING','copies':records,'scope':'Two native diagnostics plus separate engineering implementation component; no code release or performance event.'},indent=2)+'\n');paths.add(str(f.relative_to(R)))
shutil.copyfile(Path(__file__),O/'apply-followups.py');paths.add(str((O/'apply-followups.py').relative_to(R)))
assert all(sha(R/p)==h for p,h in prot.items())
(D/'publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'FOLLOWUPS_APPLIED','new_records':len(records),'owned_paths':len(paths),'protected_unchanged':476}))
