from pathlib import Path
import json,gzip,subprocess,hashlib,tarfile,collections
R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();result={};procs={}
def req(c,m):
 if not c:raise ValueError(m)
def git(repo,spec):
 if repo not in procs:procs[repo]=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
 p=procs[repo];p.stdin.write(spec.encode()+b'\n');p.stdin.flush();line=p.stdout.readline().decode().split();req(len(line)==3 and line[1]=='blob','immutable blob '+spec);n=int(line[2]);data=p.stdout.read(n);req(p.stdout.read(1)==b'\n','git delimiter');return data
for name in ['ot02-dyadic-native-deferral/copy-omission-manifest.json','discopt-absolute-deadlines-followup/copy-omission-manifest.json','im02-first-admission-evidence/copy-omission-manifest.json']:
 d=json.loads((R/'report/data'/name).read_text());records=d.get('files',d.get('entries'))+d.get('complete_source_context',[]);counts=collections.Counter()
 for rec in records:
  action=rec['action'];counts[action]+=1
  if action=='external-identity-omission':continue
  if 'destination' in rec:
   b=(R/rec['destination']).read_bytes();req(H(b)==rec.get('payload_sha256',rec.get('destination_sha256')),'stored '+rec['destination']);b=gzip.decompress(b) if action=='gzip' else b
  else:
   b=git(rec['repository'],rec['commit']+':'+rec['path']);req(H(b)==rec['payload_sha256'],'immutable source')
   if rec.get('encoding','').startswith('gzip'):b=gzip.decompress(b)
  req(H(b)==rec['source_sha256'],'decoded source')
 result[name]={'entries':len(records),'verified_available':len(records)-counts['external-identity-omission'],'external_identity_only':counts['external-identity-omission'],'actions':dict(counts)}
# Direct source manifests independently against immutable solver Git objects.
manifest=json.loads((R/'report/data/im02-compact-threshold-followup/packet/source-manifest.json').read_text());n=0
for rec in manifest:
 if 'commit' in rec and 'git_path' in rec:
  req(H(git(rec['origin'],rec['commit']+':'+rec['git_path']))==rec['sha256'],'compact native Git');n+=1
result['compact_native_Git']=n
d=json.loads((R/'report/data/ot05-calibration/packet/source-identities.json').read_text());rs=d.get('files',d.get('records',d.get('sources')));n=0
for rec in rs:
 if rec.get('kind','').startswith('immutable git'):
  req(H(git(rec['repository'],rec['commit']+':'+rec['path']))==rec['sha256'],'OT05 native Git');n+=1
result['OT05_native_Git']=n
# Complete archived SCIP trees: no mutable checkout file used.
source_root=R/'report/data/scip-shared-scalar-graphs/41048856763/evidence/intake/solver-source'
for commit in ['ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','8cb2898625bb82136e9276f7037ace461912f7fb']:
 count=0
 with tarfile.open(source_root/commit/'source.tar.gz','r:gz') as ar:
  for m in ar:
   if not m.isfile():continue
   data=ar.extractfile(m).read();path=m.name
   if path.startswith('./'):path=path[2:]
   req(data==git('/home/sgusev/repo/scip-dev',commit+':'+path),'SCIP archive '+path);count+=1
 result['SCIP_archive_'+commit]=count
# Compiler-observed report source set, not just the literal include graph.
m=json.loads((R/'report/data/measurement-followup-3db-integration/r2/publication-inputs.json').read_text());seen=set()
for line in (R/'report/main.fls').read_text().splitlines():
 if line.startswith('INPUT '):
  p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p
  p=p.resolve()
  if p.is_relative_to(R/'report') and p.suffix in {'.tex','.txt'}:seen.add(p.relative_to(R).as_posix())
req(seen==set(m['actual_compiler_report_sources']),'actual compiler source closure')
result['compiler_report_sources']=len(seen)
for p in procs.values():p.stdin.close();p.wait()
(O/'source-custody.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
