from common import *
# Run only after build/readback and both independent entire-proposal reviews.
target=O/'review-inputs.json';j=load(target);target_hash=sha(target)
for n,expected in j['files'].items():assert sha(O/n)==expected,('review input changed',n)
for n,r in load(O/'proposed-files.json').items():assert sha(P/n)==r['sha256'],('snapshot changed',n)
reviews=[]
for letter in ['a','b']:
 folder=O/'reviews'/letter;r=load(folder/'review.json');receipt=load(folder/'receipt.json')
 assert r['verdict']=='PASS',(letter,r.get('verdict'))
 # Reviewers preserve their own receipt schemas. Both must explicitly bind target.
 assert target_hash in json.dumps(r),(letter,'wrong review target')
 assert target_hash in json.dumps(receipt),(letter,'wrong receipt target')
 reviews.append({'review':{'path':'reviews/'+letter+'/review.json','sha256':sha(folder/'review.json')},'report':{'path':'reviews/'+letter+'/review.md','sha256':sha(folder/'review.md')},'receipt':{'path':'reviews/'+letter+'/receipt.json','sha256':sha(folder/'receipt.json')},'verdict':'PASS','review_inputs_sha256':target_hash})
assert git('rev-parse','HEAD').decode().strip()==HEAD
assert git('status','--porcelain=v1','--untracked-files=all')==(O/'input-status.txt').read_bytes()
for n,v in load(O/'input-files.json').items():assert sha(R/n)==v['sha256'],n
for n,v in load(C/'preserved-worktree.json')['files'].items():assert sha(R/n)==v,n
assert load(O/'source-audit.json')['status']=='PASS'
assert load(O/'build-readback.json')['status']=='PASS'
# Exhaustive final packet index excludes itself and ready.json to avoid cycles.
files={p.relative_to(O).as_posix():{'sha256':sha(p),'bytes':p.stat().st_size} for p in sorted(O.rglob('*')) if p.is_file() and p not in [O/'packet-sha256.json',O/'ready.json'] and '__pycache__' not in p.parts}
dump(O/'packet-sha256.json',{'schema':1,'scope':'All final packet files except this index, ready.json and disposable Python bytecode. ready.json independently binds this index.','files':files})
ready={'schema':1,'ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'proposal_only':True,'required_report_head':HEAD,'accepted_DATA_basis':'Exact existing external ROOT path R1 DATA/OFF judgment, not a new author DATA vote. Exact original reviews and identities preserved.','new_measured_admissions':1,'preserved_book_R1':True,'historical_main':{'topics':20,'implementations':40,'on':13,'off':27},'book_R1_checkpoint':{'topics':21,'implementations':41,'on':13,'off':28},'proposed_main':{'topics':22,'implementations':42,'on':13,'off':29},'proposed_master':{'topics':26,'features':46,'performance_records':63,'ledger_rows':74},'new_unmeasured_theory_packets':7,'all_seven_native_source_cost_gates_remain_closed':True,'source_hash_audit_bindings':6012,'protected_files_unchanged':476,'protected_application_overlap':0,'focused_report_tests':23,'calculator_replay':'all six output files byte-identical to accepted analyses','proposed_PDF':{'path':'proposed/report/main.pdf','sha256':sha(P/'report/main.pdf'),'pages':915,'readback':'text and six representative visual pages; no overfull/undefined/duplicate warnings'},'application_manifest':{'path':'application-manifest.json','sha256':sha(O/'application-manifest.json')},'review_inputs':{'path':'review-inputs.json','sha256':target_hash},'independent_entire_proposal_reviews':reviews,'packet_index':{'path':'packet-sha256.json','sha256':sha(O/'packet-sha256.json')},'remaining_ROOT_actions':['Review exact proposal and normalization/pin','Apply only exact manifest after all preimage/protection checks','Actual integration checker/table/build/text and visual readback','Two fresh independent entire actual-integration reviews','Record separate actual ROOT integration receipt and publish if accepted'],'no_sharedrepo_index_PR_solver_workflow_edits':True,'no_workflow_polling_or_later_outcome_ingestion':True,'no_merges_default_changes_or_releases':True}
dump(O/'ready.json',ready)
print('SEALED: ready_for_root_inspection=true; actual_report_integration_reviewed=false;',len(files),'indexed packet files')
