"""Exact separable on/off star certificates; no source parsing or native hooks.
All data are rational. Discovery is sufficient only, with fail-closed replay.
"""
from fractions import Fraction as F
import hashlib,json

def canonical(model):
 feeds=[{k:str(F(b[k]))for k in ('h','c','f','U','a')}for b in model['feeds']]
 sink={k:str(F(model['sink'][k]))for k in ('h','c','f','U')};d=str(F(model['d']))
 assert 0<len(feeds)<=4096
 for b in feeds+[sink]:assert F(b['h'])>=0 and F(b['U'])>0
 assert all(F(b['a'])>0 for b in feeds)
 assert all(max(F(x).numerator.bit_length(),F(x).denominator.bit_length())<=1024 for b in feeds+[sink] for x in b.values())
 assert max(F(d).numerator.bit_length(),F(d).denominator.bit_length())<=1024
 return {'feeds':feeds,'sink':sink,'d':d}
def digest(model):return hashlib.sha256(json.dumps(canonical(model),sort_keys=True,separators=(',',':')).encode()).hexdigest()
def interval_min(h,c,U):
 pts=[F(0),U]
 if h>0:pts.append(max(F(0),min(U,-c/(2*h))))
 return min((h*x*x+c*x,x)for x in pts)
def block_min(block,tilt):
 h,c,f,U=(F(block[k])for k in ('h','c','f','U'));v,x=interval_min(h,c+tilt,U);on=v+f
 return min(F(0),on),on,x

def assess(model,lam,point):
 m=canonical(model);lam=F(lam);assert lam>=0;assert len(point)==len(m['feeds'])+1
 lower=-lam*F(m['d']);upper=F(0);activities=[];mins=[]
 for j,b in enumerate(m['feeds']+[m['sink']]):
  x,y=map(F,point[j]);h,c,f,U=(F(b[k])for k in ('h','c','f','U'));assert y in(0,1)and 0<=x<=U*y
  tilt=-lam*F(b['a'])if j<len(m['feeds'])else lam
  best,on,arg=block_min(b,tilt);lower+=best;mins.append({'minimum':str(best),'active_minimum':str(on),'active_argmin':str(arg)});upper+=h*x*x+c*x+f*y;activities.append(x)
 residual=activities[-1]-F(m['d'])-sum((F(b['a'])*activities[i]for i,b in enumerate(m['feeds'])),F(0));assert residual<=0
 return lower,upper,mins,residual

def compute(model):
 m=canonical(model);t=F(m['d'])+sum((F(b['a'])*F(b['U'])for b in m['feeds']),F(0));sink=m['sink'];T=F(sink['U']);h,c,f=(F(sink[k])for k in('h','c','f'))
 if not 0<=t<=T:return {'status':'declined','reason':'saturated feeds give infeasible sink'}
 if t<T:lam=-(2*h*t+c);rule='interior_sink_stationarity'
 else:
  low=F(0)
  for b in m['feeds']:
   hi,ci,fi,U,a=(F(b[k])for k in('h','c','f','U','a'));low=max(low,(2*hi*U+ci)/a,(hi*U*U+ci*U+fi)/(a*U))
  high=min(-(2*h*T+c),-(h*T*T+c*T+f)/T)
  if low>high:return {'status':'declined','reason':'empty multiplier interval'}
  lam=low;rule='all_capacity_multiplier_interval'
 if lam<0:return {'status':'declined','reason':'negative multiplier'}
 point=[[b['U'],'1']for b in m['feeds']]+[[str(t),'1']];lower,upper,mins,residual=assess(m,lam,point)
 if lower!=upper:return {'status':'declined','reason':'block minima do not match witness'}
 return {'status':'certified_optimal','model_sha256':digest(m),'rule':rule,'multiplier':str(lam),'point':point,'lower_bound':str(lower),'objective':str(upper),'block_minima':mins,'coupling_residual':str(residual)}
def verify(model,proof):
 try:
  assert proof['status']=='certified_optimal'and proof['model_sha256']==digest(model)
  lo,hi,mins,r=assess(model,proof['multiplier'],proof['point']);assert lo==hi==F(proof['lower_bound'])==F(proof['objective']);assert mins==proof['block_minima']and str(r)==proof['coupling_residual'];return True
 except (AssertionError,KeyError,ValueError,TypeError,ZeroDivisionError,OverflowError):return False
