"""Apply the reviewed-format same-feature R2 OFF successor proposal."""
from pathlib import Path
import hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent;P=B/'book-r2-successor-proposal';O=R/'report/data/next-theory-im02-integration'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(P/'packet-manifest.json')=='326d09e3531a6ba7c79dd8210b213419f9c8ff8e9cf196c5a5c73abf90cd6683'
assert sha(P/'ready-receipt.json')=='83329bbdefd002c1537c23091112d16127fcbd9ddda742f6bae4682ca58c72a1'
m=json.loads((P/'application.json').read_text());prot=json.loads((B/'preserved-worktree.json').read_text())['files']
assert all(sha(R/p)==h for p,h in prot.items())
paths=set(json.loads((D/'publication-paths.json').read_text()));copied=[]
for item in m['changed']+m['new_files']:
    rel=item['path'];assert rel not in prot;dst=R/rel;src=P/item['proposal_path']
    assert sha(src)==item['postimage_sha256']
    if 'preimage_sha256' in item:assert sha(dst)==item['preimage_sha256'],rel
    else:assert not dst.exists(),rel
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(rel)
    copied.append({'source':str(src),'destination':rel,'sha256':sha(dst)})
for item in m['final_controls_to_publish']:
    src=P/item['source'];dst=R/item['destination'];assert not dst.exists()
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(item['destination'])
    copied.append({'source':str(src),'destination':item['destination'],'sha256':sha(dst)})
p=R/m['main_tex_splice']['path'];s=p.read_text();needle=m['main_tex_splice']['remove_exactly_one'];assert s.count(needle)==1;p.write_text(s.replace(needle,''));paths.add(str(p.relative_to(R)))
e=m['tools_README_splice'];src=P/e['append_fragment'];assert sha(src)==e['fragment_sha256'];p=R/e['path'];p.write_bytes(p.read_bytes()+b'\n'+src.read_bytes());paths.add(e['path'])
f=O/'book-r2-application.json';f.write_text(json.dumps({'schema':1,'tentative_registry_event_until_ROOT_actual_gate':True,'source':'c16c3f4377dcb0c88a1e0a2d314ade7066c65437','judgment':'off','ROOT_DATA_judgment_sha256':'c4059d13b074d2278c43f6d1720bd2d665b47727a6513ead0da119a5c1bfa02d','copies':copied},indent=2)+'\n');paths.add(str(f.relative_to(R)))
shutil.copyfile(Path(__file__),O/'apply-book-r2.py');paths.add(str((O/'apply-book-r2.py').relative_to(R)))
assert all(sha(R/p)==h for p,h in prot.items())
(D/'publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'BOOK_R2_SUCCESSOR_APPLIED_AWAITING_ACTUAL_REPORT_GATE','copied':len(copied),'owned_paths':len(paths),'protected_unchanged':476}))
