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
   if len(leaves)>=4 and any(types[j]!='binary' for j in [i]+leaves):centers.append({'center':i,'leaves':leaves})
  r.update(raw_centers=centers,quadratic_declines=declines)
  if centers:leads.append(name)
 except Exception as e:r['scan_error']=repr(e)
(ROOT/'affected.txt').write_bytes(FULL.read_bytes())
(ROOT/'raw-source-leads.txt').write_text(''.join(n+'\n' for n in leads))
payload={'solver':'discopt','feature':'book-star-cuts','frozen_base':'8740242d1688072bd9b444cc106a5b2370ccad86','declaration_role':'Prospective structural affected superset, before server outcomes; not an activation list.','affected_definition':'All 1609 official full-set inputs conservatively included: the switch can be read in default native dispatch and presolve/reformulation can change carriers; no input is excluded by an incomplete raw-source scan. Actual extra proof work requires an accepted native spec with 5..32 originals, <=1024 columns, bare power2 squares and simple unit/zero-offset products with a center having >=4 square-bearing neighbors, not entirely binary unit-box marginals. Other solve routes and specs refuse.','affected_count':len(rows),'affected_sha256':sha(ROOT/'affected.txt'),'raw_source_leads_count':len(leads),'raw_source_leads_sha256':sha(ROOT/'raw-source-leads.txt'),'raw_scan_scope':'Syntactic upper/proposal leads only; no actual route/carrier/cut claim and no exhaustive absence proof. Binary square surrogates omitted because production does not admit them.','scan_limits':{'bytes':1000000,'originals':100,'constraints':1000,'nodes':100000,'quadratic_terms_per_row':50000},'runtime_caps':{'originals':32,'columns_and_descriptors':1024,'centers':8,'leaves':16,'fixed_embedding_repricings':256,'rows':8,'rational_bits':4096,'soft_seconds':1,'samples_per_form':9,'forms':3,'root_calls':1},'rows':rows}
(ROOT/'structural-census.json').write_text(json.dumps(payload,indent=2));print('affected',len(rows),'raw leads',len(leads),'scan refusals',sum('scan_refusal'in r for r in rows),'scan errors',sum('scan_error'in r for r in rows))
