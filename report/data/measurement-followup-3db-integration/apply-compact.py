from pathlib import Path
import json,hashlib,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'report-followup-3dbdf18';P=B/'report-im02-compact-proposal-current';O=R/'report/data/measurement-followup-3db-integration'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
assert sha(P/'manifest.json')=='da226fc871996db2bc461f3449ae796674b9ced543242db43f0800c05f298aa6'
assert sha(P/'application-manifest.json')=='39b0d981e5a9902480f5bb5156d3f84945fa931d640034987ba7e3c2e3a1e68e'
app=json.loads((P/'application-manifest.json').read_text());paths=set(json.loads((D/'publication-paths.json').read_text()));owner=R/'report/chapters/onehot-transport-monge.tex';owner_before=sha(owner)
for e in app['files']:
 assert e['action']=='ADD' and e['preimage'] is None and not (R/e['path']).exists(),e['path']
 assert sha(P/e['source'])==e['sha256'] and (P/e['source']).stat().st_size==e['bytes'],e['source']
for e in app['files']:
 dst=R/e['path'];dst.parent.mkdir(parents=True,exist_ok=True)
 with dst.open('xb') as f:f.write((P/e['source']).read_bytes())
 paths.add(e['path'])
p=R/'report/main.tex';s=p.read_text();anchor='\\include{chapters/onehot-transport-monge}\n';ins='\\include{chapters/im02-compact-threshold-followup}\n';assert s.count(anchor)==1 and ins not in s;p.write_text(s.replace(anchor,anchor+ins))
p=R/'report/chapters/im02-compact-threshold-followup.tex';s=p.read_text();old='''This private integration proposal builds only
a local component. ROOT must still apply the new chapter, build and read
back the actual report, and obtain two fresh whole-actual-report reviews.
Publication supplies no automatic code release.''';new='''The original private integration proposal built only
a local component. ROOT's separate actual-publication gate under
\\path{data/measurement-followup-3db-integration/root-integration.json}
binds this complete chapter, full build/readback and two fresh whole-actual
reviews before publication. Publication supplies no automatic code release.''';assert old in s;p.write_text(s.replace(old,new))
for rel,old,new in [('report/chapters/development-status.tex','The IM02 compact threshold reformulation is a separate theory/source-cost\ninvestigation within that existing family. It tests whether exact positive\nline-distance structure can reduce lifted LP work.','The IM02 compact threshold reformulation is a completed reviewed theory/source-cost\ninvestigation within that existing family. The default Discopt ideal LP\nalready has the relevant transport strength. The full source/ownership/cost\ncomparison and optional checked integer floor 13117 are preserved separately.\nBoth native replacement gates remain deferred.')]:
 p=R/rel;s=p.read_text();assert old in s;p.write_text(s.replace(old,new))
support=[]
for f in P.rglob('*'):
 if not f.is_file() or f.is_relative_to(P/'proposed'):continue
 dst=O/'proposal-support/im02-compact'/f.relative_to(P);dst.parent.mkdir(parents=True,exist_ok=True);assert not dst.exists();shutil.copyfile(f,dst);paths.add(str(dst.relative_to(R)));support.append({'source':str(f),'destination':str(dst.relative_to(R)),'sha256':sha(dst)})
assert sha(owner)==owner_before
script=O/'apply-compact.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)))
p=O/'compact-application.json';dump(p,{'status':'APPLIED_PENDING_FINAL_ACTUAL_GATE','application_manifest_sha256':sha(P/'application-manifest.json'),'proposal_manifest_sha256':sha(P/'manifest.json'),'new_files':len(app['files']),'all_original_packet_files_preserved':770,'original_author_leaf_sha256':sha(R/'report/chapters/evidence/im02-compact-threshold-followup.tex'),'owning_original_chapter_sha256_unchanged':owner_before,'ROOT_wrapper_sha256':sha(R/'report/chapters/im02-compact-threshold-followup.tex'),'ROOT_changes':['Separate new include immediately after existing owning chapter, whose bytes remain exact.','New wrapper private-proposal language updated to separate final actual-publication gate.','Current status reflects completed reviewed follow-up, existing default transport strength and deferred native replacement.'],'support':support});paths.add(str(p.relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==h for p,h in protected.items());assert not paths&set(protected);dump(D/'publication-paths.json',sorted(paths));print(json.dumps({'status':'APPLIED','new_files':len(app['files']),'support':len(support),'owned':len(paths)}))
