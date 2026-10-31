"""Replay actually captured candidate queries; operation/cost evidence, no speed claim."""
import json,time,hashlib
from pathlib import Path
import discopt._relax.path_cuts as pc
ROOT=Path(__file__).parent
r=[]
for name in ['nvs13','nvs18']:
 p=ROOT/'checks'/f'activation-{name}-0.json';data=json.loads(p.read_text())
 for source in data['path']:
  for observation in source['calls']:
   counts={'priced_orientations':0,'attempted_exports':0};realprice=pc._price;realexport=pc._export
   def price(*a):counts['priced_orientations']+=1;return realprice(*a)
   def export(*a):counts['attempted_exports']+=1;return realexport(*a)
   pc._price=price;pc._export=export
   t=time.perf_counter();sep=pc.make_separator(source['spec']);build=time.perf_counter()-t
   t=time.perf_counter();rows=sep(observation['query']);elapsed=time.perf_counter()-t
   pc._price=realprice;pc._export=realexport
   assert rows==[(x[0],x[1],x[2]) for x in observation['rows']]
   r.append(dict(name=name,input=str(p),input_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),counts=counts,source_bind_s=build,callback_replay_s=elapsed,rows=len(rows),replay_identical=True,role='Single local operation/overhead observation, not whole-solver speed measurement'))
(ROOT/'cost-audit.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
