from pathlib import Path
import json,collections
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-bt07-ot06-proposal-20261031');O=Path('/home/sgusev/work/minlp-theory-speed-20261030/bt07-ot06-root-preflight-20261031/independent');checks=[]
def add(name,x):checks.append({'check':name,'pass':bool(x)})
for name,view in [('input-custody','inputs'),('preparation-custody','preparation')]:
 z=json.loads((P/'postimages/report/data/bt07-ot06-proposal-20261031'/name/'manifest.json').read_text());inodes=collections.defaultdict(list)
 for root,path in z['roots'].items():
  expected={e['path'] for e in z['entries'] if e['root']==root and e['kind']=='file'};recon=P/'reconstruction'/view/root
  add(name+':exact reconstruction closure:'+root,{str(p.relative_to(recon)) for p in recon.rglob('*') if p.is_file()}==expected)
 for e in z['entries']:
  if e['kind']=='file':
   p=P/'reconstruction'/view/e['root']/e['path'];s=p.stat();inodes[(s.st_dev,s.st_ino)].append((e['root'],e['path']))
 add(name+':reconstruction alias absence independently checked',not [g for g in inodes.values() if len(g)>1] and z['known_within_capture_hardlink_groups']==[])
 if name=='input-custody':
  inodes=collections.defaultdict(list)
  for e in z['entries']:
   if e['kind']=='file':
    p=Path(z['roots'][e['root']])/e['path'];s=p.stat();inodes[(s.st_dev,s.st_ino)].append((e['root'],e['path']))
  add(name+':source alias absence independently checked',not [g for g in inodes.values() if len(g)>1])
(O/'supplemental-checks.json').write_text(json.dumps({'status':'PASS' if all(x['pass'] for x in checks) else 'FAIL','checks':checks},indent=2)+'\n');print(len(checks),all(x['pass'] for x in checks))
