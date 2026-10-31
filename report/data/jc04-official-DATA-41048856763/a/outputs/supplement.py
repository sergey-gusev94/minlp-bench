#!/usr/bin/env python3
"""Final independent profile, input-identity and adverse boundary checks."""
from pathlib import Path
import json,hashlib,subprocess,csv,math,re
from decimal import Decimal as Dec
O=Path(__file__).resolve().parent;B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04/benchmark-41048856763');I=B/'intake';S=I/'source-packet';H='255831890a6a446257916e8f9e2df039976a9456';checks=[]
def load(p):return json.loads(p.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(n,v,d=None):checks.append({'name':n,'pass':bool(v),'detail':d})
run=load(B/'download/bench-41048856763/run.json');old=load(I/'origin40779254550/run.json');contract=load(B/'analysis/harness-contract.json');key={'solver':'scip','sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':{},'instances':sorted(r['instance'] for r in csv.DictReader((B/'download/bench-41048856763/instances.csv').open())),'time_limit':run['time_limit'],'workers':run['workers'],'memory_mb':run['memory_mb'],'cpus':run['cpus'],'host':run['host'],'parse':2};prefix=sha(json.dumps(key,sort_keys=True).encode())[:16]
ck('reconstruct exact cache-key prefix',prefix=='65f85fdfa75de5ed' and key==contract['cache_key'],prefix)
ck('recorded recipe same source profile self',run['results_recipe']==old['results_recipe']=='ec76801e5129')
h=hashlib.sha256(b'v8.1.0 v3.0.2')
for f in ['solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh']:h.update(f.encode()+b'\0'+(I/'harness'/H/f).read_bytes())
h.update(b''.join(l for l in (I/'build-context/local-scip-deps.lock').read_bytes().splitlines(keepends=True) if not l.startswith((b'#',b'@'))));recipe=h.hexdigest()[:12];ck('independent local recipe mismatch preserved',recipe=='3f62bdc1da4b' and recipe!=run['results_recipe'],recipe)
for f in ['bench.py','sets/full.txt','data/minlplib.sha256','solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh','solvers/toolchain.env','env/setup.sh','.github/workflows/bench.yml','README.md']:
 git=subprocess.check_output(['git','-C','/home/sgusev/repo/minlp-bench','show',H+':'+f]);ck('measured harness Git object '+f,git==(I/'harness'/H/f).read_bytes())
v=Path('/home/sgusev/work/minlp-theory-speed-20261030/final-actual-reviews-3db-r2/published-verification.json');(O/'published-verification.json').write_bytes(v.read_bytes());ck('published verification exact release',sha(v.read_bytes())=='158c6881c6779a15650c0def3aa49774d26b8d259a59b6c0be5dabd70e3ebeae')
inv=load(S/'full1609-identities.json');bad=[];total=0
for x in inv:
 p=Path('/home/sgusev/minlp-bench-data/minlplib/nl')/x['name'];data=p.read_bytes();total+=len(data)
 if len(data)!=x['bytes'] or sha(data)!=x['sha256']:bad.append(x['name'])
ck('all1609 external corpus identities read-only',len(inv)==1609 and not bad,{'bytes':total,'bad':bad})
by={x['name']:x for x in inv}
ck('nine fixed fixtures and inventory',all(sha(p.read_bytes())==by[p.name]['sha256'] and len(p.read_bytes())==by[p.name]['bytes'] for p in (I/'fixtures').glob('*.nl')) and len(list((I/'fixtures').glob('*.nl')))==9)
workflow=(I/'workflow-log.stdout').read_text();ck('workflow missing native counters remains explicit',all(s not in workflow for s in ['LP iterations','primal LP','SCIP Status','out.txt']) and 'ec76801e5129' in workflow and 'sharedscalar' in workflow)
ck('before-code original actual gate',sha((I/'authority/published-9b/report/data/combined-next-integration/root-integration.json').read_bytes())=='1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e')
wrongs=load(O/'every-wrong-error.json');trigger=[]
for x in wrongs['wrong']:
 n=x['instance'];r=x['base'];q=x['reference'];ob=Dec(str(r['objective']));bd=Dec(str(r['bound']));pb=Dec(q['primalbound']);db=Dec(q['dualbound']);tol=lambda x:Dec('0.000001')+Dec('0.0001')*max(Dec(1),abs(x));t={}
 if bd>pb+tol(pb):t['bound_above_reference_primal']={'difference':str(bd-pb),'tolerance':str(tol(pb))}
 if ob<db-tol(db):t['objective_below_reference_dual']={'difference':str(db-ob),'tolerance':str(tol(db))}
 if ob>pb+tol(pb):t['optimal_objective_above_reference_primal']={'difference':str(ob-pb),'tolerance':str(tol(pb))}
 trigger.append({'instance':n,'triggers':t,'identical_objective_bound':all(x['base'][k]==x['cand'][k] for k in ['objective','bound']),'reference_dual_exceeds_primal':db>pb})
ck('all4 wrong exact decimal trigger investigations',len(trigger)==4 and all(x['triggers'] and x['identical_objective_bound'] for x in trigger),trigger)
tailcheck=[]
for x in load(O/'every-process-risk-and-tail.json'):
 for a in ['base','cand']:
  r=x[a];t=r.get('output_tail');reason='no tail supplied' if t is None else 'watchdog output without final status' if r['killed'] else 'unsupported tanh' if 'unsupported: tanh' in t else 'unsupported vararg expression' if 'unsupported: vararg expression' in t else 'LP solver error -6' if 'SCIP Error (-6): error in LP solver' in t else 'UNKNOWN'
  tailcheck.append({'instance':x['instance'],'arm':a,'rc':r['rc'],'killed':r['killed'],'status':r['status'],'tail_bytes':None if t is None else len(t.encode()),'tail_sha256':None if t is None else sha(t.encode()),'reviewed_reason':reason})
ck('all13 process cases and25 tails accounted',len(tailcheck)==26 and sum(x['tail_bytes'] is not None for x in tailcheck)==25 and all(x['reviewed_reason']!='UNKNOWN' for x in tailcheck),tailcheck)
pages=(O/'published-full-layout.txt').read_text().split('\f');region=''.join(pages[567:684]);compact=re.sub(r'\s','',region).lower();ns=key['instances'];missing=[n for n in ns if n.lower() not in compact];ck('all1609 names present actual JC04 PDF region',not missing,{'physical_region':[568,684],'missing':missing})
(O/'supplement-checks.json').write_text(json.dumps(checks,indent=2,sort_keys=True)+'\n');print(json.dumps({'checks':len(checks),'failed':[c for c in checks if not c['pass']]},indent=2));assert all(c['pass'] for c in checks)
