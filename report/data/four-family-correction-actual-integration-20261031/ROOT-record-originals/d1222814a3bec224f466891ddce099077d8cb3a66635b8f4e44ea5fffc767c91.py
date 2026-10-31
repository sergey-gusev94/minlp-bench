"""New stdlib final closure, fresh recovery and guard-plan validation."""
from pathlib import Path
import gzip,hashlib,io,json,os,shutil,stat,tarfile,zipfile
O=Path(__file__).resolve().parent;P=O/'proposed';D=P/'report/data/scip-allocation-correction-41167673425';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
h=lambda b:hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_bytes())
apply=load(O/'ROOT-APPLY.json');ops=apply['operations'];assert len({r['target'] for r in ops})==len(ops)
assert {r['target'] for r in ops}=={str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()}
dest=O/'validation/fresh-complete-proposal';assert not dest.exists();dest.mkdir()
records=[]
for r in ops:
 p=O/r['payload'];b=p.read_bytes();s=p.stat();assert h(b)==r['after_sha256'] and len(b)==r['after_bytes']<=32*1024*1024
 target=R/r['target']
 if r['operation']=='add_absent':assert not target.exists();assert r['absence_marker_sha256']==h(b'ABSENT\0'+r['target'].encode())
 else:
  old=target.read_bytes();assert h(old)==r['before_sha256'] and len(old)==r['before_bytes']
  if r['operation']=='append_exact_prefix':assert b[:len(old)]==old and h(b[len(old):])==r['append_sha256']
  else:assert b.replace(b'\\include{chapters/scip-correction-results-41167673425}\n\n',b'',1)==old
 q=dest/r['target'];q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b);q.chmod(stat.S_IMODE(s.st_mode));os.utime(q,ns=(s.st_mtime_ns,s.st_mtime_ns))
 assert q.read_bytes()==b and q.stat().st_mtime_ns==s.st_mtime_ns and stat.S_IMODE(q.stat().st_mode)==stat.S_IMODE(s.st_mode)
 records.append({'target':r['target'],'sha256':h(b),'bytes':len(b),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns,'fresh_recovery_exact':True})
F=dest/'report/data/scip-allocation-correction-41167673425'
intake=F/'intake';m=load(intake/'output-manifest.json');assert h((intake/'output-manifest.json').read_bytes())=='f4423dfac9285489f815c7c757c47b2e28c6f3d476154b9edf4d0fc93c977470'
for r in m['files']:assert h((intake/r['path']).read_bytes())==r['sha256']
assert len(m['files'])==256 and len([p for p in intake.rglob('*') if p.is_file()])==258
zips=[]
for z in sorted((intake/'inputs/J').rglob('*.zip')):
 with zipfile.ZipFile(z) as f:
  assert f.testzip() is None
  members=[{'name':n.filename,'sha256':h(f.read(n)),'bytes':n.file_size} for n in f.infolist() if not n.is_dir()]
 zips.append({'path':str(z.relative_to(F)),'members':members})
assert len(zips)==2
hist=load(F/'own-history/index.json')
for r in hist['files']:
 z=F/'own-history'/r['gzip'];packed=z.read_bytes();assert h(packed)==r['gzip_sha256'];b=gzip.decompress(packed);assert len(b)==r['bytes'] and h(b)==r['sha256']
source=load(F/'source-archive/index.json');packed=b''
for r in source['parts']:
 b=(F/r['path']).read_bytes();assert h(b)==r['sha256'];packed+=b
data=gzip.decompress(packed);assert len(data)==source['bytes'] and h(data)==source['sha256']
with tarfile.open(fileobj=io.BytesIO(data)) as tf:
 ms=tf.getmembers();assert len(ms)==len(source['members'])==3186
 for member,r in zip(ms,source['members']):
  assert member.name==r['path'] and member.mode==r['mode'] and member.mtime==r['mtime_seconds'] and member.linkname==r['link_target']
  if member.isfile():assert h(tf.extractfile(member).read())==r['sha256']
for r in load(F/'logical-path-resolver.json')['intake_aliases']:assert h((F/r['copy']).read_bytes())==r['sha256']
for name in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
 assert (F/'41167673425'/name).read_bytes()==(intake/'inputs/J/extracted/bench-41167673425'/name).read_bytes()
assert h((intake/'inputs/J/CAPTURE-SEAL.json').read_bytes())=='bf2413c322bbe0edd3905427200bd4e06eafb2ed3e4e6ec6c1a68b955612b4aa'
# Verify current immutable J originals, without altering their times or contents.
J=O.parent/'benchmarks/scip-allocation-correction-41167673425'
for p in (intake/'inputs/J').rglob('*'):
 if p.is_file():assert p.read_bytes()==(J/p.relative_to(intake/'inputs/J')).read_bytes()
readback=load(O/'validation/readback.json');assert readback['pages']==94 and readback['rendered_primary_pair_rows_exact']==1609
log=(O/'component/render-r3-pass2.log').read_text();alog=(O/'component/append-render-pass2.log').read_text()
for s in ['Overfull','undefined','Undefined','Fatal error']:assert s not in log and s not in alog
assert '??' not in (O/'component/append-component.txt').read_text()
out={'status':'PRIVATE_COMPLETE_PROPOSAL_VALIDATED','operations':len(ops),'existing_files_changed_in_plan':2,'actual_shared_writes':0,'fresh_complete_proposal_files':len(records),'intake_members':258,'intake_manifest_members':256,'source_members':3186,'history_entries_verified':len(hist['files']),'raw_zip_count':len(zips),'zip_members':zips,'complete_component_pages':94,'append_component_pages':1,'all_guards_match_current_readonly_targets':True,'max_proposed_bytes':max(r['bytes'] for r in records),'records':records,'no_archived_execution':True,'official_DATA_accepted':False,'actual_report_integration_reviewed':False,'baseline_transition_approved':False,'both_feature_holds':True,'no_new_native_runs':True}
(O/'validation/final-validation.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('Complete fresh recovery/closure/guard validation passed:',len(records),'files.')
