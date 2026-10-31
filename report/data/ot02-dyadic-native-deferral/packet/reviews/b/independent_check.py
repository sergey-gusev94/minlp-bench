from pathlib import Path
from fractions import Fraction as F
import hashlib,json,math,importlib.util,copy,collections,subprocess
P=Path(__file__).resolve().parents[2];D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price'
R=P/'reviews/b'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,v):(R/n).write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
manifest=json.loads((P/'payload-manifest.json').read_text());assert sha(P/'payload-manifest.json')=='7df9e9d64ed41ce8dbcb6794accaa9dba7521c18cacd9d759e1f9d7e41aeaa0f'
for name,record in manifest['files'].items():assert sha(P/name)==record['sha256']
raw=json.loads((D/'raw/original.json').read_text());m=json.loads((D/'role-proposal.json').read_text());report=json.loads((P/'source-audit.json').read_text())
# A separate exact polynomial evaluator, including the full stored sides/constants.
def q(x):
 y=float.fromhex(x);assert math.isfinite(y);return F(y)
def plus(x,y):
 r=collections.defaultdict(F,x)
 for term,value in y.items():r[term]+=value
 return {k:v for k,v in r.items() if v}
def times(x,y):
 r=collections.defaultdict(F)
 for a,u in x.items():
  for b,v in y.items():r[tuple(sorted(a+b))]+=u*v
 return {k:v for k,v in r.items() if v}
visits=0;scalars=0
def walk(e):
 global visits,scalars
 visits+=1;kind=e['type'];cs=e['children']
 if kind=='var':return {(e['index'],):F(1)}
 if kind=='val':scalars+=1;return {():q(e['value'])}
 if kind=='sum':
  scalars+=1+len(e['coefs']);r={():q(e['constant'])}
  for co,c in zip(e['coefs'],cs):r=plus(r,{k:q(co)*v for k,v in walk(c).items()})
  return r
 if kind=='prod':
  scalars+=1;r={():q(e['coef'])}
  for c in cs:r=times(r,walk(c))
  return r
 assert kind=='pow' and len(cs)==1 and q(e['exponent'])==2
 scalars+=1;r=walk(cs[0]);return times(r,r)
inf=q(raw['infinity'])
def side(t):return '-inf' if q(t)<=-inf else 'inf' if q(t)>=inf else q(t)
canonical=[];linrefs=0
for row in raw['rows']:
 if 'linear' in row:
  linrefs+=len(row['linear']);poly={}
  for j,co in row['linear']:poly=plus(poly,{(j,):q(co)})
 else:poly=walk(row['expr'])
 constant=poly.pop((),F(0));lo,hi=side(row['lb']),side(row['ub'])
 canonical.append({'p':{str(k):str(v) for k,v in sorted(poly.items())},'lb':str(lo-constant) if isinstance(lo,F) else lo,'ub':str(hi-constant) if isinstance(hi,F) else hi})
old=json.loads((D/'canonical.json').read_text());assert canonical==old['rows']
for actual,expected in zip(raw['vars'],old['vars']):
 assert actual['type']==expected['type'] and str(side(actual['lb']))==expected['lb'] and str(side(actual['ub']))==expected['ub']
assert raw['sense']==1 and q(raw['offset'])==0
assert {j:q(v['obj']) for j,v in enumerate(raw['vars']) if q(v['obj'])}=={m['objective']:F(-1)}
assert visits==4947 and linrefs==384
native_scalars=scalars+3*len(raw['vars'])+2*len(raw['rows'])+linrefs
assert native_scalars==6057
# Execute only the newly authored audit function in memory: no main, no writes.
spec=importlib.util.spec_from_file_location('new_audit_under_review',P/'audit_source.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
assert module.audit(raw,m)==report
refusals=0
for row_id in report['witness_rows']:
 r=copy.deepcopy(raw);del r['rows'][int(row_id)]
 try:module.audit(r,m)
 except AssertionError:refusals+=1
 else:raise AssertionError('missing witness accepted '+row_id)
assert refusals==293
# Recompute the scalar directly, independently of the source audit's helpers.
K=F(m['K']);V={int(i):F(v) for i,v in m['V'].items()};c={int(i):F(v) for i,v in m['c'].items()}
import ast
G={ast.literal_eval(ij):F(v) for ij,v in m['G'].items()};N=m['N'];beta=F(float(K))
A={j:sum(V[i]*K*G.get((i,j),F(0)) for i in range(N)) for j in range(N)}
cap=beta+sum(c[j]*max(F(0),A[j]-beta*V[j]) for j in range(N));export=float.fromhex(report['smallest_outward'])
assert cap==F(report['exact_D']) and F(export)>=cap and F(math.nextafter(export,-math.inf))<cap
assert report['beta']==float(K).hex()=='0x1.3333333333333p+0'
assert int.from_bytes(__import__('struct').pack('>d',float.fromhex('0x1.33b7952d234f3p+0')),'big')-int.from_bytes(__import__('struct').pack('>d',export),'big')==7
# Reconcile all new native observations and recorded build commands.
cmds=json.loads((P/'commands.json').read_text());assert len(cmds)==3
for cmd in cmds:assert cmd['status']=='COMPLETED' and cmd['exit_code']==0 and sha(P/cmd['stdout'])==cmd['stdout_sha256']
assert len([x for x in cmds[1]['argv'] if x.endswith('.o')])==435 # 434 unchanged plus new probe
native=(P/'raw/native.log').read_text();reads=[]
for line in native.splitlines():
 if line.startswith('READBACK '):reads.append(dict(kv.split('=',1) for kv in line.split()[1:]))
assert [(r['cycle'],r['point'],r['stage']) for r in reads]==[('0','transformed','3'),('0','presolved','7'),('1','transformed','3'),('1','presolved','7')]
assert all(r['active']==r['direct']==r['unit']==r['infinity']=='1' and r['status']=='0' and r['ub']=='0x1.5af1d78b58c4p+66' for r in reads)
assert all(t not in (P/'source/source_scan.c').read_text() for t in ['SCIPtightenVar','SCIPchgVar','0x1.33b7952d234f3'])
result={'manifest_files':len(manifest['files']),'canonical_rows':len(canonical),'variables':len(raw['vars']),'expression_visits':visits,'native_scalar_inputs':native_scalars,'linear_refs':linrefs,'new_audit_recomputed':True,'required_row_deletions_refused':refusals,'new_native_invocations':1,'readbacks':reads,'unmodified_linked_objects':434,'exact_D':str(cap),'outward_export':export.hex(),'seven_steps_confirmed':True,'no_publication_call':True,'claim':'Independent read-only evidence checks; no native feature qualification'}
save('checks.json',result);print(json.dumps(result,indent=2))
