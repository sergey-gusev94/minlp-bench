import collections, json, pathlib
from discopt.modeling import from_nl
from discopt._relax.finite_log_images import _Refusal,_plan
root=pathlib.Path('/home/sgusev/minlp-bench-data/minlplib/nl')
names=pathlib.Path('/home/sgusev/repo/minlp-bench/sets/full.txt').read_text().split()
counts=collections.Counter(); admitted=[]; errors=[]
for name in names:
 path=root/(name+'.nl')
 with path.open('rb') as f:
  header=[next(f).decode('ascii').split('#')[0].split() for _ in range(10)]
 n,c=map(int,header[1][:2])
 if not 1<=n<=32 or c>256:
  counts['dimension/header skip']+=1;continue
 try:
  m=from_nl(str(path));plan=_plan(m);admitted.append(name)
 except _Refusal as e: counts[str(e)]+=1
 except Exception as e: errors.append([name,type(e).__name__,str(e)])
record={'set':'full','instances':len(names),'admitted':admitted,'refusals':dict(counts),'errors':errors}
p=pathlib.Path('/home/sgusev/work/minlp-campaign/finite-log/discopt/scan.json');p.write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(record,indent=2))
