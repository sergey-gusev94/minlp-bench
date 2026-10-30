"""Pure uniform rational native cut/witness constructor; no solver/I/O/prior imports.
Physical Gram uses f in[0,d], kernel(-H,1,-ones). Normalized Gram is separate.
"""
from fractions import Fraction as Q
from math import lcm
from itertools import product


def rat(x):
 if isinstance(x,bool) or not isinstance(x,(Q,int,str)):raise ValueError('exact rational parameter required')
 return Q(x)
def multiply(A,B):return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*B)] for row in A]
def transpose(A):return [list(row) for row in zip(*A)]
def gram(factors,n):
 M=[[Q(0)]*n for _ in range(n)]
 for f in factors:
  w,v=f['weight'],f['vector']
  for i in range(n):
   for j in range(n):M[i][j]+=w*v[i]*v[j]
 return M

def old_data():
 pairs=[(0,3),(0,4),(3,4),(1,2),(1,4),(2,4)];weights=[Q(1,6),Q(1,12),Q(1,3),Q(1,12),Q(1,6),Q(1,6)];true_s=[Q(0),Q(0),Q(1,4),Q(1),Q(1),Q(1)]
 law=[];factors=[]
 for pair,w,s in zip(pairs,weights,true_s):
  y=[Q(int(i in pair)) for i in range(5)];b=Q(3,5)-Q(2,5)*y[0]+Q(3,10)*(y[1]+y[2])-Q(3,10)*y[3]
  law.append(dict(weight=w,Y=y,true_attaining_s=s,PSD_only_s=b));factors.append(dict(weight=w,vector=[Q(1),b]+y))
 factors.append(dict(weight=Q(1,160),vector=[Q(0),Q(1)]+[Q(0)]*5))
 return dict(M=gram(factors,7),PSD_factors=factors,physical_R4_indicator_law=law,true_square=Q(7,16),pseudomoment_square=Q(69,160))

def scalar_rows(M,A,C,width):
 m,T=M[0][0],M[1][1];w=M[0][2:];q=M[1][2:];Z=[row[2:] for row in M[2:]];n=len(w);d=width
 rows=[('inverse lower',m-1/C),('inverse upper',1/A-m),('GLOBAL scalar cap',A+C-T-A*C*m)]
 for i in range(n):rows.extend([(str(i)+':interval lower',q[i]-A*w[i]),(str(i)+':interval upper',C*w[i]-q[i]),(str(i)+':complement lower',d-q[i]-A*(d*m-w[i])),(str(i)+':complement upper',C*(d*m-w[i])-(d-q[i]))])
 for i in range(n):
  for j in range(i,n):rows.extend([(str((i,j))+':pair',Z[i][j]),(str((i,j))+':first complement',d*w[i]-Z[i][j]),(str((i,j))+':second complement',d*w[j]-Z[i][j]),(str((i,j))+':both complement',d*d*m-d*w[i]-d*w[j]+Z[i][j])])
 return rows

def dotcost(C,X):return sum((a*b for row,x in zip(C,X) for a,b in zip(row,x)),Q(0))

def parameters(n,B,H,d):
 if not isinstance(n,int) or isinstance(n,bool) or n<6:raise ValueError('family requires integer n>=6')
 B,H,d=map(rat,(B,H,d));K=H+2*d
 if H<=0 or d<=0 or B<=0 or B>K:raise ValueError('family requires H,d>0 and 0<B<=H+2d')
 C=K+d;D=K+d/2
 return dict(n=n,B=B,H=H,d=d,K=K,C=C,D=D,kappa=1/D,E=16*K*K+47*K*d+31*d*d)

def native_row(n,B,H,d,roles=(1,4,5)):
 """One polynomial-coefficient valid row for an ordered distinct non-slack triple."""
 p=parameters(n,B,H,d);B,H,d,K,E=[p[k] for k in ['B','H','d','K','E']]
 if not isinstance(roles,(list,tuple)) or len(roles)!=3 or any(not isinstance(i,int) or isinstance(i,bool) or not 0<=i<n for i in roles) or len(set(roles))!=3:raise ValueError('three distinct non-slack role indices required')
 cost=[[16*B*H]*(n+1) for _ in range(2)]
 for i,alpha,beta in zip(roles,(Q(128),Q(24),Q(15)),(Q(16),Q(15),Q(15))):cost[0][i]+=alpha*B*H;cost[1][i]+=alpha*B*H-H*(alpha*K+beta*d)
 cost[1][n]+=E
 return dict(roles=list(roles),cost=cost,bound=B*H*(32*K+47*d))

def separate(n,B,H,d,query):
 """Exact O(n) unnormalized separation over this row family ONLY.

    Signed rational queries allowed. Nonnegative minimum does not imply
    native membership or SDP exactness. Stable global ties use role tuple.
 """
 p=parameters(n,B,H,d);B,H,d,K,E=[p[k] for k in ['B','H','d','K','E']]
 if not isinstance(query,(list,tuple)) or len(query)!=2 or any(not isinstance(row,(list,tuple)) or len(row)!=n+1 for row in query):raise ValueError('query requires two complete native rows')
 X=[list(map(rat,row)) for row in query];top=[[],[],[]]
 for j in range(n):
  for r,(alpha,beta) in enumerate([(Q(128),Q(16)),(Q(24),Q(15)),(Q(15),Q(15))]):
   score=alpha*B*H*(X[0][j]+X[1][j])-H*(alpha*K+beta*d)*X[1][j]
   top[r].append((score,j));top[r].sort();del top[r][3:]
 base=16*B*H*sum((v for row in X for v in row),Q(0))+E*X[1][n]-B*H*(32*K+47*d)
 best=None;count=0
 for a,b,c in product(*top):
  if len({a[1],b[1],c[1]})!=3:continue
  count+=1;candidate=(a[0]+b[0]+c[0],a[1],b[1],c[1])
  if best is None or candidate<best:best=candidate
 assert best is not None
 row=native_row(n,B,H,d,list(best[1:]));value=dotcost(row['cost'],X);residual=base+best[0]
 assert value-row['bound']==residual
 return dict(roles=list(best[1:]),minimum_residual=residual,common_base=base,top_three=[[dict(score=v,index=i) for v,i in entries] for entries in top],candidate_count=count,native_cost=row['cost'],bound=row['bound'],query_value=value,violated=residual<0,tie_rule='minimum residual, then lexicographic ordered role tuple',scanned_non_slack_indices=n)

def build(n,B,H,d):
 """One fixed-label member; outside-family parameters are unsupported, not infeasible."""
 raw=dict(n=n,B=B,H=H,d=d);p=parameters(n,B,H,d)
 B,H,d,K,C,D,kappa,E=[p[k] for k in ['B','H','d','K','C','D','kappa','E']];Ndata=old_data();N=Ndata['M']
 A=[[Q(0)]*7 for _ in range(n+2)];A[0][0]=1;A[1][0]=K;A[1][1]=d;A[2][1]=d
 for i in range(5):A[i+3][i+2]=d
 M=[[kappa*x for x in row] for row in multiply(multiply(A,N),transpose(A))]
 factors=[dict(weight=kappa*f['weight'],vector=[sum((a*b for a,b in zip(row,f['vector'])),Q(0)) for row in A]) for f in Ndata['PSD_factors']]
 congruence=[Q(1),Q(1)]+[1/d]*n;norm=[[congruence[i]*M[i][j]*congruence[j] for j in range(n+2)] for i in range(n+2)]
 m,T=M[0][0],M[1][1];w=M[0][2:];q=M[1][2:];X=[[q[i]-B*w[i] for i in range(n)]+[H-B*H*m],[B*x for x in w]+[B*H*m]]
 row=native_row(n,B,H,d);cost=row['cost'];bound=row['bound'];gap=B*H*d*d/(10*D);value=dotcost(cost,X)
 denominator=1
 for z in [bound]+[x for row in cost for x in row]:denominator=lcm(denominator,z.denominator)
 integer_cost=[[int(denominator*x) for x in row] for row in cost];integer_bound=int(denominator*bound)
 attainers=[]
 for s,roles in [(Q(0),{1:Q(1),5:Q(1)}),(Q(1,12),{1:Q(1,12),4:Q(1),5:Q(1)})]:
  z=[roles.get(i,Q(0)) for i in range(n)];F=K+d*s;flows=[d*v for v in z]+[H];native=[[f-B*f/F for f in flows],[B*f/F for f in flows]]
  attainers.append(dict(s=s,F=F,normalized_flows=z,physical_flows=flows,X=native,objective=dotcost(cost,native),integer_objective=dotcost(integer_cost,native)))
 pk=[-H,Q(1)]+[Q(-1)]*n;nk=[-H,Q(1)]+[-d]*n
 return dict(raw_parameters=raw,parameters=dict(n=n,B=B,H=H,d=d,K=K,C=C,D=D,kappa=kappa,E=E),
             model=dict(columns=['a','y1','y2','y3','y4','y5']+['padding_'+str(i) for i in range(6,n)]+['h'],row_lower=[K-B,B],row_upper=[C-B,B],column_lower=[Q(0)]*n+[H],column_upper=[d]*n+[H],total_lower=K,total_upper=C),
             old_R4=Ndata,physical_transform=A,physical_M=M,physical_PSD_factors=factors,PSD_vectors_are_not_physical_source_atoms=True,
             normalization_congruence=congruence,normalized_M=norm,
             physical_scalar_rows=scalar_rows(M,K,C,d),normalized_scalar_rows=scalar_rows(norm,K,C,Q(1)),physical_kernel=pk,normalized_kernel=nk,
             physical_kernel_products=[sum((a*b for a,b in zip(row,pk)),Q(0)) for row in M],normalized_kernel_products=[sum((a*b for a,b in zip(row,nk)),Q(0)) for row in norm],
             physical_retained=dict(m=m,T=T,w=w,q=q),native_X=X,polynomial_cost=cost,polynomial_bound=bound,feasible_candidate_value=value,strict_gap=gap,
             raw_cost=[[x/(B*H) for x in row] for row in cost],raw_bound=32*K+47*d,raw_gap=d*d/(10*D),
             integer_cut=dict(positive_common_denominator=denominator,cost=integer_cost,bound=integer_bound,gap=denominator*gap,candidate_value=dotcost(integer_cost,X)),
             physical_attainers=attainers,candidate_optimality_claimed=False,all_model_padding_leaves_remain_variable=True,
             dimensions=dict(PSD_order=n+2,full_matrix_entries=(n+2)**2,PSD_factors=7,PSD_factor_vector_entries=7*(n+2),scalar_rows=2*n*n+6*n+3,FULL_kernel_rows=n+2,native_entries=2*(n+1),dense_cut_entries=2*(n+1)))

def encode(x):
 if isinstance(x,Q):return str(x)
 if isinstance(x,(list,tuple)):return [encode(v) for v in x]
 if isinstance(x,dict):return {k:encode(v) for k,v in x.items()}
 return x
