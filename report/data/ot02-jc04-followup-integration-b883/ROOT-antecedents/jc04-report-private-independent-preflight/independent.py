"""Independent metadata/application/source-custody audit. No native/scientific execution."""
from pathlib import Path,PurePosixPath
from collections import Counter
import hashlib,json,subprocess,os,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');J=B/'report-jc04-post-fixed-proposal-b883';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;E=J/'proposed/report/data/jc04-authentic-post-fixed-b883'
def load(p):return json.loads(p.read_bytes())
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for block in iter(lambda:f.read(1048576),b''):h.update(block)
 return h.hexdigest()
def ck(p,x):assert p.is_file() and p.stat().st_size==x['bytes'] and digest(p)==x['sha256'],str(p)
def safe(p):return bool(p) and not PurePosixPath(p).is_absolute() and '..' not in PurePosixPath(p).parts
checks=[]
def ok(v,name):assert v,name;checks.append(name)
def git(*args,repo=R):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args])
seal=load(J/'seal.json');sealhash=digest(J/'seal.json');ok((J/'SEAL.sha256').read_text()==sealhash+'  seal.json\n','exact final SEAL binding')
rows=seal['files'];ok(len(rows)==len({r['path'] for r in rows})==3625,'3625 unique sealed members')
actual={p.relative_to(J).as_posix() for p in J.rglob('*') if p.is_file()};ok(actual=={r['path'] for r in rows}|{'seal.json','SEAL.sha256'},'exact private file membership')
for row in rows:ok(safe(row['path']),'safe sealed path '+row['path']);ck(J/row['path'],row)
ok(digest(J/'application-manifest.json')==seal['application_manifest']['sha256'],'application bound by final seal')
app=load(J/'application-manifest.json');files=app['files'];ok(len(files)==len({r['path'] for r in files})==3529,'3529 distinct application paths')
newpaths=set();owners=[]
for row in files:
 p=row['path'];ok(safe(p),'safe application '+p);ck(J/'proposed'/p,row)
 if row['action']=='new_file':ok(not (R/p).exists() and not (R/p).is_symlink() and row['preimage']=='ABSENT','absent new target '+p);newpaths.add(p)
 else:
  ok(row['action']=='append_existing_owner_at_eof' and p=='report/chapters/shared-scalar-graphs.tex','single permitted existing owner');owners.append(p)
  ck(R/p,row['preimage']);ck(J/row['preimage_path'],row['preimage']);ck(J/row['append_path'],row['append'])
  ok((J/'proposed'/p).read_bytes()==(R/p).read_bytes()+(J/row['append_path']).read_bytes(),'exact EOF concatenation')
ok(owners==['report/chapters/shared-scalar-graphs.tex'],'only one owner action')
ok({p.relative_to(J/'proposed').as_posix() for p in (J/'proposed').rglob('*') if p.is_file()}=={r['path'] for r in files},'all proposed files installed exactly once')
leaf=J/'proposed'/app['scientific_leaf']['path'];ok(leaf.stat().st_size==26529 and digest(leaf)=='d8a8df4ec744c8634075089c3d0e68eb7640e930e1e5a1f2e786cdc931a82f64','exact complete sealed scientific body')
body=(J/'owner-append.tex').read_text();ok(body.count('\\input{chapters/evidence/jc04-authentic-post-fixed-checkpoint}')==1,'direct exact scientific input once')
ok('\\seqsplit' not in body and '\\scantokens' not in body,'no active scientific token rescan or space transform')
O=B/'report-ot02-results-proposal-41097288193-b883';other=load(O/'application-manifest.json');otherpaths={x['destination'] for x in other['new_files']}|{other['owner']['path']}
ok(not ({r['path'] for r in files}&otherpaths),'OT02 and JC04 applications disjoint')
# Every physical input is independently matched to its exact original file.
phys=load(E/'physical-recovery-map.json');objects=load(E/'objects.json');counts=Counter(x['root'] for x in phys['files']);ok(counts=={'P':20128,'next-step-audit':44,'ROOT-intake':6,'ROOT-verification':2},'all 20180 physical inputs and complete root scopes')
bykey={};total=Counter();types=Counter()
for x in phys['files']:
 key=x['root']+'/'+x['path'];ok(safe(x['path']) and key not in bykey,'unique safe physical '+key);bykey[key]=x
 p=Path(phys['roots'][x['root']])/x['path'];ck(p,x);ok(x['object']==x['sha256'] and objects[x['object']]['bytes']==x['bytes'],'original-to-object identity '+key)
 kind='symlink' if p.is_symlink() else 'regular';ok(kind==x['physical_type'],'original physical type '+key)
 if p.is_symlink():ok(os.readlink(p)==x['symlink_target'],'exact symlink target '+key)
 total[x['root']]+=x['bytes'];types[kind]+=1
for name,root in phys['roots'].items():
 if name=='ROOT-verification':continue
 expected={x['path'] for x in phys['files'] if x['root']==name};got={p.relative_to(root).as_posix() for p in Path(root).rglob('*') if p.is_file()};ok(got==expected,'full physical membership '+name)
ok(total['P']==819945853 and seal['P_payload_review_bytes']==815827503,'correct all-physical and payload/review byte roles')
P=Path(phys['roots']['P']);ps=load(P/'seal.json');pm=load(P/'content-manifest.json');ok(digest(P/'seal.json')=='f64bec657a52d1bb20d8f7ad205ef2fbd7dc1357a16bb77bc1530a5b8dd410b1','authentic native packet seal')
expected={x['path']:x for x in pm+ps['review_members']};ok(len(expected)==20125 and len(pm)==20049 and len(ps['review_members'])==76,'native payload/review closure')
for name,x in expected.items():y=bykey['P/'+name];ok((x['bytes'],x['sha256'])==(y['bytes'],y['sha256']),'exact native seal member '+name)
receipts=[]
for ref in ps['reviews']:
 v=load(P/ref['path']);ok(v['status']=='PASS' and v['whole_final'] and not v['blocking_findings'] and not v.get('conditions',[]) and v['manifest_sha256']==ps['manifest_sha256'],'fresh complete native review '+ref['role']);receipts.append(v['identity'])
ok(len(receipts)==len(set(receipts))==2,'distinct final reviewers')
A=Path(phys['roots']['next-step-audit']);am=load(A/'output-manifest.json');ok(len(am['files'])==40,'40 explicitly scoped static outputs')
for role in ['a','b']:
 ok(bykey[f'next-step-audit/inputs/packet/reviews/{role}/receipt.json']['object']==bykey[f'P/reviews/{role}/receipt.json']['object'],'extra copied original review receipt '+role)
ok({k.split('/',1)[1] for k in bykey if k.startswith('next-step-audit/')}==set(am['files'])|{'receipt.json','output-manifest.json','inputs/packet/reviews/a/receipt.json','inputs/packet/reviews/b/receipt.json'},'44 physical static-audit files complete beyond40outputscope')
# Frozen ROOT draft, every source/checkpoint binding and protected files.
checkpoint=R/'report/data/three-component-integration-b883/ROOT-draft-checkpoint.json';ok(digest(checkpoint)=='5cf41add67c5fbc29912438e358937d217922c334133157b299dc80c9a195670','unchanged Root draft checkpoint');c=load(checkpoint)
for path,x in c['owned_files_except_this_control'].items():ck(R/path,x)
ok(len(c['owned_files_except_this_control'])==511,'all511draftbindings verified')
prot=load(B/'preserved-worktree.json')['files'];ok(len(prot)==476,'476 protected inventory')
for p,h in prot.items():ok(digest(R/p)==h,'unchanged protected '+p)
staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'));ok(not staged&set(prot),'all476protectedunstaged')
shared=load(J/'support/shared-before.json')
for p,x in shared.items():ck(R/p,x)
ok(len(shared)==3720,'all3720frozen sharedsnapshot files')
refdiff={}
for repo,before in load(J/'support/git-before.json').items():
 ok(git('rev-parse','HEAD',repo=repo).decode().strip()==before['head'],'unchanged HEAD '+repo);ck(Path(before['index_path']),before['index']);ok(git('status','--porcelain=v1','--untracked-files=all',repo=repo).decode()==before['status'],'unchanged full status '+repo)
 old={r:h for h,r in (line.split(' ',1) for line in before['refs'].splitlines())};now={r:h for h,r in (line.split(' ',1) for line in git('show-ref',repo=repo).decode().splitlines())};diff={k:{'before':old.get(k),'after':now.get(k)} for k in sorted(old.keys()|now.keys()) if old.get(k)!=now.get(k)}
 for ref,change in diff.items():ok(change['before'] is None and change['after'] is not None and ref.startswith('refs/t3/orchestration-v2/checkpoints/'),'only exact administrative addition '+ref)
 refdiff[repo]=diff
# No changed authoritative advice/data layers or registry is part of either application.
for name in ['report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/data/source-history/revisions.json','report/decisions.csv']:
 ok((R/name).read_bytes()==git('show','b88359fc660a6f595e92334c5240b6a87ca0bff8:'+name),'published registry/advice/history exact '+name)
log=(J/'validation/component.log').read_text();ok(not any(x in log for x in ['Overfull','undefined references','multiply defined','Missing character']),'private component no material TeX warnings')
text=re.sub(r'\s+',' ',(J/'validation/component.txt').read_text());tokens=['Thirteen significant centered directions','Forty-one fixed rows','UNKNOWN_NOT_SOLVED','ready_for_code=false','write parameters','set save','4202','one accepted-row','64 cumulative','full fixed-family nonredundancy']
for t in tokens:ok(t in text,'rendered scientific/status token '+t)
ok(not app['ready_for_code'] and not app['actual_report_integration_reviewed'] and not seal['new_official_DATA_or_source_vote'],'no code/actual/DATA gate implied')
# Preserve the exact private originals not in installation; ROOT must retain them separately.
installed={('proposed/'+x['path']) for x in files};excluded=sorted(actual-installed)
private_controls=[{'path':x,'bytes':(J/x).stat().st_size,'sha256':digest(J/x)} for x in excluded]
(D/'private-uninstalled-originals.json').write_text(json.dumps({'files':private_controls,'rule':'ROOT preserves exact original controls/private previews/failures/tools in an immutable custody namespace before publication. Installed default verify-recovery.py is usable after application; --originals and verify-proposal.py retain frozen private-preimage scope.'},indent=2)+'\n')
summary={'status':'PASS_INDEPENDENT_PRIVATE_CUSTODY_APPLICATION_AND_FIDELITY','checks':len(checks),'seal_sha256':sealhash,'application_manifest_sha256':digest(J/'application-manifest.json'),'private_files':len(actual),'sealed_payload_files':len(rows),'application_files':3529,'new_files':len(newpaths),'owner_append':owners[0],'OT02_disjoint':True,'physical_inputs':dict(counts),'P_all_physical_bytes':total['P'],'P_payload_review_bytes':815827503,'exact_scientific_leaf_sha256':digest(leaf),'source_objects':len(objects),'prior_objects':sum(x['storage']=='prior' for x in objects.values()),'physical_types':dict(types),'native_review_identities':receipts,'all511draftbindings_3720shared_files_and476protected_unchanged':True,'protected476_unstaged':True,'ref_differences':refdiff,'scientific_or_native_execution':False,'official_DATA_vote':False,'whole_actual_review':False,'ready_for_code':False,'remaining_Root_duties':'Preserve uninstalled originals/controls separately, contextual combined application, actual build/readback/TWO NEW whole-actual reviews/publication, separate code release. Existing8cbOFF/nooverride unchanged.'}
(D/'independent-results.json').write_text(json.dumps(summary,indent=2)+'\n');(D/'check-list.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(summary,indent=2))
