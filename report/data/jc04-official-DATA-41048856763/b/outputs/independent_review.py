"""Independent standard-library saved-record DATA review; no native execution."""
from pathlib import Path
import collections, contextlib, csv, hashlib, importlib.util, json, math, os, shutil, subprocess, tarfile
from fractions import Fraction

O=Path(__file__).resolve().parent
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
A=P/'download/bench-41048856763'
H=P/'intake/harness/255831890a6a446257916e8f9e2df039976a9456'
PUB=O/'published636/report'
D=PUB/'data/scip-shared-scalar-graphs/41048856763'
def load(p):return json.loads(p.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,v):(O/n).write_text(json.dumps(v,indent=2,sort_keys=True,allow_nan=False)+'\n')
def rows(p):return list(csv.DictReader(p.open(newline='')))
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
checks={}
def check(n,v):
 checks[n]=bool(v)
 if not v:raise AssertionError(n)
def f(x):
 try:y=float(x)
 except (TypeError,ValueError):return None
 return y if math.isfinite(y) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def gap(x,y):
 if x is None or y is None:return 1.0
 if abs(x-y)<=tol(y):return 0.0
 return 1.0 if x*y<0 else abs(x-y)/max(abs(x),abs(y))
def classify(r,ref):
 st=r.get('status');kill=bool(r.get('killed'));sgn=-1 if ref['objsense']=='max' else 1
 if st=='error' or st is None and not kill:return 'error'
 pb,db,obj,bnd=map(f,[ref['primalbound'],ref['dualbound'],r.get('objective'),r.get('bound')])
 try:inf=sgn*float(ref['dualbound'])==math.inf
 except (TypeError,ValueError):inf=False
 if st=='infeasible' and pb is not None or inf and obj is not None:return 'wrong'
 if pb is not None and bnd is not None and sgn*bnd>sgn*pb+tol(pb):return 'wrong'
 if db is not None and obj is not None and sgn*obj<sgn*db-tol(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if kill else 'unverified'
  if obj is None or sgn*obj>sgn*pb+tol(pb):return 'wrong'
  return 'limit' if kill else 'solved'
 if st=='infeasible':return 'limit' if kill else 'solved' if inf else 'unverified'
 return 'limit'
def direction(b,c,sgn):
 b,c=f(b),f(c)
 if b is None and c is None:return 'missing'
 if b is None:return 'better'
 if c is None:return 'worse'
 delta=sgn*(c-b)
 return 'better' if delta < -tol(b) else 'worse' if delta > tol(b) else 'same'
def sgm(v):return math.exp(sum(math.log(1+x) for x in v)/len(v))-1 if v else None
def metric(ns,raw,table):
 lost=[n for n in ns if table[n]['base_class'] in ('solved','unverified') and table[n]['cand_class'] not in ('solved','unverified')]
 gained=[n for n in ns if table[n]['cand_class'] in ('solved','unverified') and table[n]['base_class'] not in ('solved','unverified')]
 common=[n for n in ns if all(table[n][a+'_class'] in ('solved','unverified') for a in ['base','cand'])]
 out={'n':len(ns),'gained':gained,'lost':lost,'net':len(gained)-len(lost),'both_finished':len(common)}
 for kind in ['csv','raw']:
  time=lambda n,a:float(table[n][a+'_time']) if kind=='csv' else raw[n,a]['wall']
  v={a:sgm([time(n,a) if table[n][a+'_class'] in ('solved','unverified') else 60 for n in ns]) for a in ['base','cand']}
  both={a:sgm([time(n,a) for n in common]) for a in ['base','cand']}
  out[kind]={'sgm':v,'ratio':v['cand']/v['base'],'both_sgm':both,'both_ratio':both['cand']/both['base'] if both['base'] else None,'strict_slowdowns':[n for n in ns if Fraction(str(time(n,'cand')))>2*Fraction(str(time(n,'base'))) and Fraction(str(time(n,'cand')))-Fraction(str(time(n,'base')))>5]}
 out['finished']={a:sum(table[n][a+'_class'] in ('solved','unverified') for n in ns) for a in ['base','cand']}
 out['borderline']=[n for n in lost+gained if any(table[n][a+'_class'] in ('solved','unverified') and float(table[n][a+'_time'])>55 for a in ['base','cand'])]
 return out

ref={r['name']:r for r in csv.DictReader((P/'intake/reference/instancedata.csv').open(),delimiter=';')}
csvrows=rows(A/'instances.csv');table={r['instance']:r for r in csvrows};names=sorted(table)
lines=(A/'results.jsonl').read_bytes().splitlines(keepends=True);recs=[json.loads(b) for b in lines];raw={(r['name'],r['arm']):r for r in recs}
full=[s for s in (H/'sets/full.txt').read_text().splitlines() if s and not s.startswith('#')]
check('1609 unique CSV and 3218 unique raw exact full set',len(csvrows)==len(table)==len(full)==len(set(full))==1609 and len(raw)==len(recs)==3218 and set(names)==set(full) and set(raw)=={(n,a) for n in names for a in ['base','cand']})
run=load(A/'run.json');origin=P/'intake/origin40779254550';orun=load(origin/'run.json')
check('exact profile',(run['arms']['base']['sha'],run['arms']['cand']['sha'],run['bench_commit'],run['set'],run['time_limit'],run['workers'],run['cpus'],run['memory_mb'],run['shift'],run['results_recipe'])==('ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','8cb2898625bb82136e9276f7037ace461912f7fb','255831890a6a446257916e8f9e2df039976a9456','full',60,24,None,16000,1,'ec76801e5129'))
check('sole exact option and cached BASE',run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'separating/sharedscalar/enabled':'TRUE'} and run['arms']['base']['build'] is None and bool(run['base_reused_from']) and orun['base_reused_from'] is None)
check('canonical five equal published originals',all((A/n).read_bytes()==(D/n).read_bytes() for n in ['run.json','results.jsonl','instances.csv','report.md','summary.json']))
cells=0;classsets={a:collections.defaultdict(list) for a in ['base','cand']};tails=[];pairs=[];quality=[];adverse=[];favorable=[]
for n in names:
 row=table[n];rr=ref[n]
 for k,rk in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
  check('reference CSV '+n+' '+k,row[k]==rr[rk]);cells+=1
 p={'instance':n,'csv':row,'reference':rr,'base':raw[n,'base'],'cand':raw[n,'cand']}
 for a in ['base','cand']:
  r=raw[n,a];cl=classify(r,rr);classsets[a][cl].append(n)
  expected={'class':cl,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'gap':round(gap(f(r['objective']),f(r['bound'])),6) if cl=='limit' else None,'nodes':r['nodes']}
  for k,v in expected.items():
   check('raw CSV '+n+' '+a+' '+k,row[a+'_'+k]==('' if v is None else str(v)));cells+=1
  if 'output_tail' in r:tails.append({'name':n,'arm':a,'tail':r['output_tail']})
 reasons=[];b,c=raw[n,'base'],raw[n,'cand'];sgn=-1 if rr['objsense']=='max' else 1
 if any(row[a+'_class']=='limit' for a in ['base','cand']):
  q={'instance':n,'incumbent':direction(b['objective'],c['objective'],sgn),'bound':direction(b['bound'],c['bound'],-sgn),'paired':all(row[a+'_class']=='limit' for a in ['base','cand'])}
  quality.append(q)
  for k,label in [('incumbent','final_limit_incumbent_worse'),('bound','final_limit_bound_worse')]:
   if q[k]=='worse':reasons.append(label)
 if row['base_class'] in ('solved','unverified') and row['cand_class'] not in ('solved','unverified'):reasons.append('lost_finish')
 if Fraction(str(c['wall']))-Fraction(str(b['wall']))>5:reasons.append('uncapped_raw_wall_increase_over5s')
 if f(b['nodes']) is not None and f(c['nodes']) is not None and c['nodes']>b['nodes']:reasons.append('nodes_increase')
 if b['status']!=c['status']:reasons.append('status_change_requires_review')
 if c['killed'] and not b['killed']:reasons.append('new_hard_kill')
 if row['cand_class'] in ('wrong','error'):reasons.append('candidate_'+row['cand_class'])
 if any(r['rc']!=0 or r['killed'] or r['status'] in (None,'error') for r in [b,c]):reasons.append('process_risk_in_either_arm')
 p['adverse_reasons']=sorted(reasons);pairs.append(p)
 if reasons:adverse.append(p)
 if c['wall']<b['wall'] or any(q0['instance']==n and 'better' in (q0['incumbent'],q0['bound']) for q0 in quality):favorable.append(p)
check('25744 CSV fields',cells==25744)
basecurrent=[x for x in lines if json.loads(x)['arm']=='base'];basethen=[x for x in (origin/'results.jsonl').read_bytes().splitlines(keepends=True) if json.loads(x)['arm']=='base']
check('1609 BASE original line bytes',len(basecurrent)==1609 and basecurrent==basethen)
check('1609 BASE full objects',{json.loads(x)['name']:json.loads(x) for x in basecurrent}=={json.loads(x)['name']:json.loads(x) for x in basethen})
otable={r['instance']:r for r in rows(origin/'instances.csv')};basecols=['instance','ref_primal','ref_dual']+[k for k in csvrows[0] if k.startswith('base_')]
check('16090 BASE reference CSV cells',len(basecols)==10 and all(table[n][k]==otable[n][k] for n in names for k in basecols))
check('four canonical self originals',all((origin/n).read_bytes()==(P/'intake/canonical40779254550'/n).read_bytes() for n in ['run.json','summary.json','instances.csv','report.md']))
check('BASE profile and self source',all(run[k]==orun[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','host','shift','results_recipe','bench_commit']) and run['base_reused_from']['measured']==orun['finished'] and all(orun['arms'][a]['sha']==run['arms']['base']['sha'] and orun['arms'][a]['opts']=={} for a in ['base','cand']))
cohort=(P/'intake/prospective9.txt').read_text().splitlines()
check('predeclared fixed cohort',len(cohort)==9 and [n+'.nl' for n in cohort]==load(P/'intake/source-packet/cohort-binding.json')['structural_expected_names'])
metrics={k:metric(ns,raw,table) for k,ns in [('full1609',names),('prospective9',cohort),('target',['waterno2_06'])]}
oraw={(r['name'],r['arm']):r for r in map(json.loads,(origin/'results.jsonl').read_text().splitlines())}
metrics['self_full']=metric(names,oraw,otable);metrics['self_nine']=metric(cohort,oraw,otable)
def qsummary(ns):
 qq=[q for q in quality if q['paired'] and q['instance'] in ns];nn=[q['instance'] for q in qq];known=[n for n in nn if f(ref[n]['primalbound']) is not None]
 out={'instances':len(nn),'with_reference':len(known),'incumbent_change':dict(collections.Counter(q['incumbent'] for q in qq)),'bound_change':dict(collections.Counter(q['bound'] for q in qq))}
 out['incumbents']=[sum(f(raw[n,a]['objective']) is not None for n in nn) for a in ['base','cand']]
 avg=lambda v:sum(v)/len(v) if v else None
 for k,field,ns2 in [('final_gap','bound',nn),('primal_gap','primalbound',known),('dual_gap','primalbound',known)]:
  out[k]=[avg([gap(f(raw[n,a]['objective' if k!='dual_gap' else 'bound']),f(raw[n,a]['bound']) if k=='final_gap' else f(ref[n][field])) for n in ns2]) for a in ['base','cand']]
 return out
qs={k:qsummary(ns) for k,ns in [('full1609',names),('prospective9',cohort),('target',['waterno2_06'])]}
check('exact original paired limit summary',qs['full1609']==load(A/'summary.json')['limits'])
prepared=load(P/'analysis/all-adverse-union.json')
check('all adverse identities and exact reasons', {x['instance']:x['adverse_reasons'] for x in adverse}=={x['instance']:sorted(x['reasons']) for x in prepared})
check('331 adverse and 268 favorable',len(adverse)==331 and len(favorable)==268)
check('all server counters absent',all(not any(any(t in k.lower() for t in ['lp','activat','load_time']) for k in r) for r in recs))
save('all-pairs.json',pairs);save('all-adverse.json',adverse);save('all-favorable.json',favorable);save('all-quality.json',quality);save('all-original-tails.json',tails);save('metrics.json',metrics);save('quality-summary.json',qs)

# Validate every archived source blob without using a mutable solver checkout.
archives={}
for commit,count in [(run['arms']['base']['sha'],2928),(run['arms']['cand']['sha'],2931)]:
 src=P/'intake/solver-source'/commit;tree={line.split('\t',1)[1]:line.split()[2] for line in (src/'tree.txt').read_text().splitlines() if line.split()[1]=='blob'}
 archive={}
 with tarfile.open(src/'source.tar.gz','r:gz') as t:
  for member in t:
   if member.isfile() or member.issym():
    b=member.linkname.encode() if member.issym() else t.extractfile(member).read();archive[member.name]={'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),'sha256':sha(b),'bytes':len(b)}
 check('archive '+commit,len(archive)==len(tree)==count and all(archive[n]['git_blob']==blob for n,blob in tree.items()))
 check('commit object '+commit,hashlib.sha1(b'commit '+str((src/'commit.txt').stat().st_size).encode()+b'\0'+(src/'commit.txt').read_bytes()).hexdigest()==commit)
 archives[commit]=archive
save('full-source-archive-blobs.json',archives)
changed=[n for n in set(archives[run['arms']['base']['sha']])|set(archives[run['arms']['cand']['sha']]) if archives[run['arms']['base']['sha']].get(n)!=archives[run['arms']['cand']['sha']].get(n)]
check('exact six changed source paths',len(changed)==6)
for commit in archives:
 for p in (P/'intake/solver-source'/commit/'changed').rglob('*'):
  if p.is_file():check('changed blob '+commit+' '+str(p),sha(p.read_bytes())==archives[commit][str(p.relative_to(P/'intake/solver-source'/commit/'changed'))]['sha256'])
save('changed-source-paths.json',sorted(changed))
for p in H.rglob('*'):
 if p.is_file():check('harness Git blob '+str(p.relative_to(H)),p.read_bytes()==git(Path('/home/sgusev/repo/minlp-bench'),'show',run['bench_commit']+':'+str(p.relative_to(H))))
check('reference pin',sha((P/'intake/reference/instancedata.csv').read_bytes())==next(l.split()[0] for l in (H/'data/minlplib.sha256').read_text().splitlines() if l.endswith('  instancedata.csv')))

# Report-only harness replay. Import has no producer side effects; entry point is not run.
replay=O/'harness-replay';replay.mkdir()
for n in ['run.json','results.jsonl']:shutil.copyfile(A/n,replay/n)
spec=importlib.util.spec_from_file_location('b_readonly_harness',H/'bench.py');bench=importlib.util.module_from_spec(spec);spec.loader.exec_module(bench);bench.DATA=P/'intake/reference'
with (O/'harness-replay.log').open('w') as log,contextlib.redirect_stdout(log):bench.report(replay)
check('three generated originals byte equality',all((replay/n).read_bytes()==(A/n).read_bytes() for n in ['summary.json','instances.csv','report.md']))
save('checks.json',checks)
summary={'checks_passed':len(checks),'csv_fields':cells,'raw_records':len(recs),'base_raw_byte_records':len(basecurrent),'base_reference_csv_cells':16090,'classes':{a:{k:len(v) for k,v in classsets[a].items()} for a in classsets},'wrong_error_sets':{a:{k:classsets[a][k] for k in ['wrong','error']} for a in classsets},'adverse':len(adverse),'favorable':len(favorable),'reason_counts':dict(collections.Counter(s for p in adverse for s in p['adverse_reasons'])),'tail_records':len(tails),'metrics':metrics,'quality':qs,'source_blobs':{c:len(v) for c,v in archives.items()},'changed_source_paths':sorted(changed),'canonical_hashes':{n:sha((A/n).read_bytes()) for n in ['run.json','results.jsonl','summary.json','report.md','instances.csv']}}
save('independent-results.json',summary)
print(json.dumps({k:v for k,v in summary.items() if k not in ['metrics','quality']},indent=2))
