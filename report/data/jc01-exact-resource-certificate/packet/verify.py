"""Independent certificate checks, using a separate closed-source reconstruction."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json

HERE=Path(__file__).resolve().parent

def require(ok,msg):
    if not ok:raise ValueError(msg)

def integer(x):return type(x) is int

def source(data):
    # Reconstruct every record of this closed saved source from its independent layout.
    text=data.decode('ascii');a=[line.split('#',1)[0].strip() for line in text.splitlines()]
    require(a[:10]==['g3 0 1 0','480 97 1 0 96','0 1','0 0','0 48 0','0 0 0 1','432 0 0 0 0','960 48','3 4','0 0 0 0 0'],'header')
    p=10
    def take():
        nonlocal p
        require(p<len(a),'EOF');s=a[p];p+=1;return s
    require(take()=='b','bounds')
    for i in range(480):require(take()==('0 3 156' if i<48 else '0 0 1'),'variable box')
    require(take()=='x48','initial count')
    for i in range(48):require(take()==str(i)+' 3','initial point')
    require(take()=='r' and take()=='1 300','budget')
    for i in range(96):require(take()==('4 0' if i<48 else '4 1'),'row equality')
    for i in range(97):require(take()=='C'+str(i) and take()=='n0','zero constraint expression')
    require(take()=='O0 0' and take()=='o54' and take()=='48','objective tree')
    tokens=[]
    for i in range(48):
        require(take()=='o3','division');s=take();require(s.startswith('n'),'objective literal');q=F(s[1:]);require(q>0,'positive objective cost');tokens.append(s[1:]);require(take()=='v'+str(i),'objective variable')
    require(take()=='k479','column pointers')
    for i in range(1,480):require(take()==str(2*i),'column count')
    require(take()=='J0 48','budget Jacobian')
    for i in range(48):require(take()==str(i)+' 1','budget coefficient')
    ds=[3,6,9,12,18,36,52,78,156]
    for i in range(48):
        require(take()=='J'+str(i+1)+' 10' and take()==str(i)+' -1','link Jacobian')
        for k,d in enumerate(ds):require(take()==str(48+9*i+k)+' '+str(d),'choice coefficient')
    for i in range(48):
        require(take()=='J'+str(i+49)+' 9','onehot Jacobian')
        for k in range(9):require(take()==str(48+9*i+k)+' 1','onehot coefficient')
    require(take()=='G0 48','gradient')
    for i in range(48):require(take()==str(i)+' 0','zero linear objective')
    require(p==len(a),'trailing source')
    return {'lengths':[ds[:] for _ in range(48)],'literal_costs':[F(s) for s in tokens],'binary64_costs':[F.from_float(float(s)) for s in tokens],'budget':300,'sha256':hashlib.sha256(data).hexdigest()}

def check_dp(lengths,costs,budget,cert):
    require(integer(budget) and budget>=0,'budget type');R=len(lengths);N=budget+1;S=cert['scale'];require(integer(S) and S>0,'positive scale');require(all(integer(d) and d>0 for row in lengths for d in row),'positive resource')
    vals=cert['layers'];pred=cert['predecessors'];require(len(vals)==R+1 and all(len(row)==N for row in vals),'layer dimensions');require(len(pred)==R and all(len(row)==N for row in pred),'predecessor dimensions');require(vals[0]==[0]+[None]*budget,'base states')
    scaled=[]
    for qrow in costs:
        row=[]
        for q in qrow:
            v=q*S;require(v.denominator==1,'exact scaled costs');row.append(v.numerator)
        scaled.append(row)
    require(cert['scaled_costs']==scaled,'cost table')
    inequalities=equalities=0
    for r in range(1,R+1):
        require(vals[r][0] is None and pred[r-1][0] is None,'positive lengths zero state')
        for b in range(1,N):
            v=vals[r][b];k=pred[r-1][b];require(v is None or integer(v),'state type');incoming=False
            for ell,(d,c) in enumerate(zip(lengths[r-1],scaled[r-1])):
                if d<=b and vals[r-1][b-d] is not None:
                    incoming=True;require(v is not None and v<=vals[r-1][b-d]+c,'Bellman lower inequality');inequalities+=1
            if v is None:require(not incoming and k is None,'unreachable state');continue
            require(integer(k) and 0<=k<len(lengths[r-1]),'predecessor index');d=lengths[r-1][k];require(d<=b and vals[r-1][b-d] is not None,'predecessor reachability');require(v==vals[r-1][b-d]+scaled[r-1][k],'Bellman attaining edge');equalities+=1
    finite=[v for v in vals[-1] if v is not None]
    if cert['status']=='infeasible':require(not finite,'infeasible terminal');return {'status':'infeasible','Bellman_inequalities':inequalities,'attaining_edges':equalities}
    require(cert['status']=='optimal' and finite,'optimal status');best=F(cert['objective']);require(best*S==min(finite),'terminal lower bound');picks=cert['choices'];require(len(picks)==R and all(integer(k) and 0<=k<len(lengths[r]) for r,k in enumerate(picks)),'choice indices');used=sum(ds[k] for ds,k in zip(lengths,picks));actual=sum(qs[k] for qs,k in zip(costs,picks));require(used<=budget and used==cert['resource'],'resource');require(actual==best and vals[-1][used]==best*S,'attaining full selection')
    return {'status':'optimal','objective':str(best),'resource':used,'Bellman_inequalities':inequalities,'attaining_edges':equalities}

def check_sweep(lengths,costs,budget,cert):
    require(cert['status']=='optimal_LP','sweep status');weights=[[F(z) for z in row] for row in cert['weights']];require(len(weights)==len(lengths),'weight rows');require(all(len(z)==len(ds) and all(v>=0 for v in z) and sum(z)==1 for z,ds in zip(weights,lengths)),'simplex');resource=sum(d*z for ds,zs in zip(lengths,weights) for d,z in zip(ds,zs));value=sum(c*z for cs,zs in zip(costs,weights) for c,z in zip(cs,zs));require(resource<=budget and resource==F(cert['resource']),'resource feasibility');lam=F(cert['lambda']);require(lam>=0,'dual multiplier');hs=[F(h) for h in cert['reduced_minima']];require(len(hs)==len(lengths),'dual group count');n=0
    for ds,cs,zs,h in zip(lengths,costs,weights,hs):
        for d,c,z in zip(ds,cs,zs):require(h<=c+lam*d,'dual inequality');n+=1
    bound=sum(hs)-lam*budget;require(bound==value==F(cert['objective'])==F(cert['dual_bound']),'primal dual equality');require(lam*(budget-resource)==0,'complementarity');integral=all(z in [0,1] for row in weights for z in row);require(integral==cert['integral'],'integrality flag')
    return {'status':'optimal_LP','objective':str(value),'resource':str(resource),'dual_vertex_inequalities':n,'integral':integral}

def check_minimal(original,mode,cert):
    require(mode in ['literal_decimal','conditional_binary64_coefficients'],'mode');cs=original['literal_costs' if mode=='literal_decimal' else 'binary64_costs'];ds=original['lengths'];budget=original['budget'];require(cert['source_sha256']==original['sha256'] and cert['mode']==mode,'source binding');lam=F(cert['lambda']);require(lam>=0,'multiplier');S=cert['common_scale'];require(integer(S) and S>0 and integer(cert['scaled_lambda']),'scale types');require(F(cert['scaled_lambda'],S)==lam,'scaled multiplier');hs=cert['scaled_reduced_minima'];require(len(hs)==len(ds) and all(integer(x) for x in hs),'reduced minima');checks=0
    for c,row,h in zip(cs,ds,hs):
        for d in row:require(F(h,S)<=c/d+lam*d,'minimal dual vertex');checks+=1
    bound=F(sum(hs)-cert['scaled_lambda']*budget,S);require(bound==F(cert['objective']) and cert['scaled_dual_numerator']==sum(hs)-cert['scaled_lambda']*budget,'minimal bound');point=cert['point'];require(len(point)==480 and all(integer(x) for x in point),'original point type');actual=F(0);used=0
    for r,row in enumerate(ds):
        z=point[48+9*r:48+9*(r+1)];require(all(x in [0,1] for x in z) and sum(z)==1,'original onehot');d=sum(x*y for x,y in zip(row,z));require(point[r]==d and 3<=d<=156,'original link/domain');used+=d;actual+=cs[r]/d
    require(used<=budget and actual==bound,'original complete feasibility/attainment');require(cert['choices']==[point[48+9*r:48+9*(r+1)].index(1) for r in range(48)],'choice-map agreement')
    return {'status':'optimal_original_source','objective':str(actual),'resource':used,'dual_vertex_checks':checks,'complete_original_rows_checked':97,'complete_point_coordinates_checked':480,'native_incumbent_or_runtime_claim':False}

def main():
    original=source((HERE/'inputs/stockcycle.nl').read_bytes());out={'source_sha256':original['sha256'],'modes':{}}
    for mode in ['literal_decimal','conditional_binary64_coefficients']:
        cs=original['literal_costs' if mode=='literal_decimal' else 'binary64_costs'];ds=original['lengths'];costs=[[c/d for d in row] for c,row in zip(cs,ds)];read=lambda name:json.loads((HERE/(mode+'-'+name+'.json')).read_text());out['modes'][mode]={'DP':check_dp(ds,costs,300,read('dp')),'sweep':check_sweep(ds,costs,300,read('sweep')),'minimal_primal_dual':check_minimal(original,mode,read('minimal-certificate')),'preferred_integer_price':check_minimal(original,mode,read('integer-price-certificate'))}
    (HERE/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))

if __name__=='__main__':main()
