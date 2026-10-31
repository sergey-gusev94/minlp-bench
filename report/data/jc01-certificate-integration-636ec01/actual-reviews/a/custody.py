from pathlib import Path
import hashlib,json,gzip,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report'); A=Path(__file__).resolve().parent
P=R/'report/data/jc01-certificate-integration-636ec01/publication-inputs.json'
def sh(b):return hashlib.sha256(b).hexdigest()
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
def load(p):return json.loads(p.read_bytes())
errors=[];out={}
def check(ok,msg):
 if not ok:errors.append(msg)
index={}
for e in git('ls-files','--stage','-z').split(b'\0'):
 if e:
  meta,p=e.split(b'\t');mode,oid,stage=meta.split();index[p.decode()]=oid.decode()
batch=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
cache={}
def blob(oid):
 if oid not in cache:
  batch.stdin.write((oid+'\n').encode());batch.stdin.flush();h=batch.stdout.readline().split();assert h[1]==b'blob',h
  n=int(h[2]);cache[oid]=batch.stdout.read(n);assert batch.stdout.read(1)==b'\n'
 return cache[oid]
pub=load(P); allfiles={}
for key in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for p,h in pub[key].items():
  check(sh((R/p).read_bytes())==h,'working '+p)
  check(p in index and sh(blob(index[p]))==h,'index '+p)
  if p in allfiles:check(allfiles[p]==h,'inconsistent duplicate '+p)
  allfiles[p]=h
 out[key]=len(pub[key])
check(sh(P.read_bytes())=='0f2157126d1ee0c20f1f5b15986962699406b962788965eb6b68dd4e3477ba06','freeze hash')
check(sh((R/'report/main.pdf').read_bytes())==pub['PDF']['sha256'],'PDF hash')
# Complete recoverable storage translations, independently of saved verifiers.
for d in ['jc01-cardinality-anchors','jc01-exact-resource-certificate','jc04-official-DATA-41048856763']:
 base=R/'report/data'/d;t=load(base/'transport.json'); decoded={};actions=collections.Counter(); refs={}
 if d.startswith('jc04'):
  tree={}
  for e in git('ls-tree','-r','-z',t['published_commit']).split(b'\0'):
   if e:
    meta,p=e.split(b'\t');mode,typ,oid=meta.split();tree[p.decode()]=(mode.decode(),oid.decode())
 for e in t['files']:
  action=e.get('action',e.get('transport'));actions[action]+=1
  if action=='immutable-published-Git-reference':
   ref=e['reference'];check(ref['commit']==t['published_commit'],'transport commit');check(tree.get(ref['path'])==(ref['mode'],ref['blob']),'tree ref '+ref['path']);b=blob(ref['blob']);refs[ref['blob']]=1
  else:
   raw=(R/e['published_path']).read_bytes();check(sh(raw)==e['stored_sha256'] and len(raw)==e['stored_bytes'],'stored '+e['published_path']);b=gzip.decompress(raw) if action=='gzip' else raw
  h=e.get('original_sha256',e.get('source_sha256'));n=e.get('original_bytes',e.get('source_bytes'))
  check(sh(b)==h and len(b)==n,'decoded '+e['original_path']);decoded[(e.get('group'),e['original_path'])]=b
 if not d.startswith('jc04'):
  content=load(base/'packet'/('CONTENT.json' if 'exact' in d else 'FINAL-CONTENT.json'));seal=load(base/'packet/SEAL.json')
  for m in [content,seal]:
   for e in m['files']:
    b=decoded[(None,e['path'])];check(sh(b)==e['sha256'] and len(b)==e['bytes'],'inner seal '+d+'/'+e['path'])
  if 'exact' in d:
   ant=json.loads(decoded[(None,'inputs/antecedent/SEAL.json')]);ii=json.loads(decoded[(None,'input-identities.json')]);check(sh(decoded[(None,'inputs/antecedent/SEAL.json')])==ii['antecedent_packet']['original_SEAL_sha256'],'indirect ancestor')
   old=load(R/'report/data/jc01-cardinality-anchors/transport.json')
   for e in old['files']:check(sh(decoded[(None,'inputs/antecedent/'+e['original_path'])])==e['source_sha256'],'ancestor copy '+e['original_path'])
  for leaf in ['report-ready.tex']:
   chap='jc01-exact-resource-certificate.tex' if 'exact' in d else 'jc01-cardinality-anchors.tex';check(decoded[(None,leaf)]==(R/'report/chapters/evidence'/chap).read_bytes(),'scientific leaf '+chap)
 else:
  physical={str(f.relative_to(base)) for f in base.rglob('*') if f.is_file()};check(physical==set(t['package_files'])|{'transport.json'},'physical DATA closure')
  for p,e in t['package_files'].items():
   b=(base/p).read_bytes();check(sh(b)==e['sha256'] and len(b)==e['bytes'],'DATA physical '+p)
 out[d]={'originals':len(t['files']),'actions':dict(actions),'distinct_Git_blobs':len(refs),'physical':sum(f.is_file() for f in base.rglob('*'))}
# Immutable ancestor report objects and append-only event streams.
OLD='636ec0144a52910bc9a98f7e78457dd47e7ba715'
for p in ['report/data/campaign-decisions/measured-decisions.json']:
 old=json.loads(git('show',OLD+':'+p));new=load(R/p);check(new[:len(old)]==old,'matrix objects prefix');out['matrix_counts']=[len(old),len(new)]
p='report/decisions.csv';old=git('show',OLD+':'+p);new=(R/p).read_bytes();check(new.startswith(old),'ledger byte prefix');out['ledger_data_rows']=[len(old.splitlines())-1,len(new.splitlines())-1]
for p in ['report/chapters/evidence/shared-scalar-graphs.tex','report/chapters/evidence/scip-jc04-implementation.tex','report/results/scip-jc04-41048856763.tex','report/data/measurement-followup-3db-integration/root-integration.json']:
 check((R/p).read_bytes()==git('show',OLD+':'+p),'unchanged old '+p)
p='report/chapters/shared-scalar-graphs.tex';check((R/p).read_bytes().startswith(git('show',OLD+':'+p)),'old owner prefix')
for p in ['report/tools/measured_extension.py','report/tools/source_history.py']:
 import re
 a=git('show',OLD+':'+p);b=(R/p).read_bytes();strip=lambda v:re.sub(rb'((?:TRANCHE|HISTORY)_SHA256\s*=\s*)[^\n]+',rb'\1PIN',v);check(strip(a)==strip(b),'algorithm change '+p)
# All protected bytes, and no staging of their user changes.
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json');check(sh(p.read_bytes())==pub['protected_files']['inventory_sha256'],'protected inventory');protected=load(p)['files'];staged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))
for p,h in protected.items():check(sh((R/p).read_bytes())==h and p not in staged,'protected '+p)
out['protected_unchanged_unstaged']=len(protected)
plan=load(R/'report/data/jc01-certificate-integration-636ec01/work-remaining.json');tranche=load(R/'report/data/measured-topic-extension/tranche.json');check(set(plan['accepted_first_admissions'])=={e['feature'] for e in tranche['admissions']},'accepted ports IDs')
for e in plan['families']:
 if e.get('report_leaf'):
  leaf=e['report_leaf'];check(sh((R/leaf['path']).read_bytes())==leaf['sha256'],'plan leaf '+e['family'])
out['plan_families']=len(plan['families']);out['plan_full']=sum(e['full_report_theory_packet'] for e in plan['families']);out['plan_port_classes']={s:dict(collections.Counter(e['ports'][s] for e in plan['families'])) for s in ['discopt','scip']}
out['input_unique_files']=len(allfiles);out['errors']=errors;out['status']='PASS' if not errors else 'FAIL';out['publication_sha256']=sh(P.read_bytes());out['PDF_sha256']=sh((R/'report/main.pdf').read_bytes());(A/'custody.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2));batch.terminate()
