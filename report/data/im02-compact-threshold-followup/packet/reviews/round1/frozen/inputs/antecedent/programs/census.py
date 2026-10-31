"""Bounded STATIC recognition only. Never authenticates a native importer."""
from pathlib import Path
from fractions import Fraction as F
import sys,time,json,hashlib,zipfile,collections
from types import SimpleNamespace
D=Path(__file__).resolve().parents[1];N=D/'inputs/notes/solver_improvements/consolidated/features';sys.path.insert(0,str(N))
import source_admission as sa
from transport.model import Source,Row,polynomial,Work
from transport.compiler import groups_of,compile_plan,compile_model
ROOT=Path('/home/sgusev/minlp-bench-data/minlplib'); names=(D/'inputs/harness/sets/full.txt').read_text().splitlines()
def sha(data):return hashlib.sha256(data).hexdigest()
def source(ex,identity):
 if ex.sense!='minimize' or any(k not in ('binary','integer') or lo!=0 or hi!=1 for k,lo,hi in ex.domains):raise ValueError('not complete binary minimization')
 polys=[]
 for node in ex.nodes:
  tag=node[0]
  if tag=='affine': p={():node[1],**{(i,):v for i,v in node[2]}}
  elif tag=='sum':
   p={}
   for child in node[1]:
    for m,v in polys[child].items():p[m]=p.get(m,F(0))+v
  elif tag=='neg':p={m:-v for m,v in polys[node[1]].items()}
  elif tag in ('mul','pow','div'):
   a=polys[node[1]]; b=polys[node[2]]
   if tag=='div':
    den=ex.nodes[node[2]]
    if den[0]!='affine' or den[2] or not den[1]:raise ValueError('nonconstant divisor')
    p={m:v/den[1] for m,v in a.items()}
   else:
    if tag=='pow':
     if ex.nodes[node[2]]!=('affine',F(2),()):raise ValueError('nonsquare power')
     b=a
    if len(a)*len(b)>100000:raise ValueError('expansion cap')
    p={}
    for i,u in a.items():
     for j,v in b.items():
      m=tuple(sorted(i+j))
      if len(m)>2:raise ValueError('nonquadratic')
      p[m]=p.get(m,F(0))+u*v
  else:raise ValueError('unsupported '+tag)
  polys.append(dict(polynomial(p,len(ex.columns))))
 return Source(ex.columns,polynomial(polys[ex.objective],len(ex.columns)),tuple(Row(s,polynomial(polys[i],len(ex.columns),1)) for s,i in ex.rows),identity)
def main():
 records=[]; static=[]
 archive=ROOT/'minlplib_nl.zip'
 z=zipfile.ZipFile(archive);members={Path(x).name:x for x in z.namelist() if x.endswith('.nl')}
 for name in names:
  p=ROOT/'nl'/(name+'.nl'); data=p.read_bytes();h=[x.decode('ascii').partition('#')[0].split() for x in data.split(b'\n')[:10]]
  rec={'name':name,'nl_sha256':sha(data),'bytes':len(data)};records.append(rec)
  # Entire declared integer count must cover n, and source rows must be affine.
  try:
   n,m=map(int,h[1][:2]);disc=sum(map(int,h[6]));rec.update(n=n,m=m)
   if disc!=n or int(h[2][0]) or n>4096 or m>4096:rec['status']='header_outside_scope';continue
   cap=time.perf_counter()+3
   # Diagnostic raw parser: deliberately does not fabricate a .col or native mapping.
   ca=sa._Canonical(cap); audit=sa._Audit(data,sa.Capabilities(affine_rows=True,powers=True),ca.budget);audit.audit()
   nb,ni,_,_,oi=audit.h[5];nonlinear=audit.h[3][1];domains=[]
   for i,(kind,values) in enumerate(zip(*audit.variable_bounds)):
    k='integer' if nonlinear-oi<=i<nonlinear or i>=audit.n-ni else 'binary' if audit.n-nb-ni<=i<audit.n-ni else 'continuous'
    domains.append((k,*sa._ordinary_bound(kind,values,ca)))
   obj=sa._raw_expression(audit.objective_lines,ca);obj=ca.add((obj,ca.affine(terms=((i,ca.q(v)) for i,v in audit.gradient))))
   rows=[]
   for i,(kind,values) in enumerate(zip(*audit.row_bounds)):
    body=ca.affine(terms=((j,ca.q(v)) for j,v in audit.matrix.get(i,())))
    lo,hi=sa._ordinary_bound(kind,values,ca)
    sides=(('==',lo),) if kind==4 else tuple((sense,bound) for sense,bound in (('>=',lo),('<=',hi)) if bound is not None)
    rows.extend((sense,ca.add((body,ca.affine(-bound)))) for sense,bound in sides)
   ex=sa.ExactSource(tuple('ordinal_'+str(i) for i in range(n)),tuple(domains),audit.objective_sense,tuple(ca.nodes),obj,tuple(rows))
   src=source(ex,(rec['nl_sha256'],'diagnostic ordinals only; no native mapping'))
   rec['source_signature']=src.signature;rec['col_present']=p.with_suffix('.col').exists()
   rec['groups']=[{'row':g.row,'indices':g.indices,'count':g.cardinality} for g in groups_of(src,Work(cap))]
   rec['status']='static_source';static.append(name)
   # All accepted raw source bytes must match the pinned archive member.
   rec['archive_member']=members[p.name];rec['archive_member_equal']=z.read(members[p.name])==data
   out=D/'inputs/corpus'/name;out.mkdir(parents=True,exist_ok=True)
   (out/(name+'.nl')).write_bytes(data)
   def poly(p):return [[m,str(v)] for m,v in p]
   (out/'source.json').write_text(json.dumps(dict(names=src.names,domains=ex.domains,sense=src.sense,objective=poly(src.objective),rows=[dict(sense=r.sense,polynomial=poly(r.polynomial)) for r in src.rows]),default=str,indent=2)+'\n')
   rec['forms']={}
   for form in ('center','transport_full','transport_sparse','ordered_metric','monge'):
    try:
     plan=compile_plan(src,form=form,deadline=time.perf_counter()+5);tgt=compile_model(src,plan,deadline=time.perf_counter()+5)
     rec['forms'][form]=dict(status=plan.status,blocks=len(plan.blocks),added_columns=len(tgt.names)-n,added_rows=len(tgt.rows)-len(src.rows),objective_terms=len(tgt.objective),pair_terms=sum(len(mon)==2 for mon,v in tgt.objective),row_nonzeros=sum(sum(bool(mon) for mon,v in r.polynomial) for r in tgt.rows))
    except (ValueError,RuntimeError) as e:rec['forms'][form]={'refusal':str(e)}
  except (ValueError,RuntimeError,FileNotFoundError) as e:rec['status']='limited_or_refused';rec['reason']=str(e)
 out=dict(authority='STATIC ordinal-only raw-source recognition; no .col/native identity or speed claim',selection='all 1609 full names; header all integer, affine rows, n,m<=4096; raw grammar/caps next; all forms attempted regardless outcome',archive_sha256=sha(archive.read_bytes()),metadata_sha256=sha((ROOT/'instancedata.csv').read_bytes()),counts=dict(collections.Counter(r['status'] for r in records)),records=records)
 (D/'results/census.json').write_text(json.dumps(out,indent=2)+'\n')
 print(out['counts']);print('static sources',static)
 for r in records:
  if r.get('forms'):print(r['name'],len(r['groups']),r['forms'])
if __name__=='__main__':main()
