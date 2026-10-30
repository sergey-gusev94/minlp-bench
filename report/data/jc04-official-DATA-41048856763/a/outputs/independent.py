#!/usr/bin/env python3
"""Independent saved-record audit. Standard library only; private outputs only."""
from pathlib import Path
import csv, json, math, hashlib, collections, tarfile, subprocess, sys, os, importlib.util, contextlib, io
from fractions import Fraction as F
O=Path(__file__).resolve().parent
B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763')
I=B/'intake'; A=B/'download/bench-41048856763'; P=O/'published'
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'; CAND='8cb2898625bb82136e9276f7037ace461912f7fb'; H='255831890a6a446257916e8f9e2df039976a9456'
checks=[]
def check(name, condition, detail=None):
 checks.append({'name':name,'pass':bool(condition),'detail':detail})
 if not condition: print('FAILED',name,detail)
def dump(name, obj):
 p=O/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n')
def load(p):return json.loads(p.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(p, delimiter=','):return list(csv.DictReader(p.open(newline=''),delimiter=delimiter))
def finite(x):
 try:v=float(x)
 except (ValueError,TypeError):return None
 return v if math.isfinite(v) else None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def gap(x,y):
 if x is None or y is None:return 1.
 if abs(x-y)<=tol(y):return 0.
 return 1. if x*y<0 else abs(x-y)/max(abs(x),abs(y))
def direction(x,y):
 if x is None and y is None:return 'missing'
 if x is None:return 'better'
 if y is None:return 'worse'
 return 'better' if y<x-tol(x) else 'worse' if y>x+tol(x) else 'same'
ref={r['name']:r for r in rows(I/'reference/instancedata.csv',';')}
def signed(n,x):
 x=finite(x)
 return None if x is None else x*(-1 if ref[n]['objsense']=='max' else 1)
def classify(n,r):
 st=r.get('status');killed=bool(r.get('killed'));q=ref[n]
 if st=='error' or (st is None and not killed):return 'error'
 s=-1 if q['objsense']=='max' else 1
 pb,db,ob,bd=map(finite,(q['primalbound'],q['dualbound'],r.get('objective'),r.get('bound')))
 try:infeas=s*float(q['dualbound'])==math.inf
 except (TypeError,ValueError):infeas=False
 if st=='infeasible' and pb is not None:return 'wrong'
 if infeas and ob is not None:return 'wrong'
 if pb is not None and bd is not None and s*bd>s*pb+tol(pb):return 'wrong'
 if db is not None and ob is not None and s*ob<s*db-tol(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if killed else 'unverified'
  if ob is None or s*ob>s*pb+tol(pb):return 'wrong'
  return 'limit' if killed else 'solved'
 if st=='infeasible':return 'limit' if killed else 'solved' if infeas else 'unverified'
 return 'limit'
run=load(A/'run.json');rawlines=(A/'results.jsonl').read_bytes().splitlines(keepends=True)
raw=[json.loads(x) for x in rawlines];rr={(r['name'],r['arm']):r for r in raw};cr=rows(A/'instances.csv');cc={r['instance']:r for r in cr};names=sorted(cc)
full=[x.strip() for x in (I/'harness'/H/'sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')]
cohort=(I/'prospective9.txt').read_text().splitlines()
check('full raw unique coverage',len(raw)==len(rr)==3218 and len(cr)==len(cc)==1609 and set(names)==set(full) and set(rr)=={(n,a) for n in names for a in ['base','cand']})
check('exact measured source/options/profile',run['arms']['base']['sha']==BASE and run['arms']['cand']['sha']==CAND and run['arms']['base']['opts']=={} and run['arms']['cand']['opts']=={'separating/sharedscalar/enabled':'TRUE'} and run['bench_commit']==H and (run['set'],run['time_limit'],run['workers'],run['cpus'],run['memory_mb'],run['shift'])==('full',60,24,None,16000,1))
check('prospective names exactly declared before outcomes',[n+'.nl' for n in cohort]==load(I/'source-packet/cohort-binding.json')['structural_expected_names'] and len(set(cohort))==9)
pins={parts[1]:parts[0] for x in (I/'harness'/H/'data/minlplib.sha256').read_text().splitlines() if (parts:=x.split(maxsplit=1))}
check('reference hash pin',sha((I/'reference/instancedata.csv').read_bytes())==pins['instancedata.csv'])
fieldchecks=0; mismatch=[];classes={}
for n in names:
 for k,rk in [('ref_primal','primalbound'),('ref_dual','dualbound')]:
  fieldchecks+=1
  if cc[n][k]!=ref[n][rk]:mismatch.append((n,k,cc[n][k],ref[n][rk]))
 for arm in ['base','cand']:
  r=rr[n,arm];cl=classify(n,r);classes[n,arm]=cl
  expected={'class':cl,'status':r['status'],'time':round(r['wall'],2),'objective':r['objective'],'bound':r['bound'],'nodes':r['nodes'],'gap':round(gap(finite(r['objective']),finite(r['bound'])),6) if cl=='limit' else None}
  for k,v in expected.items():
   fieldchecks+=1
   if cc[n][arm+'_'+k] != ('' if v is None else str(v)):mismatch.append((n,arm,k,cc[n][arm+'_'+k],v))
check('every raw/reference CSV cell',fieldchecks==25744 and not mismatch,{'fields':fieldchecks,'mismatches':mismatch})
origin=I/'origin40779254550';old=load(origin/'run.json');oldraw=(origin/'results.jsonl').read_bytes().splitlines(keepends=True)
blines=lambda ls:[x for x in ls if json.loads(x)['arm']=='base']
check('all 1609 BASE raw line bytes',len(blines(rawlines))==1609 and blines(rawlines)==blines(oldraw))
oldobjects={(r['name'],r['arm']):r for r in map(json.loads,oldraw)}
check('all BASE full objects',all(rr[n,'base']==oldobjects[n,'base'] for n in names))
oc={r['instance']:r for r in rows(origin/'instances.csv')};basekeys=[k for k in cr[0] if k=='instance' or k.startswith('base_') or k.startswith('ref_')];bcells=0
for n in names:
 for k in basekeys:
  bcells+=1
  if cc[n][k]!=oc[n][k]:mismatch.append((n,k,'BASE origin differs'))
check('all 16090 BASE/reference CSV cells',bcells==16090 and not mismatch)
check('origin fresh corrected self/profile',old['base_reused_from'] is None and old['arms']['base']['sha']==old['arms']['cand']['sha']==BASE and old['arms']['base']['opts']==old['arms']['cand']['opts']=={} and all(run[k]==old[k] for k in ['solver','set','time_limit','workers','cpus','memory_mb','shift','host','bench_commit']) and run['base_reused_from']['measured']==old['finished'] and run['arms']['base']['build'] is None)
for f in ['run.json','summary.json','instances.csv','report.md']:
 check('origin canonical '+f,(origin/f).read_bytes()==(I/'canonical40779254550'/f).read_bytes())
for f in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
 check('published original '+f,(A/f).read_bytes()==(P/'report/data/scip-shared-scalar-graphs/41048856763'/f).read_bytes())
finished={'solved','unverified'}
def sgm(xs):return math.exp(sum(math.log(1+x) for x in xs)/len(xs))-1 if xs else None
def scope(ns, objects=rr, csvrows=cc, clas=classes):
 out={'n':len(ns),'classes':{a:dict(collections.Counter(clas[n,a] for n in ns)) for a in ['base','cand']}}
 both=[n for n in ns if all(clas[n,a] in finished for a in ['base','cand'])]
 out['finished']={a:sum(clas[n,a] in finished for n in ns) for a in ['base','cand']}
 out['gained']=[n for n in ns if clas[n,'cand'] in finished and clas[n,'base'] not in finished];out['lost']=[n for n in ns if clas[n,'base'] in finished and clas[n,'cand'] not in finished]
 out['borderline']=[n for n in out['gained']+out['lost'] if any(clas[n,a] in finished and objects[n,a]['wall']>55 for a in ['base','cand'])]
 for mode in ['csv','raw']:
  wall=lambda n,a:float(csvrows[n][a+'_time']) if mode=='csv' else objects[n,a]['wall']
  g=[sgm([wall(n,a) if clas[n,a] in finished else 60 for n in ns]) for a in ['base','cand']]
  b=[sgm([wall(n,a) for n in both]) for a in ['base','cand']]
  out[mode]={'sgm':g,'ratio':g[1]/g[0],'both_finished':len(both),'both_sgm':b,'both_ratio':None if not both else b[1]/b[0],'strict_slowdowns':[n for n in ns if wall(n,'cand')>2*wall(n,'base') and wall(n,'cand')-wall(n,'base')>5]}
 return out
metrics={label:scope(ns) for label,ns in [('full1609',names),('prospective9',cohort),('target_waterno2_06',['waterno2_06'])]}
oldc={r['instance']:r for r in rows(origin/'instances.csv')};oldcls={(n,a):classify(n,oldobjects[n,a]) for n in names for a in ['base','cand']}
metrics['corrected_self_full1609']=scope(names,oldobjects,oldc,oldcls);metrics['corrected_self_prospective9']=scope(cohort,oldobjects,oldc,oldcls);metrics['corrected_self_target']=scope(['waterno2_06'],oldobjects,oldc,oldcls)
dump('independent-metrics.json',metrics)
quality=[];adverse=[];risks=[];status=[];cost=[];nodes=[];wrongs=[];errors=[]
for n in names:
 b,c=rr[n,'base'],rr[n,'cand'];reasons=[];q={'instance':n}
 if 'limit' in (classes[n,'base'],classes[n,'cand']):
  ob,ocv,bb,bc=map(lambda x:signed(n,x),[b['objective'],c['objective'],b['bound'],c['bound']])
  q.update({'paired_limit':classes[n,'base']==classes[n,'cand']=='limit','incumbent_change':direction(ob,ocv),'bound_change':direction(None if bb is None else -bb,None if bc is None else -bc),'raw':{'base':b,'cand':c},'reference':ref[n]});quality.append(q)
  if q['incumbent_change']=='worse':reasons.append('final_limit_incumbent_worse')
  if q['bound_change']=='worse':reasons.append('final_limit_bound_worse')
 if classes[n,'cand'] in ['wrong','error']:reasons.append('candidate_'+classes[n,'cand'])
 if n in metrics['full1609']['lost']:reasons.append('lost_finish')
 if c['killed'] and not b['killed']:reasons.append('new_hard_kill')
 if finite(b['nodes']) is not None and finite(c['nodes']) is not None and c['nodes']>b['nodes']:reasons.append('nodes_increase');nodes.append(n)
 if any(r['killed'] or r['rc']!=0 or r['status'] is None for r in [b,c]):
  reasons.append('process_risk_in_either_arm');risks.append({'instance':n,'base':b,'cand':c})
 if b['status']!=c['status']:reasons.append('status_change_requires_review');status.append(n)
 if c['wall']-b['wall']>5:reasons.append('uncapped_raw_wall_increase_over5s');cost.append(n)
 if reasons:adverse.append({'instance':n,'reasons':sorted(reasons),'base':b,'cand':c,'reference':ref[n]})
 if 'wrong' in (classes[n,'base'],classes[n,'cand']):wrongs.append({'instance':n,'base':b,'cand':c,'reference':ref[n]})
 if 'error' in (classes[n,'base'],classes[n,'cand']):errors.append({'instance':n,'base':b,'cand':c,'reference':ref[n]})
check('complete 331 adverse exact names and reasons',{r['instance']:r['reasons'] for r in adverse}=={r['instance']:sorted(r['reasons']) for r in load(B/'analysis/all-adverse-union.json')})
dump('every-adverse-case.json',adverse);dump('every-any-limit-case.json',quality);dump('every-process-risk-and-tail.json',risks);dump('every-wrong-error.json',{'wrong':wrongs,'error':errors})
def quality_summary(ns):
 lim=[n for n in ns if classes[n,'base']==classes[n,'cand']=='limit'];known=[n for n in lim if signed(n,ref[n]['primalbound']) is not None];v={}
 for a in ['base','cand']:
  ob={n:signed(n,rr[n,a]['objective']) for n in lim};bd={n:signed(n,rr[n,a]['bound']) for n in lim}
  mean=lambda xs:sum(xs)/len(xs) if xs else None
  v[a]={'incumbents':sum(x is not None for x in ob.values()),'final_gap':mean([gap(ob[n],bd[n]) for n in lim]),'primal_gap':mean([gap(ob[n],signed(n,ref[n]['primalbound'])) for n in known]),'dual_gap':mean([gap(bd[n],signed(n,ref[n]['primalbound'])) for n in known])}
 return {'instances':len(lim),'with_reference':len(known),'incumbents':[v[a]['incumbents'] for a in ['base','cand']],**{k:[v[a][k] for a in ['base','cand']] for k in ['final_gap','primal_gap','dual_gap']},**{k:dict(collections.Counter(q[k] for q in quality if q['instance'] in set(lim))) for k in ['incumbent_change','bound_change']}}
qs={label:quality_summary(ns) for label,ns in [('full1609',names),('prospective9',cohort),('target_waterno2_06',['waterno2_06'])]}
check('paired limit summary exact full original',qs['full1609']==load(A/'summary.json')['limits'])
dump('independent-quality.json',qs)
inventory={'adverse':len(adverse),'reasons':dict(collections.Counter(k for r in adverse for k in r['reasons'])),'any_limit':len(quality),'paired_limit':sum(q['paired_limit'] for q in quality),'cost_over5s':cost,'nodes_increase':nodes,'status_changes':status,'process_risks':[x['instance'] for x in risks],'wrong':[x['instance'] for x in wrongs],'error':[x['instance'] for x in errors],'kills':{a:sum(rr[n,a]['killed'] for n in names) for a in ['base','cand']},'raw_keys':dict(collections.Counter(k for r in raw for k in r)),'missing':{a:{k:sum(finite(rr[n,a].get(k)) is None for n in names) for k in ['objective','bound','nodes','solver_time']} for a in ['base','cand']},'reference_senses':dict(collections.Counter(ref[n]['objsense'] for n in names)),'raw_favorable_wall_names':[n for n in names if rr[n,'cand']['wall']<rr[n,'base']['wall']]}
check('no server native counters',not any(any(t in k.lower() for t in ['lp_call','lp_iter','load_time','activation']) for r in raw for k in r))
dump('independent-inventory.json',inventory)
# Authenticate all source archive blobs, and compare to full BASE SHA256 manifest.
archives={};trees={}
baseline_manifest=load(I/'source-packet/baseline-source-manifest.json')
for commit in [BASE,CAND]:
 d=I/'solver-source'/commit;tree={line.split('\t',1)[1]:line.split()[2] for line in (d/'tree.txt').read_text().splitlines()}
 members={};bad=[]
 with tarfile.open(d/'source.tar.gz','r:gz') as t:
  for m in t.getmembers():
   if m.isfile() or m.issym():
    b=t.extractfile(m).read() if m.isfile() else m.linkname.encode();members[m.name]=sha(b)
    g=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
    if tree.get(m.name)!=g:bad.append(m.name)
 check('archive '+commit,len(tree)==len(members) and not bad,{'blobs':len(members),'bad':bad})
 trees[commit]=tree;archives[commit]={'blob_count':len(members),'archive_sha256':sha((d/'source.tar.gz').read_bytes()),'all_blob_ids_match':not bad,'sha256_members':members}
base_map={r['path']:r['sha256'] for r in baseline_manifest}
check('full BASE qualified SHA256 manifest',all(archives[BASE]['sha256_members'].get(k)==(v if isinstance(v,str) else v.get('sha256')) for k,v in base_map.items()),{'entries':len(base_map)})
changed=sorted(k for k in trees[CAND] if trees[CAND].get(k)!=trees[BASE].get(k));removed=sorted(set(trees[BASE])-set(trees[CAND]));check('six feature-only files',len(changed)==6 and not removed,changed)
dump('independent-source-archives.json',archives)
# Exact rational finite probes corroborate, but do not replace, the proofs.
m,q,w,v,t=F(2),F(1,2),F(5,4),F(43,10),F(13,23)
viol=F(28,5)*m+F(154,625)*w-F(74,125)*q-F(989,100)-(v-F(529,100)*t)
check('J5 exact violation',viol==F(3,250),str(viol))
check('cubic independent localizer counterexample',F(1,4)-F(9,5)*F(3,10)+F(24,25)*F(1,2)-F(4,25)==F(3,100))
check('fixed row rational identities on signed intervals',all((x-a)*x*x==x**3-a*x*x and (b-x)*x*x==b*x*x-x**3 and (x-a)*x*x>=0 and (b-x)*x*x>=0 for a,b in [(F(-2),F(3)),(F(0),F(4,5)),(F(-4),F(-1))] for x in [a,(2*a+b)/3,(a+2*b)/3,b]))
dump('independent-checks.json',checks)
print(json.dumps({'checks':len(checks),'failed':[r for r in checks if not r['pass']],'metrics':metrics,'inventory':{k:v for k,v in inventory.items() if k not in ['raw_favorable_wall_names']}},indent=2))
