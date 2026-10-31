from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
import json,csv,math,re,collections,itertools
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;D=R/'report/data/ot02-results-41097288193-b883/evidence/intake';failures=[]
def ck(ok,tag):
 if not ok:failures.append(tag)
def read(p):return json.loads(p.read_text())
def finite(x):
 try:
  z=float(x);return z if math.isfinite(z) else None
 except (TypeError,ValueError):return None
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def gap(x,y):
 if x is None or y is None:return 1.0
 if abs(x-y)<=tol(y):return 0.0
 return 1.0 if x*y<0 else abs(x-y)/max(abs(x),abs(y))
def close(x,y):return abs(x-y)<=1e-13*max(1,abs(x),abs(y))
raw=[json.loads(l) for l in (D/'canonical/results.jsonl').read_text().splitlines()];rawmap={(e['name'],e['arm']):e for e in raw};rows=list(csv.DictReader((D/'canonical/instances.csv').open()));paired=read(D/'intake/paired-all1609.json');pmap={e['instance']:e for e in paired};origin=[json.loads(l) for l in (D/'intake/origin40779254550/results.jsonl').read_text().splitlines()]
ck(len(raw)==len(rawmap)==3218,'raw uniqueness');ck(len(rows)==len(paired)==1609,'paired count');ck([e for e in raw if e['arm']=='base']==[e for e in origin if e['arm']=='base'],'BASE exact sequence and records')
classes={a:collections.Counter() for a in ['base','cand']};gaps=[];quality_diffs=[]
for e in rows:
 name=e['instance'];p=pmap[name];ref=p['reference'];sign=-1 if ref.get('objsense')=='max' else 1
 for a in classes:
  v=rawmap[name,a];pb=finite(ref.get('primalbound'));db=finite(ref.get('dualbound'));obj=finite(v.get('objective'));bound=finite(v.get('bound'));st=v.get('status');killed=v.get('killed');infeasible=False
  try:infeasible=sign*float(ref.get('dualbound'))==math.inf
  except (TypeError,ValueError):pass
  wrong=(st=='infeasible' and pb is not None) or (infeasible and obj is not None) or (pb is not None and bound is not None and sign*bound>sign*pb+tol(pb)) or (db is not None and obj is not None and sign*obj<sign*db-tol(db))
  if st=='error' or st is None and not killed:cl='error'
  elif wrong:cl='wrong'
  elif st=='optimal':cl=('limit' if killed else 'unverified') if pb is None else ('wrong' if obj is None or sign*obj>sign*pb+tol(pb) else 'limit' if killed else 'solved')
  elif st=='infeasible':cl='limit' if killed else 'solved' if infeasible else 'unverified'
  else:cl='limit'
  ck(cl==e[a+'_class'],['class',name,a]);classes[a][cl]+=1
  ck(p[a]==dict(v,**{'class':cl}),['paired raw',name,a])
  for field in ['status','objective','bound','nodes']:
   got=e[a+'_'+field];want=v.get(field)
   ck((not got and want is None) or (got==want if field=='status' else got and float(got)==want),['csv',name,a,field])
  ck(float(e[a+'_time'])==float(f'{v["wall"]:.2f}'),['csv time',name,a])
  q=p['quality'];x=sign*obj if obj is not None else None;y=sign*bound if bound is not None else None;refp=sign*pb if pb is not None else None
  computed={'final_gap':gap(x,y),'primal_gap':gap(x,refp),'dual_gap':gap(y,refp)}
  for field,value in computed.items():
   if q[field][a] is not None and not close(value,q[field][a]):quality_diffs.append([name,a,field,value,q[field][a]])
finished=lambda e,a:e[a+'_class'] in ['solved','unverified']
sgms={}
with localcontext() as ctx:
 ctx.prec=45
 for mode in ['csv','raw']:
  for pop in ['full','common']:
   chosen=[e for e in rows if pop=='full' or all(finished(e,a) for a in classes)]
   z=[]
   for a in classes:
    v=[Decimal(e[a+'_time']) if mode=='csv' else Decimal(str(rawmap[e['instance'],a]['wall'])) for e in chosen]
    charged=[t if finished(e,a) else Decimal(60) for t,e in zip(v,chosen)]
    z.append((sum((t+1).ln() for t in charged)/Decimal(len(charged))).exp()-1)
   sgms[mode+'_'+pop]={'n':len(chosen),'base':str(z[0]),'cand':str(z[1]),'ratio':str(z[1]/z[0])}
added=[e['instance'] for e in rows if rawmap[e['instance'],'cand']['wall']-rawmap[e['instance'],'base']['wall']>5]
strict=[e['instance'] for e in rows if rawmap[e['instance'],'cand']['wall']>2*rawmap[e['instance'],'base']['wall'] and rawmap[e['instance'],'cand']['wall']-rawmap[e['instance'],'base']['wall']>5]
# Independently read hexadecimal native LP data, every row activity and bound residual.
J=O/'recovered/JC04';text=(J/'native/observer1/observer.txt').read_text();active={};variables={};native_rows=[]
def attrs(line):return dict(re.findall(r'(\w+)=([^\s]+)',line))
def dy(x):return F(float.fromhex(x))
for line in text.splitlines():
 if line.startswith('ACTIVE '):a=attrs(line);active[a['id']]=dy(a['value'])
 if line.startswith('VAR '):a=attrs(line);variables[a['id']]=a
 if line.startswith('ROW '):native_rows.append(line)
inf=dy(attrs(next(l for l in text.splitlines() if l.startswith('SNAPSHOT ')))['infinity']);row_res={}
for line in native_rows:
 a=attrs(line);terms=re.findall(r'(\d+):(-?0x[^\s]+)',line);value=dy(a['constant'])+sum((dy(coef)*active[col] for col,coef in terms),F());res=max(F(),dy(a['lhs'])-value if dy(a['lhs'])>-inf else F(),value-dy(a['rhs']) if dy(a['rhs'])<inf else F());row_res[a['id']]={'activity':value,'residual':res}
audit=read(J/'raw-audit.json')
for e in audit['rows']:ck(row_res[e['id']]=={'activity':F(e['activity']),'residual':F(e['residual'])},['native row residual',e['id']])
for e in audit['bounds']:
 a=variables[str(e['id'])];v=active[str(e['id'])];res=max(F(),dy(a['lblocal'])-v,v-dy(a['ublocal']));ck(res==F(e['residual']),['bound residual',e['id']])
# All represented export errors, support maxima, vertices, norm and query violation.
exports=read(J/'results.json');nexport=vertices=0;by_method={};significant=[]
for e in exports:
 by_method.setdefault(e['method'],collections.Counter())[e['status']]+=1
 ck(e['general_combination_implication']=='UNKNOWN_NOT_SOLVED',['implication scope',e['root']])
 if 'C' not in e:continue
 nexport+=1;C={k:dy(v) for k,v in e['C'].items()};ideal={k:F(v) for k,v in e['exact'].items()};boxes={k:tuple(map(F,v)) for k,v in e['boxes'].items()};errors={k:C.get(k,F())-ideal.get(k,F()) for k in C.keys()|ideal.keys()};E=sum((max(errors[k]*boxes[k][0],errors[k]*boxes[k][1]) for k in errors),F());B=dy(e['B']);norm2=sum((v*v for v in C.values()),F());violation=sum((v*active[k] for k,v in C.items()),F())-B
 ck(E==F(e['E']) and errors=={k:F(v) for k,v in e['errors'].items()},['export support',e['root'],e['method'],e['side']]);ck(B>=F(e['exact_rhs'])+E,['rhs outward',e['root'],e['method'],e['side']]);ck(norm2==F(e['norm2']) and violation==F(e['violation']),['final bytes norm/violation',e['root'],e['method'],e['side']])
 for point in itertools.product(*boxes.values()):
  vertices+=1;ck(sum((errors[k]*v for k,v in zip(boxes,point)),F())<=E,['vertex',e['root']])
 lo,hi=map(F,e['efficacy']);ck(lo<=hi,['efficacy order',e['root']]);threshold=dy(float(0.0001).hex());issig=violation>0 and violation*violation>threshold*threshold*norm2;ck(issig==(e['status']=='SIGNIFICANT'),['exact significance',e['root'],e['method'],e['side']])
 if issig and e['same_triple_fixed_satisfied']:significant.append([e['root'],e['side'],e['method']])
fixed=read(J/'fixed-controls.json');negative={side:[{'root':e['root'],'exact_slack':e['slacks'][i]} for e in fixed if F(e['slacks'][i])<0] for i,side in enumerate(['A_lower','B_upper'])}
# A direct original/native witness: graph original 48^3=972, 972->COLUMN1968, a=0.
ck('CONS index=79 ' in text and '(pow exponent=0x1.8p+1 (var id=48)) (var id=972)' in text,'root48 original cube premise')
ck(variables['972']['trans']=='1968' and variables['1968']['status']=='2','root48 original unit map')
root48=next(e for e in fixed if e['root']==48);ck(F(root48['slacks'][0])==active['1968']<0,'root48 lower slack exact raw witness')
# Independent exact universal-algebra fixtures for centered cubic factors/support and price inequality.
fixtures=0
for a,b,s,x in itertools.product([F(-2),F(0)],[F(1),F(3)],[F(-5),F(1,3),F(8)],[F(0),F(1,2),F(1)]):
 X=a+(b-a)*x;A=X**3-(a+2*s)*X**2+(s*s+2*a*s)*X-a*s*s;B=-X**3+(b+2*s)*X**2-(s*s+2*b*s)*X+b*s*s;ck(A==(X-a)*(X-s)**2>=0 and B==(b-X)*(X-s)**2>=0,'centered identity fixture');fixtures+=1
result={'status':'PASS' if not failures and not quality_diffs else 'FAIL','failures':failures,'quality_diffs':quality_diffs,'classes':{k:dict(v) for k,v in classes.items()},'all_raw_records':len(raw),'all_paired_rows':len(rows),'all_quality_rows':sum(e['base_class']=='limit' or e['cand_class']=='limit' for e in rows),'sgm_decimal_45digit':sgms,'added_wall_above5':added,'strict_slowdowns':strict,'gained':[e['instance'] for e in rows if finished(e,'cand') and not finished(e,'base')],'lost':[e['instance'] for e in rows if finished(e,'base') and not finished(e,'cand')],'native_rows_recomputed':len(native_rows),'native_bounds_recomputed':len(active),'native_row_max':str(max(e['residual'] for e in row_res.values())),'jc04_records':len(exports),'exports':nexport,'vertices':vertices,'method_status_counts':{k:dict(v) for k,v in by_method.items()},'same_triple_significant':significant,'fixed_negative_side_split':negative,'root48_raw_cube_column1968':str(active['1968']),'centered_identity_fixtures':fixtures,'limits':'Own exact checks do not redo full native source/proof ownership or all original NL polynomial comparison, and do not execute captured code. Rounded CSV and gap checks use stated scalar contracts; Decimal SGM is descriptive arithmetic, not a speed judgment.'}
(O/'numerical-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['same_triple_significant','fixed_negative_side_split']},indent=2))
