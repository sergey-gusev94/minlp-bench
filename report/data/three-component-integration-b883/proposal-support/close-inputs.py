from pathlib import Path
import hashlib,json,re,subprocess,tarfile,collections
O=Path(__file__).resolve().parent;B=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');S=Path('/home/sgusev/repo/scip-dev');D=O/'proposed/report/data/three-component-ot02-ot04-jc04-b883';C='b88359fc660a6f595e92334c5240b6a87ca0bff8'
def sha(x):return hashlib.sha256(x).hexdigest()
def js(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def git(r,*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(r),*a])
checks=[]
p=B/'native-pilots/scip-ot02-source-r2';head=json.loads((p/'source-manifest.json').read_bytes())['head'];tree={}
for raw in git(S,'ls-tree','-rz','--full-tree',head).split(b'\0'):
 if raw:
  meta,path=raw.split(b'\t',1);mode,typ,oid=meta.split();assert typ==b'blob';tree[path.decode()]=oid.decode()
archive={}
with tarfile.open(p/'source.tar.gz')as t:
 for m in t:
  if m.isfile():d=t.extractfile(m).read()
  elif m.issym():d=m.linkname.encode()
  elif m.isdir():continue
  else:raise AssertionError(m.name)
  assert m.name not in archive;archive[m.name]=hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()
assert archive==tree
man=json.loads((p/'source-manifest.json').read_bytes())['files'];assert all(tree[path]==e['git_blob']for path,e in man.items())
checks.append({'name':'complete source archive vs immutable candidate tree','whole_repository_blobs':len(tree),'source_manifest_subset':len(man),'manifest_paths_by_top':dict(collections.Counter(x.split('/')[0]for x in man))})
old=p/'attempts/reviewed-v1/review-target.json';j=json.loads(old.read_bytes());assert len(j['payload'])==327
for path,h in j['payload'].items():assert sha((old.parent/path).read_bytes())==h
checks.append({'name':'preserved OT02 failed target','members':327,'target_sha256':sha(old.read_bytes())})
p=B/'theory/quadratic-intersection-ray-normalization';
with tarfile.open(p/'reviews/round1-payload.tar.gz')as t:
 files={m.name:t.extractfile(m).read()for m in t if m.isfile()};oldman=json.loads(files['payload-manifest.json']);entries=oldman.get('files',oldman.get('entries'));entries={x['path']:x for x in entries}if isinstance(entries,list)else entries;assert len(entries)==102;assert set(files)==set(entries)|{'payload-manifest.json'}
 for path,e in entries.items():assert sha(files[path])==(e if isinstance(e,str)else e['sha256'])
 checks.append({'name':'complete OT04 first failed payload','payload_members':len(entries),'archive_file_members':len(files),'manifest_sha256':sha(files['payload-manifest.json'])})
p=B/'diagnostics/jc04-centered-cost-strength';binding=json.loads((p/'history/round1-binding.json').read_bytes());oldman=json.loads((p/binding['old_manifest']).read_bytes());assert sha((p/binding['old_manifest']).read_bytes())==binding['manifest_sha256'];assert len(oldman['entries'])==16413
for x in oldman['entries']:
 f=p/binding['changed_payload_paths'].get(x['path'],x['path']);d=f.read_bytes();assert len(d)==x['bytes']and sha(d)==x['sha256']
checks.append({'name':'complete JC04 superseded round1','members':16413,'verdict_history':'Two PASS votes with nonblocking L1; fresh final reviews after layout correction.'})
# Original preflight map remains incomplete; ROOT's exact additive controls close it.
p=B/'native-pilots/scip-ot02-source-r2-root-preflight';m=json.loads((p/'output-manifest.json').read_bytes())['files'];
for path,e in m.items():d=(p/path).read_bytes();assert len(d)==e['bytes']and sha(d)==e['sha256']
checks.append({'name':'original preflight map','mapped':len(m),'physical':len([x for x in p.rglob('*')if x.is_file()]),'additive_ROOT_complete_closure':'dispatch/preflight-complete-closure.json (two exact Git3db receipts), preserved separately'})
# Check known external dependencies as bytes only, without reproducing runtime.
p=B/'native-pilots/scip-ot02-source-r2';j=json.loads((p/'verified-baseline-inputs.json').read_bytes());external=[]
for path,h in {**j['build_inputs'],**j['libraries'],j['compiler']['path']:j['compiler']['sha256']}.items():
 f=Path(path);e={'path':path,'expected_sha256':h,'stored_in_this_proposal':False,'availability':'missing'}
 if f.is_file():d=f.read_bytes();assert sha(d)==h,path;e.update(availability='available_and_hash_verified',bytes=len(d))
 external.append(e)
js(D/'external-baseline-build-inputs.json',{'inputs':external,'limitations':j['limitations'],'source_provenance':'OT02/verified-baseline-inputs.json, build-recipe.json, cmake-build.json; exact original documents remain in physical-files.json','scope':'These immutable baseline objects/libraries are external dependencies, explicitly allowed to remain exact references. No runtime or dependency reproduction; future availability is not guaranteed.'})
# Bind the baseline source subset to exact immutable AB5 paths/blobs as metadata.
baseproc=subprocess.Popen(['git','--no-optional-locks','-C',str(S),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for path,e in j['source'].items():
 baseproc.stdin.write((j['baseline']+':'+path+'\n').encode());baseproc.stdin.flush();header=baseproc.stdout.readline().split();n=int(header[2]);raw=baseproc.stdout.read(n);assert baseproc.stdout.read(1)==b'\n';assert header[0].decode()==e['git_blob'] and sha(raw)==e['sha256']
baseproc.stdin.close();assert baseproc.wait()==0
checks.append({'name':'immutable AB5 source subset','members':len(j['source']),'commit':j['baseline'],'external_build_objects_and_libraries':len(j['build_inputs'])+len(j['libraries']),'compiler_separately_hash_checked':True})
# Current published gate, subject, both historical votes, and current active graph.
base='report/data/jc01-certificate-integration-636ec01/';rel=base+'root-integration.json';gate=git(R,'show',C+':'+rel);assert sha(gate)=='b62956b6388777c21fbe50be16c8793f4e89e348e2165ac65ea148a3aa8ff25f';(O/'support/published-gate.json').write_bytes(gate);g=json.loads(gate)
refs=[]
for v in g['two_fresh_independent_whole_actual_reviews']:
 for key in ['receipt','review']:
  x=v[key];d=git(R,'show',C+':'+x['path']);assert sha(d)==x['sha256'];refs.append({'commit':C,**x})
subject=(R/(base+'publication-inputs.json')).read_bytes();assert sha(subject)=='0f2157126d1ee0c20f1f5b15986962699406b962788965eb6b68dd4e3477ba06';sub=json.loads(subject);labels={}
for rel,h in sub['actual_main_graph'].items():
 d=git(R,'show',C+':'+rel);assert sha(d)==h;assert (R/rel).read_bytes()==d
 for label in re.findall(rb'\\label\{([^}]+)\}',d):labels.setdefault(label.decode(),[]).append(rel)
newlabels={}
for f in (O/'proposed/report').rglob('*.tex'):
 rel=f.relative_to(O/'proposed').as_posix();data=f.read_bytes()
 if rel in json.loads((O/'append-guards.json').read_bytes()):data=data[json.loads((O/'append-guards.json').read_bytes())[rel]['preimage_bytes']:]
 for label in re.findall(rb'\\label\{([^}]+)\}',data):
  s=label.decode();assert s not in labels and s not in newlabels,s;newlabels[s]=rel
js(O/'support/published-authority.json',{'published_commit':C,'gate_path':base+'root-integration.json','gate_sha256':sha(gate),'subject_sha256':sha(subject),'historical_actual_votes':refs,'actual_main_graph_verified':len(sub['actual_main_graph']),'new_labels':newlabels,'new_label_collisions':0,'old_actual_reviews_transferred':False,'no_new_remote_query':True})
p=B/'report-jc01-integration-636ec01/published-verification.json';d=p.read_bytes();assert sha(d)=='4784e58c29399452214b80e97cad27040ad37dcbc3c1e81beaa62fe8f2ab9c85';(O/'support/published-verification.json').write_bytes(d)
# Verify the presentation overlay is reversible and leaves every math byte unchanged.
s=(O/'proposed/report/chapters/evidence/jc04-centered-cost-strength.tex').read_text();transforms=[('),(x',r'),\allowbreak(x')]
for h in ['8cb2898625bb82136e9276f7037ace461912f7fb','e0496f817d15a01e83d337d960c8723e322ea7b865d182c0049d161824eb5ed8']:transforms.append((h,r'\seqsplit{'+h+'}'))
for word in ['global/enforced/checked/nonmodifiable','coefficient/constant/sides/scope/readback','Output/checking/document/reviews','integration/build/readback/reviews/publication']:transforms.append((word,word.replace('/',r'/\allowbreak ')))
t=s
for a,b in transforms:t=t.replace(a,b)
r=t
for a,b in reversed(transforms):r=r.replace(b,a)
assert r==s
math=lambda x:re.findall(r'\\\[.*?\\\]|\$[^$]*\$|\\begin\{align\*\}.*?\\end\{align\*\}',x,re.S)
assert math(s)==math(t)
js(O/'support/layout-semantics.json',{'exact_author_leaf_sha256':sha(s.encode()),'wrapper_only':True,'transformations':[{'original':a,'presentation':b,'matches':s.count(a)}for a,b in transforms],'reverse_recovers_complete_author_bytes':True,'all_math_segments_byte_identical':True,'added_math_operators':0,'deleted_symbols':0,'font':'JC04 leaf only uses small type; other bodies retain main font','verbatim':'Character-line reader rescans with normal catcodes, preserving original verbatim/math input. The first token-list approach failed on verbatim and is retained as history.','preview_external_reference_standins':[]})
js(O/'support/supplemental-input-closure.json',{'status':'PASS','checks':checks,'baseline_external_inputs':len(external),'native_scientific_execution':False,'math_replay':False})
print(json.dumps({'status':'PASS','checks':checks,'external_baseline_inputs':len(external),'new_labels':newlabels},indent=2))
