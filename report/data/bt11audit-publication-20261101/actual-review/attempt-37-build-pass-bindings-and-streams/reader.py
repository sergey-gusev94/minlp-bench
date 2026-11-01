import pathlib,json,re,hashlib
O=pathlib.Path.cwd();P=O.parent;B=P/'final-main-build-07';records=[]
def record(p):
 assert p.is_file() and not p.is_symlink();b=p.read_bytes();r={'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()};records.append(r);return b
for i in [2,3]:
 d=B/f'pass-{i:02d}';previous=B/f'pass-{i-1:02d}';state=json.loads(record(d/'retained-input-state.json'))
 for n,h in state.items():assert hashlib.sha256(record(previous/n)).hexdigest()==h,(i,n)
print('Second and third passes consume exact retained previous-pass auxiliary bytes.')
# Bind all three complete pass folders and read complete logs/recorder streams as data.
for i in [1,2,3]:
 d=B/f'pass-{i:02d}'
 for p in sorted(d.rglob('*')):
  if p.is_file():record(p)
 assert (d/'main.log').read_text().rstrip().endswith('>') or 'PDF statistics:' in (d/'main.log').read_text()
 if i>=2:assert not re.search(r'undefined|Rerun|Label\(s\) may have changed', (d/'main.log').read_text())
# Exact source graph and source bindings were checked independently in attempts05 and29.
# Read parent runner only as data to derive stream paths without executing/importing it.
s=(P/'publish.py').read_text();print('saved runner data:')
start=s.index('def run(');end=s.find('\ndef ',start+1);print(s[start:end])
print('direct stream candidates',[x.name for x in P.iterdir() if x.is_dir() and any(t in x.name for t in ['log','stream','command','attempt'])][:60])
(O/'build-pass-input-map.json').write_text(json.dumps(records,indent=2)+'\n')
