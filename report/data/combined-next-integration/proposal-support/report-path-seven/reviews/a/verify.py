from pathlib import Path
import hashlib,json,gzip,subprocess,collections
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-path-seven');P=O/'proposed';R=Path('/home/sgusev/worktrees/minlp-campaign-report');C=O.parent;D=O/'reviews/a'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_bytes())
target='80cee75673f24fe9f29f05cd58ec463dee837840d742f0f9a07035c74f95e906'
assert sha(O/'review-inputs.json')==target
for n,h in load(O/'review-inputs.json')['files'].items():assert sha(O/n)==h,('target',n)
snapshot=load(O/'proposed-files.json')
for n,r in snapshot.items():assert sha(P/n)==r['sha256'] and (P/n).stat().st_size==r['bytes'],('snapshot',n)
manifest=load(O/'application-manifest.json');protected=load(C/'preserved-worktree.json')['files']
for r in manifest['files']:
 assert r['destination'] not in protected
 assert sha(Path(r['source']))==r['sha256']
 d=R/r['destination']
 if r['action']=='add':assert not d.exists(),str(d)
 else:assert sha(d)==r['required_input_sha256'],str(d)
for r in manifest['unchanged_uncommitted_canonical_publication_inputs']:assert sha(R/r['destination'])==r['sha256']==sha(P/r['destination'])
for n,h in protected.items():assert sha(R/n)==h
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==manifest['required_report_head']
assert subprocess.check_output(['git','-C',str(R),'status','--porcelain=v1','--untracked-files=all'])==(O/'input-status.txt').read_bytes()
inv=load(P/'report/data/path-seven-evidence/copy-omission-manifest.json');counts=collections.Counter()
for r in inv['files']:
 source=Path(r['source']);assert sha(source)==r['source_sha256'];counts[r['action']]+=1
 if r['action']=='omit':continue
 d=P/r['destination'];assert sha(d)==r['destination_sha256'];b=d.read_bytes()
 if r['action']=='gzip' or r.get('encoding')=='gzip':b=gzip.decompress(b)
 assert b==source.read_bytes(),r['source']
for root in inv['roots']:
 assert {str(p) for p in Path(root).rglob('*') if p.is_file()}=={r['source'] for r in inv['files'] if Path(r['source']).is_relative_to(root)}
for a,b in [('analysis-full','full'),('analysis-raw-leads','raw-leads')]:
 for n in ['analysis.json','summary.tex','affected.tex']:
  src=C/'quadratic-path-cuts/discopt/benchmark-41002436370'/a/n
  assert src.read_bytes()==(O/'calculator-replay'/b/n).read_bytes()==(P/'report/features/generated/path-r1'/a/n).read_bytes()
for n in ['topic-map.json','current-source-chapters.json']:
 q='report/data/campaign-execution/'+n;a=load(R/q);b=load(P/q);key='topics' if n=='topic-map.json' else 'features';assert a[key]==b[key][:-1]
a=load(R/'report/data/campaign-decisions/measured-decisions.json');b=load(P/'report/data/campaign-decisions/measured-decisions.json');assert a==b[:-1]
for p in (R/'report/data/measured-topic-extension/book-r1').rglob('*'):
 if p.is_file():assert p.read_bytes()==(P/p.relative_to(R)).read_bytes()
result={'status':'PASS','target_sha256':target,'snapshot_files':len(snapshot),'application_files':len(manifest['files']),'inventory_entries':len(inv['files']),'inventory_actions':dict(counts),'protected_files':len(protected),'canonical_and_six_calculator_files_exact':True,'bookR1_metadata_prefixes_unchanged':True,'shared_status_unchanged':True}
(D/'integrity.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
