"""Narrow literal-source on/off star recognizer and complete proof replay.
No native plugin, file-name dispatch or solver default changes.
"""
from fractions import Fraction as F
from exact_objective_only_nl_r1382 import parse
from exact_text_nl_r511 import Unsupported
from star_saturation_r1391 import compute as core_compute,verify as core_verify,canonical
import math

def polynomial(row):return {tuple(mon):F(c)for mon,c in row['terms']if F(c)}
def evaluate(p,x):return sum((c*math.prod(x[i]for i in mon)for mon,c in p.items()),F(0))
def normalize(row):
 if row['sense']not in('<=','>='):return None
 p=polynomial(row);sign=1 if row['sense']=='<='else-1
 return {mon:sign*c for mon,c in p.items()if mon},sign*(F(row['rhs'])-p.get((),F(0)))
def candidates(path):
 roots,dom,meta=parse(path);cont=sorted(i for i,v in dom.items()if v[0]=='continuous');bins={i for i,v in dom.items()if v[0]=='binary'}
 if not 2<=len(cont)<=512 or len(bins)!=len(cont):raise Unsupported('one selector per continuous block required')
 if any(dom[i][1]!=0 for i in cont):raise Unsupported('zero continuous lower bounds required')
 obj=polynomial(next(r for r in roots if r['row']==-1));h={i:obj.get((i,i),F(0))for i in cont}
 if any(v<=0 for v in h.values())or any(len(mon)>1 and(not len(mon)==2 or mon[0]!=mon[1]or mon[0]not in cont)for mon in obj):raise Unsupported('positive diagonal continuous quadratic objective required')
 activations={};constraints=[r for r in roots if r['row']>=0]
 for r in constraints:
  normalized=normalize(r)
  if normalized is None:continue
  p,rhs=normalized
  if rhs!=0 or len(p)!=2 or any(len(mon)!=1 for mon in p):continue
  cc=[mon[0]for mon,c in p.items()if mon[0]in h and c>0];bb=[mon[0]for mon,c in p.items()if mon[0]in bins and c<0]
  if len(cc)!=1 or len(bb)!=1:continue
  i,j=cc[0],bb[0];U=-p[(j,)]/p[(i,)]
  if dom[i][2]!=float('inf'):U=min(U,dom[i][2])
  if U<=0:continue
  if i not in activations or U<activations[i]['U']:activations[i]={'selector':j,'U':U,'row':r['row']}
 if set(activations)!=set(cont)or {v['selector']for v in activations.values()}!=bins:raise Unsupported('missing or shared activation selectors')
 out=[]
 for r in constraints:
  norm=normalize(r)
  if norm is None:continue
  p,rhs=norm
  if set(p)!={(i,)for i in cont}:continue
  plus=[i for i in cont if p[(i,)]>0];minus=[i for i in cont if p[(i,)]<0]
  if len(plus)!=1 or len(minus)!=len(cont)-1:continue
  sink=plus[0];s=p[(sink,)];order=minus+[sink];blocks=[]
  for i in order:
   j=activations[i]['selector'];b={'h':h[i],'c':obj.get((i,),F(0)),'f':obj.get((j,),F(0)),'U':activations[i]['U']}
   if i!=sink:b['a']=-p[(i,)]/s
   blocks.append(b)
  model=canonical({'feeds':blocks[:-1],'sink':blocks[-1],'d':rhs/s});out.append({'coupling_row':r['row'],'block_variables':order,'selectors':[activations[i]['selector']for i in order],'activation_rows':[activations[i]['row']for i in order],'model':model,'objective_offset':str(obj.get((),F(0)))})
  if len(out)>8:raise Unsupported('candidate budget')
 return roots,dom,meta,out

def source_point(candidate,proof):
 point={}
 for i,j,(x,y)in zip(candidate['block_variables'],candidate['selectors'],proof['point']):point[i]=F(x);point[j]=F(y)
 return point

def check_source(roots,dom,point):
 assert set(point)==set(dom)
 for i,(kind,l,u)in dom.items():
  assert l<=point[i]<=u
  if kind=='binary':assert point[i]in(0,1)
 objective=None
 for row in roots:
  v=evaluate(polynomial(row),point)
  if row['row']<0:objective=v;continue
  rhs=F(row['rhs']);assert (v<=rhs if row['sense']=='<='else v>=rhs if row['sense']=='>='else v==rhs)
 return objective

def compute(path):
 try:roots,dom,meta,cc=candidates(path)
 except (Unsupported,ValueError,AssertionError,OverflowError)as e:return {'status':'declined','reason':str(e)}
 for candidate in cc:
  proof=core_compute(candidate['model'])
  if proof['status']!='certified_optimal':continue
  point=source_point(candidate,proof)
  try:objective=check_source(roots,dom,point)
  except AssertionError:continue
  assert objective==F(proof['objective'])+F(candidate['objective_offset'])
  return {'status':'certified_optimal','source_sha256':meta['input_sha256'],'candidate':candidate,'core_certificate':proof,'source_point':{str(i):str(x)for i,x in sorted(point.items())},'objective':str(objective)}
 return {'status':'declined','reason':'no full-source saturation witness'}

def verify(path,proof):
 try:
  roots,dom,meta,cc=candidates(path);assert proof['status']=='certified_optimal'and proof['source_sha256']==meta['input_sha256'];candidate=proof['candidate'];assert candidate in cc;assert core_verify(candidate['model'],proof['core_certificate']);point=source_point(candidate,proof['core_certificate']);assert {str(i):str(x)for i,x in sorted(point.items())}==proof['source_point'];objective=check_source(roots,dom,point);assert objective==F(proof['objective'])==F(proof['core_certificate']['lower_bound'])+F(candidate['objective_offset']);return True
 except (Unsupported,ValueError,AssertionError,KeyError,TypeError,OverflowError):return False
