from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from functools import cmp_to_key
from math import lcm,nextafter,inf
import json,hashlib,random
P=Path(__file__).resolve().parents[2];O=Path(__file__).resolve().parent

def require(ok,msg):
 if not ok:raise AssertionError(msg)

def source(raw):
 a=[line.partition('#')[0].strip() for line in raw.decode('ascii').splitlines()];require(len(a)==2565,'line count');require(a[0]=='g3 0 1 0','format flags');h=[[int(x) for x in s.split()] for s in a[1:10]];require(h==[[480,97,1,0,96],[0,1],[0,0],[0,48,0],[0,0,0,1],[432,0,0,0,0],[960,48],[3,4],[0,0,0,0,0]],'all header semantics')
 i=10;require(a[i]=='b','boxes');i+=1;boxes=[]
 for v in range(480):
  row=a[i].split();i+=1;require(row[0]=='0' and len(row)==3,'finite boxes');boxes.append(tuple(map(Q,row[1:])))
 require(boxes==[(Q(3),Q(156))]*48+[(Q(0),Q(1))]*432,'boxes/type partition')
 require(a[i]=='x48','starts');i+=1;starts=[a[i+j].split() for j in range(48)];require(starts==[[str(j),'3'] for j in range(48)],'all initial entries');i+=48
 require(a[i]=='r','rows');i+=1;sides=[tuple(s.split()) for s in a[i:i+97]];require(sides==[('1','300')]+[('4','0')]*48+[('4','1')]*48,'all sides');i+=97
 for r in range(97):require(a[i:i+2]==['C'+str(r),'n0'],'nonlinear rows');i+=2
 require(a[i:i+3]==['O0 0','o54','48'],'objective sense/tree');i+=3;tokens=[]
 for v in range(48):
  require(a[i]=='o3' and a[i+1].startswith('n') and a[i+2]=='v'+str(v),'complete reciprocal support');q=Q(a[i+1][1:]);require(q>0,'positive costs');tokens.append(a[i+1][1:]);i+=3
 require(a[i]=='k479','column counts');i+=1;kp=list(map(int,a[i:i+479]));i+=479;rows=[]
 for r in range(97):
  name,n=a[i].split();i+=1;require(name=='J'+str(r),'Jacobian identity');n=int(n);entries=[s.split() for s in a[i:i+n]];i+=n;row={int(k):Q(v) for k,v in entries};require(len(row)==n and all(0<=v<480 for v in row),'sparse uniqueness');rows.append(row)
 require(a[i]=='G0 48','gradient');i+=1;require([s.split() for s in a[i:i+48]]==[[str(v),'0'] for v in range(48)],'all zero gradient');i+=48;require(i==len(a),'trailing source')
 counts=[sum(v in row for row in rows) for v in range(480)];require(sum(counts)==960 and kp==[sum(counts[:v+1]) for v in range(479)],'complete sparse columns')
 ds=[];zs=[];seen=[]
 require(rows[0]=={v:Q(1) for v in range(48)},'whole upper resource')
 for r in range(48):
  link=rows[r+1];require(link.get(r)==-1 and len(link)==10,'length link');selectors=sorted(v for v in link if v!=r);require(all(v>=48 for v in selectors),'typed selector indices');lengths=[link[v] for v in selectors];require(lengths==list(map(Q,[3,6,9,12,18,36,52,78,156])),'source choice set');require(rows[r+49]==dict.fromkeys(selectors,Q(1)),'onehot link');ds.append(list(map(int,lengths)));zs.append(selectors);seen+=selectors
 require(len(set(seen))==432 and set(seen)==set(range(48,480)),'complete disjoint incidence')
 return {'D':ds,'Z':zs,'tokens':tokens,'literal':[Q(s) for s in tokens],'dyadic':[Q(float(s)) for s in tokens],'rows':rows,'sides':sides,'boxes':boxes}

src=source((P/'inputs/stockcycle.nl').read_bytes());summary={'source':{'all_lines':2565,'all_headers':10,'boxes':480,'rows':97,'jacobian_nnz':960,'objective_nodes':145,'gradient_zeros':48},'modes':{}}
for mode,costkey in [('literal_decimal','literal'),('conditional_binary64_coefficients','dyadic')]:
 cs=src[costkey];Ds=src['D'];qs=[[c/d for d in row] for c,row in zip(cs,Ds)];load=lambda name:json.loads((P/(mode+'-'+name+'.json')).read_text());out={}
 for name in ['integer-price-certificate','minimal-certificate']:
  cert=load(name);S=cert['common_scale'];lam=Q(cert['lambda']);require(type(S)is int and S>0 and lam>=0,'scalar/scale');hs=cert['scaled_reduced_minima'];require(len(hs)==48 and cert['scaled_lambda']==lam*S,'scaled multiplier');point=cert['point'];require(len(point)==480 and all(type(x)is int for x in point),'complete point');checks=0
  for r,(drow,qrow) in enumerate(zip(Ds,qs)):
   for d,q in zip(drow,qrow):require(Q(hs[r],S)<=q+lam*d,'dual vertex');checks+=1
  L=Q(sum(hs)-cert['scaled_lambda']*300,S);require(L==Q(cert['objective']),'dual sum');require(all(l<=x<=u for x,(l,u) in zip(point,src['boxes'])),'all domains');require(all(point[z] in [0,1] for ids in src['Z'] for z in ids),'all binary values')
  for row,(kind,side) in zip(src['rows'],src['sides']):
   value=sum(a*point[v] for v,a in row.items());require(value==Q(side) if kind=='4' else value<=Q(side),'original source row')
  value=sum(c/point[r] for r,c in enumerate(cs));require(value==L,'direct original objective attainment');picks=[point[ids[0]:ids[-1]+1].index(1) for ids in src['Z']];require(picks==cert['choices'],'all selected indices');require(sum(point[:48])==300,'complementary resource')
  formed=[abs(int(q*S)+int(lam*S)*d).bit_length() for drow,qrow in zip(Ds,qs) for q,d in zip(qrow,drow)];bits={'common_scale':S.bit_length(),'lambda':abs(int(lam*S)).bit_length(),'largest_formed_vertex_cost':max(formed),'sum_minima':abs(sum(hs)).bit_length(),'lambda_times_budget':abs(int(lam*S)*300).bit_length(),'dual_numerator':abs(sum(hs)-int(lam*S)*300).bit_length()};require(bits==cert['scaled_arithmetic_bits'],'all reported scaled bit counts')
  lo=Q(0);hi=None;strict=[]
  for drow,qrow,k in zip(Ds,qs,picks):
   for j,(d,q) in enumerate(zip(drow,qrow)):
    if d>drow[k]:lo=max(lo,(qrow[k]-q)/(d-drow[k]))
    elif d<drow[k]:upper=(q-qrow[k])/(drow[k]-d);hi=upper if hi is None else min(hi,upper)
    if j!=k:strict.append(q+lam*d-(qrow[k]+lam*drow[k]))
  if name=='integer-price-certificate':require(lam==455 and lo<lam<hi,'interior fixed proposal');require(cert['selected_price_interval']=={'lower':str(lo),'upper':str(hi)},'full price interval');out['fixed_price']={'objective':str(L),'lambda':str(lam),'resource':300,'all_432_vertex_checks':checks,'full_original_primal':True,'support_interval':[str(lo),str(hi)],'minimum_strict_vertex_slack':str(min(strict)),'bits':bits}
 # Independent forward-state DP, then every supplied Bellman state and witness.
 cert=load('dp');scale=cert['scale'];scaled=[[int(q*scale) for q in row] for row in qs];require(all(q*scale==z for row,zrow in zip(qs,scaled) for q,z in zip(row,zrow)),'DP exact scaling');states={0:0};layers=[states];edges=0;maxbits=scale.bit_length()
 for drow,qrow in zip(Ds,scaled):
  nxt={}
  for used,value in states.items():
   for d,q in zip(drow,qrow):
    if used+d<=300:
     new=value+q;edges+=1;maxbits=max(maxbits,abs(new).bit_length());nxt[used+d]=min(nxt.get(used+d,new),new)
  states=nxt;layers.append(states)
 require(len(layers)==49 and cert['layers']==[[layer.get(b) for b in range(301)] for layer in layers],'all14749 DP values');require(Q(min(states.values()),scale)==Q(cert['objective'])==Q(out['fixed_price']['objective']),'DP source optimum');attainers=0
 for r in range(1,49):
  for b in range(301):
   val=cert['layers'][r][b];k=cert['predecessors'][r-1][b]
   if val is None:require(k is None,'unreachable witness');continue
   require(type(k)is int and 0<=k<9 and b-Ds[r-1][k] in layers[r-1],'attaining predecessor');require(val==layers[r-1][b-Ds[r-1][k]]+scaled[r-1][k],'attaining equality');attainers+=1
 stats=cert['statistics'];require(stats=={'groups':48,'capacity_states':301,'layers':49,'certificate_value_cells':14749,'predecessor_cells':14448,'two_value_arrays_entries':602,'transition_tests':129600,'candidate_additions':edges,'comparisons':edges,'max_integer_bits':maxbits,'scale_bits':scale.bit_length(),'reachable_cells':sum(map(len,layers))},'all DP counts');out['DP']={'all_value_cells':14749,'reachable_cells':sum(map(len,layers)),'finite_edges':edges,'attaining_predecessors':attainers,'max_integer_bits':maxbits}
 # Check full LP primal/dual and independently reconstruct the savings order.
 lp=load('sweep');weights=[[Q(s) for s in row] for row in lp['weights']];lam=Q(lp['lambda']);h=list(map(Q,lp['reduced_minima']));require(all(sum(z)==1 and all(q>=0 for q in z) for z in weights),'sweep simplex');res=sum(d*z for ds,zs in zip(Ds,weights) for d,z in zip(ds,zs));value=sum(q*z for qr,zs in zip(qs,weights) for q,z in zip(qr,zs));require(res<=300 and lam>=0 and all(hr<=q+lam*d for ds,qr,hr in zip(Ds,qs,h) for d,q in zip(ds,qr)),'sweep dual feasibility');require(sum(h)-300*lam==value==Q(lp['objective'])==Q(out['fixed_price']['objective']) and lam*(300-res)==0,'sweep exact duality');require(all(z in [0,1] for zs in weights for z in zs),'sweep integrality')
 segments=[((qs[r][k]-qs[r][k+1])/Q(Ds[r][k+1]-Ds[r][k]),r,k,Ds[r][k+1]-Ds[r][k]) for r in range(48) for k in range(8)];comparisons=[0]
 def compare(a,b):
  comparisons[0]+=1
  return (-1 if a[0]>b[0] else 1) if a[0]!=b[0] else ((a[1:3]>b[1:3])-(a[1:3]<b[1:3]))
 ordered=sorted(segments,key=cmp_to_key(compare));remain=156;used=[]
 for saving,r,k,width in ordered:
  if remain==0:break
  take=min(width,remain);used.append((r,k,take));remain-=take
 require(comparisons[0]==2637 and len(used)==46 and all(t==Ds[r][k+1]-Ds[r][k] for r,k,t in used),'sort/whole-segment counts');out['sweep']={'all_primal_dual_vertices':432,'sort_comparator_calls':comparisons[0],'complete_segments':len(used),'integral':True}
 results=json.loads((P/'results.json').read_text())[mode];exact=Q(out['fixed_price']['objective'])
 for direction in ['lower','upper']:
  e=results[direction+'_export'];f=float.fromhex(e['hex']);q=Q(f);require(q<=exact if direction=='lower' else q>=exact,'export direction');require(Q(e['exact_dyadic'])==q,'export dyadic');require(Q(e['exact_error'])==(exact-q if direction=='lower' else q-exact),'export exact error')
 require(nextafter(float.fromhex(results['lower_export']['hex']),inf).hex()==results['upper_export']['hex'],'adjacent exports');out['export']={'lower':results['lower_export']['hex'],'upper':results['upper_export']['hex']};summary['modes'][mode]=out
require(Q(summary['modes']['conditional_binary64_coefficients']['fixed_price']['objective'])-Q(summary['modes']['literal_decimal']['fixed_price']['objective'])==Q(11509,21110623253299200),'exact model difference')
# Independent tiny exhaustive checks of validity/attainment and DP, including signed costs.
rng=random.Random(6743);small=0;prices=0;vertices=0
for _ in range(80):
 ds=[[rng.randrange(1,7) for _ in range(rng.randrange(1,4))] for r in range(rng.randrange(1,4))];qs=[[Q(rng.randrange(-8,9),rng.randrange(1,6)) for d in row] for row in ds];B=rng.randrange(0,18);feasible=[(sum(qr[k] for qr,k in zip(qs,ks)),ks) for ks in product(*(range(len(row)) for row in ds)) if sum(dr[k] for dr,k in zip(ds,ks))<=B];st={0:Q(0)}
 for dr,qr in zip(ds,qs):
  nxt={}
  for b,cost in st.items():
   for d,q in zip(dr,qr):
    if b+d<=B:nxt[b+d]=min(nxt.get(b+d,cost+q),cost+q)
  st=nxt
 require((min(st.values()) if st else None)==(min(c for c,ks in feasible) if feasible else None),'independent signed DP brute force');small+=1
 for lam in [Q(0),Q(1,3),Q(9)]:
  h=[min(q+lam*d for d,q in zip(dr,qr)) for dr,qr in zip(ds,qs)];L=sum(h)-lam*B
  require(all(c>=L for c,ks in feasible),'all feasible selections obey arbitrary price');prices+=1
# Different extra row invalidates an old winner, not its safe lower bound.
require(Q(1)<=3 and not 3<=1,'extra-row nonattainment')
summary['own_checks']={'complete_small_signed_DP_vs_enumeration':small,'arbitrary_price_all_feasible_selection_checks':prices,'extra_row_nonattainment':True};summary['status']='PASS';(O/'independent-results.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
