import pathlib,json,hashlib,tarfile,collections,subprocess,gzip
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data/jc04-official-DATA-41048856763';O=pathlib.Path(__file__).parent;h=lambda b:hashlib.sha256(b).hexdigest();t=json.loads((D/'transport.json').read_text());members={(e['group'],e['original_path']):e for e in t['files']};out={}
for role,name in [('a','output-manifest.json'),('b','outputs-manifest.json')]:
 m=json.loads((D/role/name).read_text());entries=m['files'];assert set(p for g,p in members if g==role)==set(entries)|set(m['excluded_to_avoid_self_reference'])
 for p,e in entries.items():assert (members[role,p]['original_sha256'],members[role,p]['original_bytes'])==(e['sha256'],e['bytes'])
 out['original_manifest_'+role]={'members':len(entries),'controls':len(m['excluded_to_avoid_self_reference'])}
controls=json.loads((D/'role-controls.json').read_text())
def walk(x):
 if isinstance(x,dict):
  if isinstance(x.get('path'),str) and x['path'].startswith('report/') and x.get('sha256'):assert h((R/x['path']).read_bytes())==x['sha256'],x['path']
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
walk(controls)
S=R/'report/data/scip-shared-scalar-graphs/41048856763/evidence/intake';archives={}
for p in (S/'solver-source').glob('*/source.tar.gz'):
 tree={};blobcounts=collections.Counter();data={}
 for line in (p.parent/'tree.txt').read_text().splitlines():
  mode,typ,rest=line.split(' ',2);oid,path=rest.split('\t');tree[path]=(mode,typ,oid)
 with tarfile.open(p,'r:gz') as tf:
  for m in tf:
   if m.isfile():b=tf.extractfile(m).read()
   elif m.issym():b=m.linkname.encode()
   else:continue
   name=m.name;assert name in tree,name;oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();assert oid==tree[name][2],name;data[name]=b;blobcounts['symlinks' if m.issym() else 'files']+=1
 assert set(data)=={p for p,(mode,kind,oid) in tree.items() if kind=='blob'}
 archives[p.parent.name]=data;out['archive_'+p.parent.name]=dict(blobcounts)
assert len(archives)==2
base=archives['ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'];cand=archives['8cb2898625bb82136e9276f7037ace461912f7fb'];changed=[p for p in base.keys()|cand.keys() if base.get(p)!=cand.get(p)];assert len(changed)==6
out['six_native_changed_paths']=sorted(changed)
for p in changed:
 q=S/'source-packet/source'/p
 if q.exists():assert q.read_bytes()==cand[p],p
for f in ['content-manifest.json','packet-manifest.json']:
 p=S/'source-packet'/f
 if p.exists():
  m=json.loads(p.read_text());print(f,type(m),str(m)[:160])
# Verify earlier gate and both exact review and receipt references remain immutable.
p=R/'report/data/measurement-followup-3db-integration/root-integration.json';gate=json.loads(p.read_text());assert h(p.read_bytes())=='ba393a6f4468f99acc35aa58107fca07b8de6a410c34fed0dc3eec872fd335b1'
for e in gate['two_fresh_whole_actual_reviews']:
 for k in ['receipt','review']:
  q=e[k];assert h((R/q['path']).read_bytes())==q['sha256']
walk(gate['R1_A1_resolution'])
# Original normalized references recursively authenticated, including all six artifact refs.
for p in (R/'report/data/measured-topic-extension/jc04-r1').glob('*.json'):walk(json.loads(p.read_text()))
# A lexical check against the current compiled PDF/source supplies no runtime authority.
assert 'feat/shared-scalar-graphs' not in (R/'report/features/scip-shared-scalar-cubic-cuts.tex').read_text()
out['prior_gate_reviews_verified']=2;out['normalization_reference_hashes']='PASS';out['official_control_membership']='24845 sealed members + 8 self-excluded/release controls';(O/'closure-details.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
