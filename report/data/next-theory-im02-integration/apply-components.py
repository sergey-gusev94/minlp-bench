"""Apply the exact completed theory and JC04 publication proposals."""
from pathlib import Path
import hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent;O=R/'report/data/next-theory-im02-integration'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
protected=json.loads((B/'preserved-worktree.json').read_text())['files']
assert all(sha(R/p)==h for p,h in protected.items())
paths=set(json.loads((D/'publication-paths.json').read_text()));records=[]
def copy(src,rel,expected=None,prefix=False):
    dst=R/rel;assert rel not in protected
    if expected:assert sha(src)==expected
    if dst.exists():
        assert dst.read_bytes()==src.read_bytes() or (prefix and src.read_bytes().startswith(dst.read_bytes())),rel
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    paths.add(rel);records.append({'source':str(src),'destination':rel,'sha256':sha(dst)})
P=B/'report-im03-jc06-jc07-proposal';m=json.loads((P/'application-manifest.json').read_text())
for row in m['files']:copy(P/'proposed'/row['path'],row['path'],row['sha256'])
for rel in m['self_exclusions']['stage_exact_paths']:copy(P/Path(rel).name,rel)
for edit in m['exact_existing_edits']['insertions']:
    p=R/edit['path'];assert sha(p)==edit['preimage_sha256'];s=p.read_text()
    if edit['operation']=='single-exact-replacement':
        assert s.count(edit['needle'])==1;s=s.replace(edit['needle'],edit['replacement'])
    else:assert edit['operation']=='append-only';s+=edit['append']
    p.write_text(s);assert sha(p)==edit['expected_postimage_sha256'];paths.add(edit['path'])
P=B/'report-jc04-implementation-proposal';m=json.loads((P/'application-manifest.json').read_text())
wrapper=m['owning_wrapper'];assert sha(R/wrapper['path'])==wrapper['preimage_sha256']
for rel,row in m['apply_files'].items():copy(P/'apply'/rel,rel,row['sha256'],row['operation']=='exact-prefix-append')
for rel,row in m['support_publication'].items():copy(P/rel,row['destination'],row['sha256'])
for rel,row in m['separate_seal_publication'].items():copy(P/rel,row['destination'])
# JC08 arrived before the actual report freeze. Preserve its entire small
# scientific packet, with no new source or implementation authority.
P=B/'theory/onecore-submodular-mincut'
assert sha(P/'sealed-manifest.json')=='b2d36569d8fcb1934e486d150893c66fdeb800899a2a0193eafb271fde5e1695'
for src in sorted(P.rglob('*')):
    if src.is_file():copy(src,'report/data/next-theory-im02-integration/jc08-packet/'+src.relative_to(P).as_posix())
leaf='report/chapters/evidence/onecore-submodular-mincut.tex';copy(P/'packet.tex',leaf)
p=R/'report/chapters/onecore-submodular-mincut.tex';assert not p.exists()
p.write_text('''\\chapter{One-core submodular min-cut optimization}
\\label{ch:onecore-submodular-mincut}
This is a completed theory/source investigation of the existing JC08 family.
The full author component below retains its capture-time findings. Both
solver ports remain source/cost deferred; no native measurement or release
is supplied. Original input, checks, failures and both complete final
reviews are preserved in \\path{data/next-theory-im02-integration/jc08-packet/}.
\\begingroup\\sloppy
\\input{chapters/evidence/onecore-submodular-mincut}
\\endgroup
''');paths.add(str(p.relative_to(R)))
p=R/'report/main.tex';s=p.read_text();needle='\\include{chapters/low-resource-rank-products}\n';assert s.count(needle)==1;p.write_text(s.replace(needle,needle+'\\include{chapters/onecore-submodular-mincut}\n'));paths.add(str(p.relative_to(R)))
f=O/'component-application.json';f.write_text(json.dumps({'schema':1,'actual_reviews':'PENDING','copies':records},indent=2)+'\n');paths.add(str(f.relative_to(R)))
copy(Path(__file__),'report/data/next-theory-im02-integration/apply-components.py')
assert all(sha(R/p)==h for p,h in protected.items())
(D/'publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'COMPONENTS_APPLIED','new_application_records':len(records),'owned_paths':len(paths),'protected_unchanged':476}))
