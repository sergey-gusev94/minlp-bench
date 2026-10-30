import pathlib,json,subprocess,hashlib,csv,io,gzip,re,datetime
O=pathlib.Path(__file__).resolve().parent; W=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report'); B=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871'); S=pathlib.Path('/home/sgusev/repo/discopt-dev')
C='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'; counts={}; verified=[]; failures=[]
def sha(b):return hashlib.sha256(b).hexdigest()
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def check(p,h,size=None):
 p=pathlib.Path(p); b=p.read_bytes();assert sha(b)==h,(str(p),h,sha(b)); assert size is None or len(b)==size,(str(p),size,len(b));verified.append({'path':str(p),'sha256':h,'bytes':len(b)});return b
def manifest(path,root):
 d=json.loads(path.read_text()); fs=d['files']; fs=[dict(path=k,sha256=v) for k,v in fs.items()] if isinstance(fs,dict) else fs
 for item in fs:check(root/item['path'],item['sha256'],item.get('bytes'))
 counts[str(path)]=len(fs)
def descriptors(d,root):
 if isinstance(d,dict):
  if 'path' in d and 'sha256' in d:check(root/d['path'],d['sha256'],d.get('bytes'))
  for v in d.values():descriptors(v,root)
 elif isinstance(d,list):
  for v in d:descriptors(v,root)
release=json.loads((O/'frozen/root-release.json').read_text())
for k in ['actual_report_gate','actual_report_inputs','actual_report_PDF','published_verification']:
 d=release[k];check(d['path'],d['sha256'])
pub=json.loads((W/'report/data/next-theory-im02-integration/publication-inputs.json').read_text());gate=json.loads((W/'report/data/next-theory-im02-integration/root-integration.json').read_text())
assert gate['status']=='PASS' and not gate['IM02']['official_DATA_accepted']
for r in gate['two_fresh_whole_actual_reviews']:
 assert r['verdict']=='PASS' and r['full_scope'] and not r['unresolved_findings']
 for k in ('receipt','review'): check(W/r[k]['path'],r[k]['sha256'])
# Each published payload must match both working bytes and the exact released Git tree.
tree={}
for line in git(W,'ls-tree','-r',C).decode().splitlines():
 meta,p=line.split('\t');tree[p]=meta.split()[2]
proc=subprocess.Popen(['git','-C',str(W),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def blob(oid):
 proc.stdin.write((oid+'\n').encode());proc.stdin.flush();hdr=proc.stdout.readline().split();assert hdr[1]==b'blob',hdr;b=proc.stdout.read(int(hdr[2]));assert proc.stdout.read(1)==b'\n';return b
payloads={**pub['publication_files'],**pub['actual_main_graph'],**pub['canonical_prior_artifacts'],**pub['canonical_new_unaccepted_IM02_artifacts']}
for p,h in payloads.items():
 if isinstance(h,dict): h=h['sha256']
 b=check(W/p,h);assert blob(tree[p])==b,(p,'published Git mismatch')
for p in ['report/data/next-theory-im02-integration/root-integration.json','report/data/next-theory-im02-integration/publication-inputs.json']+[r[k]['path'] for r in gate['two_fresh_whole_actual_reviews'] for k in ['receipt','review']]:assert blob(tree[p])==(W/p).read_bytes()
proc.stdin.close();proc.stdout.close();proc.wait();counts['published_distinct_payload_paths']=len(payloads);counts['published_files']=len(pub['publication_files']);counts['main_graph']=len(pub['actual_main_graph'])
for p,h in release['IM02_DATA']['canonical_originals'].items():check(W/p,h)
check(W/release['IM02_DATA']['source_report_leaf']['path'],release['IM02_DATA']['source_report_leaf']['sha256'])
prot=pathlib.Path(pub['protected_files']['inventory']);d=json.loads(check(prot,pub['protected_files']['sha256']))
for p,h in d['files'].items():check(pathlib.Path(d['root'])/p,h)
staged=git(W,'diff','--cached','--name-only').decode().splitlines();assert not set(staged)&d['files'].keys();counts['protected_files_unchanged_unstaged']=len(d['files'])
manifest(B/'preparation/preparation-manifest.json',B)
manifest(B/'intake/source-packet/manifest.json',B.parent)
manifest(B/'report-proposal/packet-manifest.json',B/'report-proposal')
for f in ['intake/input-bindings.json','analysis/source-qualification-binding.json']:
 descriptors(json.loads((B/f).read_text()),B)
q=json.loads((B/'analysis/source-qualification-binding.json').read_text())
for p in q['changed_files']:
 rel=str(pathlib.Path(p['path']).relative_to(B/'intake/solver-source'/p['commit'])); b=git(S,'show',p['commit']+':'+rel);assert b==pathlib.Path(p['path']).read_bytes();assert git(S,'rev-parse',p['commit']+':'+rel).decode().strip()==p['git_blob']
ready=json.loads((B/'intake/source-packet/ready.json').read_text())
for entry in q['unchanged_rust_build_blobs']:
 p,h=entry['path'],entry['base_and_cand_blob']
 for c in [ready['head'],ready['base']]:assert git(S,'rev-parse',c+':'+p).decode().strip()==h
counts['unchanged_solver_Rust_build_blobs']=len(q['unchanged_rust_build_blobs'])
assert git(S,'merge-base','--is-ancestor',ready['base'],ready['head'])==b''
# Actual reuse identity, not the unrelated origin CAND.
origin=B/'intake/origin40616068911'; current=O/'frozen'
streams=[]
for p in [current,origin]: streams.append([s for s in (p/'results.jsonl').read_bytes().splitlines(keepends=True) if json.loads(s)['arm']=='base'])
assert len(streams[0])==1609 and streams[0]==streams[1]; assert [json.loads(s) for s in streams[0]]==[json.loads(s) for s in streams[1]]
joined=sha(b''.join(streams[0]));assert joined=='e7573d9c05b4234063be427533faaf571373a110834f2e935c956a7979ac3f31'
a={r['instance']:r for r in csv.DictReader((current/'instances.csv').open())};b={r['instance']:r for r in csv.DictReader((origin/'instances.csv').open())};assert a.keys()==b.keys()
keys=[k for k in next(iter(a.values())) if k.startswith('base_') or k.startswith('ref_') or k=='instance'];assert all(a[n][k]==b[n][k] for n in a for k in keys)
x=json.loads((current/'run.json').read_text());y=json.loads((origin/'run.json').read_text());assert x['base_reused_from']['measured']==y['finished'] and y['base_reused_from'] is None and y['arms']['base']['build']
for k in ['solver','set','time_limit','memory_mb','workers','cpus','host','results_recipe','bench_commit','shift']:assert x[k]==y[k]
assert x['arms']['base']['sha']==y['arms']['base']['sha'] and x['arms']['base']['opts']==y['arms']['base']['opts']=={}
for p in ['run.json','summary.json','report.md','instances.csv']:assert (origin/p).read_bytes()==(B/'intake/canonical40616068911'/p).read_bytes()
counts['origin_BASE_equal_lines_objects']=1609;counts['origin_BASE_CSV_equal_fields']=11263;counts['origin_reference_equal_fields']=3218
# All standalone build recorder input hashes are audited without invoking TeX or a scientific run.
build=json.loads((B/'report-proposal/build-inputs.json').read_text())
for p,d in build['inputs'].items():check(p,d['sha256'],d.get('bytes'))
counts['component_build_recorder_inputs']=len(build['inputs'])
info=subprocess.check_output(['pdfinfo',str(B/'report-proposal/component.pdf')],text=True);assert re.search(r'Pages:\s+79\b',info)
info2=subprocess.check_output(['pdfinfo',str(W/'report/main.pdf')],text=True);assert re.search(r'Pages:\s+1148\b',info2)
for name,p in [('component',B/'report-proposal/component.pdf'),('published',W/'report/main.pdf')]:
 subprocess.run(['pdftotext','-layout',str(p),str(O/(name+'-readback.txt'))],check=True)
counts['component_pages']=79;counts['published_pages']=1148
result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'published_report_commit':C,'root_gate_sha256':release['actual_report_gate']['sha256'],'publication_manifest_sha256':release['actual_report_inputs']['sha256'],'PDF_sha256':release['actual_report_PDF']['sha256'],'counts':counts,'base_stream_sha256':joined,'checked':verified,'no_native_build_or_solve':True}
(O/'binding-verification.json').write_text(json.dumps(result,indent=2)+'\n'); print(json.dumps({k:v for k,v in result.items() if k!='checked'},indent=2))
