from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,subprocess,zipfile
O=Path(__file__).resolve().parents[2]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
manifest=O/'payload-manifest.json';assert sha(manifest)=='c309b26d8170ba2f0c2013983f2a06e45d199a8677d08bf1663813c8cf22cf4d'
files=json.loads(manifest.read_text())['files']
for p,h in files.items():assert sha(O/p)==h,p
sources=json.loads((O/'source-manifest.json').read_text());git_verified=0
for s in sources:
 if s['source'].startswith('git:'):
  _,solver,commit,path=s['source'].split(':',3)
  b=subprocess.check_output(['git','-C','/home/sgusev/repo/'+solver+'-dev','show',commit+':'+path])
  assert hashlib.sha256(b).hexdigest()==s['sha256'];git_verified+=1
sel=json.loads((O/'source-gate/official-selection.json').read_text());archive=Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip')
assert sha(archive)==sel['archive_sha256']
with zipfile.ZipFile(archive) as z:
 for s in sel['rows']:assert z.read('minlplib/nl/'+s['name']+'.nl')==(O/'source-gate/inputs'/(s['name']+'.nl')).read_bytes()
trace=json.loads((O/'source-gate/pooling_adhya2pq-baseline-trace.json').read_text());rebase=json.loads((O/'checks/native-rebase.json').read_text());old=json.loads((O/'checks/reconstructed-acquisition.json').read_text())
rows=[]
for idx,(built,sw,c) in enumerate(zip(trace['builds'],trace['sweeps'],rebase['builds'])):
 lp=built['lp'];assert lp==sw['lp_before']
 point=list(map(Q,c['pools'][0]['point']));obj=list(map(Q,lp['c']));A=[list(map(Q,r)) for r in lp['A_ub']];b=list(map(Q,lp['b_ub']));box=[tuple(map(Q,r)) for r in lp['bounds']]
 assert len(point)==53
 assert all(dot<=bound for dot,bound in ((sum(v*x for v,x in zip(row,point)),rhs) for row,rhs in zip(A,b)))
 assert all(lo<=x<=hi for x,(lo,hi) in zip(point,box))
 assert all(point[13+4*i+j]==point[i]*point[5+j] for i in range(2) for j in range(4))
 assert all(point[33+k]==point[13+k] for k in range(20))
 lam=[Q(0)]*len(A)
 for i,v in old['lower_certificate']['raw_upper_multipliers'].items():lam[120+int(i)]=Q(v)
 assert min(lam)>=0
 residual=[cost+sum(mult*row[j] for mult,row in zip(lam,A)) for j,cost in enumerate(obj)]
 floor=Q(lp['obj_offset'])-sum(x*y for x,y in zip(lam,b))+sum(min(r*lo,r*hi) for r,(lo,hi) in zip(residual,box))
 value=Q(lp['obj_offset'])+sum(x*y for x,y in zip(obj,point))
 assert floor==Q(c['valid_floor']) and value==Q(c['primal_value'])
 assert value<=Q(old['cutoff'])
 assert 0<=value-floor<Q(18,10**16)
 rows.append({'state':idx,'full_primal_and_P_graph_pass':True,'floor':str(floor),'gap':str(value-floor),'captured_build_equals_actual_sweep_start':True,'retained_extra_cutoff_pass':True})
print(json.dumps({'status':'PASS','payload_files':len(files),'git_source_objects_verified':git_verified,'six_selected_nl_archive_bytes_verified':True,'native_states':rows,'limits':'Static rows/states only, no future numerical persistence or automatic native acquisition inferred.'},indent=2))
