from fractions import Fraction as Q

def diff_nonnegative(d,x,y):
    # d+sqrt(x)-sqrt(y)>=0, via sqrt(x)-sqrt(y)>=-d
    t=-d
    if t==0:return x>=y
    if t>0:
        z=x-y-t*t
        return z>=0 and z*z>=4*t*t*y
    u=-t
    z=y-x-u*u
    return z<=0 or z*z<=4*u*u*x
count=0;uniform=0
for n in range(3,7):
 for r in (0,1):
  ks=list(range(r,n+1,2))
  for sigma in map(Q,[-2,-1,0,1,2]):
   for alpha in map(Q,range(-4,15)):
    if min(alpha+sigma*k for k in ks)<0:continue
    for slope in (Q(-3),Q(-9,8),Q(-1),Q(0),Q(2)):
     for beta in (Q(t,2) for t in range(0,33)):
      active=[k for k in ks if k<=beta]
      if not active:continue
      def wins(k,budget):
       return diff_nonnegative(slope*(k-r),(budget-r)*(alpha+sigma*r),(budget-k)*(alpha+sigma*k))
      first=len(active)==1 or wins(active[1],beta)
      allw=all(wins(k,beta) for k in active)
      if first!=allw:raise RuntimeError(('query',n,r,sigma,alpha,slope,beta))
      count+=1
     for B in (Q(3),Q(4),Q(7),Q(10)):
      j=r+2
      if B<j:continue
      turn=-alpha/sigma if sigma<0 else B
      critical=min(B,turn) if sigma<0 else B
      cert=wins(j,critical)
      # exact bounded grid never purports to prove continuum; compare necessary critical witness and all sampled beta.
      for budget in [Q(t,4) for t in range(0,int(4*B)+1) if Q(t,4)>=j]+[critical]:
       if cert and not wins(j,budget):raise RuntimeError(('uniform',n,r,sigma,alpha,slope,B,budget))
      uniform+=1
print('PASS fixed-budget exact cases:',count)
print('PASS uniform certificates and critical-witness checks:',uniform)
print('Methods: rational sign/squaring only; no float radical comparisons; no imports outside stdlib.')
