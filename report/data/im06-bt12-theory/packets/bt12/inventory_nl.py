from pathlib import Path
import json,hashlib
O=Path(__file__).resolve().parent; rows=[]
for p in sorted(Path('/home/sgusev/minlp-bench-data/minlplib/nl').glob('*.nl')):
 data=p.read_bytes();header=data.split(b'\n',10)[:10];head=[h.decode('ascii') for h in header];row={'name':p.name,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'header':head,'format':chr(data[0])}
 if data[:1]==b'g':
  lines=data.decode('ascii').splitlines();nv=int(head[1].split()[0]);idx=next(i for i,line in enumerate(lines[10:],10) if line.split('#')[0].strip()=='b');row['raw_bounds']=lines[idx+1:idx+1+nv];assert len(row['raw_bounds'])==nv
 else: row['raw_bounds']=None
 rows.append(row)
with (O/'inputs/nl-complete-inventory.json').open('x') as f:json.dump(rows,f,indent=2);f.write('\n')
print('complete-byte hash inventory',len(rows),'files',sum(r['bytes'] for r in rows),'bytes','formats',{c:sum(r['format']==c for r in rows) for c in set(r['format'] for r in rows)})
