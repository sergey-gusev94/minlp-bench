import pathlib, subprocess, hashlib,json,gzip,collections,re
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report'); O=pathlib.Path(__file__).parent
N=R/'report/data/jc01-certificate-integration-636ec01'; OLD='636ec0144a52910bc9a98f7e78457dd47e7ba715'
h=lambda b:hashlib.sha256(b).hexdigest()
def git(*a): return subprocess.check_output(['git','-C',str(R),*a])
def batch(ids):
 p=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 for x in ids:
  p.stdin.write((x+'\n').encode());p.stdin.flush();header=p.stdout.readline().split();assert header[1]==b'blob',header
  n=int(header[2]);b=p.stdout.read(n);assert p.stdout.read(1)==b'\n';yield x,b
 p.stdin.close();assert p.wait()==0
j=json.loads((N/'publication-inputs.json').read_text());out={'freeze':h((N/'publication-inputs.json').read_bytes())}
paths={}
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:
 for p,d in j[group].items():
  assert h((R/p).read_bytes())==d,(group,p)
  if p in paths:assert paths[p]==d
  paths[p]=d
 out[group]=len(j[group])
index={p:h(b) for p,b in batch([':'+p for p in paths])}
assert all(index[':'+p]==d for p,d in paths.items());out['unique_index_and_working']=len(paths)
prot=json.loads(pathlib.Path(j['protected_files']['inventory_path']).read_text());assert h(pathlib.Path(j['protected_files']['inventory_path']).read_bytes())==j['protected_files']['inventory_sha256']
staged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))
for p,d in prot['files'].items():assert h((R/p).read_bytes())==d and p not in staged,p
out['protected_unchanged_unstaged']=len(prot['files'])
# Independently decode every JC01 member and verify both inner and outer manifests.
packets={}
for family in ['jc01-cardinality-anchors','jc01-exact-resource-certificate']:
 t=json.loads((R/'report/data'/family/'transport.json').read_text());m={}
 for e in t['files']:
  b=(R/e['published_path']).read_bytes();assert h(b)==e['stored_sha256'] and len(b)==e['stored_bytes']
  if e['transport']!='exact':assert e['transport']=='gzip';b=gzip.decompress(b)
  assert h(b)==e.get('source_sha256',e.get('original_sha256')) and len(b)==e.get('source_bytes',e.get('original_bytes'));m[e['original_path']]=b
 for name in ['SEAL.json','FINAL-CONTENT.json' if 'anchors' in family else 'CONTENT.json']:
  q=json.loads(m[name]);entries=q.get('files');assert isinstance(entries,list)
  for e in entries:
   p=e['path'];assert h(m[p])==e['sha256'] and len(m[p])==e['bytes'],(family,name,p)
 # byte identical science leaf
 leaf='jc01-cardinality-anchors.tex' if 'anchors' in family else 'jc01-exact-resource-certificate.tex'
 assert (R/'report/chapters/evidence'/leaf).read_bytes()==m['report-ready.tex']
 packets[family]=m;out[family]={'physical':len(m),'scientific':len(json.loads(m['FINAL-CONTENT.json' if 'anchors' in family else 'CONTENT.json'])['files'])}
a=packets['jc01-cardinality-anchors'];b=packets['jc01-exact-resource-certificate'];assert all(b['inputs/antecedent/'+p]==v for p,v in a.items());out['exact_copied_ancestor']=len(a)
# Complete JC04 storage map, all Git blobs independently read from immutable repository.
D=R/'report/data/jc04-official-DATA-41048856763';t=json.loads((D/'transport.json').read_text());tree={}
for line in git('ls-tree','-r',OLD).decode().splitlines():
 mode,kind,rest=line.split(' ',2);blob,path=rest.split('\t');tree[path]=(mode,blob)
blobs={};refs={};seen=set();counts=collections.Counter()
for e in t['files']:
 key=(e['group'],e['original_path']);assert key not in seen;seen.add(key);counts[e['action']]+=1
 if e['action']=='immutable-published-Git-reference':
  q=e['reference'];assert q['commit']==OLD and tree[q['path']]==(q['mode'],q['blob']);refs[q['blob']]=(q['sha256'],q['bytes']);continue
 b=(R/e['published_path']).read_bytes();assert h(b)==e['stored_sha256'] and len(b)==e['stored_bytes']
 if e['action']=='gzip':b=gzip.decompress(b)
 else:assert e['action']=='copy'
 assert h(b)==e['original_sha256'] and len(b)==e['original_bytes']
for blob,b in batch(refs):assert (h(b),len(b))==refs[blob];blobs[blob]=h(b)
for e in t['files']:
 if e['action']=='immutable-published-Git-reference':assert blobs[e['reference']['blob']]==e['original_sha256']
for p,d in t['package_files'].items():
 b=(D/p).read_bytes();assert h(b)==d['sha256'] and len(b)==d['bytes']
assert {str(p.relative_to(D)) for p in D.rglob('*') if p.is_file()}==set(t['package_files'])|{'transport.json'}
out['JC04_transport']={'members':len(seen),'actions':dict(counts),'distinct_git_blobs':len(refs),'physical_files':len(t['package_files'])+1}
# Old source and historical report bytes: compare all preexisting tree paths against working/index.
changed=[];missing=[]
for p in tree:
 if not p.startswith('report/'):continue
 if not (R/p).is_file():missing.append(p)
 elif git('hash-object','--',p).decode().strip()!=tree[p][1]:changed.append(p)
out['changed_old_report_paths']=changed;out['missing_old_report_paths']=missing
for p in ['report/tools/measured_extension.py','report/tools/source_history.py']:
 old=git('show',OLD+':'+p).decode();new=(R/p).read_text();norm=lambda x:re.sub(r'(?m)^((?:TRANCHE|HISTORY)_SHA256\s*=\s*)["\'][^"\']+["\']',r'\1"PIN"',x)
 assert norm(old)==norm(new),p
ledger=git('show',OLD+':report/decisions.csv');assert (R/'report/decisions.csv').read_bytes().startswith(ledger);out['old_ledger_byte_prefix']=len(ledger)
assert len((R/'report/decisions.csv').read_text().splitlines())==len(ledger.decode().splitlines())+1
(O/'custody.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
