"""Independent exact closed-source diagnostic. No solver/prototype imports."""
from pathlib import Path
from fractions import Fraction as F
from math import lcm, isfinite, nextafter, inf
import hashlib,json,re,sys
from functools import cmp_to_key

HERE=Path(__file__).resolve().parent
SOURCE=HERE/'inputs/stockcycle.nl'
DECIMAL=re.compile(r'[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?\Z')
MAX_SOURCE_BYTES=65536
MAX_LINES=10000
MAX_COST_BITS=512
MAX_STATES=100000
MAX_TRANSITIONS=1000000

class Refusal(ValueError):pass

def need(ok,msg):
    if not ok:raise Refusal(msg)

def rat(token):
    need(len(token)<=100 and DECIMAL.fullmatch(token) is not None,'number syntax')
    if 'e' in token.lower():need(abs(int(token.lower().split('e')[1]))<=400,'number exponent')
    q=F(token);need(q.numerator.bit_length()<=2048 and q.denominator.bit_length()<=2048,'number bits');return q

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def encode(v):
    if isinstance(v,F):return str(v)
    if isinstance(v,dict):return {str(k):encode(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)):return [encode(x) for x in v]
    return v

def dump(p,v):p.write_text(json.dumps(encode(v),indent=2,allow_nan=False)+'\n')

def parse_nl(data):
    need(len(data)<=MAX_SOURCE_BYTES,'source bytes')
    text=data.decode('ascii');lines=[x.split('#',1)[0].strip() for x in text.splitlines()]
    need(len(lines)<=MAX_LINES and all(lines),'blank/line count')
    need(lines[0]=='g3 0 1 0','NL encoding/arithmetic flags')
    header=[[int(s) for s in line.split()] for line in lines[1:10]]
    expected=[[480,97,1,0,96],[0,1],[0,0],[0,48,0],[0,0,0,1],[432,0,0,0,0],[960,48],[3,4],[0,0,0,0,0]]
    need(header==expected,'complete ten-record header')
    nv,nr=header[0][:2];ng=header[3][1];nb=header[5][0]
    pos=10
    def line():
        nonlocal pos
        need(pos<len(lines),'unexpected EOF');v=lines[pos];pos+=1;return v
    need(line()=='b','bounds marker')
    boxes=[]
    for _ in range(nv):
        a=line().split();need(len(a)==3 and a[0]=='0','finite box encoding');lo,hi=map(rat,a[1:]);need(lo<=hi,'box order');boxes.append((lo,hi))
    a=line();need(a=='x48','initial value count');starts={}
    for _ in range(ng):
        a=line().split();need(len(a)==2,'start arity');i=int(a[0]);need(i not in starts and 0<=i<ng,'initial variable');q=rat(a[1]);need(boxes[i][0]<=q<=boxes[i][1],'start outside box');starts[i]=q
    need(set(starts)==set(range(ng)),'initial coverage')
    need(line()=='r','row marker');sides=[]
    for _ in range(nr):
        a=line().split();need(len(a)==2 and a[0] in ['1','4'],'row side');sides.append((a[0],rat(a[1])))
    for i in range(nr):need(line()=='C'+str(i) and line()=='n0','nonlinear row or order')
    need(line()=='O0 0','single minimized objective')
    ast_nodes=0
    def expr(depth=0):
        nonlocal ast_nodes
        need(depth<=4,'expression depth');ast_nodes+=1;need(ast_nodes<=200,'expression node cap');s=line()
        if s.startswith('n'):return ('n',rat(s[1:]),s[1:])
        if s.startswith('v'):
            i=int(s[1:]);need(0<=i<nv,'expression variable');return ('v',i)
        if s=='o3':return ('/',expr(depth+1),expr(depth+1))
        if s=='o54':
            n=int(line());need(1<=n<=ng,'sum length');return ('sum',tuple(expr(depth+1) for _ in range(n)))
        raise Refusal('unsupported expression')
    objective=expr();need(objective[0]=='sum' and len(objective[1])==ng,'objective form')
    costs={};tokens={}
    for term in objective[1]:
        need(term[0]=='/' and term[1][0]=='n' and term[2][0]=='v','reciprocal term');i=term[2][1];need(i<ng and i not in costs,'objective identity');need(term[1][1]>0,'positive source cost');costs[i]=term[1][1];tokens[i]=term[1][2]
    need(set(costs)==set(range(ng)),'complete objective support')
    need(line()=='k'+str(nv-1),'column-count record');col_prefix=[int(line()) for _ in range(nv-1)]
    rows=[]
    for row in range(nr):
        a=line().split();need(len(a)==2 and a[0]=='J'+str(row),'Jacobian row identity');n=int(a[1]);need(0<n<=nv,'Jacobian row size');v={}
        for _ in range(n):
            a=line().split();need(len(a)==2,'Jacobian entry');i=int(a[0]);need(0<=i<nv and i not in v,'Jacobian variable');q=rat(a[1]);need(q!=0,'zero sparse entry');v[i]=q
        rows.append(v)
    need(line()=='G0 48','objective gradient record');gradient={}
    for _ in range(ng):
        a=line().split();need(len(a)==2,'gradient entry');i=int(a[0]);need(i not in gradient and 0<=i<ng,'gradient variable');gradient[i]=rat(a[1]);need(gradient[i]==0,'linear objective term')
    need(set(gradient)==set(costs) and pos==len(lines),'gradient/trailing coverage')
    column_counts=[0]*nv
    for r in rows:
        for i in r:column_counts[i]+=1
    need(sum(column_counts)==header[6][0],'Jacobian count');acc=0
    for i,n in enumerate(column_counts[:-1]):acc+=n;need(col_prefix[i]==acc,'column pointer consistency')
    binary=set(range(ng,nv));need(len(binary)==nb and all(boxes[i]==(0,1) for i in binary),'binary partition boxes')
    resources=[];links={};hots={};used_rows=set()
    for r,(coeff,(kind,rhs)) in enumerate(zip(rows,sides)):
        cont=set(coeff)&set(range(ng));sel=set(coeff)&binary
        if kind=='1':
            need(cont==set(range(ng)) and not sel and all(v==1 for v in coeff.values()),'whole resource row');need(rhs.denominator==1 and rhs>=0,'integral budget');resources.append(int(rhs));used_rows.add(r)
        elif cont:
            need(len(cont)==1 and rhs==0,'value link side');i=next(iter(cont));need(coeff[i]==-1 and i not in links,'direct value link');need(len(sel)==9 and all(coeff[z]>0 and coeff[z].denominator==1 for z in sel),'positive integral choices');links[i]=[(z,int(coeff[z])) for z in sorted(sel)];used_rows.add(r)
        else:
            need(rhs==1 and len(sel)==9 and all(coeff[z]==1 for z in sel),'onehot row');key=frozenset(sel);need(key not in hots,'duplicate onehot');hots[key]=r;used_rows.add(r)
    need(len(resources)==1 and len(links)==ng and len(hots)==ng and len(used_rows)==nr,'full row class')
    all_selectors=[];groups=[]
    for i in range(ng):
        pairs=links[i];need(frozenset(z for z,d in pairs) in hots,'link/onehot match');choices=[d for z,d in pairs];need(boxes[i]==(min(choices),max(choices)),'complete original length domain');all_selectors += [z for z,d in pairs];groups.append({'length_variable':i,'selectors':[z for z,d in pairs],'lengths':choices,'cost':costs[i],'cost_token':tokens[i]})
    need(len(all_selectors)==len(set(all_selectors))==len(binary) and set(all_selectors)==binary,'disjoint complete groups')
    return {'groups':groups,'budget':resources[0],'variables':nv,'rows':nr,'objective_sense':'min','objective_offset':F(0),'boxes':boxes,'starts':starts,'jacobian':rows,'row_sides':sides,'ast_nodes':ast_nodes,'source_lines':len(lines),'source_bytes':len(data),'jacobian_entries':sum(column_counts),'gradient_entries':len(gradient)}

def cost_groups(model,mode):
    need(mode in ['literal_decimal','conditional_binary64_coefficients'],'mode')
    ds=[g['lengths'] for g in model['groups']]
    cs=[g['cost'] if mode=='literal_decimal' else F.from_float(float(g['cost_token'])) for g in model['groups']]
    return ds,[[c/F(d) for d in drow] for c,drow in zip(cs,ds)],cs

def solve_dp(lengths,costs,budget):
    need(type(budget) is int and budget>=0 and len(lengths)==len(costs) and len(lengths)>0,'DP dimensions')
    need(all(len(d)==len(c)>0 and all(type(v) is int and v>0 for v in d) for d,c in zip(lengths,costs)),'positive integral DP lengths')
    need((budget+1)*(len(lengths)+1)<=MAX_STATES,'DP state cap');need(budget*sum(map(len,lengths))<=MAX_TRANSITIONS,'DP work cap')
    scale=1
    for row in costs:
        for q in row:scale=lcm(scale,q.denominator);need(scale.bit_length()<=MAX_COST_BITS,'DP scale bits')
    scaled=[[int(q*scale) for q in row] for row in costs];need(all(abs(q).bit_length()<=MAX_COST_BITS for row in scaled for q in row),'DP cost bits')
    layers=[[0]+[None]*budget];preds=[];tries=adds=compares=0;maxbits=scale.bit_length()
    for drow,crow in zip(lengths,scaled):
        prev=layers[-1];cur=[None]*(budget+1);pr=[None]*(budget+1)
        for b in range(1,budget+1):
            for ell,(d,c) in enumerate(zip(drow,crow)):
                tries+=1
                if d>b or prev[b-d] is None:continue
                value=prev[b-d]+c;adds+=1;maxbits=max(maxbits,abs(value).bit_length());need(maxbits<=MAX_COST_BITS,'DP accumulated bits')
                compares+=1
                if cur[b] is None or value<cur[b]:cur[b]=value;pr[b]=ell
        layers.append(cur);preds.append(pr)
    feasible=[(v,b) for b,v in enumerate(layers[-1]) if v is not None]
    if not feasible:return {'status':'infeasible','scale':scale,'layers':layers,'predecessors':preds,'scaled_costs':scaled,'statistics':{'transition_tests':tries,'candidate_additions':adds,'comparisons':compares,'max_integer_bits':maxbits}}
    value,used=min(feasible);picks=[];b=used
    for r in range(len(lengths)-1,-1,-1):ell=preds[r][b];need(ell is not None,'recovery');picks.append(ell);b-=lengths[r][ell]
    need(b==0,'recovery start');picks.reverse()
    return {'status':'optimal','scale':scale,'layers':layers,'predecessors':preds,'scaled_costs':scaled,'objective':F(value,scale),'resource':used,'choices':picks,'statistics':{'groups':len(lengths),'capacity_states':budget+1,'layers':len(layers),'certificate_value_cells':len(layers)*(budget+1),'predecessor_cells':len(preds)*(budget+1),'two_value_arrays_entries':2*(budget+1),'transition_tests':tries,'candidate_additions':adds,'comparisons':compares,'max_integer_bits':maxbits,'scale_bits':scale.bit_length(),'reachable_cells':sum(v is not None for row in layers for v in row)}}

def sweep(lengths,costs,budget):
    need(len(lengths)==len(costs)>0 and all(len(d)==len(c)>0 for d,c in zip(lengths,costs)),'sweep dimensions')
    need(all(all(d>0 for d in row) and all(row[i]<row[i+1] for i in range(len(row)-1)) for row in lengths),'strict positive sweep choices')
    # This diagnostic uses the positive reciprocal family; a generic row-cost LP is outside scope.
    need(all(all(q>0 for q in crow) and all(crow[i]*drow[i]==crow[0]*drow[0] for i in range(len(drow))) for drow,crow in zip(lengths,costs)),'positive reciprocal sweep costs')
    minimum=sum(row[0] for row in lengths)
    if minimum>budget:return {'status':'infeasible','minimum_resource':minimum}
    segments=[]
    for r,(ds,qs) in enumerate(zip(lengths,costs)):
        for k in range(len(ds)-1):
            width=ds[k+1]-ds[k];saving=(qs[k]-qs[k+1])/width;segments.append((saving,r,k,width))
    sort_comparisons=0
    def compare(a,b):
        nonlocal sort_comparisons
        sort_comparisons+=1
        if a[0]!=b[0]:return -1 if a[0]>b[0] else 1
        return (a[1:3]>b[1:3])-(a[1:3]<b[1:3])
    segments.sort(key=cmp_to_key(compare));weights=[[F(int(k==0)) for k in range(len(row))] for row in lengths];remaining=F(budget-minimum);threshold=segments[0][0] if remaining==0 and segments else F(0);taken=[]
    for saving,r,k,width in segments:
        if remaining==0:break
        amount=min(remaining,F(width));need(weights[r][k]==1 and all(weights[r][i]==0 for i in range(k)),'segment precedence');t=amount/width;weights[r][k]-=t;weights[r][k+1]+=t;remaining-=amount;threshold=saving;taken.append({'group':r,'segment':k,'amount':amount,'width':width,'saving':saving})
    if remaining>0:threshold=F(0)
    resource=sum(F(d)*z for ds,zs in zip(lengths,weights) for d,z in zip(ds,zs));objective=sum(q*z for row,zs in zip(costs,weights) for q,z in zip(row,zs));reduced=[min(q+threshold*d for q,d in zip(qrow,drow)) for drow,qrow in zip(lengths,costs)];bound=sum(reduced)-threshold*budget
    need(objective==bound,'sweep dual equality')
    return {'status':'optimal_LP','objective':objective,'resource':resource,'weights':weights,'lambda':threshold,'reduced_minima':reduced,'dual_bound':bound,'integral':all(all(z in [0,1] for z in row) for row in weights),'taken_segments':taken,'statistics':{'segments':len(segments),'sort_comparisons':sort_comparisons,'vertices':sum(map(len,lengths)),'segments_taken':len(taken),'positive_weights':sum(z>0 for row in weights for z in row),'fractional_weights':sum(z not in [0,1] for row in weights for z in row)}}

def fixed_price(lengths,costs,budget,price):
    price=F(price);need(price>=0,'nonnegative upper-budget price')
    need(len(lengths)==len(costs)>0 and all(len(ds)==len(qs)>0 for ds,qs in zip(lengths,costs)),'price dimensions')
    picks=[min(range(len(qs)),key=lambda k:(qs[k]+price*ds[k],k)) for ds,qs in zip(lengths,costs)]
    minima=[min(q+price*d for q,d in zip(qs,ds)) for ds,qs in zip(lengths,costs)]
    used=sum(ds[k] for ds,k in zip(lengths,picks));value=sum(qs[k] for qs,k in zip(costs,picks));bound=sum(minima)-price*budget
    return {'price':price,'choices':picks,'reduced_minima':minima,'dual_bound':bound,'selected_cost':value,'resource':used,'candidate_feasible':used<=budget,'attains_global_bound':used<=budget and value==bound,'vertex_checks':sum(map(len,lengths))}

def integer_price_certificate(model,mode,price=455):
    ds,qs,cs=cost_groups(model,mode);scan=fixed_price(ds,qs,model['budget'],price);need(scan['attains_global_bound'],'chosen price does not close source gap')
    point=[0]*model['variables']
    for r,k in enumerate(scan['choices']):point[r]=ds[r][k];point[model['groups'][r]['selectors'][k]]=1
    scale=lcm(F(price).denominator,*[q.denominator for row in qs for q in row]);scalar=int(F(price)*scale);minima=[int(h*scale) for h in scan['reduced_minima']]
    formed=[abs(int(q*scale)+scalar*d).bit_length() for drow,qrow in zip(ds,qs) for q,d in zip(qrow,drow)]
    # The support interval is diagnostic explanation, not an input to this generation scan.
    lo=F(0);hi=None
    for drow,qrow,k in zip(ds,qs,scan['choices']):
        for j in range(len(drow)):
            if drow[j]>drow[k]:lo=max(lo,(qrow[k]-qrow[j])/(drow[j]-drow[k]))
            elif drow[j]<drow[k]:
                upper=(qrow[j]-qrow[k])/(drow[k]-drow[j]);hi=upper if hi is None else min(hi,upper)
    return {'mode':mode,'source_sha256':sha(SOURCE),'lambda':F(price),'choices':scan['choices'],'point':point,'objective':scan['dual_bound'],'common_scale':scale,'scaled_lambda':scalar,'scaled_reduced_minima':minima,'scaled_dual_numerator':sum(minima)-scalar*model['budget'],'certificate_vertex_checks':scan['vertex_checks'],'selected_price_interval':{'lower':lo,'upper':hi},'generation':'Single scan at integer455; no DP table, segment sorting or generic LP. Price selected after seeing this source and remains an untrusted proposal.','scaled_arithmetic_bits':{'common_scale':scale.bit_length(),'lambda':abs(scalar).bit_length(),'largest_formed_vertex_cost':max(formed),'sum_minima':abs(sum(minima)).bit_length(),'lambda_times_budget':abs(scalar*model['budget']).bit_length(),'dual_numerator':abs(sum(minima)-scalar*model['budget']).bit_length()}}

def outward(q,direction):
    need(direction in ['lower','upper'],'export direction')
    try:x=float(q)
    except OverflowError:raise Refusal('floating overflow')
    need(isfinite(x) and abs(F.from_float(x))<10**19,'finite advisory export')
    if direction=='lower' and F.from_float(x)>q:x=nextafter(x,-inf)
    elif direction=='upper' and F.from_float(x)<q:x=nextafter(x,inf)
    need(isfinite(x) and (F.from_float(x)<=q if direction=='lower' else F.from_float(x)>=q),'outward comparison')
    return {'hex':x.hex(),'decimal':repr(x),'exact_dyadic':F.from_float(x),'direction':direction,'exact_error':q-F.from_float(x) if direction=='lower' else F.from_float(x)-q,'scope':'advisory exact-real conversion, not native publication'}

def main():
    need(sys.float_info.mant_dig==53 and sys.float_info.max_exp==1024,'binary64 Python platform')
    model=parse_nl(SOURCE.read_bytes());dump(HERE/'source-model.json',model);results={}
    for mode in ['literal_decimal','conditional_binary64_coefficients']:
        ds,costs,cs=cost_groups(model,mode);dp=solve_dp(ds,costs,model['budget']);lp=sweep(ds,costs,model['budget']);need(dp['status']=='optimal' and lp['status']=='optimal_LP','source feasibility');dump(HERE/(mode+'-dp.json'),dp);dump(HERE/(mode+'-sweep.json'),lp)
        point=[0]*model['variables']
        for r,ell in enumerate(dp['choices']):point[r]=ds[r][ell];point[model['groups'][r]['selectors'][ell]]=1
        dump(HERE/(mode+'-point.json'),point)
        # A small primal/dual certificate needs no DP table or issued LP row.
        scale=lcm(lp['lambda'].denominator,*[q.denominator for row in costs for q in row])
        scalar=int(lp['lambda']*scale);minima=[min(int(q*scale)+scalar*d for q,d in zip(qrow,drow)) for drow,qrow in zip(ds,costs)]
        formed=[abs(int(q*scale)+scalar*d).bit_length() for drow,qrow in zip(ds,costs) for q,d in zip(qrow,drow)]
        minimal={'mode':mode,'source_sha256':sha(SOURCE),'lambda':lp['lambda'],'choices':dp['choices'],'point':point,'objective':dp['objective'],'common_scale':scale,'scaled_lambda':scalar,'scaled_reduced_minima':minima,'scaled_dual_numerator':sum(minima)-scalar*model['budget'],'certificate_vertex_checks':sum(map(len,ds)),'scaled_arithmetic_bits':{'common_scale':scale.bit_length(),'lambda':abs(scalar).bit_length(),'largest_formed_vertex_cost':max(formed),'sum_minima':abs(sum(minima)).bit_length(),'lambda_times_budget':abs(scalar*model['budget']).bit_length(),'dual_numerator':abs(sum(minima)-scalar*model['budget']).bit_length()}}
        need(F(minimal['scaled_dual_numerator'],scale)==dp['objective'],'minimal source certificate equality')
        dump(HERE/(mode+'-minimal-certificate.json'),minimal)
        fixed=integer_price_certificate(model,mode);dump(HERE/(mode+'-integer-price-certificate.json'),fixed)
        # Whole-original source row and direct reciprocal objective check, separate from DP costs.
        for row,(sense,side) in zip(model['jacobian'],model['row_sides']):
            v=sum(a*point[i] for i,a in row.items());need(v==side if sense=='4' else v<=side,'original primal row')
        need(all(lo<=v<=hi for v,(lo,hi) in zip(point,model['boxes'])),'original primal bounds');q=sum(cs[r]/point[r] for r in range(len(cs)));need(q==dp['objective'],'direct original objective')
        results[mode]={'objective':dp['objective'],'objective_display':str(float(dp['objective'])),'LP_bound':lp['objective'],'integer_minus_LP':dp['objective']-lp['objective'],'sweep_integral':lp['integral'],'DP_resource':dp['resource'],'source_primal_verified':True,'choices':dp['choices'],'DP_statistics':dp['statistics'],'LP_statistics':lp['statistics'],'preferred_fixed_integer_price':fixed['lambda'],'fixed_price_arithmetic_bits':fixed['scaled_arithmetic_bits'],'supporting_price_interval':fixed['selected_price_interval'],'lower_export':outward(dp['objective'],'lower'),'upper_export':outward(dp['objective'],'upper'),'LP_lower_export':outward(lp['objective'],'lower')}
    results['source']={'sha256':sha(SOURCE),'variables':model['variables'],'rows':model['rows'],'groups':len(model['groups']),'budget':model['budget'],'source_bytes':model['source_bytes'],'source_lines':model['source_lines'],'objective_ast_nodes':model['ast_nodes'],'jacobian_entries':model['jacobian_entries'],'gradient_entries':model['gradient_entries'],'conditional_binary64_map_not_native_authenticated':True};results['native']={'ready_for_code':False,'report_integration_pending':True,'reader_consumer_lifetime_cost_speed_qualified':False}
    dump(HERE/'results.json',results);print(json.dumps(encode(results),indent=2))

if __name__=='__main__':main()
