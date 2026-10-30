"""Own metadata/application closeout only; no application or scientific execution."""
from pathlib import Path
import datetime,hashlib,json,re,shutil,subprocess
O=Path(__file__).resolve().parent;P=O/'proposed';D=P/'report/data/three-component-ot02-ot04-jc04-b883'
def sha(d):return hashlib.sha256(d).hexdigest()
def js(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
assert not(O/'seal.json').exists()
# Verify the exact unified diffs independently as text transforms.
guards=json.loads((O/'append-guards.json').read_bytes());patchchecks=[]
for rel,g in guards.items():
 old=(O/'support/preimages'/rel).read_text().splitlines(True);lines=(O/g['patch_path']).read_text().splitlines(True);out=[];cursor=0;i=2
 while i<len(lines):
  match=re.fullmatch(r'@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@\n',lines[i]);assert match;start=int(match[1])-1;out.extend(old[cursor:start]);cursor=start;i+=1
  while i<len(lines)and not lines[i].startswith('@@'):
   row=lines[i];op=row[0];text=row[1:]
   if op in ' -':assert old[cursor]==text;cursor+=1
   if op in ' +':out.append(text)
   assert op in ' +-';i+=1
 out.extend(old[cursor:]);assert ''.join(out).encode()==(P/rel).read_bytes();patchchecks.append({'path':rel,'exact_patch_application':True,'whole_prefix_sha256':g['preimage_sha256'],'postimage_sha256':g['postimage_sha256']})
js(O/'support/patch-verification.json',{'status':'PASS','owners':patchchecks})
shutil.copyfile(O/'verify.py',D/'verify-evidence.py')
# Preserve the proposal verification/readback artifacts alongside installed evidence.
for f in ['patch-verification.json','protected-before.json','context-preimages.json']:
 shutil.copyfile(O/'support'/f,D/'audit'/f)
for c in ['OT02','OT04','JC04']:
 for ext in ['pdf','txt','log']:
  dest=D/f'audit/preview/{c}.{ext}';dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(O/f'preview/{c}.{ext}',dest)
for f in (O/'preview').glob('*.page*.txt'):shutil.copyfile(f,D/'audit/preview'/f.name)
for f in (O/'preview').glob('*.sheet*.png'):shutil.copyfile(f,D/'audit/preview'/f.name)
shutil.copyfile(O/'preview/final-build.json',D/'audit/preview/final-build.json')
# Exact source, append and contextual proposal application set.
files=[]
for p in sorted(P.rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(P).as_posix();d=p.read_bytes();e={'path':rel,'bytes':len(d),'sha256':sha(d)}
 if rel in guards:e.update(action='append_existing_owner_at_eof',**guards[rel])
 else:e.update(action='new_file',preimage='ABSENT')
 files.append(e)
js(O/'application-manifest.json',{'schema':1,'scope':'PRIVATE ONLY; no application performed. Exact new files and two guarded owner EOF appends. Contextual metadata/main proposals are separate and never automatic writes.','published_report':'b88359fc660a6f595e92334c5240b6a87ca0bff8','files':files,'contextual_only':[{'path':p.relative_to(O).as_posix(),'bytes':len(p.read_bytes()),'sha256':sha(p.read_bytes())}for p in sorted((O/'guidance').glob('*'))],'preimage_context_manifest':{'path':'support/context-preimages.json','sha256':sha((O/'support/context-preimages.json').read_bytes())},'allowed_existing_paths':list(guards),'main_metadata_registry_tool_pin_writes':False,'actual_report_integration_reviewed':False})
# Both verifier entry points are read-only. Their saved results precede the outer seal.
for name,script,args in [('preseal-verification',O/'verify.py',['--originals']),('installed-evidence-verification',D/'verify-evidence.py',[])]:
 r=subprocess.run(['python3',str(script),*args],stdout=subprocess.PIPE,stderr=subprocess.PIPE);(O/f'support/{name}.stdout').write_bytes(r.stdout);(O/f'support/{name}.stderr').write_bytes(r.stderr);assert r.returncode==0,(name,r.stderr.decode());result=json.loads(r.stdout);assert result['status']=='PASS';js(O/f'support/{name}.json',result)
# No scientific/input program ran; final TeX logs are checked in addition to page inspection.
for c in ['OT02','OT04','JC04']:
 log=(O/f'preview/{c}.log').read_text();assert not re.search(r'Overfull|undefined|multiply.defined|same identifier|Missing character|LaTeX Warning|Package .* Warning',log,re.I)
for p in O.rglob('*'):
 if p.is_file():assert p.stat().st_size<100_000_000,p
status={'schema':1,'status':'SEALED_PRIVATE_PROPOSAL_ONLY','ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'children':0,'provider_model_settings':'Inherited parent settings; no override or signed runtime attestation claimed.','input_report':'b88359fc660a6f595e92334c5240b6a87ca0bff8','components':['OT02 qualified SCIP source and queued UNMEASURED comparison','OT04 complete reviewed theory/source, code readiness false','JC04 complete centered-cost diagnostic; fixed8cb OFF/no override unchanged'],'full_component_pages_read_and_viewed':26,'component_pages':{'OT02':4,'OT04':11,'JC04':11},'layout':{'overfull':0,'undefined':0,'duplicate_labels':0,'missing_characters':0,'mathematical_symbol_loss':False},'application_files':len(files),'new_files':len(files)-2,'guarded_owner_EOF_appends':2,'protected_unchanged_unstaged':476,'Git_index_refs_heads_status_unchanged':True,'sealed_physical_input_files':19527,'recoverable_unique_objects':16986,'exact_immutable_Git_storage_objects':33,'bundle_parts':20,'bundle_part_max_bytes':33554432,'explicit_unbound_OT02_CMake_bulk_omissions':1844,'all_original_seals_controls_failed_histories_preserved':True,'no_results_intake_or_run_polling':True,'scientific_native_producer_execution_import_build_solve':False,'new_DATA_or_speed_judgment':False,'shared_or_remote_writes':False,'new_code_experiment_merge_permission':False,'next_owner':'ROOT applies contextually; full actual build/readback; TWO NEW whole-actual reviews; actual gate/publication; later results/decisions separately.'}
js(O/'status.json',status)
files=[{'path':p.relative_to(O).as_posix(),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())}for p in sorted(O.rglob('*'))if p.is_file()and p.relative_to(O).as_posix()not in ['seal.json','SEAL.sha256']]
seal={'schema':1,'scope':'Exact private three-component proposal including complete evidence/recovery, controls/history, guarded application and full component readback. No actual integration or publication.','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'status_sha256':sha((O/'status.json').read_bytes()),'application_manifest_sha256':sha((O/'application-manifest.json').read_bytes()),'files':files,'self_exclusions':['seal.json','SEAL.sha256'],'acyclic_contract':'All payload/application/readback/verifier receipts precede this outer inventory. This seal never inventories its own bytes; SEAL.sha256 hashes only seal.json.'}
js(O/'seal.json',seal);(O/'SEAL.sha256').write_text(sha((O/'seal.json').read_bytes())+'  seal.json\n')
print(json.dumps({'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'seal_sha256':sha((O/'seal.json').read_bytes()),'application_files':status['application_files'],'sealed_output_files':len(files),'output_bytes':sum(x['bytes']for x in files)},indent=2))
