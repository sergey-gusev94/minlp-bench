from pathlib import Path
import collections,copy,datetime,gzip,hashlib,json,subprocess
O=Path(__file__).resolve().parents[1];A=O/'apply';D='report/data/scip-jc04-implementation';T=A/D
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04');R=Path('/home/sgusev/worktrees/minlp-campaign-report');PUB='9b332a9fed93a04c11213296581c923cbefb78e5'
def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,d):p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def git(*args):return subprocess.check_output(['git','-C',str(R),*args])
d=json.loads((T/'copy-omission-manifest.json').read_text());rows=d['files'];index={(x['source'],x['source_sha256']):x for x in rows};byhash={x['source_sha256']:x for x in rows};blobs={}
for line in git('ls-tree','-rz',PUB).split(b'\0'):
 if line:
  meta,p=line.split(b'\t',1);mode,typ,blob=meta.split()
  if typ==b'blob':blobs.setdefault(blob.decode(),p.decode())
def retain(source,b,h,role):
 assert sha(b)==h,(source,sha(b),h)
 if (source,h) in index:
  if role not in index[(source,h)]['roles']:index[(source,h)]['roles'].append(role)
  return
 if h in byhash:
  e=copy.deepcopy(byhash[h]);e.update(source=source,roles=[role]);e.pop('original_relative_path',None);e.pop('source_git',None)
 else:
  e={'source':source,'source_sha256':h,'source_bytes':len(b),'roles':[role]}
  blob=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  if blob in blobs:
   path=blobs[blob];assert git('show',PUB+':'+path)==b;e.update(action='immutable-published-git-reference',repository=str(R),commit=PUB,path=path,blob=blob,encoding='identity')
  else:
   enc='gzip' if len(b)>65536 or b'\0' in b[:2048] else 'identity';raw=gzip.compress(b,mtime=0) if enc=='gzip' else b;dest=D+'/objects/'+h+('.gz' if enc=='gzip' else '.bin');q=A/dest;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(raw);e.update(action='gzip' if enc=='gzip' else 'copy',destination=dest,encoding=enc,payload_sha256=sha(raw),payload_bytes=len(raw))
 rows.append(e);index[(source,h)]=e;byhash.setdefault(h,e)
# Resolve historical source-path references against already preserved exact bytes.
remaining=[];resolved=[]
for e in d['omissions']:
 if e['action']=='omitted-external-recorded-dependency' and e['source_sha256'] in byhash:
  old=byhash[e['source_sha256']];b=None
  if 'destination' in old:
   raw=(A/old['destination']).read_bytes();b=gzip.decompress(raw) if old['encoding']=='gzip' else raw
  else:
   raw=subprocess.check_output(['git','-C',old['repository'],'show',old['commit']+':'+old['path']]);b=gzip.decompress(raw) if old['encoding']=='gzip' else raw
  retain(e['source'],b,e['source_sha256'],'historical-source-path-binding');resolved.append(e)
 elif e['action']=='excluded-later-ROOT-work':pass
 else:remaining.append(e)
d['omissions']=remaining
rootfiles=sorted([p for p in P.rglob('*') if p.is_file() and (str(p.relative_to(P)).startswith('root-') or p.name=='dispatch-41048856763.json')])
assert sha((P/'root-independent-preflight/receipt.json').read_bytes())=='d5a151a679dcc42b2dccbfe2a8ab89763825f42638a547633afb9b225464eccf'
for p in rootfiles:retain(str(p),p.read_bytes(),sha(p.read_bytes()),'separate-ROOT-preflight-publication-dispatch-record')
receipt=json.loads((P/'root-independent-preflight/receipt.json').read_text())
for f,h in receipt['files'].items():assert sha((P/'root-independent-preflight'/f).read_bytes())==h,f
bindings=json.loads((P/'root-independent-preflight/input-bindings.json').read_text());missing=[]
for source,e in bindings.items():
 h=e['sha256']
 if (source,h) in index:
  if 'ROOT-independent-preflight-bound-input' not in index[(source,h)]['roles']:index[(source,h)]['roles'].append('ROOT-independent-preflight-bound-input')
 elif Path(source).is_file() and sha(Path(source).read_bytes())==h:retain(source,Path(source).read_bytes(),h,'ROOT-independent-preflight-bound-input')
 elif h in byhash:
  old=byhash[h]
  raw=(A/old['destination']).read_bytes() if 'destination' in old else subprocess.check_output(['git','-C',old['repository'],'show',old['commit']+':'+old['path']])
  retain(source,gzip.decompress(raw) if old['encoding']=='gzip' else raw,h,'ROOT-independent-preflight-bound-input')
 else:missing.append({'source':source,**e})
assert not missing,missing
ident={'schema':1,'captured_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'author_packet_unchanged':True,'separate_ROOT_files':{str(p.relative_to(P)):sha(p.read_bytes()) for p in rootfiles},'preflight_receipt_sha256':sha((P/'root-independent-preflight/receipt.json').read_bytes()),'preflight_input_bindings':len(bindings),'all_preflight_input_bindings_preserved':True,'run':'41048856763','dispatched_utc':'2026-10-30T11:32:56.528380+00:00','initial_workflow_status':'in_progress','no_later_workflow_query':True,'no_measurement_or_speed_judgment':True}
write(T/'ROOT-checkpoint-identities.json',ident)
d['ROOT_checkpoint']={'identity_file':D+'/ROOT-checkpoint-identities.json','separate_files':len(rootfiles),'input_bindings':len(bindings),'no_author_seal_rewrite':True,'scope':'Sealed independent ROOT preflight and recorded initial dispatch only; no workflow polling or result inference.'}
d['scope']+=' Separate dated ROOT preflight, PR-body correction, initial dispatch and all 3902 preflight input identities are also preserved.'
write(T/'copy-omission-manifest.json',d)
write(O/'support/ROOT-capture-summary.json',{'root_files':len(rootfiles),'preflight_bound_inputs':len(bindings),'resolved_historical_source_omissions':len(resolved),'remaining_omissions':d['omissions'],'total_entries':len(rows),'actions':dict(collections.Counter(x['action'] for x in rows))})
print(json.dumps(json.loads((O/'support/ROOT-capture-summary.json').read_text()),indent=2))
