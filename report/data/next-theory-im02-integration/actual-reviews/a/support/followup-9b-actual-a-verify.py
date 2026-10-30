import pathlib,json,hashlib,gzip,subprocess,collections,sys
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');sha=lambda b:hashlib.sha256(b).hexdigest();bad=[];counts=collections.Counter();refs=collections.defaultdict(list)
def check(b,h,label,n=None):
 if sha(b)!=h or n is not None and len(b)!=n:bad.append(label)
for dirname in ['scip-jc04-implementation','discopt-seed-deadline-implementation','im06-chakra-native-readback','ot02-dyadic-dual-price']:
 p=R/'report/data'/dirname;m=json.loads((p/'copy-omission-manifest.json').read_text())
 for e in m['files']:
  a=e['action'];counts[dirname+':'+a]+=1
  if a in ['copy','gzip']:
   raw=(R/e['destination']).read_bytes();check(raw,e['payload_sha256'],e['destination']+':payload',e['payload_bytes']);b=gzip.decompress(raw) if a=='gzip' else raw;check(b,e['source_sha256'],e['destination']+':decoded',e['source_bytes'])
   source=pathlib.Path(e['source'])
   if source.exists() and '/repo/' not in str(source) and not str(source).endswith('root-pr-body.txt'):check(source.read_bytes(),e['source_sha256'],str(source)+':original',e['source_bytes'])
  elif 'git-reference' in a:refs[e['repository']].append((e['commit']+':'+e['path'],e['source_sha256'],e.get('blob'),e['source_bytes'],e.get('encoding','identity')))
for p in (R/'report/data/im03-jc06-jc07-theory').glob('*complete-packet-manifest.json'):
 m=json.loads(p.read_text())
 for e in m['entries']:
  st=e['storage'];counts[m['packet']+':'+st['kind']]+=1
  if st['kind']=='new-copy':
   raw=(R/st['path']).read_bytes();b=gzip.decompress(raw) if st['encoding'].startswith('gzip') else raw;check(b,e['sha256'],st['path'],e['bytes'])
  elif st['kind']=='published-git-reference':refs[str(R)].append((st['commit']+':'+st['path'],e['sha256'],st['git_blob_sha1'],e['bytes'],st.get('encoding','identity')))
for name in ['bt01-packet','jc08-packet']:
 p=R/'report/data/next-theory-im02-integration'/name;m=json.loads((p/'content-manifest.json').read_text())
 for e in m['files']:check((p/e['path']).read_bytes(),e['sha256'],str(p/e['path']),e['bytes']);counts[name]+=1
for repo,rr in refs.items():
 rr=list(dict.fromkeys(rr));raw=subprocess.run(['git','-C',repo,'cat-file','--batch'],input=('\n'.join(e[0] for e in rr)+'\n').encode(),stdout=subprocess.PIPE,check=True).stdout;off=0
 for name,h,blob,size,encoding in rr:
  end=raw.index(b'\n',off);head=raw[off:end].split();off=end+1
  if head[-1]==b'missing':bad.append(name);continue
  n=int(head[-1]);b=raw[off:off+n];off+=n+1;decoded=gzip.decompress(b) if encoding.startswith('gzip') else b;check(decoded,h,name,size)
  if blob and head[0].decode()!=blob:bad.append(name+':blob')
 counts['unique_git_refs:'+repo]=len(rr)
result={'counts':dict(counts),'bad':bad};pathlib.Path('/tmp/followup-9b-actual-a-custody.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
