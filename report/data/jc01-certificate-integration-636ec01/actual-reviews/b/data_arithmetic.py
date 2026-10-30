import pathlib,csv,json,math,collections
from fractions import Fraction as F
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report/report');D=R/'data/scip-shared-scalar-graphs/41048856763';O=pathlib.Path(__file__).parent
raw=[json.loads(x) for x in (D/'results.jsonl').read_text().splitlines()];pairs={}
for x in raw:assert x['arm'] not in pairs.setdefault(x['name'],{});pairs[x['name']][x['arm']]=x
rows={x['instance']:x for x in csv.DictReader((D/'instances.csv').open())};refs={x['name']:x for x in csv.DictReader((D/'evidence/intake/reference/instancedata.csv').open(),delimiter=';')}
assert len(raw)==3218 and len(rows)==len(pairs)==1609 and rows.keys()==pairs.keys()
def number(v):
 try:v=float(v);return v if math.isfinite(v) else None
 except (ValueError,TypeError):return None
def tol(v):return 1e-6+1e-4*max(1,abs(v))
def cl(x,r):
 s=-1 if r['objsense']=='max' else 1;pb=number(r['primalbound']);db=number(r['dualbound']);v=number(x.get('objective'));b=number(x.get('bound'));st=x.get('status');kill=x.get('killed',False)
 try:inf=s*float(r['dualbound'])==math.inf
 except (ValueError,TypeError):inf=False
 if st=='error' or (st is None and not kill):return 'error'
 if (st=='infeasible' and pb is not None) or (inf and v is not None):return 'wrong'
 if pb is not None and b is not None and s*b>s*pb+tol(pb):return 'wrong'
 if db is not None and v is not None and s*v<s*db-tol(db):return 'wrong'
 if st=='optimal':
  if pb is None:return 'limit' if kill else 'unverified'
  if v is None or s*v>s*pb+tol(pb):return 'wrong'
  return 'limit' if kill else 'solved'
 if st=='infeasible':return 'limit' if kill else 'solved' if inf else 'unverified'
 return 'limit'
def gap(a,b):return 1 if a is None or b is None else 0 if abs(a-b)<=tol(b) else 1 if a*b<0 else abs(a-b)/max(abs(a),abs(b))
def better(b,c):
 if b is None or c is None:return (b is None)-(c is None)
 return 1 if c<b-tol(b) else -1 if c>b+tol(b) else 0
finish={'solved','unverified'};classes={a:collections.Counter() for a in ['base','cand']};checks=0
for n,p in pairs.items():
 assert set(p)=={'base','cand'};r=refs[n];row=rows[n]
 for a,x in p.items():
  klass=cl(x,r);assert klass==row[a+'_class'];classes[a][klass]+=1;checks+=1
  assert row[a+'_status']==(x.get('status') or '');checks+=1
  assert float(row[a+'_time'])==round(x['wall'],2);checks+=1
  for k in ['objective','bound','nodes']:assert row[a+'_'+k]==('' if x.get(k) is None else str(x[k]));checks+=1
  assert row[a+'_gap']==(str(round(float(gap(x.get('objective'),x.get('bound'))),6)) if klass=='limit' else ''),(n,a,row[a+'_gap']);checks+=1
 for k in ['primal','dual']:assert row['ref_'+k]==str(r[k+'bound']);checks+=1
loss=[n for n in rows if rows[n]['base_class'] in finish and rows[n]['cand_class'] not in finish];gains=[n for n in rows if rows[n]['cand_class'] in finish and rows[n]['base_class'] not in finish];border=[n for n in loss if pairs[n]['base']['wall']>55];wall=[n for n,p in pairs.items() if F(str(p['cand']['wall']))-F(str(p['base']['wall']))>5];strict=[n for n,p in pairs.items() if F(str(p['cand']['wall']))>2*F(str(p['base']['wall'])) and F(str(p['cand']['wall']))-F(str(p['base']['wall']))>5]
quality={k:collections.Counter() for k in ['objective','bound']};adverse={};fav=[]
for n,p in pairs.items():
 b,c=p['base'],p['cand'];row=rows[n];reasons=[];anylimit='limit' in [row['base_class'],row['cand_class']];s=-1 if refs[n]['objsense']=='max' else 1
 changes={}
 for k in ['objective','bound']:
  bv=b.get(k);cv=c.get(k);sgn=s if k=='objective' else -s;v=better(None if bv is None else sgn*bv,None if cv is None else sgn*cv);changes[k]=v
  if row['base_class']==row['cand_class']=='limit':quality[k]['missing' if bv is None and cv is None else {1:'better',-1:'worse',0:'same'}[v]]+=1
 if n in loss:reasons.append('lost_finish')
 if n in wall:reasons.append('wall')
 if anylimit and changes['objective']<0:reasons.append('incumbent')
 if anylimit and changes['bound']<0:reasons.append('bound')
 if b.get('nodes') is not None and c.get('nodes') is not None and c['nodes']>b['nodes']:reasons.append('nodes')
 if b.get('status')!=c.get('status'):reasons.append('status')
 if c.get('killed') and not b.get('killed'):reasons.append('kill')
 if row['cand_class'] in ['wrong','error']:reasons.append(row['cand_class'])
 if any(x.get('rc')!=0 or x.get('killed') or x.get('status') in [None,'error'] for x in p.values()):reasons.append('process')
 if reasons:adverse[n]=reasons
 if c['wall']<b['wall'] or anylimit and 1 in changes.values():fav.append(n)
original=json.loads((D/'evidence/analysis/all-adverse-union.json').read_text());assert {x['instance'] for x in original}==set(adverse)
# Saved origin BASE is independently compared as full canonical original lines.
origins=list((D/'evidence').rglob('results.jsonl'));base=[x for x in (D/'results.jsonl').read_bytes().splitlines() if json.loads(x)['arm']=='base'];matched=[]
for p in origins:
 if p==D/'results.jsonl':continue
 try:q=[x for x in p.read_bytes().splitlines() if json.loads(x)['arm']=='base']
 except Exception:continue
 if q==base:matched.append(str(p.relative_to(R)))
assert matched
scopes={}
for label,names in [('full',list(rows)),('prospective9',['waterno2_'+x for x in ['01','02','03','04','06','09','12','18','24']]),('target',['waterno2_06'])]:
 gm=[]
 for a in ['base','cand']:gm.append(math.expm1(sum(math.log1p(float(rows[n][a+'_time']) if rows[n][a+'_class'] in finish else 60) for n in names)/len(names)))
 scopes[label]={'finishes':[sum(rows[n][a+'_class'] in finish for n in names) for a in ['base','cand']],'sgm':gm,'ratio':gm[1]/gm[0]}
for klass in ['wrong','error']:assert {n for n,r in rows.items() if r['base_class']==klass}=={n for n,r in rows.items() if r['cand_class']==klass}
out={'raw_records':len(raw),'CSV_rows':len(rows),'field_comparisons':checks,'classes':{a:dict(c) for a,c in classes.items()},'scopes':scopes,'losses':loss,'borderline_losses':border,'gains':gains,'uncapped_wall_increases_over5':sorted(wall),'strict_slowdowns':strict,'paired_limit_quality':{k:dict(c) for k,c in quality.items()},'adverse_names':len(adverse),'favorable_names':len(fav),'adverse_reason_counts':dict(collections.Counter(x for row in adverse.values() for x in row)),'exact_origin_BASE_matches':matched,'recommendation':'OFF','override':False}
(O/'data-arithmetic.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
