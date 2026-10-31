#!/usr/bin/env python3
"""Seal this proposal only. Never applies it or writes outside the fixed root."""
import datetime,hashlib,json,pathlib,subprocess
OUT=pathlib.Path(__file__).resolve().parents[1]
assert OUT==pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im03-jc06-jc07-proposal')
PREFIX='report/data/im03-jc06-jc07-theory'
SUPPORT=PREFIX+'/proposal-support'
P=OUT/'proposed'
D=P/PREFIX
S=P/SUPPORT
S.mkdir(parents=True,exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
def desc(b):return dict(sha256=sha(b),bytes=len(b))
def js(p,d):
 assert p.resolve().is_relative_to(OUT)
 p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
def get(p):return json.loads(p.read_bytes())
# Recheck all825 originals and all476 protected bytes. This verifier runs no original programs.
v=subprocess.run(['python3','-B',str(OUT/'tools/verify_bundle.py')],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
assert v.returncode==0,v.stderr.decode();verification=json.loads(v.stdout)
assert verification['original_files_verified']==825 and verification['protected_local_files_unchanged']==476
assert get(OUT/'evidence/author-readback.json')['status']=='PASS'
# Publish all original owned proposal evidence, including failed and superseded preview builds.
source_rows=[]
for source in sorted(x for x in OUT.rglob('*') if x.is_file() and not x.is_relative_to(P)):
 rel=str(source.relative_to(OUT))
 if rel in {'application-manifest.json','support-manifest.json','ready_for_root_inspection.json'}:continue
 b=source.read_bytes();target=S/rel;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(b)
 source_rows.append(dict(source=rel,path=SUPPORT+'/'+rel,**desc(b)))
js(S/'source-owned-files.json',dict(schema=1,scope='Every owned proposal source/evidence file outside proposed/, except the three convenience aliases inventoried separately below',files=source_rows,root_aliases_excluded=[dict(path=x,staged_identical_path=SUPPORT+'/'+x,reason='Convenience alias of the staged manifest or readiness receipt; included by the explicit closure order') for x in ['support-manifest.json','application-manifest.json','ready_for_root_inspection.json']]))
admin=[SUPPORT+'/'+x for x in ['support-manifest.json','application-manifest.json','ready_for_root_inspection.json']]
js(S/'support-self-exclusions.json',dict(schema=1,original_packet_omissions=[],original_packet_self_exclusions='Every original manifest, readiness/seal and bytecode file is covered by the separate complete-packet manifests. Original unlisted sets are explicit in original-authentication.json.',closure_order=[dict(layer=1,path=admin[0],excludes=admin,reason='Hash-cycle prevention; all excluded paths are explicit and mandatory to stage.'),dict(layer=2,path=admin[1],excludes=admin[1:],reason='Binds layer1 and all other staged files; cannot hash itself or its binding receipt.'),dict(layer=3,path=admin[2],excludes=[admin[2]],reason='Final readiness binds layers1/2. Its own SHA256 is supplied in the author handoff, not recursively inside itself.')],mandatory_stage_paths=admin,root_convenience_aliases=['support-manifest.json','application-manifest.json','ready_for_root_inspection.json'],ready_for_code=False))
# Layer1: all staged files except the three cycle-prevention records.
files=[]
for f in sorted(x for x in P.rglob('*') if x.is_file()):
 rel=str(f.relative_to(P))
 if rel in admin:continue
 files.append(dict(path=rel,**desc(f.read_bytes())))
support=dict(schema=1,kind='complete staged support inventory',proposed_only=True,files=files,file_count=len(files),self_exclusions=admin,mandatory_stage_paths=admin,original_packet_index=PREFIX+'/complete-packet-index.json',original_packet_files=825,original_packet_omissions=[])
js(S/'support-manifest.json',support)
(OUT/'support-manifest.json').write_bytes((S/'support-manifest.json').read_bytes())
# Layer2: the full actual application set, including layer1, except itself and readiness.
files=[]
for f in sorted(x for x in P.rglob('*') if x.is_file()):
 rel=str(f.relative_to(P))
 if rel in admin[1:]:continue
 files.append(dict(path=rel,**desc(f.read_bytes())))
app=dict(schema=1,proposal='IM03, JC06 and later JC07 diagnostic',applied=False,application='Copy every listed new file to its same repository-relative path, then apply only the two exact ROOT insertions; ROOT owns all metadata/pin/planning edits.',published_preimage_commit='9b332a9fed93a04c11213296581c923cbefb78e5',files=files,file_count=len(files),new_chapters=['report/chapters/concave-resource-projections.tex','report/chapters/low-resource-rank-products.tex'],later_diagnostic='report/chapters/late-jc07-diagonal-acquisition.tex',original_packet_index=PREFIX+'/complete-packet-index.json',support_manifest=dict(path=admin[0],**desc((S/'support-manifest.json').read_bytes())),exact_existing_edits=get(OUT/'insertions.json'),pending_entry_proposals=dict(path=SUPPORT+'/pending-entry-proposals.json',**desc((S/'pending-entry-proposals.json').read_bytes())),self_exclusions=dict(stage_exact_paths=admin[1:],reason='Manifest cannot hash itself or its final binding readiness receipt; explicit paths must still be copied and staged.'),ready_for_code=False)
js(S/'application-manifest.json',app)
(OUT/'application-manifest.json').write_bytes((S/'application-manifest.json').read_bytes())
# Layer3: readiness for ROOT inspection only, with actual integration/reviews pending.
ready=dict(schema=1,status='ready_for_root_inspection',recorded_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),author='/root/im03_jc06_jc07_report_proposal',independent_review_claimed=False,output_root=str(OUT),application_manifest=dict(path=admin[1],**desc((S/'application-manifest.json').read_bytes())),support_manifest=dict(path=admin[0],**desc((S/'support-manifest.json').read_bytes())),new_application_files_including_self_exclusions=len(files)+2,packet_authentication=dict(original_files=825,original_bytes=40893556,payload_final_input_manifests_verified=7,final_whole_packet_review_receipts_verified=6,new_copy_records=266,published_reference_records=559,unique_published_paths=319,original_omissions=0,all_authored_leaves_byte_identical=True),custody=dict(inventory_sha256='3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4',protected_local_files_verified_unchanged=476,role='local custody; not all published refs'),standalone=dict(path=SUPPORT+'/preview/build-r3/standalone.pdf',pages=16,sha256='5ba3db6d9b11527c565209ef3d789f0919af35d12d001b247277250f041e589c',build_passes=3,text_readback='PASS',visual_readback='PASS all16page layouts plus individual dense/final pages',undefined_references=0,overfull_boxes=0,duplicate_labels=0,duplicate_destinations=0,prior_failed_and_superseded_builds_preserved=True),proposed_accounting=dict(main_topics=22,implementations=43,ON=13,OFF=30,existing_inventory_families=45,full_current_packets_after_actual_ROOT_integration=19,remaining_after_actual_ROOT_integration=26,JC07_diagnostic_is_extra_family=False),decisions=dict(IM03='source/cost deferred both solvers',JC06='source/cost deferred both solvers',JC07_diagnostic='ACQUISITION_DEFERRED both solvers; no native solve, redundancy or speed conclusion'),root_actual_report_integration=False,root_actual_full_build_readback=False,two_fresh_whole_actual_report_reviews=False,separate_explicit_implementation_release=False,ready_for_code=False,shared_report_or_source_packets_modified=False,solvers_indexes_remote_measurements_PR_workflow_merge_defaults_baselines_tags_modified=False,original_checkers_or_native_captures_rerun=0,required_next_step='ROOT inspects/applies new files and exact insertions, reconciles its own metadata/pin/planning, builds and reads actual report and obtains two fresh whole-actual reviews. No code release follows from this receipt.',mandatory_stage_self_exclusions=admin[1:])
js(S/'ready_for_root_inspection.json',ready)
(OUT/'ready_for_root_inspection.json').write_bytes((S/'ready_for_root_inspection.json').read_bytes())
# Close the loop on file coverage and all byte identities without rewriting receipts.
actual={str(x.relative_to(P)) for x in P.rglob('*') if x.is_file()}
assert actual=={r['path'] for r in app['files']}|set(admin[1:])
assert actual=={r['path'] for r in support['files']}|set(admin)
for manifest in [app,support]:
 for r in manifest['files']:assert desc((P/r['path']).read_bytes())=={k:r[k] for k in ['sha256','bytes']}
for row in source_rows:assert (OUT/row['source']).read_bytes()==(P/row['path']).read_bytes()
assert sha((S/'application-manifest.json').read_bytes())==ready['application_manifest']['sha256']
assert sha((S/'support-manifest.json').read_bytes())==ready['support_manifest']['sha256']
for name in ['application-manifest.json','support-manifest.json','ready_for_root_inspection.json']:assert (OUT/name).read_bytes()==(S/name).read_bytes()
print(json.dumps(dict(status='PASS',ready_for_root_inspection_sha256=sha((OUT/'ready_for_root_inspection.json').read_bytes()),application_manifest_sha256=sha((OUT/'application-manifest.json').read_bytes()),support_manifest_sha256=sha((OUT/'support-manifest.json').read_bytes()),actual_new_application_files=len(actual),mirrored_owned_source_files=len(source_rows),new_application_bytes=sum(x.stat().st_size for x in P.rglob('*') if x.is_file()),independent_review=False,actual_ROOT_integration=False,ready_for_code=False),indent=2))
