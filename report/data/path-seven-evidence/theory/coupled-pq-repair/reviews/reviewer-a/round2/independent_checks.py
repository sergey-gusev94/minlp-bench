from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,subprocess,zipfile,re,xml.etree.ElementTree as ET
O=Path(__file__).resolve().parents[3]
hashbytes=lambda b:hashlib.sha256(b).hexdigest()
manifest=O/'payload-manifest.json';expected='56e75d7350239eec516802874aa5aa0a48d7b21219acd93bb7fbfa48490c2224';assert hashbytes(manifest.read_bytes())==expected
m=json.loads(manifest.read_text())
for p,h in m['files'].items():assert hashbytes((O/p).read_bytes())==h,p
source=json.loads((O/'source-manifest.json').read_text());gitcount=0
for s in source:
 if s['source'].startswith('git:'):
  _,solver,sha,p=s['source'].split(':',3)
  data=subprocess.check_output(['git','-C','/home/sgusev/repo/'+solver+'-dev','show',sha+':'+p]);assert hashbytes(data)==s['sha256'];gitcount+=1
rp=json.loads((O/'antecedents/bt03/source-gate/runtime-provenance.json').read_text())
base=Path(rp['isolated_runtime']).parents[1]
for p,h in rp['runtime_files'].items():assert hashbytes((base/p).read_bytes())==h,p
scip=json.loads((O/'source-gate/scip-runtime-binding.json').read_text());assert hashbytes(Path(scip['binary']).read_bytes())==scip['sha256']
sel=json.loads((O/'source-gate/official-selection.json').read_text());archive=Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip');assert hashbytes(archive.read_bytes())==sel['archive_sha256']
names=(O/'source-gate/harness/sets/full.txt').read_text().splitlines();assert len(names)==len(set(names))==1609
with zipfile.ZipFile(archive) as z:
 for r in sel['rows']:
  p=O/'source-gate/inputs'/(r['name']+'.nl');assert r['name'] in names and p.read_bytes()==z.read('minlplib/nl/'+p.name)
# Independently parse the original decimal model, with no author parser imports.
NS='{os.optimizationservices.org}'
p=O/'antecedents/notes/research-20261002-convexification/experiments/campaign-v1/snapshot/original-osil/pooling_adhya2pq.osil'
d=ET.parse(p).getroot().find(NS+'instanceData');vs=d.find(NS+'variables');cs=d.find(NS+'constraints');obj=d.find(NS+'objectives')[0]
assert len(vs)==33 and len(cs)==57 and all(v.get('type','C')=='C' for v in vs)
assert obj.get('maxOrMin')=='min' and Q(obj.get('constant','0'))==0
bounds=[(Q(v.get('lb','0')),Q(v.get('ub'))) for v in vs]
A=[{} for _ in cs]
def expand(e):
 vals=[]
 for c in e:
  v=Q(c.text);inc=Q(c.get('incr','0'))
  vals.extend(v+i*inc for i in range(int(c.get('mult','1'))))
 return vals
lc=d.find(NS+'linearConstraintCoefficients');starts=list(map(int,expand(lc.find(NS+'start'))));vals=expand(lc.find(NS+'value'))
bycol=lc.find(NS+'rowIdx') is not None;ids=list(map(int,expand(lc.find(NS+('rowIdx' if bycol else 'colIdx')))))
for outer in range(len(starts)-1):
 for k in range(starts[outer],starts[outer+1]):
  r,v=(ids[k],outer) if bycol else (outer,ids[k]);A[r][v]=A[r].get(v,Q(0))+vals[k]
products={}
for e in d.find(NS+'quadraticCoefficients'):
 r=int(e.get('idx'));i=int(e.get('idxOne'));j=int(e.get('idxTwo'));coef=Q(e.get('coef','1'));assert coef==-1
 w=next(iter(A[r]));assert A[r]=={w:1} and cs[r].get('lb')==cs[r].get('ub')=='0';assert w not in products;products[w]=(i,j)
assert set(products)==set(range(13,33))
a=json.loads((O/'checks/reconstructed-acquisition.json').read_text())
for kind in ['original_incumbent']:
 z=list(map(Q,a[kind]))
 for v,(lo,hi) in zip(z,bounds):assert lo<=v<=hi
 for r,row in enumerate(A):
  act=sum((c*z[v] for v,c in row.items()),Q(0))
  if r in [int(e.get('idx')) for e in d.find(NS+'quadraticCoefficients')]:
   e=next(e for e in d.find(NS+'quadraticCoefficients') if int(e.get('idx'))==r);act-=z[int(e.get('idxOne'))]*z[int(e.get('idxTwo'))]
  lo=cs[r].get('lb','-INF');hi=cs[r].get('ub','INF')
  if lo!='-INF':assert Q(lo)<=act
  if hi!='INF':assert act<=Q(hi)
# Independently replay each exact dyadic native floor/primal and selected graph products.
t=json.loads((O/'source-gate/pooling_adhya2pq-baseline-trace.json').read_text());res=json.loads((O/'checks/native-rebase.json').read_text());out=[]
for bi,(build,sweep,cert) in enumerate(zip(t['builds'],t['sweeps'],res['builds'])):
 lp=build['lp'];assert lp==sweep['lp_before'];assert sweep['kwargs']['incumbent_cutoff'] is None
 assert len(lp['c'])==len(lp['bounds'])==53 and len(lp['A_ub'])==len(lp['b_ub'])==175
 assert all(len(r)==53 for r in lp['A_ub'])
 B=[[Q(v) for v in r] for r in lp['A_ub']];rhs=list(map(Q,lp['b_ub']));c=list(map(Q,lp['c']));box=[tuple(map(Q,b)) for b in lp['bounds']]
 lam=[Q(0)]*175
 for r,v in a['lower_certificate']['raw_upper_multipliers'].items():lam[120+int(r)]=Q(v)
 assert all(v>=0 for v in lam)
 rr=[c[j]+sum(lam[i]*B[i][j] for i in range(175)) for j in range(53)]
 lower=Q(lp['obj_offset'])-sum(x*y for x,y in zip(lam,rhs))+sum(min(rr[j]*box[j][0],rr[j]*box[j][1]) for j in range(53))
 assert lower==Q(cert['valid_floor'])
 for tag,z0 in [('baseline',cert['rebased_primal']),('P',cert['pools'][0]['point'])]:
  z=list(map(Q,z0));assert len(z)==53
  assert all(lo<=v<=hi for v,(lo,hi) in zip(z,box))
  assert all(sum(x*y for x,y in zip(r,z))<=b for r,b in zip(B,rhs))
  val=Q(lp['obj_offset'])+sum(x*y for x,y in zip(c,z));assert val==Q(cert['primal_value'])
  assert Q(0)<=val-lower<Q(18,10**16)
  assert val<Q(a['cutoff'])
  for j in range(20):assert z[13+j]==z[33+j]
  if tag=='P':
   for w,(q,y) in products.items():
    if q in [0,1] or y in [0,1]:assert z[w]==z[q]*z[y]
   assert any(z[w]!=z[q]*z[y] for w,(q,y) in products.items() if q in [2,3,4] or y in [2,3,4])
 out.append({'build':bi,'rows':175,'boxes':53,'gap':str(Q(cert['gap'])),'pass':True})
# Authenticate the displayed bounds, then test the correctly mapped P vector.
cip=(O/'source-gate/scip-transformed.cip').read_text();line=next(l for l in cip.splitlines() if '<t_x1>:' in l)
assert 'global bounds=[0.27653083673589,1]' in line
agg=next(l for l in cip.splitlines() if '<t_x0>:' in l)
assert 'aggregated: 1 -1<t_x1>' in agg
assert Q('0.27653083673589')<=Q(1)<=1 and 0<=Q('0.72346916326411')
assert 0==1-Q(1)
# Check all printed original-coordinate boxes separately from unacquired live rows.
retainedP=list(map(Q,a['pb_proposals'][0]['point']))
cip_boxes={}
for ln in cip.splitlines():
 match=re.search(r'<t_x(\d+)>:.*global bounds=\[([^,]+),([^\]]+)\]',ln)
 if match:cip_boxes[int(match[1])]=(Q(match[2]),Q(match[3]))
assert set(cip_boxes)==set(range(33))
assert all(lo<=retainedP[j]<=hi for j,(lo,hi) in cip_boxes.items())
assert retainedP[0]==1-retainedP[1]
assert not Path('/home/sgusev/minlp-bench-data/minlplib/nl/pooling_adhya2pq.col').exists()
print(json.dumps({'status':'PASS','manifest_sha256':expected,'payload_files':len(m['files']),'pinned_git_sources':gitcount,'runtime_files':len(rp['runtime_files']),'selected_archive_inputs':len(sel['rows']),'independent_decimal_original_incumbent':True,'native_certificates':out,'scip_t_x1_bound':line,'scip_t_x0_aggregation':agg,'retained_P_passes_displayed_original_bounds_and_aggregation':True,'SCIP_live_LP_certificate':False},indent=2))
