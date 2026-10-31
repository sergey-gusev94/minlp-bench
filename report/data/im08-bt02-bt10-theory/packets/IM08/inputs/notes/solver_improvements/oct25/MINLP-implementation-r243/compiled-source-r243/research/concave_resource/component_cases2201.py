from single_active_cases2115 import make as base

def make(n=4,kind='quartic',crossing=False):
 m,_=base(n);z=m._variables[0];private=list(range(1,3*n+1))
 if kind=='quartic':m.minimize(m._objective.expression-z*z+64*(z*z-.25)**2)
 w=m.continuous('outside',lb=-1,ub=1)
 m.minimize(m._objective.expression+(w-z)**2);m.subject_to(w+z>=0)
 if crossing:m.subject_to(m._variables[4]+w>=1)
 return m,private,0

def exported_indices(names,n):
 return [i for i,name in enumerate(names)if name in {prefix+str(k)for k in range(n)for prefix in ['x','y','b']}],names.index('z')
