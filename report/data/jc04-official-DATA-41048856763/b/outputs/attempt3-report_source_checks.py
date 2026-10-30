"""Read-only immutable report/source/provenance and native-log checks."""
from pathlib import Path
import collections,csv,difflib,gzip,hashlib,json,math,re,subprocess,tarfile
from fractions import Fraction
O=Path(__file__).resolve().parent
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763')
Q=P.parent/'report-proposal-41048856763'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
PUB=O/'published636/report';D=PUB/'data/scip-shared-scalar-graphs/41048856763'
def load(p):return json.loads(p.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,v):(O/n).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
checks={};details={}
def check(n,v):
 checks[n]=bool(v)
 if not v:raise AssertionError(n)
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
cache={}
def prefetch(specs):
 specs=sorted(set(specs)-set(cache))
 if not specs:return
 result=subprocess.run(['git','-C',str(R),'cat-file','--batch'],input=('\n'.join(specs)+'\n').encode(),stdout=subprocess.PIPE,check=True).stdout
 pos=0
 for spec in specs:
  end=result.index(b'\n',pos);header=result[pos:end].split();size=int(header[2]);pos=end+1
  cache[spec]=(header[0].decode(),result[pos:pos+size]);pos+=size+1
 check('batch complete '+str(len(specs)),pos==len(result))
def imm(commit,path):
 spec=commit+':'+path
 if spec not in cache:prefetch([spec])
 return cache[spec][1]
commit='636ec0144a52910bc9a98f7e78457dd47e7ba715'
gate=load(PUB/'data/measurement-followup-3db-integration/root-integration.json')
check('ROOT actual gate exact',sha((PUB/'data/measurement-followup-3db-integration/root-integration.json').read_bytes())=='ba393a6f4468f99acc35aa58107fca07b8de6a410c34fed0dc3eec872fd335b1')
check('published PDF exact',sha((PUB/'main.pdf').read_bytes())=='b87bf452afb596b499eae400a16537dad9f73decfc9d0cb3692ead0195dd7d11' and (PUB/'main.pdf').stat().st_size==4929057)
manifest=load(PUB/'data/measurement-followup-3db-integration/r2/publication-inputs.json')
check('R2 input manifest exact',sha((PUB/'data/measurement-followup-3db-integration/r2/publication-inputs.json').read_bytes())=='4e7994a72e90937e77e68a39fcee60a77e29162039f882524de7cc45e3d67ad2')
bound={}
for key in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for p,h in manifest[key].items():
  if p in bound:check('manifest duplicate '+p,bound[p]==h)
  bound[p]=h
prefetch([commit+':'+p for p in bound])
for p,h in bound.items():check('publication Git input '+p,sha(imm(commit,p))==h)
for vote in gate['two_fresh_whole_actual_reviews']:
 check('whole R2 vote '+vote['role'],vote['verdict']=='PASS' and vote['full_scope'])
 for key in ['receipt','review']:
  e=vote[key];check('whole R2 '+vote['role']+' '+key,sha(imm(commit,e['path']))==e['sha256'])
details['publication_unique_bound_inputs']=len(bound)

# The old private verifier deliberately binds a pre-application worktree status.
# Verify its immutable packet and application outputs, never the mutable worktree.
pm=load(Q/'packet-manifest.json');actual={str(p.relative_to(Q)) for p in Q.rglob('*') if p.is_file()}-set(pm['excluded_to_avoid_self_reference'])
check('complete proposal membership',actual=={e['path'] for e in pm['files']})
for e in pm['files']:check('proposal seal '+e['path'],sha((Q/e['path']).read_bytes())==e['sha256'] and (Q/e['path']).stat().st_size==e['bytes'])
app=load(Q/'application-manifest.json')
for e in app['files']:
 b=(Q/e['source']).read_bytes();check('application source '+e['destination'],sha(b)==e['sha256'])
 if e['destination']=='report/chapters/shared-scalar-graphs.tex':
  current=imm(commit,e['destination']);prefix=b.split(b'% Append-only completed observation checkpoint;')[0]
  check('ROOT owner preserves full historical prefix',current.startswith(prefix))
  (O/'ROOT-owner-integration.diff').write_text(''.join(difflib.unified_diff(b.decode().splitlines(True),current.decode().splitlines(True),fromfile='proposal',tofile='published636')))
  details['ROOT_owner_delta']='Registry context and evidence typography, independently read; exact result/theory/implementation leaves unchanged.'
 else:check('application published '+e['destination'],imm(commit,e['destination'])==b)
check('author result leaf unchanged',(Q/'proposed/report/results/scip-jc04-41048856763.tex').read_bytes()==(PUB/'results/scip-jc04-41048856763.tex').read_bytes())
for e in app['unchanged_context_preimages']:check('unchanged context '+e['path'],sha(imm(commit,e['path']))==e['sha256'])

coverage=load(D/'provenance/evidence-coverage.json')['files']
check('372 coverage members',len(coverage)==372 and {e['benchmark_relative_path'] for e in coverage}==set(load(O/'initial-inputs.json')))
for e in coverage:
 b=(P/e['benchmark_relative_path']).read_bytes();check('coverage original '+e['benchmark_relative_path'],sha(b)==e['original']['sha256'])
 if 'destination' in e:check('coverage published '+e['benchmark_relative_path'],imm(commit,e['destination'])==b)
trans=load(D/'provenance/transitive-original-bindings.json')['sets'];archives=load(O/'full-source-archive-blobs.json')
check('all preflight upstream entries',len(trans['ROOT_preflight3902'])==3902 and len(trans['original_upstream316'])==316)
entries=sum(trans.values(),[])
refs=[]
for rel in ['provenance/published-antecedents.json.gz','provenance/baseline-context.json.gz']:refs+=json.loads(gzip.decompress((D/rel).read_bytes()))['refs']
prefetch([e['commit']+':'+e['path'] for e in entries+refs if e['disposition'].startswith('immutable-published-Gitref')])
for i,e in enumerate(entries):
 if 'destination' in e:b=imm(commit,e['destination'])
 elif e['disposition'].startswith('immutable-published-Gitref'):
  b=imm(e['commit'],e['path'])
  if 'gzip' in e['disposition']:b=gzip.decompress(b)
 else:
  check('archive reference '+str(i),archives[e['commit']][e['path']]['sha256']==e['sha256'] and archives[e['commit']][e['path']]['git_blob']==e['git_blob']);continue
 check('transitive bytes '+str(i),sha(b)==e['sha256'])
for i,e in enumerate(refs):
 blob,b=cache[e['commit']+':'+e['path']]
 check('antecedent reference '+str(i),blob==e['git_blob'] and sha(b)==e['sha256'] and len(b)==e['bytes'])
 if e in refs[-24:]:
  p=O/'baseline-context'/e['path'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
details['antecedent_refs']=len(refs);details['transitive_entries']=len(entries)

for c in archives:
 d=P/'intake/solver-source'/c
 check('source tree immutable '+c,(d/'tree.txt').read_bytes()==subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','ls-tree','-r','--full-tree',c]))
base='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
bm=load(P/'intake/source-packet/baseline-source-manifest.json')
check('all 2928 qualified BASE source hashes',len(bm)==2928 and all(archives[base][e['path']]['git_blob']==e['blob'] and archives[base][e['path']]['sha256']==e['sha256'] for e in bm))

# Independently check every generated full/quality table cell against own pairs.
pairs=load(O/'all-pairs.json');pairmap={p['instance']:p for p in pairs};quality={q['instance']:q for q in load(O/'all-quality.json')}
def esc(v):return str(v).replace('_',r'\_')
def val(v):return '--' if v is None or v=='' else esc(v)
def pair(b,c):return r'\shortstack[l]{'+val(b)+r'\\'+val(c)+'}'
def gap(a,b):
 if a is None or b is None:return 1.0
 if abs(a-b)<=1e-6+1e-4*max(1,abs(b)):return 0.0
 return 1.0 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
for table in ['all1609-cost','all1609-values','all804-quality']:
 actual=[s for s in (D/'tables'/f'{table}.tex').read_text().splitlines() if s.startswith(r'\path{')];expected=[]
 for p in pairs:
  n=p['instance'];b,c=p['base'],p['cand'];row=p['csv'];prefix=r'\path{'+n+'} & '
  if table=='all1609-cost':cols=[pair(row['base_class'],row['cand_class']),pair(b['status'],c['status']),pair(b['wall'],c['wall']),pair(b['solver_time'],c['solver_time']),pair(b['nodes'],c['nodes']),pair(str(b['rc'])+'/'+str(b['killed']),str(c['rc'])+'/'+str(c['killed']))]
  elif table=='all1609-values':cols=[pair(b['objective'],c['objective']),pair(b['bound'],c['bound']),pair(gap(b['objective'],b['bound']) if row['base_class']=='limit' else None,gap(c['objective'],c['bound']) if row['cand_class']=='limit' else None)]
  else:
   if n not in quality:continue
   q=quality[n];cols=[p['reference']['objsense'],pair(row['base_class'],row['cand_class']),q['incumbent'],q['bound'],pair(gap(b['objective'],b['bound']) if row['base_class']=='limit' else None,gap(c['objective'],c['bound']) if row['cand_class']=='limit' else None)]
  expected.append(prefix+' & '.join(cols)+r'\\')
 check('every generated '+table+' row',actual==expected);details[table+'_rows']=len(actual)
for p in pairs:
 for a in ['base','cand']:
  r=p[a]
  if 'output_tail' in r:check('exact published tail '+p['instance']+' '+a,(D/'tails'/f"{p['instance']}-{a}.txt").read_text()==r['output_tail']+'\n')
author=load(D/'independent-audit/all-paired-observations.json')
for e in author:
 p=pairmap[e['instance']]
 check('published paired original objects '+e['instance'],e['base_raw']==p['base'] and e['cand_raw']==p['cand'] and e['csv']==p['csv'] and e['reference']==p['reference'] and sorted(e['reasons'])==p['adverse_reasons'])

# Parse all saved OFF controls separately from the prepared extractor.
S=P/'intake/source-packet';local={}
lp_labels=['primal LP','dual LP','lex dual LP','barrier LP','resolve instable','diving/probing LP','strong branching']
def parse_local(path):
 t=path.read_text();out={}
 for label in ['SCIP Status','Solving Nodes','Primal Bound','Dual Bound']:
  m=re.search(r'^'+label+r'\s*:\s*(.*)$',t,re.M);out[label]=m.group(1) if m else None
 out['LP']={}
 for label in lp_labels:
  m=re.search(r'^\s*'+re.escape(label)+r'\s*:\s*([\d.]+)\s+(\d+)\s+(\d+)',t,re.M)
  if not m:raise AssertionError((path,label))
  out['LP'][label]=[int(m[2]),int(m[3])]
 return out
for model in ['waterno2_06','nuclearva']:
 logs=[parse_local(S/f'{model}-{arm}-{i}.log') for arm in ['baseline','off'] for i in [1,2,3]]
 check('six full native control contracts '+model,all(v==logs[0] for v in logs));local[model]=logs
local['ON']=parse_local(S/'activation-ordinary.log');local['nonmatch']=parse_local(S/'nonmatch.log')
check('ON saved lower dual',float(local['ON']['Dual Bound'].split()[0])<float(local['waterno2_06'][0]['Dual Bound'].split()[0]))
check('ON more dual LP work',local['ON']['LP']['dual LP']==[56,17973] and local['waterno2_06'][0]['LP']['dual LP']==[54,17962])
save('independent-local-controls.json',local)

# Exact polynomial checks corroborate, and do not replace, the symbolic proofs.
math_checks=0
for a,b in [(Fraction(-3),Fraction(-1)),(Fraction(-2),Fraction(3)),(Fraction(0),Fraction(4,5)),(Fraction(1),Fraction(3))]:
 for i in range(21):
  x=a+(b-a)*Fraction(i,20);v=x*x;t=x*x*x
  check('signed lower factor '+str(math_checks),t-a*v==(x-a)*x*x and t-a*v>=0);math_checks+=1
  check('signed upper factor '+str(math_checks),b*v-t==(b-x)*x*x and b*v-t>=0);math_checks+=1
check('exact aggregate counterexample',Fraction(3)*Fraction(float(1/3))!=1 and 3*float(1/3)==1)
check('stored endpoint differs from decimal',Fraction(float(.8))!=Fraction(4,5))
details['exact_factor_checks']=math_checks
save('report-source-checks.json',{'checks':checks,'details':details,'status':'PASS'})
print(json.dumps({'status':'PASS','checks':len(checks),'details':details},indent=2))
