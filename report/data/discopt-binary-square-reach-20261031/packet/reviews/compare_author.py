"""Independently compare complete source-derived models to author JSON; no author code import."""
from pathlib import Path
from fractions import Fraction as Q
import json,math,hashlib,collections
P=Path(__file__).resolve().parents[1]
i=json.loads((P/'reviews/independent-streams.json').read_text());checks=[];errors=[]
def compare(label,a,b):
 checks.append(label)
 if a!=b:errors.append(dict(label=label,independent=a,author=b))
def poly(r):return {tuple(x['powers']):Q(x['coefficient']) for x in r}
def authored(r):return {tuple(k):Q(v) for k,v in r}
for name,r in i.items():
 a=json.loads((P/'decoded'/ (name+'.json')).read_text())
 compare(name+' completeness',r['status']=='complete',a['complete'])
 if r['status']!='complete':continue
 compare(name+' SHA',r['sha256'],a['source_sha256']);compare(name+' dimensions',[r['n'],r['m']],[a['n'],a['m']]);compare(name+' original objective',str(poly(r['objective'])),str(authored(a['original_objective'])))
 compare(name+' all rows',[str(poly(x)) for x in r['rows']],[str(authored(x)) for x in a['original_rows']]);compare(name+' types',r['types'],[d['type'] for d in a['domains']]);compare(name+' sense',r['objective_sense'],int(a['sense']=='max'))
 for j,(b,d) in enumerate(zip(r['bounds'],a['domains'])):
  l,u=d['lower'],d['upper']
  if d['type']=='Binary':l=str(max(Q(0),Q(l))) if l is not None else '0';u=str(min(Q(1),Q(u))) if u is not None else '1'
  compare(name+' bound'+str(j),b,[l,u])
 # Semantic qualifying excludes author strict native export guards; equality here means only source math.
 if r['qualifying']:
  compare(name+' source qualification','QUALIFIED_SOURCE_ONLY',a['disposition']);compare(name+' reduced objective',str(poly(r['reduced'])),str(authored(a['reduced_objective'])))
  compare(name+' normalized min objective',str({k:(-v if r['objective_sense'] else v) for k,v in poly(r['reduced']).items()}),str(authored(a['normalized_min_objective'])))
  compare(name+' integer map',[j for j,t in enumerate(r['types']) if t!='Continuous'],a['integer_indices']);compare(name+' structural point map',list(range(r['n'])),a['column_map'])
  for j,(b,t) in enumerate(zip(r['bounds'],r['types'])):
   l,u=b
   if t!='Continuous':l=None if l is None else str(math.ceil(Q(l)));u=None if u is None else str(math.floor(Q(u)))
   compare(name+' reduced hull bound'+str(j),[l,u],[a['reduced_box'][j]['lower'],a['reduced_box'][j]['upper']])
  for j,(p,bs) in enumerate(zip(r['rows'],r['row_bounds'])):
   coef=poly(p);constant=coef.get((),Q(0));l,u=bs;maps=[]
   if l is not None and u is not None and l==u:maps.append(('=',1,str(Q(l)-constant)))
   else:
    if l is not None:maps.append(('<=',-1,str(constant-Q(l))))
    if u is not None:maps.append(('<=',1,str(Q(u)-constant)))
   compare(name+' whole row orientation '+str(j),maps,[(q['sense'],q.get('scale',1),q['rhs']) for q in a['row_maps'][j]['standard_rows']])
 for e in a['exports']:
  v=Q(e['rational'])
  try:f=float(v);ok=math.isfinite(f) and Q.from_float(f)==v
  except OverflowError:f=None;ok=False
  compare(name+' strict export '+e['location'],ok,e['strict_exact']);compare(name+' export hex '+e['location'],None if f is None else f.hex(),e['hex'])
out=dict(checks=len(checks),source_count=len(i),complete=sum(r['status']=='complete' for r in i.values()),qualifying=[n for n,r in i.items() if r['qualifying']],errors=errors,author_subject_files={f:hashlib.sha256((P/f).read_bytes()).hexdigest() for f in ['checks/audit.py','decode-summary.json']},note='Models independently decoded from complete original stream. Partial reasons can differ when a cap is reached earlier. Exports checked as mathematical final values, not native runtime activation.')
(P/'reviews/author-comparison.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='errors'},indent=2));print('errors',len(errors));print(json.dumps(errors[:5],indent=2))
