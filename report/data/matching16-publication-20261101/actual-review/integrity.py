from readlib import *
import difflib
P=B/'ROOT-next-native-owner-and-completed-data-20261101/matching-certificate-accepted-private-report'
N=B/'ROOT-next-native-owner-and-completed-data-20261101/four-private-normalizations-13-16'
def bound(e):
 b=read(Path(e['path']));assert sha(b)==e['sha256'] and ('bytes' not in e or len(b)==e['bytes']),e['path'];return b
def manifest(p):
 m=js(p); fs=m['files']; counts={};total=0
 for rel,e in fs.items():
  q=p.parent/rel
  if e.get('kind')=='symlink':
   assert q.is_symlink(); target=os.readlink(q); assert target==e.get('target',e.get('link_target')); counts['symlink']=counts.get('symlink',0)+1
  else:
   b=read(q);assert sha(b)==e['sha256'] and len(b)==e['bytes'],str(q);total+=len(b);counts['regular']=counts.get('regular',0)+1
 return {'path':str(p),'sha256':sha(read(p)),'counts':counts,'bytes':total}
print('proposal symlink', {k:v for k,v in js(P/'MANIFEST.json')['files'].items() if v.get('kind')=='symlink'})
# Do not execute any retained producer, administrator or reviewer program.
for f in ['admin.py','publish.py','serial_admissions_v11.py','last_reports_install_v3.py','overview_adapter.py','proposal_integrity.py'] : read(O/f)
for rel in ['CURRENT.json','RECOVERY.md','READINESS.json','FINALIZATION-RECEIPT.json','MODULES-AND-PINS.json']:read(N/rel)
a=js(N/'build-03/16-matching-certificate/APPLICATION.json');assert sha(read(N/'build-03/16-matching-certificate/APPLICATION.json'))=='1f506dddbacf4311f7f290f15e5be34d2207317ef0c396474b544554458945fc'
assert len(a['files'])==5 and len(a['creates'])==56
assert not a['adoption'] and not a['application'] and not a['actual_admission']
c=js(Path(a['canonical_create_map']['path']));bound(a['canonical_create_map'])
prepared=js(O/'matching16-application-01/prepared.json');applied=js(O/'matching16-application-01/applied.json')
assert set(prepared)==set(a['files'])|set(a['creates'])
checks=[]
headtree=run('predecessor-tree',['git','-C',R,'ls-tree','-r','-z','HEAD']);assert headtree.returncode==0
entries={v.split(b'\t',1)[1].decode():v.split(b'\t',1)[0].decode() for v in headtree.stdout.split(b'\0') if v}
for rel,e in dict(a['files'],**a['creates']).items():
 assert all(not p.is_symlink() for p in [R/rel,*(R/rel).parents])
 assert prepared[rel]['before']==e['before'] and prepared[rel]['after']==e['after']
 b=bound(e['after']);assert read(O/'matching16-application-01/postimages'/rel)==b==read(R/rel);assert applied[rel]==sha(b)
 if e['before']:
  before=bound(e['before']); assert read(O/'matching16-application-01/preimages'/rel)==before
  q=run('preimage-'+Path(rel).name,['git','-C',R,'show','HEAD:'+rel]);assert q.returncode==0 and q.stdout==before
 else:
  assert rel not in entries;assert not (O/'matching16-application-01/preimages'/rel).exists()
  assert all(not entries.get(str(p.relative_to(R)),'').startswith('120000') for p in (R/rel).parents if p.is_relative_to(R))
 checks.append({'path':str(R/rel),'before':e['before'],'after':e['after'],'initial_absence_evidence':'guarded create-only journal + parent data-only transaction no-symlink/exists guards + predecessor tree absence' if e['before'] is None else 'exact predecessor git bytes and retained live preimage'})
for rel,e in c['files'].items(): assert bound(e)==read(R/rel)
# Report-only exact nine payloads, followed by two scoped wrapper successors.
prep=js(O/'matching-application-01/prepared.json');ap=js(O/'matching-application-01/applied.json');assert len(prep)==9
for rel,e in prep.items():
 assert e['before'] is None and rel not in entries
 b=bound(e['after']);assert read(O/'matching-application-01/postimages'/rel)==b and ap[rel]==sha(b)
 assert all(not p.is_symlink() for p in [R/rel,*(R/rel).parents])
 if rel.endswith('41284523701.tex'):
  assert read(O/'matching-report-edit-01/preimages'/rel)==b
 else:assert read(R/rel)==b
# Chained current main and wrapper preimages/postimages; no stale whole-file restore.
chains={
 'report/main.tex':['matching-report-edit-01','matching-report-edit-01/status-route','matching16-report-edit-01'],
 'report/chapters/evidence/scip-matching-certificate-b4-accepted-41284523701.tex':['matching-report-edit-01','matching16-report-edit-01'],
 'report/features/generated/decision-impact.tex':['matching16-report-edit-01'],
 'report/features/generated/decision-impact-final.tex':['matching16-report-edit-01']}
for rel,steps in chains.items():
 last=None
 for i,step in enumerate(steps):
  pre=read(O/step/'preimages'/rel);post=read(O/step/'postimages'/rel)
  if last is not None:assert pre==last
  elif rel!='report/chapters/evidence/scip-matching-certificate-b4-accepted-41284523701.tex':
   q=run('report-preimage-'+Path(rel).name,['git','-C',R,'show','HEAD:'+rel]);assert q.stdout==pre and q.returncode==0
  write(step.replace('/','--')+'--'+Path(rel).name+'.diff',''.join(difflib.unified_diff(pre.decode().splitlines(True),post.decode().splitlines(True),fromfile='before/'+rel,tofile='after/'+rel)))
  last=post
 assert read(R/rel)==last
# Actual source logic is unchanged: only the two exact adopted descriptor literals.
rel='report/tools/source_history.py';pre=read(O/'matching16-application-01/preimages'/rel).decode();post=read(R/rel).decode()
diff=''.join(difflib.unified_diff(pre.splitlines(True),post.splitlines(True)));write('source-pins.diff',diff)
changed=[l for l in diff.splitlines() if l[:1] in '+-' and not l.startswith(('+++','---'))];assert len(changed)==4 and all(l[1:].startswith(('HISTORY_SHA256 =','LEGACY_RELEASES_SHA256 =')) for l in changed)
# Stable loader caller, original registries/rules and current source map.
stable=['report/tools/test_legacy_admission.py','report/tools/measured_extension.py','report/tools/check_topic_report.py','report/tools/decision_impact_table.py','report/data/current-source-chapters.json','report/data/tranche.json']
for rel in stable:
 if (R/rel).exists():
  q=run('stable-'+Path(rel).name,['git','-C',R,'show','HEAD:'+rel]);assert q.returncode==0 and q.stdout==read(R/rel)
assert sha(read(R/'report/tools/test_legacy_admission.py'))=='0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'
new=js(D/'loader-projection.json');old=js(O/'commands/diagonal15-real-loader/stdout')
assert new['matrix'][:-1]==old['matrix'] and len(old['matrix'])==84
assert new['ledger'][:-1]==old['ledger'] and len(old['ledger'])==97
assert read(R/'report/decisions.csv').startswith(read(O/'matching16-application-01/preimages/report/decisions.csv'))
for k in ['current_sources','current_decisions']:
 assert {n:v for n,v in new[k].items() if n!='scip-matching-certificate'}=={n:v for n,v in old[k].items() if n!='scip-matching-certificate'}
assert old['baseline_events']==new['baseline_events']==2
assert js(R/'report/data/campaign-decisions/measured-decisions.json')==new['matrix']
protect=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'));assert len(protect['files'])==476
for rel,h in protect['files'].items():assert sha(read(R/rel))==h
q=run('protected-index',['git','-C',R,'diff','--cached','--name-only','-z','--',*protect['files']]);assert q.returncode==0 and not q.stdout
save('application-and-preservation.json',{'checks':checks,'canonical_creates':len(c['files']),'report_creates':9,'prior_matrix_objects':84,'prior_ledger_objects':97,'ledger_byte_prefix':True,'other50_source_and_advice_selections':True,'source_map_count':51,'baseline_events':2,'protected_exact_unstaged':476,'initial_absence_scope':'Historical initial absence verified by journals, static guard code and HEAD tree; current lstat/ancestor guards independently verified. No retrospective claim of personally observing pre-install state.'})
print('application/preservation complete')
