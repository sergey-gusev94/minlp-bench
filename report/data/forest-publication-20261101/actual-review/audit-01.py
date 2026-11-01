from pathlib import Path
import os,json,hashlib,subprocess,re,collections,difflib
D=Path(__file__).parent; O=D.parent
F=O.parent.parent.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=F/'ROOT-final-source-and-two-accepted-reports-20261101/binary-count-forest-accepted-private-report'
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def j(p): return json.loads(Path(p).read_text())
def save(n,v): (D/n).write_text(json.dumps(v,indent=2)+'\n')
records={}
def check(p,info):
 p=Path(p); actual={'sha256':h(p),'bytes':p.stat().st_size}
 assert actual['sha256']==(info if isinstance(info,str) else info['sha256']),(str(p),'hash')
 if isinstance(info,dict) and 'bytes' in info: assert actual['bytes']==info['bytes'],str(p)
 records[str(p)]=actual
def manifest(root):
 m=j(root/'MANIFEST.json'); entries=m['files']
 for rel,info in entries.items(): check(root/rel,info)
 return len(entries)
assert h(P/'MANIFEST.json')=='29003bfde04b52729f0717e5b86d57dc9e64804a4b16bed767e9a6a6e5444e4c'
n=manifest(P); assert n==140
seal=j(P/'SEAL.json')
for name,key in [('MANIFEST.json','manifest_sha256'),('SHA256SUMS','sha256sums_sha256'),('ready.json','ready_sha256'),('HANDOFF.md','handoff_sha256'),('receipt.json','receipt_sha256'),('preview.pdf','preview_sha256')]: check(P/name,seal[key])
sumlines=(P/'SHA256SUMS').read_text().splitlines()
for line in sumlines:
 digest,rel=line.split('  ',1);check(P/rel,digest)
actual={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
assert actual==set(j(P/'MANIFEST.json')['files'])|{'MANIFEST.json','SHA256SUMS','SEAL.json'}
for p,info in j(O/'forest-report-edit-01/bound-inputs.json').items(): check(p,info)
a=j(P/'custody/authority-inputs.json')
for p,info in a['files'].items():check(p,info)
decision=P/'payload/report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/authority/ROOT-binary-count-forest-decision.json'
assert h(decision)=='5d5eef546da0f6022bb407461299841f856289cfb9b56dc491416146a2edf536'
for rev in j(decision)['data_reviews']:
 root=Path(rev['review']['path']).parent
 manifest(root)
 for name,key in [('MANIFEST.json','manifest_sha256'),('SHA256SUMS','sha256sums_sha256')]:
  rs=j(root/'SEAL.json')
  if key in rs:check(root/name,rs[key])
 assert rev['verdict']=='PASS' and rev['accuracy_verdict']=='PASS' and rev['full_scope']
for info in j(P/'custody/dependency-graph.json')['original_all_files'].values():check(info['path'],info)
cov=j(P/'custody/pdf-coverage-reuse.json')
for info in [cov['original']]+cov['selected_by']+cov['full_paired_page_coverage']:check(info['path'],info)
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0'
def git(repo,*args): return subprocess.check_output(['git','-C',str(repo),*args],env=env)
source=[]
for rel,info in j(O/'forest-report-edit-01/immutable-source-objects.json').items():
 data=git(info['recovery'][2],'show',info['commit']+':'+rel)
 assert hashlib.sha256(data).hexdigest()==info['sha256'] and len(data)==info['bytes']
 source.append(rel)
protected=j('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
for rel,digest in protected['files'].items():check(R/rel,digest)
assert len(protected['files'])==476
staged=git(R,'diff','--cached','--name-only','-z').decode().split('\0');staged=[x for x in staged if x]
assert not set(staged)&set(protected['files'])
H=Path('/home/sgusev/repo/minlp-bench')
head=git(H,'rev-parse','HEAD').decode().strip()
assert head=='255831890a6a446257916e8f9e2df039976a9456'
assert not git(H,'status','--porcelain=v1','--untracked-files=all')
owned=j(O/'forest-owned.json');assert len(owned)==len(set(owned))==47
for rel in owned:
 p=R/rel
 for q in [p,*p.parents]:
  assert not q.is_symlink(),q
 assert p.is_file() and p.resolve().is_relative_to(R)
prepared=j(O/'forest-application-01/prepared.json'); applied=j(O/'forest-application-01/applied.json')
mapping=j(P/'payload-application-map.json')['payload_files'];assert len(mapping)==37
wrapper='report/chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455.tex'
for m in mapping:
 rel=m['relative_destination']; assert m['operation']=='CREATE_ONLY'
 assert prepared[rel]['before'] is None
 check(m['source']['path'],m['source']);check(O/'forest-application-01/postimages'/rel,m['postimage_sha256'])
 assert applied[rel]==m['postimage_sha256']
 if rel!=wrapper:check(R/rel,m['postimage_sha256'])
ed=O/'forest-report-edit-01'
diffs={}
for rel in ['report/main.tex','report/topics/binary-count-forest.tex',wrapper]:
 before=(ed/'preimages'/rel).read_text();after=(ed/'postimages'/rel).read_text()
 assert (R/rel).read_text()==after
 if rel!=wrapper:assert git(R,'show','HEAD:'+rel)==before.encode()
 diffs[rel]=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='before/'+rel,tofile='after/'+rel))
b=(ed/'preimages/report/topics/binary-count-forest.tex').read_bytes()
anchor=b'\\input{results/scip-binary-count-forest}\n';ins=b'\\input{chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455}\n'
assert b.count(anchor)==1 and (R/'report/topics/binary-count-forest.tex').read_bytes()==b.replace(anchor,anchor+ins)
b=(ed/'preimages/report/main.tex').read_bytes();a=(R/'report/main.tex').read_bytes()
assert b.count(b'\\input{data/twelfth-publication-20261101/current-conclusion-status}')==1
assert a==b.replace(b'\\input{data/twelfth-publication-20261101/current-conclusion-status}',b'\\input{data/forest-publication-20261101/current-conclusion-status}')
for rel,info in j(P/'application-guards.json')['original_body_guards'].items():
 if rel!='topics/binary-count-forest.tex':check(R/'report'/rel,info)
main=(R/'report/main.tex').read_text();pre=main.split('\\begin{document}')[0]
preview=(O/'forest-report-preview-01/wrapper.tex').read_text();assert preview.split('\\begin{document}')[0]==pre
assert hashlib.sha256(pre.encode()).hexdigest()=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
assert r'\hyperref[ch:topic-binary-count-forest]{Binary interaction-count forests} & Off & Off \\' in (R/'report/chapters/features.tex').read_text()
def uncomment(t):return re.sub(r'(?<!\\)%[^\n]*','',t)
visits=[];edges=[];stack=[]
def walk(p):
 assert p not in stack,('include-cycle',p)
 assert p.resolve().is_relative_to(R/'report') and not p.is_symlink(),p
 stack.append(p);visits.append(p)
 t=uncomment(p.read_text())
 for m in re.finditer(r'\\(?:input|include)\{([^{}]+)\}',t):
  target=R/'report'/m[1]
  if not target.suffix:target=target.with_suffix('.tex')
  edges.append([str(p.relative_to(R)),m[1]])
  walk(target)
 stack.pop()
walk(R/'report/main.tex')
counts=collections.Counter(str(p.relative_to(R)) for p in visits)
assert counts['report/topics/binary-count-forest.tex']==1 and counts[wrapper]==1
advice='report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/current-integration-advice.tex'
assert counts[advice]==1 and counts[advice.replace('current-integration-advice','advice')]==0
assert counts[advice.replace('current-integration-advice','original-component')]==0
assert counts['report/data/forest-publication-20261101/current-conclusion-status.tex']==1
assert counts['report/data/twelfth-publication-20261101/current-conclusion-status.tex']==0
labels=collections.defaultdict(list)
for p in visits:
 for lab in re.findall(r'\\label\{([^}]+)\}',uncomment(p.read_text())):labels[lab].append(str(p.relative_to(R)))
# pdfpages addtotoc creates its label, outside a literal label command.
labels['sec:bcf-b4-41283635455-original'].append(wrapper+' [addtotoc]')
for lab in j(P/'application-guards.json')['labels']:assert len(labels[lab])==1,(lab,labels[lab])
for p in sorted((R/'report').rglob('*.tex')):
 if p in visits:continue
 # Stored originals can carry identical historical labels, but must not be active.
 if '41283635455' in p.read_text(errors='replace') and 'current-integration-advice' in p.read_text(errors='replace'):
  assert p==R/wrapper or not counts[str(p.relative_to(R))]
modified=git(R,'diff','--name-only','-z').decode().strip('\0').split('\0')
untracked=git(R,'ls-files','--others','--exclude-standard','-z').decode().strip('\0').split('\0')
unowned=set(modified+untracked)-set(owned)-set(protected['files'])-{''}
assert not unowned,sorted(unowned)
assert not staged,staged
assert h(R/'report/main.pdf')=='77ece969ec4205751a36fa8052d52794deaa13a65a73a81ed3fd31463ad702e2'
merge=j(O/'commands/twelfth-readback/stdout');assert merge['state']=='MERGED'
save('verified-inputs.json',records)
save('actual-diffs.json',diffs)
save('active-include-graph.json',{'counts':dict(counts),'edges':edges,'affected_labels':{k:labels[k] for k in j(P/'application-guards.json')['labels']},'duplicate_labels_literal_active':{k:v for k,v in labels.items() if len(v)>1}})
save('source-ownership.json',{'R_HEAD':git(R,'rev-parse','HEAD').decode().strip(),'R_branch':git(R,'branch','--show-current').decode().strip(),'owned':owned,'protected_count':476,'protected_unstaged':True,'H_head':head,'H_clean':True,'staged':staged,'other_modified_or_untracked_beyond_protected':sorted(unowned),'source_objects':source,'preamble_sha256':hashlib.sha256(pre.encode()).hexdigest(),'historical_main_pdf_sha256':h(R/'report/main.pdf'),'twelfth_merge':merge})
print(json.dumps({'verified_paths':len(records),'proposal_manifest_entries':n,'exact_initial_creates':len(mapping),'current_owned_paths':len(owned),'protected':476,'source_objects':len(source),'active_tex_files':len(visits),'active_duplicates':{k:v for k,v in labels.items() if len(v)>1},'all_assertions':'PASS'},indent=2))

