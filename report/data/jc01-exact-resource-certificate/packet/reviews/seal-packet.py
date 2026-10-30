"""Administrative final sealing; scientific payloads are already frozen."""
from pathlib import Path
import hashlib,json,datetime
D=Path(__file__).resolve().parents[1]
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def record(p):return {'path':str(p.relative_to(D)),'bytes':p.stat().st_size,'sha256':sha(p)}
content=D/'CONTENT.json';expected='7ffcc01ca5a6bf797f2a09124f8fd72c4e722f0509a313dd7d896cf08a87d7ad';assert sha(content)==expected
j=json.loads(content.read_text());assert len(j['files'])==139
for entry in j['files']:
 p=D/entry['path'];assert p.stat().st_size==entry['bytes'] and sha(p)==entry['sha256'],entry['path']
identities=json.loads((D/'input-identities.json').read_text());indirect=D/'inputs/antecedent/SEAL.json';assert sha(indirect)==identities['antecedent_packet']['original_SEAL_sha256']=='3c2a7a7121314f948cf2ea8da02a3f93469a7796977c60f535fbe3a9c71cfc7f'
original=B/'theory/common-scalar-cardinality-anchors';copied=D/'inputs/antecedent';original_files={str(p.relative_to(original)):p for p in original.rglob('*') if p.is_file()};copied_files={str(p.relative_to(copied)):p for p in copied.rglob('*') if p.is_file()};assert set(original_files)==set(copied_files) and len(copied_files)==97
for name in original_files:assert sha(original_files[name])==sha(copied_files[name]),name
reviews=[]
for role in ['a','b']:
 root=D/'reviews'/role;receipt=root/'receipt.json';r=json.loads(receipt.read_text());assert r['verdict']=='PASS' and r['full_scope'] is True
 actual_target=r.get('target_sha256') or r['target']['sha256'];assert actual_target==expected
 assert not r.get('unresolved_validity',[]) and not r.get('unresolved_material_exposition',[]) and not r.get('unresolved_identified_substantial_improvements',[])
 out=root/'output-manifest.json';out_expected=r.get('output_manifest_sha256') or r['output_manifest']['sha256'];assert sha(out)==out_expected
 md_expected=r.get('review_md_sha256') or r['review']['sha256'];assert sha(root/'review.md')==md_expected
 manifest=json.loads(out.read_text())
 for e in manifest['files']:
  p=root/e['path'];assert p.stat().st_size==e['bytes'] and sha(p)==e['sha256'],p
 reviews.append({'identity':r.get('reviewer_identity') or r['reviewer'],'receipt':record(receipt),'review':record(root/'review.md'),'output_manifest':record(out),'verdict':'PASS','full_scope':True,'target_sha256':expected})
results=json.loads((D/'results.json').read_text());assert json.loads((D/'checks.json').read_text())['total_cases']==331
seal={'schema':1,'sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scope':'Complete mathematical source/certificate packet, not native or actual-report approval','family':'JC01','adds_inventory_family':False,'scientific_manifest':record(content),'direct_content_entries':139,'indirect_antecedent_control':{'file':record(indirect),'binding_path':'input-identities.json.antecedent_packet.original_SEAL_sha256','reason':'CONTENT builder excluded files named SEAL.json by basename, including this already-copied ancestor control. It remains exact and independently verified via the included identity binding.'},'closure_contract':'The files list below is the COMPLETE flat physical inventory except this outer SEAL.json, including CONTENT, the indirect antecedent seal, all97copied ancestor files, complete reviews and administrative helper.139 is only the direct scientific-manifest count.','copied_antecedent_files':97,'original_antecedent_unchanged':True,'fresh_independent_whole_final_reviews':reviews,'reviewer_provider_model_settings':'Inherited gpt-6.1-sol without overrides; no provider-signed attestation claimed.','max_live_local_agents':3,'reviewer_children':False,'theory_ready':True,'ready_for_code':False,'report_integration_pending':True,'ready_for_root_report_proposal':True,'native_qualification':{'discopt':'DEFERRED; separately released source-certificate pilot is a supported hypothesis after ROOT actual-report gate','scip':'independent source/consumer/payoff DEFERRED; no forced port','reader_source_objective_primal_gap_cutoff_pool_lifetime_cost':'NOT_QUALIFIED','speed':'UNMEASURED'},'preferred_control':'Untrusted fixed price455 +432exactdualvertexinequalities +fulloriginalfeasiblepointattainment; no source admission/hardcoded optimum.','control_count_scope':'432 counts the dual vertex comparisons; full source acquisition, scale/bit work, all other producer/support-interval passes and original point checks remain paid.','source_results':{'literal_decimal_optimum':results['literal_decimal']['objective'],'conditional_binary64_model_optimum':results['conditional_binary64_coefficients']['objective'],'sweep_integral_both':True,'DP_adds_strength_on_target':False,'advisory_exports_are_not_native_bounds_or_incumbents':True},'preserved_failures':['Calculationr1 undefined input-check loop variable','Genericminimum-resource sweep pricezero failed dual equality, fixed before freezing','Original antecedent failed and final reviews','ReviewerA private output-inspection helper syntax failure'], 'actual_report_gate':'ROOT actual integration/full build/readback/TWO fresh whole-actual reviews/publication, then separate native-code release.','non_authority_generated_bytecode':['__pycache__/diagnostic.cpython-313.pyc'], 'shared_native_or_remote_actions':False,'no_PR_dispatch_merge_default_baseline_tag_change':True,'self_hash_excluded':'SEAL.json only','files':[record(p) for p in sorted(D.rglob('*')) if p.is_file() and p!=D/'SEAL.json']}
p=D/'SEAL.json';assert not p.exists();p.write_text(json.dumps(seal,indent=2)+'\n')
# Verify every emitted physical binding and exact closure after writing the seal.
assert {e['path'] for e in seal['files']}=={str(x.relative_to(D)) for x in D.rglob('*') if x.is_file() and x!=p}
for e in seal['files']:
 x=D/e['path'];assert x.stat().st_size==e['bytes'] and sha(x)==e['sha256']
assert sha(content)==expected
print(json.dumps({'status':'SEALED_TWO_WHOLE_FINAL_PASS','SEAL_sha256':sha(p),'CONTENT_sha256':expected,'direct_content_entries':139,'full_physical_members_except_outer_seal':len(seal['files']),'reviews':len(reviews),'ready_for_code':False,'report_integration_pending':True}))
