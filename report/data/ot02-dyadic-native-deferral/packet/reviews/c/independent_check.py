"""Independent read-only saved-source and final-packet review checks."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import json,hashlib,math,importlib.util,copy,re,subprocess
P=Path(__file__).resolve().parents[2]
D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price'
O=Path(__file__).resolve().parent
raw=json.loads((D/'raw/original.json').read_text())
canonical=json.loads((D/'canonical.json').read_text())
m=json.loads((D/'role-proposal.json').read_text())
visits=0;scalars=0
num=lambda s:F(float.fromhex(s))
def poly(e):
 global visits,scalars
 visits+=1;k=e['type'];cs=e['children']
 if k=='var':return {(e['index'],):F(1)}
 if k=='val':scalars+=1;return {():num(e['value'])}
 if k=='sum':
  scalars+=1+len(cs);z=Counter({():num(e['constant'])})
  for child,c in zip(cs,e['coefs']):
   for term,a in poly(child).items():z[term]+=num(c)*a
  return {term:a for term,a in z.items() if a}
 if k=='prod':
  scalars+=1;z={():num(e['coef'])}
  for child in cs:
   q=poly(child);n=Counter()
   for u,a in z.items():
    for v,b in q.items():n[tuple(sorted(u+v))]+=a*b
   z={term:a for term,a in n.items() if a}
  return z
 assert k=='pow' and num(e['exponent'])==2;scalars+=1
 q=poly(cs[0]);n=Counter()
 for u,a in q.items():
  for v,b in q.items():n[tuple(sorted(u+v))]+=a*b
 return {term:a for term,a in n.items() if a}
inf=num(raw['infinity'])
def bound(s):
 a=num(s);return 'inf' if a>=inf else '-inf' if a<=-inf else str(a)
rows=[]
for rr in raw['rows']:
 if 'linear' in rr:
  q=Counter()
  for i,c in rr['linear']:q[(i,)]+=num(c)
 else:q=poly(rr['expr'])
 constant=q.pop((),F(0));q={term:a for term,a in q.items() if a}
 lo,hi=(bound(rr[k]) for k in ['lb','ub'])
 lo=str(F(lo)-constant) if lo not in ['inf','-inf'] else lo
 hi=str(F(hi)-constant) if hi not in ['inf','-inf'] else hi
 rows.append({'p':{str(term):str(a) for term,a in sorted(q.items())},'lb':lo,'ub':hi})
assert rows==canonical['rows'] and visits==4947
assert [{'lb':bound(v['lb']),'ub':bound(v['ub']),'type':v['type']} for v in raw['vars']]==canonical['vars']
N,T=m['N'],m['T'];K=F(m['K']);V={int(i):F(v) for i,v in m['V'].items()};G={eval(i,{'__builtins__':{}}):F(v) for i,v in m['G'].items()};c={int(i):F(v) for i,v in m['c'].items()}
A=[sum(V[i]*K*G.get((i,j),F(0)) for i in range(N)) for j in range(N)]
beta=F(float(K));cap=beta+sum(c[i]*max(F(0),A[i]-beta*V[i]) for i in range(N))
up=float(cap)
if F(up)<cap:up=math.nextafter(up,math.inf)
assert up.hex()=='0x1.33b7952d234ecp+0' and F(up)>=cap>F(math.nextafter(up,-math.inf))
# Exact greedy normalization point independently checks weak-duality slack.
remaining=F(1);point=[F(0)]*N
for i in sorted(range(N),key=lambda i:A[i]/V[i],reverse=True):
 point[i]=min(c[i],remaining/V[i]);remaining-=V[i]*point[i]
assert remaining==0
slack=sum(max(F(0),A[i]-beta*V[i])*(c[i]-point[i])+max(F(0),beta*V[i]-A[i])*point[i] for i in range(N))
assert slack==cap-sum(A[i]*point[i] for i in range(N)) and slack>=0
# Import only this packet's pure saved-source function, not its writing main.
spec=importlib.util.spec_from_file_location('newaudit',P/'audit_source.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
result=module.audit(raw,m);saved=json.loads((P/'source-audit.json').read_text());assert result==saved
assert sum(result['witnesses'].values())==293 and len(result['extra_rows'])==24
refusals=0
for i in result['witness_rows']:
 r=copy.deepcopy(raw);del r['rows'][int(i)]
 try:module.audit(r,m)
 except (AssertionError,ValueError,KeyError):refusals+=1
 else:raise AssertionError('necessary-row deletion accepted')
assert refusals==293
# Exact preimage reconstruction: every prior 46-file target member is retained.
pre=P/'attempts/pre-review-correction';old=json.loads((pre/'payload-manifest-before.json').read_text());mapping=json.loads((pre/'preimage-map.json').read_text())
for name,h in old['files'].items():
 path=P/(mapping[name] if name in mapping else name)
 assert hashlib.sha256(path.read_bytes()).hexdigest()==h['sha256'] and path.stat().st_size==h['bytes'],name
log=(P/'raw/native.log').read_text();assert len(log.encode())==4822
readbacks=[dict(token.split('=',1) for token in line.split()[1:]) for line in log.splitlines() if line.startswith('READBACK ')]
assert len(readbacks)==4
for r in readbacks:
 assert r['active']==r['direct']==r['unit']==r['infinity']=='1' and r['status']=='0' and float.fromhex(r['scalar'])==1 and float.fromhex(r['offset'])==0
assert [(r['cycle'],r['point'],r['stage']) for r in readbacks]==[('0','transformed','3'),('0','presolved','7'),('1','transformed','3'),('1','presolved','7')]
assert log.count('RESET ')==2
text=(P/'report-readback.txt').read_text();flat=''.join(text.split());assert 'nodedicatedbytecap' in flat and 'presolving/nuclearrootbounds/enabled' in flat
final=(P/'raw/latex-corrected-final.log').read_text();assert all(w not in final for w in ['Overfull','undefined','Undefined','Rerun'])
manifest=json.loads((P/'payload-manifest.json').read_text());assert len(manifest['files'])==59
assert hashlib.sha256((P/'payload-manifest.json').read_bytes()).hexdigest()=='ed2aa92572fb230c86ca4ee4f5750255e89050525b99bcc3a084c440b270842d'
checks={'status':'PASS','rows_independently_expanded':len(rows),'variables_independently_reconciled':len(raw['vars']),'expression_visits':visits,'source_audit_output_identical':True,'required_row_deletions_refused':refusals,'exact_D':str(cap),'outward':up.hex(),'dual_slack':str(slack),'prior_target_members_reconstructed':len(old['files']),'native_readbacks':len(readbacks),'native_stdout_bytes':len(log.encode()),'report_correction_and_layout':True,'payload_files':len(manifest['files']),'native_execution_or_build':False}
(O/'checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps(checks))
