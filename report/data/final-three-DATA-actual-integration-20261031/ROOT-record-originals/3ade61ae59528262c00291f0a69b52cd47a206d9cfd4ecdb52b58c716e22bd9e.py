from pathlib import Path
import json,hashlib,stat,subprocess,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');O=B/'final-three-root-preflight-20261031/independent';P=B/'report-final-three-jc10-dc05-dc09-proposal-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):assert not p.exists(),p;p.write_text(json.dumps(x,indent=2)+'\n')
a=json.loads((O/'authentication.json').read_text());assert a['status']=='PASS_BOUNDED_FINAL_EVIDENCE_PREFLIGHT'
# Reverify every immutable proposal member after all reads; ROOT's report changes are legitimate and separate.
for f,x in json.loads((P/'output-manifest.json').read_text())['files'].items():assert (P/f).stat().st_size==x['bytes'] and h(P/f)==x['sha256'],f
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
for f,x in prot.items():assert h(R/f)==x and f not in staged,f
wrappers={}
for fam in ['jc10','dc05','dc09']:
 p=R/'report/chapters'/(fam+'-final-evidence.tex');s=p.read_text();assert 'first-pass LaTeX PDF and auxiliary' in s and 'strict complete preparation history is not asserted or waived' in s;wrappers[fam]={'path':str(p.relative_to(R)),'sha256':h(p),'scope':'Narrow source-only closure of prep-loss integration guidance; no actual report vote'}
dump(O/'ROOT-guidance-closure.json',wrappers)
dump(O/'exact-adaptation.json',{'scope':'Private final proposal; ROOT owns actual application and current DATA decisions','application_schema':'1840 add_new_file_only regular mappings plus separately guarded insert_exact_bytes_immediately_before_anchor main edit','main_anchor':json.loads((P/'application-UNAPPLIED.json').read_text())['main_edit'],'bodies':a['body_metadata'],'other42_family_records_seven_admissions_unchanged':True,'possible_counters_only_after_ROOT_adoption':{'complete':45,'remaining':0,'slots':[7,0,83,0],'discopt':[4,0,41,0],'scip':[3,0,42,0]},'counts_not_promised_PRs_or_speed':True,'new_preparation_loss_outside_body_guidance_closed_in_ROOT_source':wrappers,'all_six_native_ports':'DEFERRED','ready_for_code':False,'official_DATA_vote':False,'both_feature_holds':True,'actual_report_integration_reviewed':False,'guard_checkpoint_scope':a['coordinated_ROOT_advance']})
excluded={'output-manifest.json','receipt.json','SEAL.json'};files={}
for p in sorted(O.rglob('*')):
 if p.is_file():
  f=str(p.relative_to(O));assert f not in excluded;s=p.stat();assert s.st_size<=32*1024*1024,p;files[f]={'bytes':s.st_size,'sha256':h(p),'mode':stat.S_IMODE(s.st_mode),'mtime_ns':s.st_mtime_ns}
assert not any(p.is_symlink() for p in O.rglob('*'))
dump(O/'output-manifest.json',{'schema':1,'scope':'Complete surviving private preflight output, including fresh data-only reconstruction copies and all own attempted programs/streams; no missing historical-original assertion','excluded_self_controls':sorted(excluded),'files':files})
receipt={'schema':1,'status':'PASS','verdict':'PASS','full_scope':True,'scope':'Bounded private final JC10/DC05/DC09 proposal preflight only','reviewer':'/root/final_three_private_preflight','recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'required_findings':[],'conditions':[],'integration_guidance_closed_in_ROOT_source':True,'proposal_seal_sha256':h(P/'SEAL.json'),'application_sha256':h(P/'application-UNAPPLIED.json'),'manifest_sha256':h(O/'output-manifest.json'),'review_sha256':h(O/'review.md'),'authentication_sha256':h(O/'authentication.json'),'checks':a['checks'],'outer_payloads':a['outer_members'],'new_file_ops':1840,'custody_entries':2884,'custody_files':2389,'full_fresh_data_only_reconstruction':True,'immutable_commit_tree_roots':7,'selected_git_payloads':48,'six_existing_final_scoped_reviews_reused':True,'body_bytes':[31817,43451,41990],'author_component_page_readback_reused':29,'new_personal_image_views':0,'initial_current_guard_checkpoint_before_ROOT_application':True,'later_ROOT_report_advance_not_a_defect':True,'protected_exact_UNSTAGED':476,'all_six_native_ports':'DEFERRED','ready_for_code':False,'strict_historical_retention_met_or_waived':False,'actual_report_integration_reviewed':False,'new_math_SOURCE_DATA_visual_whole_report_native_speed_or_release_vote':False,'both_feature_holds_remain':True}
dump(O/'receipt.json',receipt);dump(O/'SEAL.json',{'status':'SEALED_PASS_BOUNDED_PRIVATE_PREFLIGHT','manifest_sha256':h(O/'output-manifest.json'),'receipt_sha256':h(O/'receipt.json'),'review_sha256':h(O/'review.md'),'payload_files':len(files),'acyclic_order':['payload','output-manifest.json','receipt.json','SEAL.json'],'actual_report_integration_reviewed':False,'new_approval_vote':False})
# Final acyclic integrity check, no more file outputs after sealing.
for f,x in files.items():assert h(O/f)==x['sha256'] and (O/f).stat().st_size==x['bytes'],f
physical={str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()};assert physical==set(files)|excluded
print(json.dumps({'status':'SEALED_PASS','manifest_sha256':h(O/'output-manifest.json'),'receipt_sha256':h(O/'receipt.json'),'seal_sha256':h(O/'SEAL.json'),'payload_files':len(files),'checks':a['checks']}))
