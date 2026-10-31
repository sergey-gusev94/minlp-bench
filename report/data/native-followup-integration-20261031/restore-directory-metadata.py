from pathlib import Path
import os,json,stat,hashlib,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030'); R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'native-followup-integration-20261031';N=R/'report/data/native-followup-integration-20261031'
c= json.loads((R/'report/data/discopt-native-followups-20261031/custody.json').read_text())
created=[]; restored=[]
for packet in c['packets']:
 root=R/packet['destination']; records=[x for x in packet['records'] if x['kind']=='directory']
 for rec in records:
  p=root/rec['path']
  if not p.exists():p.mkdir(parents=True);created.append(str(p.relative_to(R)))
 for rec in sorted(records,key=lambda x:len(Path(x['path']).parts),reverse=True):
  p=root/rec['path'];s=p.stat();assert s.st_uid==rec['uid'] and s.st_gid==rec['gid']
  os.chmod(p,rec['mode']);os.utime(p,ns=(rec['atime_ns_observed'],rec['mtime_ns']))
  restored.append(str(p.relative_to(R)))
 actual={str(p.relative_to(root)) for p in root.rglob('*') if p.is_dir()}|{'.'}
 assert actual=={r['path'] for r in records}
 for rec in records:
  s=(root/rec['path']).stat();assert (stat.S_IMODE(s.st_mode),s.st_uid,s.st_gid,s.st_mtime_ns)==(rec['mode'],rec['uid'],rec['gid'],rec['mtime_ns'])
x={'schema':1,'status':'PASS','created_empty_directories':created,'restored_directory_count':len(restored),'scope':'Restore declared original directory metadata; file bytes and document sources unchanged. Git omits directories and metadata; the publication custody envelope preserves both.', 'original_finding':'review/custody-first-pass-findings.json'}
for q in [D/'directory-metadata-repair.json',N/'directory-metadata-repair.json']:q.write_text(json.dumps(x,indent=2)+'\n')
shutil.copy2(Path(__file__),N/Path(__file__).name)
print(json.dumps({'status':'PASS','created':len(created),'restored':len(restored)}))
