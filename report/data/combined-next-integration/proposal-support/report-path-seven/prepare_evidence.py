from common import *
import gzip
base=load(O/'input-files.json'); byhash={}
for n,r in sorted(base.items()):
 if n.startswith('report/') and not any(x in n for x in ['/runtime/','/__pycache__/']):byhash.setdefault(r['sha256'],{'destination':n,'destination_bytes':r['bytes'],'destination_sha256':r['sha256'],'encoding':'identity'})
roots=['quadratic-path-cuts/discopt/benchmark-41002436370','quadratic-path-cuts/discopt/release-35233f68/final-194824b5','quadratic-path-cuts/scip/native-pilot','export-refusal-assessment','expanded-theory-root-audit']+['theory/'+s[1] for s in SPECS]
files=[]
for root in roots:
 for p in sorted((C/root).rglob('*')):
  if not p.is_file():continue
  b=p.read_bytes();hh=h(b);n=p.relative_to(C).as_posix();row={'source':str(p),'source_bytes':len(b),'source_sha256':hh,'reproduction_identity':{'packet_root':str(C/root),'original_relative_path':p.relative_to(C/root).as_posix(),'rule':'Use original captured source/build/command receipts and dependencies; no standalone relocated runtime promised.'}}
  if hh in byhash:
   row.update(action='reference',**byhash[hh],reason='Exact identical existing publication bytes or prior copy in this inventory.')
  elif any(x in p.parts for x in ['runtime','__pycache__','target']) or p.suffix in ['.so','.o','.a','.pyc','.pdf','.zip'] or b.startswith(b'\x7fELF') or b'\0' in b[:4096]:
   row.update(action='omit',reason='Binary, bytecode, runtime or build duplicate. Exact original identity retained; source/checking programs, dependencies and captured results remain separately inventoried.')
  else:
   dest=E+'/'+n
   if len(b)>200000 and p.suffix in ['.json','.jsonl','.log','.csv','.txt','.tsv']:
    dest+='.gz'; data=gzip.compress(b,compresslevel=9,mtime=0); action='gzip';assert gzip.decompress(data)==b
   else:data=b;action='copy'
   put(dest,data);row.update(action=action,destination=dest,destination_bytes=len(data),destination_sha256=h(data))
   byhash[hh]={'destination':dest,'destination_bytes':len(data),'destination_sha256':h(data),'encoding':'gzip' if action=='gzip' else 'identity'}
  files.append(row)
for name in ['root-authorization.json','theory-first-gate.md','protocol-preflight.md','preserved-worktree.json','handoffs/report-path-seven-a023455.md']:
 p=C/name;n=E+'/root-context/'+name;put(n,p.read_bytes());files.append({'source':str(p),'source_bytes':p.stat().st_size,'source_sha256':sha(p),'action':'copy','destination':n,'destination_bytes':p.stat().st_size,'destination_sha256':sha(p)})
dump(P/E/'copy-omission-manifest.json',{'schema':1,'scope':'Exhaustive file inventory of listed roots; exact hash deduplication, gzip mtime0, and explicit omissions. No original code/checker/capture/solver executed. Original absolute paths and sealed files remain unchanged.','roots':[str(C/r) for r in roots],'files':files})
from collections import Counter
print(len(files),dict(Counter(r['action'] for r in files)))
