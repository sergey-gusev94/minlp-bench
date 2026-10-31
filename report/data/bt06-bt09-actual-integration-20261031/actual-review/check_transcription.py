from fractions import Fraction as F
from pathlib import Path
import itertools,json
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/bt06-bt09-actual-review-20261031');results=[]
def ck(ok,label,data):assert ok,(label,data);results.append({'label':label,'data':str(data)})
# Own signed row-projection checks against feasible original points, no saved checker.
for a,d,h in itertools.product([-3,-1,1,2],[-2,1,3],[-1,0,2]):
 restlo=min(-d,d);resthi=max(-d,d)
 eqends=sorted([F(h-resthi,a),F(h-restlo,a)])
 for t,x in itertools.product([F(i,2) for i in range(-4,5)],[F(i,2) for i in range(-2,3)]):
  if a*t+d*x==h:ck(eqends[0]<=t<=eqends[1],'BT06 signed equality projection',(a,d,h,t,x,eqends))
  if a*t+d*x<=h:ck(a*t<=h-restlo,'BT06 necessary upper-row projection',(a,d,h,t,x))
# One nonzero equality price and original dual identity.
c=[F(3),F(-1)];nu=F(-1);alpha=[F(2),F(0)];beta=[F(0),F(2)];x=[F(0),F(1)];lower=[F(0),F(0)];upper=[F(1),F(1)]
ck(all(c[i]+nu-alpha[i]+beta[i]==0 for i in range(2)),'BT06 stationarity sign',(c,nu,alpha,beta));dual=-nu+sum(lower[i]*alpha[i]-upper[i]*beta[i] for i in range(2));ck(dual==sum(c[i]*x[i] for i in range(2))==F(-1),'BT06 matching dual objective',dual)
ck(F(1)+F(-1)==0 and F(0)+F(-1)<0,'BT06 elementary Farkas row signs','x<=0 plus -x<=-1')
# Signed physical series join with an original reversed right arc.
fleft=F(1,3);fright=F(5,3);bj=F(-2);xl=fleft;xr=-fright
ck(-xl+xr==bj and xr==xl+bj,'BT09 series sign and original balances',(fleft,fright,bj));ck(F(4)*xl+xr==F(4)*fleft-fright,'BT09 reversed leaf cost',(xl,xr))
# Exact original parallel-flow values and price-screen implications.
for ps,pt in itertools.product([-2,0,3],[-1,1]):
 rs=[F(3-ps+pt),F(-2-ps+pt)];bound=F(1,3)+ps-pt+sum(min(F(0),r) for r in rs)
 for t in [F(i,8) for i in range(9)]:
  flow=[t,1-t];v=F(1,3)+3*t-2*(1-t)
  for i,r in enumerate(rs):
   held=bound+r*flow[i]-min(F(0),r);ck(held<=v,'BT09 held-coordinate price bound',(ps,pt,t,i,r,held,v))
   for u in [v,v+F(1,7),v+2]:
    if r>0:ck(flow[i]<=(u-bound)/r,'BT09 positive-price cutoff',(ps,pt,t,i,r,u))
    elif r<0:ck(flow[i]>=1+(u-bound)/r,'BT09 negative-price cutoff',(ps,pt,t,i,r,u))
ck(F(1,2)%1!=0,'BT09 continuous fractional endpoint','q_a(t)=t,U=1/2 gives [0,1/2]')
for k,count in [(2,8),(4,24),(8,80),(16,288)]:ck(k*(k+2)==count,'BT06 reported representation example arithmetic',(k,count))
(O/'transcription-checks.json').write_text(json.dumps({'scope':'Fresh small stdlib arithmetic for new report transcription, not a producer/native rerun or new general proof.','passed':len(results),'checks':results},indent=2)+'\n');print(json.dumps({'passed':len(results)}))
