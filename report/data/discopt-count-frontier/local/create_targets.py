from pathlib import Path
import random
from discopt.modeling import Model
root=Path('/home/sgusev/work/minlp-campaign/count-frontier/discopt')
for label,kind in [('signedfields',0),('cubic',1),('quartic',2)]:
 rng=random.Random(711257)
 m=Model();x=m.binary('x',shape=(64,));m.subject_to(sum(x[i] for i in range(64))==32)
 if not kind:
  f=128*sum((x[i]-x[i+1])**2 for i in range(63))-sum(rng.choice([-3,-2,-1,1,2,3])*x[i] for i in range(64))
 elif kind==1:
  f=sum(rng.randrange(-20,21)*x[i]*x[i+1]*x[i+2] for i in range(62))+sum(rng.randrange(-10,11)*x[i]*x[i+1] for i in range(63))-sum(rng.randrange(-5,6)*x[i] for i in range(64))
 else:
  f=sum(rng.randrange(-20,21)*x[i]*x[i+1]*x[i+2]*x[i+3] for i in range(61))+sum(rng.randrange(-10,11)*x[i]*x[i+1] for i in range(63))-sum(rng.randrange(-5,6)*x[i] for i in range(64))
 m.minimize(f);m.to_nl(str(root/f'path64-{label}.nl'))
for label,fields in [('count32',[1+i%3 for i in range(64)]),('signedfields',random.Random(711257).choices([-3,-2,-1,1,2,3],k=64))]:
 # Use repeated choice, matching the original signedfields generator exactly.
 if label=='signedfields':
  rng=random.Random(711257);fields=[rng.choice([-3,-2,-1,1,2,3]) for _ in range(64)]
 m=Model();x=m.binary('x',shape=(64,));z=m.continuous('z',lb=float('-inf'),ub=float('inf'))
 m.subject_to(sum(x[i] for i in range(64))==32)
 cost=128*sum((x[i]-x[i+1])**2 for i in range(63))-sum(fields[i]*x[i] for i in range(64))
 m.subject_to(cost<=z);m.minimize(z);m.to_nl(str(root/f'path64-{label}-epigraph.nl'))
