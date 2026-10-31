"""Standalone source-graph expansion/export arithmetic for one scout lead.
No solver row is installed; auxiliary capture/lifetimes/aggregation not qualified.
"""
from pathlib import Path
from fractions import Fraction as F
import sys,json,math,hashlib
from scan_fresh import points
P=Path(__file__).resolve().parent.parent
O=Path(__file__).resolve().parent
p=next(p for p in points(P/'delayed/nvs24.log') if p['number']==10)
ids=[12,11,20,16];mask=5;s=list(map(F,[7,8,2,2,0]));a,x,g,y,z=s
r=[a,x,y,z];linear=[2*g*a,-2*g*x,-2*g*y,2*g*z];cross=[-2*a*x,2*x*y,-2*y*z]
A=[];B=[];bounds={};values={};roles={};co={};constant=g*g

def add(col,v,L,U,val,role):
    if not v:return
    co[col]=co.get(col,F(0))+v
    if col in bounds and bounds[col]!=(L,U):raise ValueError('aliased_column_ranges')
    bounds[col]=(L,U);values[col]=val;roles.setdefault(col,[]).append(role)
for i,v in enumerate(ids):
    _,typ,l,u,m=p['vs'][v];w=u-l;c=(mask>>i)&1;t=1-2*c
    A.append(F(c)-t*l/w);B.append(F(t)/w)
    constant+=r[i]**2*A[i]**2+linear[i]*A[i]
for i in range(3):constant+=cross[i]*A[i]*A[i+1]
for i,v in enumerate(ids):
    _,typ,l,u,m=p['vs'][v]
    vv=2*r[i]**2*A[i]*B[i]+linear[i]*B[i]
    if i:vv+=cross[i-1]*A[i-1]*B[i]
    if i<3:vv+=cross[i]*B[i]*A[i+1]
    if typ==0:vv+=r[i]**2*B[i]**2
    else:
        q,pos,neg,val=p['sq'][v]
        add(q,r[i]**2*B[i]**2,F(0) if l<=0<=u else min(l*l,u*u),max(l*l,u*u),val,'square:'+str(v))
    add(v,vv,l,u,m,'mean:'+str(v))
for i in range(3):
    v,w=ids[i:i+2];q,pos,neg,val=p['ed'][tuple(sorted((v,w)))];l,u=p['vs'][v][2:4];L,U=p['vs'][w][2:4];pr=[l*L,l*U,u*L,u*U]
    add(q,cross[i]*B[i]*B[i+1],min(pr),max(pr),val,'product:'+str((v,w)))
co={k:v for k,v in co.items() if v};factor=F(1)/max(map(abs,co.values()));co={k:v*factor for k,v in co.items()};rhs=-constant*factor
export={k:F(float(v)) for k,v in co.items()};reserve=sum(min((export[k]-v)*bounds[k][0],(export[k]-v)*bounds[k][1]) for k,v in co.items());target=rhs+reserve;b=float(target)
if F(b)>target:b=math.nextafter(b,-math.inf)
value=sum(export[k]*values[k] for k in co)-F(b)
row=[]
for k,v in co.items():
    row.append({'column':k,'roles':roles[k],'exact':str(v),'exported_hex':float(export[k]).hex(),'graph_bounds':list(map(str,bounds[k])),'query_value':str(values[k])})
nonnegative_recession=all(export[k]>=0 for k in co if any(r.startswith('square:') for r in roles[k]))
d={'scope':'ARITHMETIC_SCOUT_CERTIFICATE_ONLY_NOT_SCIP_ROW_OR_NATIVE_ACTIVATION','script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'capture_sha256':hashlib.sha256((P/'delayed/nvs24.log').read_bytes()).hexdigest(),'point':10,'point_metadata':p['meta'],'path':ids,'mask':mask,'scales':list(map(str,s)),'exact_scaling_factor':str(factor),'row':row,'rhs_exact':str(rhs),'coefficient_error_minimum':str(reserve),'rhs_export_hex':b.hex(),'final_row_query_minus_rhs_exact':str(value),'final_row_query_minus_rhs_float':float(value),'max_coefficient':max(map(lambda x:abs(float(x)),export.values())),'min_abs_nonzero_coefficient':min(map(lambda x:abs(float(x)),export.values())),'direct_square_recession_signs_nonnegative':nonnegative_recession,'missing_qualification':['retained SCIP_VAR captures and lifetimes','aggregation/status map beyond strict expression/carrier provenance','SCIP row construction and solver efficacy acceptance','bound/LP-work benefit and original/reference checks']}
(O/'nvs24_export.results.json').write_text(json.dumps(d,indent=2)+'\n');print('row_terms',len(co),'margin',float(value),'rhs',b,'ratio',d['max_coefficient']/d['min_abs_nonzero_coefficient'],'recession',nonnegative_recession)
