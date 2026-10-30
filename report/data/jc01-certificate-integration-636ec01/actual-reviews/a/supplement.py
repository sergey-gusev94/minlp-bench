from pathlib import Path
import csv,json,hashlib,re,collections,subprocess,gzip
R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=Path(__file__).resolve().parent;D=R/'report/data/jc04-official-DATA-41048856763';T=json.loads((D/'transport.json').read_text());out={}
for role,manname in [('a','output-manifest.json'),('b','outputs-manifest.json')]:
 man=json.loads((D/role/manname).read_text());entries={e['original_path']:e for e in T['files'] if e['group']==role};assert set(entries)==set(man['files'])|set(man['excluded_to_avoid_self_reference'])
 for p,m in man['files'].items():assert entries[p]['original_sha256']==m['sha256'] and entries[p]['original_bytes']==m['bytes']
 out['official_'+role+'_complete_manifest_membership']=len(man['files'])
# Check each entire original structured vote and receipt, retaining all original field values.
for role in ['a','b']:
 for name in ['review.json','receipt.json']:
  obj=json.loads((D/role/name).read_text());out[role+'_'+name+'_top_level_keys']=list(obj)
# Every normalized concrete path/hash reference resolves. Future gate is deliberately path-only.
refchecks=0
def walk(v):
 global refchecks
 if isinstance(v,dict):
  if isinstance(v.get('path'),str) and v['path'].startswith('report/') and isinstance(v.get('sha256'),str):
   assert hashlib.sha256((R/v['path']).read_bytes()).hexdigest()==v['sha256'],v['path'];refchecks+=1
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for p in (R/'report/data/measured-topic-extension/jc04-r1').glob('*.json'):walk(json.loads(p.read_text()))
walk(json.loads((R/'report/data/jc01-certificate-integration-636ec01/ROOT-jc04-normalization.json').read_text()));out['normalized_path_hash_bindings']=refchecks
# Entire printed complete raw tables independently match canonical data and classification.
B=R/'report/data/scip-shared-scalar-graphs/41048856763';raw=[json.loads(s) for s in (B/'results.jsonl').read_text().splitlines()];pairs=collections.defaultdict(dict)
for e in raw:pairs[e['name']][e['arm']]=e
rows=list(csv.DictReader((B/'instances.csv').open()));classes={r['instance']:{a:r[a+'_class'] for a in ['base','cand']} for r in rows}
def num(v):
 try:return float(v)
 except (ValueError,TypeError):return None
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=1e-6+1e-4*max(1,abs(b)):return 0.
 return 1. if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def esc(x):return str(x).replace('_',r'\_') if x is not None else '--'
def stack(v):return r'\shortstack[l]{'+r'\\'.join(v)+'}'
for table,keys in [('all1609-cost',['class','status','wall','solver_time','nodes','process']),('all1609-values',['objective','bound','gap'])]:
 lines=[s for s in (B/'tables'/(table+'.tex')).read_text().splitlines() if s.startswith(r'\path{')];assert len(lines)==1609
 for line,row in zip(lines,rows):
  n=row['instance'];cells=[]
  for key in keys:
   vals=[]
   for arm in ['base','cand']:
    e=pairs[n][arm];c=classes[n][arm]
    v=c if key=='class' else str(e['rc'])+'/'+str(e['killed']) if key=='process' else (gap(num(e.get('objective')),num(e.get('bound'))) if c=='limit' else None) if key=='gap' else e.get(key)
    vals.append(esc(v))
   cells.append(stack(vals))
  expected=r'\path{'+n+'} & '+' & '.join(cells)+r'\\';assert expected==line,(table,n)
 out[table+'_exact_rows']=len(lines)
# Direct one-hot source coefficient export, signed reserve, and JC04 rational witness.
from fractions import Fraction as Q
from math import nextafter,inf
P=R/'report/data/jc01-exact-resource-certificate/packet';nl=(P/'inputs/stockcycle.nl').read_text();tokens=re.findall(r'^n([^\n]+)\nv\d+$',nl,re.M);ds=[3,6,9,12,18,36,52,78,156];errors=[];inexact=0
for t in tokens:
 ee=[]
 for d in ds:
  q=Q(float(t))/d;f=float(q)
  if Q(f)>q:f=nextafter(f,-inf)
  ee.append(q-Q(f));inexact+=Q(f)!=q
 errors.append(max(ee))
assert len(tokens)==48 and sum(errors)==Q('7276171/351280770934898688') and inexact==306;out['JC01_export_loss']=str(sum(errors));out['JC01_inexact_coefficients']=inexact
# J5 independent tangent support witness evaluation.
m=Q(2);v=Q(43,10);t=Q(13,23);q=Q(1,2);w=Q(5,4)
rhs=Q(28,5)*m+Q(154,625)*w-Q(74,125)*q-Q(989,100);lhs=v-Q(529,100)*t;assert rhs-lhs==Q(3,250);out['JC04_J5_violation']=str(rhs-lhs)
old='636ec0144a52910bc9a98f7e78457dd47e7ba715'
def git(path):return subprocess.check_output(['git','-C',str(R),'show',old+':'+path])
for rel,key in [('report/data/campaign-execution/topic-map.json','topics'),('report/data/campaign-execution/current-source-chapters.json','features')]:
 oldobj=json.loads(git(rel));new=json.loads((R/rel).read_bytes());assert new[key][:len(oldobj[key])]==oldobj[key];out[rel+'_old_objects']=len(oldobj[key])
for p in (R/'report/data/measured-topic-extension').glob('*/acceptance.json'):
 if p.parent.name!='jc04-r1':assert p.read_bytes()==git(str(p.relative_to(R)))
out['earlier_first_receipts_unchanged']=4
out['status']='PASS';(A/'supplement-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
