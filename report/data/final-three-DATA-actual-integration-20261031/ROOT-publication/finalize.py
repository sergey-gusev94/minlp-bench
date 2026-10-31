from pathlib import Path
import json,hashlib,subprocess,shutil,datetime,os,stat,collections
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'final-three-DATA-integration-20261031';T=B/'final-three-DATA-publication-20261031';N=R/'report/data/final-three-DATA-actual-integration-20261031';C=B/'final-three-DATA-ROOT-record-preservation-20261031'
reviews={'families':B/'final-three-DATA-actual-review-20261031'}
def raw(p):return os.readlink(p).encode() if p.is_symlink() else p.read_bytes()
def h(p):return hashlib.sha256(raw(p)).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def git(*a):return subprocess.check_output(['git','-C',str(R),*a])
def copynew(src,dst):
 assert not dst.exists() and not dst.is_symlink(),dst;dst.parent.mkdir(parents=True,exist_ok=True)
 if src.is_symlink():dst.symlink_to(os.readlink(src))
 else:shutil.copy2(src,dst)
def verify_man(base,z):
 items=z['files'].items() if isinstance(z['files'],dict) else ((x['path'],x) for x in z['files'])
 for f,x in items:
  p=base/f
  if x.get('kind',x.get('type'))=='symlink':assert p.is_symlink() and os.readlink(p)==x.get('target',x.get('link_target')),f
  else:assert len(raw(p))==x['bytes'] and h(p)==x['sha256'],f
assert git('rev-parse','HEAD').decode().strip()=='da4bda3c1621c1fbb9724018f53f392b81df1712';assert not git('diff','--cached','--name-only')
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for f,x in prot.items():assert h(R/f)==x,f
bind=json.loads((T/'final-inputs.json').read_text());assert h(C/'MANIFEST.json')==bind['C_manifest_sha256'] and h(C/'SEAL.json')==bind['C_seal_sha256'];ready=json.loads((C/'ready.json').read_text());assert ready['ready_for_root_apply'];assert ready['manifest_sha256']==h(C/'MANIFEST.json');verify_man(C,json.loads((C/'MANIFEST.json').read_text()));ap=json.loads((C/'APPLICATION-MANIFEST.json').read_text());assert ready['application_manifest_sha256']==h(C/'APPLICATION-MANIFEST.json')
# Check every transport target before writing.
for x in ap['operations']:
 p=C/x['source'];dst=R/x['target'];assert not dst.exists() and not dst.is_symlink();assert len(raw(p))==x['bytes'] and h(p)==x['sha256']
for f,t in ap['controls_copied_separately'].items():assert not (R/t).exists() and not (R/t).is_symlink()
for f,x in ap['referenced_existing_immutable_files'].items():assert len(raw(R/f))==x['bytes'] and h(R/f)==x['sha256'],f
for name,A in reviews.items():
 assert h(A/'output-manifest.json')==bind['reviews'][name]['manifest_sha256'];s=json.loads((A/'SEAL.json').read_text());assert (s.get('manifest_sha256') or s.get('output_manifest_sha256'))==h(A/'output-manifest.json');assert s['receipt_sha256']==h(A/'receipt.json');rec=json.loads((A/'receipt.json').read_text());assert rec.get('verdict',rec.get('status'))=='PASS' and rec['full_scope'];verify_man(A,json.loads((A/'output-manifest.json').read_text()))
 assert not (N/'actual-reviews'/name).exists()
for x in ap['operations']:copynew(C/x['source'],R/x['target'])
for f,t in ap['controls_copied_separately'].items():copynew(C/f,R/t)
storage=json.loads((C/'storage-map.json').read_text())
for f,x in storage['files'].items():assert len(raw(R/x['target']))==x['bytes'] and h(R/x['target'])==x['sha256'],f
receipts={}
# Running review output was outside the earlier capture; preserve final complete originals separately.
for name,A in reviews.items():
 dest=N/'actual-reviews'/name;shutil.copytree(A,dest,symlinks=True,copy_function=shutil.copy2);entries=[];groups=collections.defaultdict(list)
 for p in [A,*sorted(A.rglob('*'))]:
  rel=str(p.relative_to(A));s=p.lstat();kind='symlink' if p.is_symlink() else 'directory' if p.is_dir() else 'file';x={'path':rel,'kind':kind,'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
  if kind=='file':x.update(bytes=s.st_size,sha256=h(p),target=str((dest/p.relative_to(A)).relative_to(R)));groups[(s.st_dev,s.st_ino)].append(rel);assert h(R/x['target'])==x['sha256']
  elif kind=='symlink':x['link_target']=os.readlink(p)
  entries.append(x)
 aliases=[v for v in groups.values() if len(v)>1];recovery=T/('review-reconstruction-'+name);assert not recovery.exists();recovery.mkdir()
 for x in entries:
  p=recovery/x['path']
  if x['kind']=='directory':p.mkdir(parents=True,exist_ok=True)
  elif x['kind']=='symlink':p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(x['link_target'])
  else:p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(R/x['target'],p)
 for group in aliases:
  for f in group[1:]:(recovery/f).unlink();os.link(recovery/group[0],recovery/f)
 for x in sorted(entries,key=lambda q:len(Path(q['path']).parts),reverse=True):
  p=recovery/x['path']
  if x['kind']!='symlink':os.chmod(p,x['mode'])
  os.utime(p,ns=(x['mtime_ns'],x['mtime_ns']),follow_symlinks=False)
 for x in entries:
  p=recovery/x['path'];s=p.lstat();assert stat.S_IMODE(s.st_mode)==x['mode'] and s.st_mtime_ns==x['mtime_ns']
  if x['kind']=='file':assert s.st_size==x['bytes'] and h(p)==x['sha256']
  elif x['kind']=='symlink':assert os.readlink(p)==x['link_target']
 for group in aliases:assert len({(recovery/f).stat().st_ino for f in group})==1
 inv={'scope':'Complete final actual affected-review originals'+'; derived reconstruction is not another historical original.','entries':entries,'known_alias_groups':aliases,'fresh_complete_reconstruction':True,'portable_limits':'No UID/GID, atime/ctime, ACL/xattr, original inode, sparse extent or unknown external-alias promise.'};dump(N/('actual-review-inventory-'+name+'.json'),inv)
 receipts[name]={'receipt':'actual-reviews/'+name+'/receipt.json','receipt_sha256':h(A/'receipt.json'),'manifest_sha256':h(A/'output-manifest.json'),'full_affected_scope':True,'verdict':'PASS','original_files':sum(x['kind']=='file' for x in entries),'inventory_sha256':h(N/('actual-review-inventory-'+name+'.json'))}
pub=N/'ROOT-publication';pub.mkdir(exist_ok=True)
for f in ['finalize.py','stage_verify.py','remote_verify.py','verify_targeted_remote.py','PR-body.md','ROOT-disposition.md','final-inputs.json','ROOT-preflight-acceptance.json','ROOT-review-acceptance.json']:copynew(T/f,pub/f)
if (T/'history').exists():shutil.copytree(T/'history',pub/'history')
binding=json.loads((D/'actual-input-binding.json').read_text());assert h(R/'report/main.pdf')==binding['actual_report_pdf_sha256']==bind['PDF_sha256']
for f,x in binding['source_inputs'].items():assert h(R/f)==x['sha256'],f
app=json.loads((D/'composed-application.json').read_text())
for x in app['operations']:assert len(raw(R/x['target']))==x['bytes'] and h(R/x['target'])==x['sha256'],x['target']
work=json.loads((N/'work-remaining.json').read_text());checks=json.loads((D/'integration-checks.json').read_text());pages=json.loads((D/'affected-pages.json').read_text());oldgate=R/'report/data/four-family-correction-actual-integration-20261031/root-integration.json';judgment=json.loads((N/'ROOT-SCIP-DATA-judgment.json').read_text())
gate={
 'schema':1,'ROOT':'/root','recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'status':'ALL45_THEORY_FAMILIES_AND_SCIP_DATA_ACCURACY_ACCEPTED_PENDING_PUBLICATION',
 'actual_report_integration_reviewed':True,'publication_antecedent':'da4bda3c1621c1fbb9724018f53f392b81df1712',
 'prior_gate':{'path':str(oldgate.relative_to(R)),'sha256':h(oldgate)},
 'new_reviewed_families':['JC10','DC05','DC09'],'six_existing_scoped_final_mathematical_reviews_reused':True,
 'all_six_native_ports':'DEFERRED','ready_for_code':False,
 'strict_complete_historical_retention_met_or_waived':False,
 'limits':'Missing family discovery/render streams, JC10 reviewer visual sample, new preparation first-pass PDF/aux loss remain unauthenticated and unwaived. Source, saved streams and final evidence retained.',
 'SCIP_comparison':{'run':41167673425,'base':judgment['base'],'candidate':judgment['candidate'],
  'official_DATA_accepted':True,'ROOT_accuracy_and_performance_assessment':'ROOT-SCIP-DATA-judgment.json',
  'judgment_sha256':h(N/'ROOT-SCIP-DATA-judgment.json'),'both_new_run_review_receipts':{k:v['receipt_sha256'] for k,v in judgment['reviews'].items()},
  'optional_feature_vote':False,'no_speed_cause_or_global_correctness_claim':True,
  'baseline_transition_approved':False,'impact_action_plan_ROOT_review_pending':True},
 'composed_application_sha256':h(D/'composed-application.json'),
 'actual_input_binding_sha256':h(D/'actual-input-binding.json'),'integration_checks_sha256':h(D/'integration-checks.json'),
 'actual_inputs':{'count':len(binding['source_inputs']),'prior':binding['old_inputs'],'unchanged_prior':binding['unchanged_old_inputs'],'intentional_changed_prior':len(binding['changed_old_inputs']),'new':len(binding['new_inputs'])},
 'affected_reviews':receipts,'total_selected_pages':pages['count'],'whole_report_review_repeated':False,
 'actual_PDF':{'pages':checks['PDF_pages'],'bytes':(R/'report/main.pdf').stat().st_size,'sha256':h(R/'report/main.pdf')},
 'current_work_snapshot':{'path':'work-remaining.json','sha256':h(N/'work-remaining.json'),'counts':work['counts']},
 'complete_current_record_preservation':{'manifest_sha256':h(C/'MANIFEST.json'),'ready':'ROOT-record/ready.json','logical_regular_files':len(storage['files']),'actual_review_separately_captured':True},
 'other42_family_records_seven_admissions_measured_advice_history_pins_algorithms_unchanged':True,
 'both_feature_comparison_holds_remain':True,'prior_local_only_heavy_native_retention_limit_unchanged':True,
 'source_epoch_baseline_default_tag_holdingbranch_ledger_dispatch_merge_change':False,
 'all45_final_theory_documented_not_a_claim_of_83_ready_PRs_or_native_speed':True,'protected_exact_UNSTAGED':476}
dump(N/'root-integration.json',gate)
whitelist={x['target'] for x in app['operations']}|{str(p.relative_to(R)) for p in N.rglob('*') if p.is_file() or p.is_symlink()}|{'report/main.pdf'};assert not whitelist.intersection(prot)
for f in whitelist:assert (R/f).is_file() or (R/f).is_symlink();assert len(raw(R/f))<=32*1024*1024,f
changed={q.decode() for q in git('diff','--name-only','-z').split(b'\0') if q};assert changed<=whitelist|set(prot)
for f,x in prot.items():assert h(R/f)==x
(T/'whitelist.nul').write_bytes(b''.join(f.encode()+b'\0' for f in sorted(whitelist)))
files={}
for f in sorted(whitelist):
 p=R/f;b=raw(p);files[f]={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'Git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest(),'kind':'symlink' if p.is_symlink() else 'file'}
dump(T/'publication-files.json',{'files':files,'gate_sha256':h(N/'root-integration.json'),'prior_HEAD':git('rev-parse','HEAD').decode().strip(),'protected_exact_UNSTAGED':476,'actual_reviewed':True})
print(json.dumps({'ready_to_stage':True,'whitelist':len(whitelist),'gate_sha256':h(N/'root-integration.json'),'work_sha256':h(N/'work-remaining.json'),'PDF_sha256':h(R/'report/main.pdf')}))
