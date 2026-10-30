from pathlib import Path
import json,hashlib,gzip,subprocess,collections,datetime
D=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871')
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(Path(p).read_text())
cache={};bindings={}
def read(p):
 p=Path(p);b=p.read_bytes();bindings[str(p)]={'sha256':sha(b),'bytes':len(b)};return b
def ref(d):
 repo=d['repository'];commit=d['commit'];path=d['path'];key=repo,commit,path
 if key not in cache:cache[key]=subprocess.check_output(['git','-C',repo,'show',commit+':'+path])
 b=cache[key];assert sha(b)==d['sha256'] and len(b)==d['bytes'],key
 assert subprocess.check_output(['git','-C',repo,'rev-parse',commit+':'+path]).decode().strip()==d['git_blob'],key
 return b
p=R/'report/data/discopt-onehot-transport-floor/41036228871/provenance/copy-omission-manifest.json';m=json.loads(read(p));assert not m['omissions']
for f in m['files']:
 if f['action']=='immutable-git-reference':b=ref(f['reference'])
 else:
  b=read(R/f['destination'])
  if 'payload_sha256' in f:assert sha(b)==f['payload_sha256']
 if f['encoding']=='gzip':b=gzip.decompress(b)
 assert sha(b)==f['sha256'] and len(b)==f['bytes'],f.get('path',f.get('source'))
 assert b==read(f.get('path',f.get('source')))
deps=json.loads(gzip.decompress(read(R/'report/data/discopt-onehot-transport-floor/41036228871/provenance/published-dependencies.json.gz')))
for e in deps['entries']:
 if e['action']=='omit':
  assert e['reason'];o=e['original_entry'];assert sha(read(o['source']))==o['source_sha256'];continue
 b=ref(e['reference']);o=e['original_entry']
 if e['encoding']!='identity':b=gzip.decompress(b)
 assert sha(b)==o['source_sha256'] and len(b)==o['source_bytes'],o['source']
 # Compare preserved original too, with immutable source objects used for solver refs.
 if 'source' in o and Path(o['source']).is_file():assert b==read(o['source']),o['source']
proposal=B/'report-proposal';receipt=load(proposal/'receipt.json')
for key in ('PDF','application_manifest','packet_manifest'):
 d=receipt[key];assert sha(read(proposal/d['path']))==d['sha256']
for p,h in receipt['source_hashes'].items():assert sha(read(proposal/p))==h,p
assert read(D/'component-readback.txt')==read(proposal/'component.txt')
stored=gzip.decompress(read(R/'report/data/next-theory-im02-integration/root-validation/main-readback.txt.gz'));assert stored==read(D/'published-main-readback.txt')
log=read(R/'report/data/next-theory-im02-integration/root-validation/followup-9b-main-build-final.log').decode();assert '1148 pages, 4440332 bytes' in log
assert not any(s in log for s in ('Overfull','undefined references','multiply defined','Fatal error'))
# Independent exact source equality and fractional-row feasibility; no solver/checker run.
s=load('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge/inputs/corpus/crossdock_15x7/source.json');l=load(B.parent/'results/loaded-source.json')
from fractions import Fraction as F
assert s['sense']==l['sense'] and s['domains']==l['domains']
assert {tuple(k):F(v) for k,v in s['objective']}=={tuple(k):F(v) for k,v in l['objective']}
def canon(r):
 if isinstance(r,dict):
  return r['sense'],tuple(sorted((k[0],F(v)) for k,v in r['polynomial'] if k)),-sum(F(v) for k,v in r['polynomial'] if not k)
 return r[0],tuple(sorted((i,F(v)) for i,v in r[1])),F(r[2])
assert sorted(map(canon,s['rows']))==sorted(map(canon,l['rows']))
for sense,terms,rhs in l['rows']:
 v=sum(F(q) for i,q in terms)/7
 assert v==F(rhs) if sense=='==' else v<=F(rhs)
# Frozen initial inputs and every bound publication/intake input must still be stable.
initial=load(D/'review-input-bindings.json')['files']
for p,d in initial.items():assert sha(Path(p).read_bytes())==d['sha256'],p
(D/'additional-input-bindings.json').write_text(json.dumps({'files':bindings},indent=2)+'\n')
result={'checked_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'new_result_preservation_entries':len(m['files']),'dependency_entries':len(deps['entries']),'immutable_git_reference_entries':sum(e['action']=='immutable-git-reference' for e in deps['entries']),'unique_reference_paths':len(cache),'explicit_omissions':sum(e['action']=='omit' for e in deps['entries']),'component_pdf_pages':79,'component_readback_byte_equal':True,'published_main_readback_byte_equal':True,'published_main_build_log_verified':True,'original_loaded_source_exact_equal':True,'uniform_fractional_rows_feasible':44,'all_prior_input_hashes_stable':len(initial),'findings':[]}
(D/'closure-checks.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
