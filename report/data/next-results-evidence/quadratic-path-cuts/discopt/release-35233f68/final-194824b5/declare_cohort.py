"""Prospective structural declaration. No outcomes or activation logs are read."""
from pathlib import Path
import hashlib,json,math
from discopt._rust import parse_nl_file
ROOT=Path(__file__).parent
FULL=Path('/home/sgusev/repo/minlp-bench/sets/full.txt')
DATA=Path('/home/sgusev/minlp-bench-data/minlplib/nl')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
rows=[];leads=[]
for name in FULL.read_text().splitlines():
 p=DATA/(name+'.nl');r={'name':name,'input_sha256':sha(p),'bytes':p.stat().st_size};rows.append(r)
 if r['bytes']>1000000:r['scan_refusal']='bytes>1000000';continue
 try:
  m=parse_nl_file(str(p));r['n_original']=m.n_vars;r['constraints']=m.n_constraints;r['nodes']=m.n_nodes
  if m.n_vars>100 or m.n_constraints>1000 or m.n_nodes>100000:r['scan_refusal']='size limits';continue
  sq=set();adj={};declines=0
  for f in [m.objective_quadratic_form(50000)]+[m.constraint_quadratic_form(i,50000) for i in range(m.n_constraints)]:
   if f is None:declines+=1;continue
   for i,j,a in zip(*f[:3]):
    if a==0:continue
    if i==j:sq.add(i)
    else:adj.setdefault(i,set()).add(j);adj.setdefault(j,set()).add(i)
  types=m.var_types();eligible={i for i in sq if math.isfinite(m.var_lb(i)[0]) and math.isfinite(m.var_ub(i)[0]) and m.var_lb(i)[0]<m.var_ub(i)[0]}
  centers=[]
  for i in sorted(eligible):
   leaves=sorted(adj.get(i,set()) & eligible)
   if len(leaves)>=2:centers.append({'center':i,'leaves':leaves})
  r.update(raw_centers=centers,quadratic_declines=declines)
  
  paths=[(i,b,d,j) for b in sorted(eligible) for d in sorted(adj.get(b,set()) & eligible) for i in sorted(adj.get(b,set()) & eligible) for j in sorted(adj.get(d,set()) & eligible) if len({i,b,d,j})==4 and i<j and any(types[k]!='binary' for k in (i,b,d,j))][:1]
  r['raw_nonbinary_path_lead']=bool(paths)
  if paths:leads.append(name)
 except Exception as e:r['scan_error']=repr(e)

(ROOT/'raw-source-leads.txt').write_text(''.join(n+'\n' for n in leads))
payload={'solver':'discopt','feature':'quadratic-path-cuts','base':'8740242d1688072bd9b444cc106a5b2370ccad86','role':'Prospective structural declaration before candidate outcomes; all official names retained.','affected_definition':'All official1609 conservatively included. Actual feature work requires native spec <=32 originals, <=1024 columns, 4 distinct bounded square-bearing originals connected by 3 simple graph products; entirely binary paths refused. Raw NL scan is incomplete and excludes no instance from this superset. Native presolve and reformulation can change sources.','affected_count':len(rows),'affected_sha256':sha(ROOT/'affected.txt'),'raw_source_leads_count':len(leads),'raw_source_leads_sha256':sha(ROOT/'raw-source-leads.txt'),'full_set_sha256':sha(FULL),'data_archive_pin':Path('/home/sgusev/repo/minlp-bench/data/minlplib.sha256').read_text(),'scan_limits':{'bytes':1000000,'originals':100,'constraints':1000,'nodes':100000,'quadratic_terms_per_row':50000},'raw_scan_refusals':sum('scan_refusal' in r for r in rows),'raw_scan_errors':sum('scan_error' in r for r in rows),'rows':rows}
(ROOT/'structural-census.json').write_text(json.dumps(payload,indent=2)+'\n')
print('affected',len(rows),'raw leads',len(leads),'refusals',payload['raw_scan_refusals'],'errors',payload['raw_scan_errors'])
