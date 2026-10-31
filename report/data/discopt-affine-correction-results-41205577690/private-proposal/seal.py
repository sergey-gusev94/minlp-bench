"""Fresh final local custody/guards/seal. Never applies postimages to shared files."""
from pathlib import Path
import hashlib,json,subprocess,datetime,tarfile
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');Q=O/'proposal/postimages';B=O.parent
h=lambda b:hashlib.sha256(b).hexdigest()
def meta(p):return {'bytes':p.stat().st_size,'sha256':h(p.read_bytes())}
def dump(p,x):p.write_text(json.dumps(x,indent=2)+'\n')
# Complete copied-input binding; copied originals are checked against source bytes again.
known=json.loads((O/'inputs.json').read_text());cache=json.loads((O/'cache-check.json').read_text())['source_files'];extra=json.loads((O/'supplemental-checks.json').read_text())['extra_inputs'];inputs={}
for p in sorted((O/'inputs').rglob('*')):
 if not p.is_file():continue
 n=str(p.relative_to(O/'inputs'));v=meta(p);origin=known.get(n,cache.get(n,{})).get('original')
 if origin:
  v['origin']=origin
  if not origin.startswith('git:'):assert meta(Path(origin))['sha256']==v['sha256'],origin
 if n in known:assert v['sha256']==known[n]['sha256']
 if n in cache:assert v['sha256']==cache[n]['sha256']
 if n in extra:assert v['sha256']==extra[n]['sha256']
 if n.startswith('workflow-members/'):v['origin']='Exact inert workflow-logs.zip member; see zip-members.json'
 if n.endswith('instancedata.derived.csv'):v['origin']='Derived lossless gzip decompression, checked against frozen checksum and saved binding'
 inputs[n]=v
INPUT=O/'INPUT-MANIFEST.json';dump(INPUT,{'scope':'All local copied/derived input files; frozen Git blobs read locally, no remote query. Exact original links where copied; ZIP and gzip-derived members explicitly identified. Source portable parts are externally referenced with exact hashes, not duplicated.','files':inputs})
protect=json.loads((B/'preserved-worktree.json').read_text());staged=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0')
current={n:h((R/n).read_bytes()) for n in protect['files']};assert current==protect['files'] and not any(n.encode() in staged for n in current)
assert not any(staged)
head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip();assert head=='bb08f46b14ae03dd134935096647ebac8d2bcd99'
assert h((R/'report/main.pdf').read_bytes())=='a7ac2fe7323077dd06c164850845a778ac83c457043f073558e1450191ea9408'
app=json.loads((O/'proposal/application.json').read_text());assert len(app['guards'])==len({g['path'] for g in app['guards']})
for g in app['guards']:
 n=g['path'];assert n not in current
 assert h((Q/n).read_bytes())==g['postimage_sha256']
 assert (Q/n).stat().st_size<=32*1024**2
 if g['operation']=='create_absent':assert not (R/n).exists()
 else:assert h((R/n).read_bytes())==g['preimage_sha256']
assert len(app['guards'])==len([p for p in Q.rglob('*') if p.is_file()])
dump(O/'protected-final.json',{'report_head':head,'all476_exact_UNSTAGED':True,'count':len(current),'files':current,'index_empty':True,'shared_PDF_unchanged':True,'all_application_preimage_absence_guards_passed':True,'application_performed':False})
# Recheck the proposed archive and complete data readback at its exact publication path.
D=Q/'report/data/discopt-affine-correction-results-41205577690';em=json.loads((D/'EVIDENCE-MEMBERS.json').read_text());assert meta(D/'evidence.tar.gz')==em['archive']
seen={}
with tarfile.open(D/'evidence.tar.gz','r:gz') as tar:
 for ti in tar:
  assert ti.isfile() and ti.name.startswith('payload/') and '..' not in Path(ti.name).parts
  n=ti.name[8:];assert n not in seen;b=tar.extractfile(ti).read();seen[n]={'bytes':len(b),'sha256':h(b)}
assert seen==em['all_members']
# All members still equal their current local originals; late terminal controls are outside that selected archive.
assert all(meta(O/n)==v for n,v in seen.items())
payload={str(p.relative_to(Q)):meta(p) for p in sorted(Q.rglob('*')) if p.is_file()};PAY=O/'PAYLOAD-MANIFEST.json';dump(PAY,{'report_head':head,'files':payload,'every_file_at_most_32MiB':True,'postimages_only_no_shared_application':True})
sumry=json.loads((O/'summary-recomputed.json').read_text());metrics=json.loads((O/'metrics.json').read_text());pdf=json.loads((O/'build-readback.json').read_text());assert pdf['personally_inspected_all_80_pages']
ready={'status':'SEALED_PRIVATE_HANDOFF_PRELIMINARY_UNACCEPTED','UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'implementation_subagent_scope_complete':True,'input_manifest':meta(INPUT),'application':meta(O/'proposal/application.json'),'payload_manifest':meta(PAY),'evidence_archive':em['archive'],'evidence_members':len(seen),'build_readback':meta(O/'build-readback.json'),'component_pdf':meta(O/'build/component.pdf'),'complete_case_pairs':1609,'raw_arms':3218,'classes':sumry['classes'],'finished_gains':0,'finished_losses':609,'borderline_losses':metrics['borderline_losses'],'finished_by_both':0,'finished_by_both_ratio':None,'raw_material_slowdowns':36,'full_cap_sgm':sumry['sgm'],'full_cap_ratio':metrics['sgm_ratio'],'quality_all_pairs':metrics['quality_all_pairs'],'quality_neither_finished':metrics['quality_neither_finished'],'quality_both_limit':metrics['quality_both_limit'],'candidate_returned_error_cause_unknown':1550,'artifact_confirmed_unsupported_refusal_count':0,'actual_unsupported_refusal_count':'unknown','new_scientific_native_archived_execution':0,'new_official_DATA_reviews':0,'new_SOURCE_vote':False,'ROOT_numerical_acceptance':False,'actual_report_integration':False,'actual_affected_parts_report_review':False,'publication':False,'both_feature_holds_remain':True,'SCIP_exact_transition_authorization_absent':True,'baseline_default_tag_merge_epoch_pin_advice_ledger_registry_or_algorithm_change':False,'all476_protected_exact_UNSTAGED':True,'remote_queries_children_monitoring_shared_writes':False,'ROOT_next':'Two fresh official NEW-run DATA reviews, judgment, guarded actual integration, one affected-parts actual report review and publication. Reuse prior unchanged mathematical/SOURCE authority; no repeated whole-report reviews.'}
dump(O/'readiness.json',ready)
apply=f'''# ROOT-APPLY — sealed private results proposal

Status: **PRELIMINARY_UNACCEPTED**. Stop at this handoff. No acceptance or approval vote is supplied.

The completed intake covers all 1,609 pairs / 3,218 arms. BASE classes are 608 solved, 1 unverified and 1,000 limit; candidate has 59 limit and 1,550 errors, no finishes. There are 609 lost finishes (six borderline), zero gains and zero both-finished cases. All 36 material slowdowns change solved to error. Both arms have zero harness wrong flags. Candidate error causes remain unknown on all 1,550; none is artifact-confirmed as an unsupported refusal. Actual refusal counts are unknown.

Finite incumbents are 1,166/59 and finite bounds 1,340/0. Across all pairs, incumbents are better/worse/same/missing-both on 0/1,146/20/443; bounds 0/1,340/0/269. The four both-limit cases have incumbent 0/3/1/0 and bound 0/4/0/0. The 1,000 neither-finished cases and all 1,609 adverse cases remain complete. Full-cap SGM is 21.9984174158355/60 seconds, ratio 2.7274689295062275. Both-finished timing is undefined. No numerical recommendation is accepted. Lower raw runtime with lost capability is not faster successful solving.

Guarded application is proposal/application.json, SHA256 `{meta(O/'proposal/application.json')['sha256']}`. It targets exact report HEAD `{head}` with {len(app['guards'])} postimages: four exact replacements and 20 create-absent files. The whitelist is complete and each postimage has a SHA256. Validate every guard before any actual copy; stop on any mismatch rather than rebasing or silently changing a guard. All existing replacement preimages are in proposal/preimages/. New data lives only under report/data/discopt-affine-correction-results-41205577690/; the new chapter and complete table input are separately guarded. report/main.pdf is not a postimage: ROOT owns the actual report rebuild and affected-parts review.

INPUT-MANIFEST.json SHA256 `{meta(INPUT)['sha256']}` binds all {len(inputs)} copied/derived input files. PAYLOAD-MANIFEST.json SHA256 `{meta(PAY)['sha256']}` binds all {len(payload)} proposed publication files. readiness.json SHA256 `{meta(O/'readiness.json')['sha256']}` keeps official DATA reviews=0, ROOT acceptance=false, actual integration=false, affected-report review=false and publication=false. The component PDF SHA256 is `{meta(O/'build/component.pdf')['sha256']}`; all 80 component pages were personally inspected. Final typesetting has no overfull/underfull or unresolved-reference warnings.

The selected portable archive has {em['archive']['bytes']:,} bytes, SHA256 `{em['archive']['sha256']}`, and {len(seen)} exact read-back members. Every proposed publication file is within 32 MiB; no new part alias is needed. Original ZIPs/workflow/API/request/source-acceptance records, new calculators/full tables, own failures/substantive history and PDF inspection evidence are included. The existing five source-evidence parts are referenced by exact hashes, not duplicated. The heavy 14.26 GB source archive and historical runtime environments remain local/indexed, not physically recertified. Missing worker point/proof/route/refusal telemetry and missing physical server build/package/cache/NL attestations remain explicit limits.

The seal graph is acyclic: SEAL.json authenticates MANIFEST.json and readiness.json; MANIFEST.json binds every local file except itself and SEAL.json; readiness binds INPUT-MANIFEST, application, PAYLOAD-MANIFEST, the portable archive and PDF readback. PAYLOAD-MANIFEST binds publication postimages, including the archive and member index. The portable member index binds only its selected pre-terminal files. Existing input seals remain unchanged. Validate both byte lengths and SHA256; read archives as data only. The terminal seal's exact SHA256 is reported in the handoff message and can also be computed locally.

ROOT retains two fresh independent official NEW-run DATA reviews and judgment, actual application, one affected-parts actual report review and publication. Prior unchanged SOURCE/mathematics reviews stay reused; do not request repeated whole-report reviews. No shared report/Git/solver writes, source changes, new experiment, remote query, monitoring, duplicate dispatch or votes occurred here. All 476 protected files remain exact and UNSTAGED, the index is empty and the shared report PDF is unchanged. Both feature holds, absent SCIP exact-transition authorization and all 45/90/7/83 and 26/47/13/34/69/80 inventories remain.
'''
(O/'ROOT-APPLY.md').write_text(apply)
terminal={'MANIFEST.json','SEAL.json'}
allfiles={str(p.relative_to(O)):meta(p) for p in sorted(O.rglob('*')) if p.is_file() and str(p.relative_to(O)) not in terminal}
MAN=O/'MANIFEST.json';dump(MAN,{'schema':1,'scope':'Complete local private implementation handoff; selected publication scope separately bound. No external heavy archive or historical executable environment is claimed as copied.','excluded_acyclic_controls':sorted(terminal),'files':allfiles})
SEAL=O/'SEAL.json';dump(SEAL,{'schema':1,'UTC':ready['UTC'],'manifest_sha256':meta(MAN)['sha256'],'readiness_sha256':meta(O/'readiness.json')['sha256'],'application_sha256':meta(O/'proposal/application.json')['sha256'],'payload_manifest_sha256':meta(PAY)['sha256'],'input_manifest_sha256':meta(INPUT)['sha256'],'acyclic':True,'status':'PRELIMINARY_UNACCEPTED_SEALED_HANDOFF','actual_report_integration':False,'actual_report_review':False,'official_DATA_votes':0,'ROOT_acceptance':False})
assert all(meta(O/n)==v for n,v in allfiles.items())
print(json.dumps({'status':ready['status'],'files_sealed':len(allfiles),'postimages':len(payload),'seal_sha256':meta(SEAL)['sha256'],'manifest_sha256':meta(MAN)['sha256'],'readiness_sha256':meta(O/'readiness.json')['sha256'],'application_sha256':meta(O/'proposal/application.json')['sha256'],'protected':len(current),'shared_writes':False},indent=2))
