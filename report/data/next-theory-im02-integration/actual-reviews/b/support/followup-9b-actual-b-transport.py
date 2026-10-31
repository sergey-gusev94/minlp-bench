from pathlib import Path
import hashlib,json,gzip,subprocess,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report'); errors=[]; counts=collections.Counter(); processes={}; cache={}
sha=lambda b:hashlib.sha256(b).hexdigest()
def git(repo,commit,path,blob=None):
 if repo.startswith('https://'): repo=str(R)
 key=(repo,commit,path)
 if key not in cache:
  proc=processes.get(repo)
  if proc is None:
   proc=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE);processes[repo]=proc
  proc.stdin.write((commit+':'+path+'\n').encode());proc.stdin.flush();h=proc.stdout.readline().decode().split()
  if len(h)!=3: raise ValueError(('gitmissing',key,h))
  b=proc.stdout.read(int(h[2])); assert proc.stdout.read(1)==b'\n';cache[key]=(b,h[0])
 b,bl=cache[key]
 if blob and blob!=bl:raise ValueError(('blob',key,blob,bl))
 return b
for p in [R/'report/data/scip-jc04-implementation/copy-omission-manifest.json',R/'report/data/source-history/book-r2/copy-omission-inventory.json']+[R/'report/data'/n/'copy-omission-manifest.json' for n in ['im06-chakra-native-readback','ot02-dyadic-dual-price','discopt-seed-deadline-implementation']]:
 d=json.loads(p.read_text())
 for x in d.get('files',d.get('entries',[])):
  try:
   a=x['action'];counts[a]+=1
   if a in ['copy','gzip','deterministic-gzip']:
    b=(R/(x.get('destination') or x['path'])).read_bytes(); assert sha(b)==(x.get('payload_sha256') or x.get('stored_sha256'))
    if a!='copy':b=gzip.decompress(b)
   elif a in ['immutable-published-git-reference','immutable-source-git-reference','immutable-Git-reference']:
    b=git(x.get('repository',str(R)),x['commit'],x['path'],x.get('blob') or x.get('git_blob'))
    if 'gzip' in x.get('encoding',''):b=gzip.decompress(b)
   elif a in ['external-frozen-input-identity','explicit-omission']:continue
   else:raise ValueError(a)
   assert sha(b)==x['source_sha256']; assert len(b)==x['source_bytes']
  except Exception as e:errors.append([str(p.relative_to(R)),x.get('source'),str(e)])
 if 'excluded_roles' in d:
  x=d['excluded_roles'];b=(R/x['destination']).read_bytes();assert sha(b)==x['payload_sha256'];assert sha(gzip.decompress(b))==x['decoded_sha256'];counts['explicit external inventory']+=x['members']
for kind in ['IM03','JC06','JC07-diagnostic']:
 p=R/f'report/data/im03-jc06-jc07-theory/{kind}-complete-packet-manifest.json';d=json.loads(p.read_text())
 for x in d['entries']:
  try:
   st=x['storage'];counts[st['kind']]+=1
   if st['kind']=='new-copy':
    b=(R/st['path']).read_bytes(); assert sha(b)==st['stored_sha256']
   elif st['kind']=='published-git-reference': b=git(st['repository'],st['commit'],st['path'],st['git_blob_sha1'])
   else:raise ValueError(st)
   if 'gzip' in st.get('encoding',''):b=gzip.decompress(b)
   assert sha(b)==x['sha256'];assert len(b)==x['bytes']
  except Exception as e:errors.append([kind,x.get('path'),str(e)])
for name in ['bt01-application.json','component-application.json']:
 d=json.loads((R/'report/data/next-theory-im02-integration'/name).read_text())
 for x in d.get('copy_records',[]):
  try:assert sha((R/x['path']).read_bytes())==x['sha256']
  except Exception as e:errors.append([name,x.get('path'),str(e)])
for repo,p in processes.items():p.stdin.close();assert p.wait()==0
out={'counts':dict(counts),'unique_git_bindings_checked':len(cache),'errors':errors};Path('/tmp/followup-9b-actual-b-transport.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
