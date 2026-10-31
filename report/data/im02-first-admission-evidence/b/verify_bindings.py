from pathlib import Path
import json,hashlib,subprocess,datetime,csv,collections
D=Path(__file__).parent;B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871');R=Path('/home/sgusev/worktrees/minlp-campaign-report');base=Path('/home/sgusev/work/minlp-theory-speed-20261030');commit='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
checks=[];inputs={};errors=[]
def digest(b):return hashlib.sha256(b).hexdigest()
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':digest(b),'bytes':len(b)};return b
def desc(d,root=None):
 p=Path(d['path']);p=p if p.is_absolute() else root/p;b=read(p);assert digest(b)==d['sha256'],str(p)
 if 'bytes' in d:assert len(b)==d['bytes'],str(p)
def cat(spec,repo=R):return subprocess.check_output(['git','-C',str(repo),'show',spec])
release=json.loads(read(base/'next-launch-after-followup/root-release.json'))
for k in ('actual_report_gate','actual_report_inputs','actual_report_PDF','published_verification'):desc(release[k])
m=json.loads(read(R/'report/data/next-theory-im02-integration/publication-inputs.json'));g=json.loads(read(R/'report/data/next-theory-im02-integration/root-integration.json'))
p=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for group in ('publication_files','actual_main_graph','canonical_prior_artifacts','canonical_new_unaccepted_IM02_artifacts'):
 for path,h in m[group].items():
  p.stdin.write((commit+':'+path+'\n').encode());p.stdin.flush();header=p.stdout.readline().decode().split();assert len(header)==3,(path,header);data=p.stdout.read(int(header[2]));assert p.stdout.read(1)==b'\n';assert digest(data)==h,(group,path)
  assert digest(read(R/path))==h,('worktree differs',path)
 checks.append({'check':group,'passed':len(m[group])})
p.stdin.close();p.wait()
for path,expected in [(release['actual_report_gate']['path'],release['actual_report_gate']['sha256']),(release['actual_report_inputs']['path'],release['actual_report_inputs']['sha256']),(release['actual_report_PDF']['path'],release['actual_report_PDF']['sha256'])]:assert digest(cat(commit+':'+str(Path(path).relative_to(R))))==expected
leaf='report/results/discopt-im02-41036228871.tex';assert digest(cat(commit+':'+leaf))==release['IM02_DATA']['source_report_leaf']['sha256']
# Published actual-report approvals are antecedents, not paired DATA votes; bind without reading their opinions.
for rev in g['two_fresh_whole_actual_reviews']:
 for k in ('receipt','review'):desc(rev[k],R);assert digest(cat(commit+':'+rev[k]['path']))==rev[k]['sha256']
protected=json.loads(read(base/'preserved-worktree.json'));assert len(protected['files'])==476
for path,h in protected['files'].items():assert digest(read(Path(protected['root'])/path))==h,path
staged=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only']).decode().splitlines();assert not set(staged)&protected['files'].keys()
checks.append({'check':'476 protected bytes and unstaged','passed':476})
prep=json.loads(read(B/'preparation/preparation-manifest.json'))
for d in prep['files']:desc(d)
checks.append({'check':'preparation payload','passed':len(prep['files'])})
# Bind the entire sealed local pilot payload independently, plus all ready descriptors, preserving prior source reviews.
manifest=json.loads(read(B/'intake/source-packet/manifest.json'))
for d in manifest['files']:desc(d,base/'native-pilots/discopt-im02')
checks.append({'check':'local pilot manifest','passed':len(manifest['files'])})
sq=json.loads(read(B/'analysis/source-qualification-binding.json'))
for d in sq['ready_descriptors']:desc(d)
for pair in sq['snapshots'].values():
 for d in pair.values():desc(d)
for d in sq['changed_files']:
 desc(d);blob=subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','cat-file','blob',d['git_blob']]);assert blob==read(d['path'])
checks.append({'check':'ready descriptors and changed source blobs','passed':len(sq['ready_descriptors'])+len(sq['changed_files'])})
# BASE exact original line order, objects and CSV/reference cells.
origin=B/'intake/origin40616068911';current=D/'frozen'
def lines(p):return [l for l in read(p).splitlines(keepends=True) if json.loads(l)['arm']=='base']
a=lines(current/'results.jsonl');b=lines(origin/'results.jsonl');assert a==b and len(a)==1609
assert [json.loads(l) for l in a]==[json.loads(l) for l in b]
cr={r['instance']:r for r in csv.DictReader((current/'instances.csv').open())};orr={r['instance']:r for r in csv.DictReader((origin/'instances.csv').open())};assert cr.keys()==orr.keys()
for n,row in cr.items():
 for k in row:
  if k.startswith('base_') or k.startswith('ref_'):assert row[k]==orr[n][k],(n,k)
for n in ('run.json','summary.json','instances.csv','report.md'):assert read(origin/n)==read(B/'intake/canonical40616068911'/n)
orig=json.loads(read(origin/'run.json'));cur=json.loads(read(current/'run.json'))
for k in ('solver','set','time_limit','memory_mb','workers','cpus','shift','results_recipe','host','bench_commit'):assert orig[k]==cur[k]
for k in ('sha','opts'):assert orig['arms']['base'][k]==cur['arms']['base'][k]
assert orig['finished']==cur['base_reused_from']['measured'] and orig['base_reused_from'] is None
checks.append({'check':'BASE exact origin line/object/CSV identity','passed':1609,'stream_sha256':digest(b''.join(a))})
# Freeze hashes of every preparation/intake/analysis and report proposal input, excluding unrelated DATA reviews.
for subtree in ('intake','analysis','preparation','report-proposal'):
 for q in (B/subtree).rglob('*'):
  if q.is_file() and '__pycache__' not in q.parts:read(q)
(D/'review-input-bindings.json').write_text(json.dumps({'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'files':inputs},indent=2)+'\n')
(D/'binding-checks.json').write_text(json.dumps({'published_commit':commit,'checks':checks,'errors':errors,'source_rust_entries_for_next_check':sq['unchanged_rust_build_blobs']},indent=2)+'\n')
print(json.dumps({'checks':checks,'input_files':len(inputs),'rust_sample':sq['unchanged_rust_build_blobs'][:1]},indent=2))
