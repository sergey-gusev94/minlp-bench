from balanced_cases1838 import make as base

def make(n=4,weighted=False,kind='basic'):
 m=base(n,weighted);R=0 if kind=='empty'else 2;K=2 if kind=='two_on'else 1;weights=[2**((i%3)-1)if weighted else 1. for i in range(n)];m._constraints[2*n]=(sum(m._variables[3+3*i]for i in range(n))<=K);m._constraints[2*n+1]=(sum(w*m._variables[1+3*i]for i,w in enumerate(weights))==R);z=m._variables[0];obj=(z-.75)**2 if kind=='extra'else(z+.75)**2 if kind=='nonnegative_products'else z*z
 for i,w in enumerate(weights):
  x,y,b=m._variables[1+3*i:4+3*i];obj+=(i+1)*w*x+.5*w**.5*x**.5+((i%3)-1)*w*y/8
  if kind=='empty':obj-=(i+1)*b/4
 m.minimize(obj);om=[]
 if kind=='product_bound':m._variables[2].lb=1.;m._variables[2].ub=2.
 if kind=='nonnegative_products':
  for i in range(n):m._variables[2+3*i].lb=0.
 if kind=='extra':
  om=[len(m._constraints),len(m._constraints)+1];m.subject_to(m._variables[2]+z<=1);m.subject_to(m._variables[3]+z>=1)
 if kind=='infeasible':om=[len(m._constraints)];m.subject_to(m._variables[1]>=3)
 initial_z=.5 if kind=='product_bound'else 0.;point={z:initial_z}
 for i,w in enumerate(weights):
  x,y,b=m._variables[1+3*i:4+3*i];amount=R/w if i==0 else 0.;point.update({x:amount,y:amount*initial_z,b:float(amount>0)})
 m.set_initial_point(point);return m,om
