import pathlib,json,re,hashlib
O=pathlib.Path.cwd();P=O.parent;B=P/'final-main-build-07';records=[]
def record(p):
 assert p.is_file() and not p.is_symlink();b=p.read_bytes();records.append({'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()});return b
states=[]
for i in [2,3]:
 d=B/f'pass-{i:02d}';previous=B/f'pass-{i-1:02d}';state=json.loads(record(d/'retained-input-state.json'))
 for n,h in state.items():assert hashlib.sha256(record(previous/n)).hexdigest()==h,(i,n)
 states.append({'pass':i,'prior_auxiliaries_exact':len(state)})
for i in [1,2,3]:
 d=B/f'pass-{i:02d}'
 for p in sorted(d.rglob('*')):
  if p.is_file():record(p)
 log=(d/'main.log').read_text();assert 'PDF statistics:' in log
 if i>=2:assert not re.search(r'(?:LaTeX|Package \w+) Warning:[^\n]*(?:undefined|Rerun)|There were undefined references|Label\(s\) may have changed',log)
(O/'build-pass-input-map.json').write_text(json.dumps({'inputs':records,'states':states},indent=2)+'\n')
print('Complete pass folders bound:',len(records),states)
print('saved publish module first lines AS DATA:', '\n'.join((P/'publish.py').read_text().splitlines()[:35]))
print('direct stream candidate names:',[x.name for x in P.iterdir() if x.is_dir() and any(t in x.name for t in ['log','stream','command','attempt'])][:40])
