"""Independent exact saved-data calculations; no packet code is imported or run."""
from fractions import Fraction as Q
from itertools import combinations,product
from pathlib import Path
import ast,json

B=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/budget-star-support')
def load(p):return json.loads((B/p).read_text())
model=next(v for v in load('source/default-read-models.json') if v['name']=='ex2_1_8')
native=load('source/discopt-observation.json');certificate=load('source/lp-certificate.json')
cost={tuple(k):Q(v) for k,v in model['objective_min']}
assert len(model['variables'])==24 and len(model['rows'])==10 and len(cost)==48
assert all(v['type']=='continuous' and v['bounds']==['0','100'] for v in model['variables'])
assert all(cost[i,i]<0 for i in range(24)) and set(cost)=={(i,) for i in range(24)}|{(i,i) for i in range(24)}
caps=list(map(Q,native['box']['ub']));row_supports=[]
for ordinal,row in enumerate(model['rows']):
    polynomial={tuple(k):Q(v) for k,v in row['polynomial']}
    indices=sorted(k[0] for k in polynomial if k)
    assert row['sense']=='==' and all(polynomial[i,]==1 for i in indices)
    assert indices==(list(range(4*ordinal,4*ordinal+4)) if ordinal<6 else list(range(ordinal-6,24,4)))
    mass=-polynomial[()]
    def extreme_minimum(upper):
        candidates=[]
        for exceptional in indices:
            remainder=[i for i in indices if i!=exceptional]
            for state in product((False,True),repeat=len(remainder)):
                values={i:(upper[i] if bit else Q(0)) for i,bit in zip(remainder,state)}
                values[exceptional]=mass-sum(values.values())
                if 0<=values[exceptional]<=upper[exceptional]:
                    candidates.append(sum(cost[i,]*values[i]+cost[i,i]*values[i]**2 for i in indices))
        return min(candidates)
    raw=extreme_minimum([Q(100)]*24);tight=extreme_minimum(caps)
    old=load('checks/source-bounds.json')['rows'][ordinal]
    assert raw==Q(old['raw_support']) and tight==Q(old['tight_support'])
    row_supports.append((raw,tight))
assert [sum(v[0] for v in row_supports[:6]),sum(v[1] for v in row_supports[:6]),sum(v[1] for v in row_supports[6:])]==[11760,14115,13875]
assert row_supports[1][1]==6387
lp=native['lp_matrix'];point=list(map(Q,certificate['primal']));matrix=[list(map(Q,row)) for row in lp['A']];rhs=list(map(Q,lp['b']));objective=list(map(Q,lp['c']))
inequality=list(map(Q,certificate['inequality_dual']));lowdual=list(map(Q,certificate['lower_dual']));highdual=list(map(Q,certificate['upper_dual']));bounds=[tuple(map(Q,pair)) for pair in lp['bounds']]
assert len(point)==len(objective)==48 and len(matrix)==116
dot=lambda u,v:sum(a*b for a,b in zip(u,v))
assert all(dot(a,point)<=b for a,b in zip(matrix,rhs)) and all(l<=x<=u for (l,u),x in zip(bounds,point))
assert all(y<=0 for y in inequality+highdual) and all(y>=0 for y in lowdual)
assert all(dot([row[j] for row in matrix],inequality)+lowdual[j]+highdual[j]==objective[j] for j in range(48))
lower=dot(inequality,rhs)+sum(l*z+u*w for (l,u),z,w in zip(bounds,lowdual,highdual))+Q(lp['offset'])
upper=dot(objective,point)+Q(lp['offset']);assert upper==14439 and upper-lower==Q(70947,175921860444160)
monomial={ast.literal_eval(k):v for k,v in native['monomial_map'].items()}
row1=sum(cost[i,]*point[i]+cost[i,i]*point[monomial[i,2]] for i in [4,5,6,7]);assert row1==5967

branches=[]
for branch in range(3):
    def f(y):
        y=Q(y)
        x=[Q(0),y,Q(1)][branch]
        return ((x-y/2-Q(1,8))**2+(y-Q(1,2))**2)/2
    constant=f(0);linear=(f(1)-f(-1))/2;quadratic=(f(1)+f(-1))/2-constant
    stationary=-linear/(2*quadratic);assert quadratic>0 and 0<=stationary<=1
    branches.append((str(stationary),str(f(stationary))))
assert branches==[('7/20','9/160'),('9/20','1/160'),('3/4','5/32')]
mean=[Q(1,2),Q(3,8)]+[Q(25,56)]*7
moment=[[a*b for b in mean] for a in mean]
for i,j in product(range(2,9),repeat=2):moment[i][j]+=Q(2,49)*(7*(i==j)-1)
assert moment[2][2]==Q(199,448) and moment[2][3]==Q(71,448)
budget=[-Q(1)]+[Q(1)]*8
assert dot(budget,mean)==3 and all(dot(row,budget)==3*u for row,u in zip(moment,mean))
literal_products=0
for i,j,a,b in product(range(9),range(9),(0,1),(0,1)):
    assert a*b+a*(1-2*b)*mean[j]+b*(1-2*a)*mean[i]+(1-2*a)*(1-2*b)*moment[i][j]>=0
    literal_products+=1
# Complete-graph Laplacian is an exact PSD Gram representation of covariance.
covariance=[[moment[i][j]-mean[i]*mean[j] for j in range(9)] for i in range(9)]
gram=[[Q(0)]*9 for _ in range(9)]
for i,j in combinations(range(2,9),2):
    gram[i][i]+=Q(2,49);gram[j][j]+=Q(2,49);gram[i][j]-=Q(2,49);gram[j][i]-=Q(2,49)
assert covariance==gram
radius=Q(199,200);weights=[Q(37207,277207),Q(35625,277207),Q(44375,277207),Q(0)]
law=[(tuple(radius*bit for bit in bits),weights[sum(bits)]) for bits in product((0,1),repeat=3)]
assert sum(w for _,w in law)==1
assert all(sum(w*z[i] for z,w in law)==Q(25,56) for i in range(3))
assert all(sum(w*z[i]*z[j] for z,w in law)==(Q(199,448) if i==j else Q(71,448)) for i,j in product(range(3),repeat=2))
g=3+moment[0][0]-sum(moment[i][i] for i in range(1,9))
value=Q(401,128)-Q(7,16)*mean[0]+Q(13,8)*moment[0][0]-moment[1][1]/2-sum(moment[i][i] for i in range(2,9))-moment[0][1]/2-mean[1]/8
assert g==value==0

# Independent small network checks use exhaustive Hoffman inequalities, no flow code.
networks_checked=0
def possible(arcs):
    global networks_checked
    networks_checked+=1
    if any(l>u for a,b,l,u in arcs):return False
    nodes=sorted({a for a,b,l,u in arcs}|{b for a,b,l,u in arcs})
    for bits in product((False,True),repeat=len(nodes)):
        S={v for v,bit in zip(nodes,bits) if bit}
        if sum(l for a,b,l,u in arcs if a in S and b not in S)>sum(u for a,b,l,u in arcs if a not in S and b in S):return False
    return True
def fixture(pools,edges,intervals,terminal,force={}):
    arcs=[('root','p'+p,v,v) for p,v in pools.items()]
    for i,((p,t),(l,u)) in enumerate(zip(edges,intervals)):
        if i in force:l,u=max(l,force[i]),min(u,force[i])
        arcs.append(('p'+p,'t'+t,l,u))
    arcs += [('t'+t,'root',l,u) for t,(l,u) in terminal.items()]
    return possible(arcs)
edges=[('A','0'),('A','1')];intervals=[(Q(0),Q(1,2))]*2;pools={'A':Q(3,4)};terminal={'0':(Q(0),Q(1)),'1':(Q(0),Q(1))}
assert fixture(pools,edges,intervals,terminal)
assert all(fixture(pools,edges,intervals,terminal,{i:Q(1,4)}) for i in range(2))
assert not fixture(pools,edges,intervals,terminal,{0:Q(1,4),1:Q(1,4)})
edges=[('A',str(i)) for i in range(4)]+[('B',str(i)) for i in range(2)]+[('C',str(i)) for i in range(2,4)]
intervals=[(Q(0),Q(1))]*4+[(Q(2,5),Q(1))]*2+[(Q(0),Q(3,5))]*2
pools={'A':Q(2),'B':Q(7,5),'C':Q(3,5)};terminal={str(i):(Q(1),Q(1)) for i in range(4)}
assert fixture(pools,edges,intervals,terminal)
targets=[Q(1,2)]*4+[Q(7,10)]*2+[Q(3,10)]*2
assert all(fixture(pools,edges,intervals,terminal,{i:v}) for i,v in enumerate(targets))
assert not fixture(pools,edges,intervals,terminal,{i:Q(1,2) for i in range(4)})
assert fixture({'A':Q(-2)},[('A','0')],[(Q(-3),Q(-1))],{'0':(Q(-2),Q(-2))})
result={'status':'PASS independent exact saved-data checks','native_equivalent_LP_rows_checked':116,'native_equivalent_columns_checked':48,'original_source_rows_checked':10,'complete_objective_terms_checked':48,'objective_partition_bounds':['11760','14115','13875'],'row1_support':'6387','row1_early_lifted_value':str(row1),'LP_upper':str(upper),'LP_primal_dual_gap':str(upper-lower),'JC07_three_branch_minima':branches,'strong_witness_literal_products':literal_products,'strong_witness_covariance_Gram':True,'strong_witness_moment_value':str(value),'BT04_Hoffman_network_queries':networks_checked,'scope':'No packet checker imported/executed, solver/build/native observer run or shared file changed. Finite saved checks corroborate the separately read general proofs; not native publication or speed evidence.'}
Path('/tmp/jc07-bt04-actual-b-math.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
