"""Exact bounded source audit. Reader only; no solve and no relaxation changes."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict,Counter
import json,importlib.util,hashlib,zipfile,os
for k in ['OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('retained',HERE/'antecedents/native-structure-fit/check_structure.py');old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
from discopt.modeling import from_nl
from discopt.modeling.core import Variable,Constant,BinaryOp,UnaryOp
permutation=list(range(20,44))+list(range(20))+list(range(44,53))
def poly(e):
 if isinstance(e,(int,float)):return {():F(float(e))} if e else {}
 if isinstance(e,Variable):return {(permutation[e._index],):F(1)}
 if isinstance(e,Constant):return poly(float(e.value))
 if isinstance(e,UnaryOp):
  assert e.op=='neg',e.op
  return {k:-v for k,v in poly(e.operand).items()}
 assert isinstance(e,BinaryOp),type(e)
 a,b=poly(e.left),poly(e.right);r=defaultdict(F)
 if e.op in ['+','-']:
  for k,v in a.items():r[k]+=v
  for k,v in b.items():r[k]+=v if e.op=='+' else -v
 elif e.op=='*':
  for k,v in a.items():
   for l,w in b.items():r[tuple(sorted(k+l))]+=v*w
 else:raise ValueError(e.op)
 assert all(len(k)<=2 for k in r)
 return {k:v for k,v in r.items() if v}
def canonical(p,sense):
 p={k:v for k,v in p.items() if v}
 if sense=='>=':p={k:-v for k,v in p.items()};sense='<='
 if sense=='==' and p and p[min(p)]<0:p={k:-v for k,v in p.items()}
 return (sense,tuple(sorted(p.items())))
def dump_poly(p):return [{'monomial':list(k),'coefficient':str(v)} for k,v in sorted(p.items())]
def main():
 d=old.read(HERE/'inputs/retained/genpooling_lee2.osil');native=old.lee_native(d)
 nl=HERE/'inputs/official/genpooling_lee2.nl';m=from_nl(str(nl));assert len(m._variables)==53 and len(m._constraints)==92
 original={}
 for i,r in enumerate(d['rows']):
  p={ (k,):F(float(v)) for k,v in r['lin'].items()};p.update({k:F(float(v)) for k,v in r['quad'].items()})
  if r['lo']==r['hi']:p[()]=-F(float(r['lo']));s='=='
  elif r['lo']=='-INF':p[()]=-F(float(r['hi']));s='<='
  else:assert r['hi']=='INF';p[()]=-F(float(r['lo']));s='>='
  original[i]=canonical(p,s)
 matches=defaultdict(list)
 for i,r in original.items():matches[r].append(i)
 rows=[]
 for i,c in enumerate(m._constraints):
  p=poly(c.body);p[()]=p.get((),F(0))-F(float(c.rhs));key=canonical(p,c.sense)
  assert matches[key],('unmatched row',i,key)
  j=matches[key].pop(0);rows.append({'nl_row':i,'retained_row':j,'sense':c.sense,'polynomial_minus_rhs':dump_poly(p)})
 assert all(not v for v in matches.values())
 domains=[]
 for i,v in enumerate(m._variables):
  j=permutation[i];lo,hi=F(float(v._lb)),F(float(v._ub));assert (lo,hi)==tuple(F(float(q)) for q in d['bounds'][j])
  assert ('binary' in v.var_type.value)==(d['types'][j]=='B')
  domains.append({'nl_column':i,'retained_column':j,'lo':str(lo),'hi':str(hi),'type':v.var_type.value})
 objective=poly(m._objective.expression);assert objective=={(k,):F(float(v)) for k,v in d['obj'].items()};assert m._objective.sense.value=='minimize'
 corpus=Path('/home/sgusev/minlp-bench-data/minlplib');z=corpus/'minlplib_nl.zip';raw=z.read_bytes();archive_hash=hashlib.sha256(raw).hexdigest();expected=(HERE/'inputs/harness/data/minlplib.sha256').read_text().splitlines()[0].split()[0];assert archive_hash==expected
 with zipfile.ZipFile(z) as arc:
  names=[n for n in arc.namelist() if n.endswith('/genpooling_lee2.nl') or n=='genpooling_lee2.nl'];assert len(names)==1;assert arc.read(names[0])==nl.read_bytes()
 count=len(list((corpus/'nl').glob('*.nl')));full=(HERE/'inputs/harness/sets/full.txt').read_text().splitlines();assert count==1609 and 'genpooling_lee2' in full
 census=[]
 for p in sorted((HERE/'inputs/retained').glob('*.osil')):
  q=old.read(p);census.append({'name':q['name'],'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'variables':len(q['names']),'rows':len(q['rows']),'literal_P':q['name']=='genpooling_lee2'})
 result={'official_sha256':hashlib.sha256(nl.read_bytes()).hexdigest(),'pinned_archive_sha256':archive_hash,'archive_member':names[0],'corpus_file_count':count,'selection':'one predeclared official lee2 plus exactly seven retained files; not a corpus structural census','rows':rows,'domains':domains,'objective':dump_poly(objective),'native_mapping':native,'retained_selection':census,'live_state_admitted':False}
 (HERE/'source-audit.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS: all 53 domains, all 92 rows and complete objective match retained schema after explicit permutation and binary64 decoding; pinned archive and 1609-file count verified')
if __name__=='__main__':main()
