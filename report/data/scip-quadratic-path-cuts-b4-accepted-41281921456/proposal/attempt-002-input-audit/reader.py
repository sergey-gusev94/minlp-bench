from pathlib import Path
import hashlib,json,os,re,subprocess,datetime,tarfile
O=Path(__file__).resolve().parent.parent
A=O/'attempt-002-input-audit'
F=O.parent.parent
I=F/'delegated/DATA-intake-quadratic-path-cuts'
D=F/'ROOT-path-potts-DATA-decisions'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
H=Path('/home/sgusev/repo/minlp-bench')
def write(p,obj):
 with p.open('x') as f: f.write(json.dumps(obj,indent=2,sort_keys=True)+'\n')
def ident(p):
 p=Path(p); h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return {'sha256':h.hexdigest(),'bytes':p.stat().st_size}
inputs={}; refs=[]
def add(p,expected=None,role='input'):
 p=Path(p)
 if p==R/'report/main.tex' and expected:
  original=I/'attempt-008-custody/frozen-report/main.tex'
  assert ident(original)==expected
  refs.append({'path':str(p),'role':'historical moving main binding; exact counterpart '+str(original),'historical_identity':expected,'live_identity_observed':ident(p),'live_equality_required':False})
  p=original
 a=ident(p)
 if expected:
  assert a['sha256']==expected['sha256'],(str(p),a,expected)
  assert 'bytes' not in expected or a['bytes']==expected['bytes'],str(p)
 if str(p) in inputs:assert inputs[str(p)]==a,str(p)
 inputs[str(p)]=a
 refs.append({'path':str(p),'role':role})
 return a
def manifest(p,root,role):
 add(p,role=role+' manifest'); data=json.loads(p.read_text())
 files=data.get('files',data)
 for n,v in files.items():
  if isinstance(v,dict) and 'sha256' in v:
   q=Path(n) if Path(n).is_absolute() else root/n
   add(q,v,role)
 return len(files)
add(O/'TASK.md',{'sha256':'e0f818b5b28650d9718dae644142ea87f65fe94dcd60073c721367dbb818f317'},'controlling task')
add(D/'MANIFEST.json',{'sha256':'883a00e9cf3bceadb238fd77eb9e5a1966ee58171de6acfb0cbadc3b08b6b1ab'},'controlling two-decision manifest')
add(D/'ROOT-quadratic-path-cuts-decision.json',{'sha256':'7ef063967befc37e7a1d22d09a9947f6905ff8f8aa055bf76505d6491a235c2d'},'current ROOT path decision')
counts={'ROOT_manifest':manifest(D/'MANIFEST.json',D,'ROOT decision packet')}
dec=json.loads((D/'ROOT-quadratic-path-cuts-decision.json').read_text())
assert dec['accuracy_accepted'] and dec['judgment']=='OFF' and dec['numerical_ON_predicate'] is False
for r in dec['data_reviews']:
 for k in ['review','receipt','manifest','seal']: add(r[k]['path'],r[k],'current complete DATA '+k)
 root=Path(r['manifest']['path']).parent
 counts[str(root.name)]=manifest(Path(r['manifest']['path']),root,'current DATA review packet and preserved attempts')
 for p in root.glob('*'):
  if p.is_file():add(p,role='review root including terminal seals')
for k in ['additional_ROOT_checks','ROOT_review_manifest_audit','protection']:
 add(dec[k]['path'],dec[k],'current ROOT '+k)
audit=json.loads(Path(dec['additional_ROOT_checks']['path']).read_text())
assert len(audit['adverse'])==93 and len(audit['positive_wall_costs'])==732
assert audit['finish_gains']==audit['finish_losses']==[]
assert audit['numerical_ON_predicate'] is False
assert audit['accepted_BASE_original_LF_matches'] is True
counts['intake_manifest']=manifest(I/'MANIFEST.json',I,'complete original intake including failures and all tables')
for p in I.iterdir():
 if p.is_file():add(p,role='intake terminal file')
for name in ['attempt-008-custody/INPUT-MANIFEST.json','attempt-015-finalization/INPUT-MANIFEST.json','attempt-015-finalization/DEPENDENCIES.json']:
 counts[name]=manifest(I/name,I,'immutable source/build/publication/self/historical dependencies')
# Verify complete existing recovery, without extraction and without running any saved code.
invp=I/'attempt-015-finalization/RECOVERY-INVENTORY.json';add(invp,role='original recovery member map')
inv=json.loads(invp.read_text()); archive=I/'attempt-015-finalization/private-data-recovery.tar.gz';add(archive,role='original recovery archive')
with tarfile.open(archive,'r:gz') as t:
 members=t.getmembers();assert len(members)==len(inv)
 assert len({m.name for m in members})==len(members)
 for m in members:
  p=Path(m.name);assert not p.is_absolute() and '..' not in p.parts and m.isfile() and not m.issym()
  b=t.extractfile(m).read();assert {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}==inv[m.name]
  add(I/m.name,inv[m.name],'original recovery live member')
for n in ['ROOT-grid-receipt-retention-disposition.json','ROOT-final-six-test-and-retention-disposition.json','ROOT-two-more-SCIP-release.json','ROOT-path-cache-parser-reconciliation.json']:
 add(F/n,role='exact ROOT source or historical retention authority')
# Actual report context is read-only, moving, and never a whole-file replacement preimage.
main=R/'report/main.tex';pre=main.read_bytes().split(b'\\begin{document}',1)[0]
assert b'\\usepackage{pdfpages}' in pre
(A/'actual-current-preamble.tex').open('xb').write(pre)
add(R/'report/preamble/ot05-calibration.tex',role='actual current preamble input')
write(A/'report-context.json',{'observed_main':str(main),'observed_main_identity':ident(main),'preamble':ident(A/'actual-current-preamble.tex'),'rule':'Main is a read-only observation, not a replacement guard. Refresh semantic anchor/preamble/labels at serialized application.'})
frozen={}
for p in (I/'attempt-008-custody/frozen-report').rglob('*.tex'):
 if p.name=='main.tex': continue
 q=R/'report'/p.relative_to(I/'attempt-008-custody/frozen-report')
 assert ident(p)==ident(q),str(q)
 add(q,ident(p),'exact frozen original scientific/report body')
 frozen[str(q)]=ident(q)
write(A/'frozen-bodies.json',frozen)
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def git(root,*args):return subprocess.check_output(['git','-C',str(root),*args],env=env)
head=git(H,'rev-parse','HEAD').decode().strip();status=git(H,'status','--porcelain=v1','--untracked-files=all').decode()
assert head=='255831890a6a446257916e8f9e2df039976a9456' and status=='',(head,status)
tracked={n:ident(H/n) for n in git(H,'ls-files','-z').decode().split('\0') if n}
protect=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');add(protect,role='476-original protection list')
pd=json.loads(protect.read_text());staged=set(git(R,'diff','--cached','--name-only','-z').decode().split('\0'));assert len(pd['files'])==476
for n,h in pd['files'].items():assert ident(Path(pd['root'])/n)['sha256']==h and n not in staged,n
write(A/'entry-protection.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'H_head':head,'H_status':status,'H_tracked':tracked,'H_index':ident(H/'.git/index'),'all_GIT_overrides_removed':True,'protected_exact_unstaged':476,'R_global_unchanged_certified':False})
write(A/'INPUT-MANIFEST.json',inputs)
write(A/'CUSTODY-ROLES.json',refs)
write(A/'audit-result.json',{'manifest_counts':counts,'unique_inputs':len(inputs),'binding_occurrences':len(refs),'mismatches':[],'original_recovery_members_verified_without_extraction':len(inv),'ROOT_audit_read_complete_as_data':True,'adverse_quality':len(audit['adverse']),'positive_wall_costs':len(audit['positive_wall_costs']),'lost_radar':[x for x in audit['adverse'] if x['name']=='radar-2000-10-a-6_lat_7'],'full_coverage_reused_not_revoted':True,'current_reviews':[r['review'] for r in dec['data_reviews']],'early_discovery':'Read-only commands/stdout exist in the session transcript; this is a final audit record, not a retrospective contemporaneous receipt.'})
print(json.dumps({'unique_inputs':len(inputs),'binding_occurrences':len(refs),'counts':counts,'protection':476,'recovery_members':len(inv)}))
