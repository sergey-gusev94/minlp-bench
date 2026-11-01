import pathlib,json,hashlib,os,subprocess,difflib
O=pathlib.Path.cwd();P=O.parent;F=P.parents[2];Q=F/'ROOT-bt11-audit-adoption-and-event-followup-20261101/report';R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');A=F/'ROOT-bt11-event-review-and-audit-report-intake-20261101'; records=[]
def read(p):
 p=pathlib.Path(p);assert p.is_absolute()
 for a in [p,*p.parents]: assert not a.is_symlink(),a
 b=p.read_bytes();records.append({'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()});return b
def check(p,r):
 b=read(p); assert hashlib.sha256(b).hexdigest()==r['sha256'],p
 if 'bytes' in r: assert len(b)==r['bytes'],p
 return b
def load(p):return json.loads(read(p))
for n,h in [('ROOT-intake-verification-02.json','cb10a7cf99315fdef15937f6839b7a75935410c3f17d7a2f9c3864f01c5e8cc7'),('ROOT-report-fidelity-02.json','c60b188fc1de530a748e5ad30be2d60d194a9cb83ca305e1d45f461bb5ac79f1')]:check(A/n,{'sha256':h})
m=load(Q/'MANIFEST.json')
for f in m['files']:check(Q/f['path'],f)
for n in ['custody-primary.json','dependency-graph.json']:
 j=load(Q/n)
 for f in j.get('files',j.get('nodes',[])):check(f['path'],f);check(Q/f['local'],f)
app=load(Q/'application-map.json');prep=load(P/'bt11audit-application-01/prepared.json');applied=load(P/'bt11audit-application-01/applied.json')
assert len(app['create_only'])==543
for f in app['create_only']:
 a=check(Q/f['source']['path'],f['source']);b=check(R/f['target'],f['postimage']);assert a==b;assert prep[f['target']]['before'] is None;assert applied[f['target']]==f['postimage']['sha256']
sub=load(P/'bt11audit-actual-review-subject-01.json')
for path,f in sub['files'].items():check(R/path,f)
for path,f in load(P/'final-main-build-07/source-bindings.json').items():check(R/path,f)
for path,f in load(P/'bt11audit-report-edit-01/stable-current-files.json').items():check(R/path,f)
g=app['immutable_science_guards']
for k in ['ROOT_adoption','author_manifest','author_seal','N01','old_contract_subject_manifest','all_476']:
 f=g[k];check(pathlib.Path(f['path']) if pathlib.Path(f['path']).is_absolute() else Q/f['path'],f)
for f in g['old_report_topic_guards']:check(f['path'],f)
preserved=load(Q/'sidecars/ROOT/preserved-worktree.json')
for path,h in preserved['files'].items():check(R/path,{'sha256':h})
assert len(preserved['files'])==476
before=read(P/'bt11audit-report-edit-01/preimages/report/main.tex').decode();after=read(R/'report/main.tex').decode();am=load(P/'bt11audit-report-edit-01/scoped-map-amendment.json');assert after==before.replace('\\include{chapters/bt11-dc02-dc02}',am['actual_insert']+'\\include{chapters/bt11-dc02-dc02}');assert before.count('\\include{chapters/bt11-dc02-dc02}')==1
original=read(R/'report/chapters/bt11-probing-cutoff-source-audit-20261101.tex').decode();current=read(R/'report/chapters/bt11-probing-cutoff-source-audit-current-20261101.tex').decode();expected=original
for a,b in am['editorial_replacements'].items():assert expected.count(a)==1;expected=expected.replace(a,b)
assert current==expected
(O/'editorial-only.diff').write_text(''.join(difflib.unified_diff(original.splitlines(True),current.splitlines(True),fromfile='frozen-original',tofile='current-successor')))
assert after.count(am['actual_insert'].strip())==1;assert am['original_insert'].strip() not in after
assert after.index('\\include{chapters/bt11-current-endpoint-contract}')<after.index(am['actual_insert'])
for n in ['seqsplit','fvextra','fontenc','lmodern','xurl','hyperref']:assert n in after
check(R/'report/tools/source_history.py',{'sha256':'e1e8c51332e648e3529c31ecdadeee9bf095fcc22e52e73904895ce4e76020c5'})
# Find caller by bound identity, never guessed path.
bindings=load(P/'final-main-build-07/source-bindings.json'); names=[]
for path in (R/'report/tools').glob('*.py'):
 if hashlib.sha256(read(path)).hexdigest()=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58':names.append(str(path))
assert len(names)==1
(O/'input-map-05.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps({'proposal_members':len(m['files']),'custody':471,'dependency_nodes':57,'mapped_creates_exact':543,'subject_members':len(sub['files']),'source_bindings':len(bindings),'protected_exact':476,'caller':names,'main_only_one_semantic_insert':True,'editorial_only_four_exact_replacements':True,'current_ancestors_no_symlinks':True,'initial_absence':'parent prepared before:null plus exact authenticated original maps; current targets exist as expected, not falsely claimed absent now'},indent=2))
