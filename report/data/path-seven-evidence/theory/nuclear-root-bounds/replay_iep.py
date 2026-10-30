"""Seven targeted F1 replays; --saved verifies retained proposals with no LP/eigensolver call."""
from pathlib import Path
from types import SimpleNamespace
import sys,json,math
P=Path(__file__).resolve().parent
saved='--saved' in sys.argv
if saved:sys.argv.remove('--saved')
sys.path.insert(0,str(P/'antecedents/research-20260922/nuclear-global/code/review'))
import osil
osil.DIR=str(P/'inputs/osil')
import cert_root_iep as C
old_lp,old_pw=C.linprog,C.perron_w
stream=json.loads((P/'iep-proposals.json').read_text()) if saved else []
position=0

def linprog(*args,**kwargs):
 global position
 if saved:
  q=stream[position];position+=1;assert q['kind']=='lp'
  return SimpleNamespace(status=q['status'],fun=q['fun'],x=C.np.array(q['x']),ineqlin=SimpleNamespace(marginals=C.np.array(q['ineq'])),eqlin=SimpleNamespace(marginals=C.np.array(q['eq'])))
 r=old_lp(*args,**kwargs)
 assert r.status==0
 stream.append(dict(kind='lp',status=r.status,fun=float(r.fun),x=r.x.tolist(),ineq=r.ineqlin.marginals.tolist(),eq=r.eqlin.marginals.tolist()))
 return r

def perron(*args,**kwargs):
 global position
 if saved:
  q=stream[position];position+=1;assert q['kind']=='perron'
  return q['value'],C.np.array(q['w'])
 v,w=old_pw(*args,**kwargs);stream.append(dict(kind='perron',value=float(v),w=w.tolist()));return v,w
C.linprog=linprog;C.perron_w=perron
out=[]
for name in 'nuclearva nuclearvb nuclearvc nuclearvd nuclearve nuclearvf nuclear14'.split():
 kh,S,c=C.main(name)
 assert all(x>0 for x in kh)
 proposal,beta=C.cert_b2(S.G,S.V,c,kh)
 out.append(dict(name=name,kh=list(map(str,kh)),peaking_exact=str(beta),peaking_upper_six=str(C.F(math.ceil(beta*10**6),10**6)),authority='captured OSiL decimals; exact LP-dual/CW replay; native implementation NOT STARTED',proposal=proposal))
 print(name,'certified B2 upper-six',out[-1]['peaking_upper_six'],flush=True)
if saved:
 assert position==len(stream)
 assert out==json.loads((P/'iep-replay.json').read_text())
 print('PASS: seven full exact derivations rechecked from saved proposals; no LP/eigensolver call')
else:
 (P/'iep-proposals.json').write_text(json.dumps(stream,separators=(',',':'))+'\n')
 (P/'iep-replay.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS: retained',len(stream),'untrusted proposals and seven exact results')
