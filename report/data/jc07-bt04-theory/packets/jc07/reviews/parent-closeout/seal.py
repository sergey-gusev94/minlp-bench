"""Administrative closeout only; scientific content must remain unchanged."""
from pathlib import Path
import datetime,hashlib,json
R=Path(__file__).resolve().parents[2]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads((R/p).read_text())
expected='90a3dec85764194cf28c78693661bc72ea9d3783bcf6a07ddad3bc049447822e'
assert sha(R/'content-manifest.json')==expected
core=read('content-manifest.json')
for e in core['files']:
 p=R/e['path'];assert sha(p)==e['sha256'] and p.stat().st_size==e['bytes'],str(p)
a=read('reviews/final-a/receipt.json');b=read('reviews/final-b/receipt.json')
assert a['verdict']==b['verdict']=='PASS'
assert not a['blocking_findings'] and not b['blocking_findings'] and not b['required_corrections']
assert a['manifest_sha256']==b['binding']['sha256']==expected
assert a['file_count']==b['binding']['content_files']==len(core['files'])==274
assert a['all_manifest_file_hashes_verified_before'] and a['all_manifest_file_hashes_verified_after']
assert b['binding']['before_pass'] and b['binding']['after_pass'] and b['binding']['unchanged']
assert a['model']==b['model']=='gpt-6.1-sol'
assert not a['independence']['packet_authorship'] and not a['independence']['other_fresh_reviewer_report_read_at_all']
assert b['independence']['fresh_final_reviewer'] and not b['independence']['development_author'] and not b['independence']['read_other_fresh_reviewer_verdict']
assert a['reviewer_identity']!=b['agent_identity']
for path,h in a['review_artifact_hashes'].items():assert sha(R/path)==h,path
for path,e in b['artifacts'].items():assert sha(R/'reviews/final-b'/path)==e['sha256'],path
for rec in [a,b]:assert sha(R/rec['review_report']['path'])==rec['review_report']['sha256']
s=read('status.json');assert s['ready_for_code'] is False and s['ready_for_implementation'] is False
reviews=[]
for name,identity in [('final-a',a['reviewer_identity']),('final-b',b['agent_identity'])]:
 reviews.append({'identity':identity,'model':'gpt-6.1-sol','scope':'fresh independent ENTIRE final mathematics/report/checker/source/numerical/improvement packet','verdict':'PASS','manifest_sha256':expected,'report':{'path':f'reviews/{name}/review.md','sha256':sha(R/f'reviews/{name}/review.md')},'receipt':{'path':f'reviews/{name}/receipt.json','sha256':sha(R/f'reviews/{name}/receipt.json')}})
seal={'topic':'JC07','title':'One-resource budget-star support','sealed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'scientific_manifest':{'path':'content-manifest.json','sha256':expected,'files':274,'all_file_hashes_verified_at_closeout':True},'inputs_manifest':{'path':'inputs-manifest.json','sha256':sha(R/'inputs-manifest.json')},'fresh_independent_entire_final_reviews':reviews,'required_two_reviews_pass':True,'mathematical_and_report_acceptance':'ACCEPTED within explicit assumptions and limits','native_source_and_cost_gate':'DEFERRED for the capped one-type proposal; preserve valid two-type diagonal lower-only lead','ready_for_code':False,'ready_for_implementation':False,'production_implementation':'NOT STARTED','production_measurements':'NOT STARTED','source_prs':[],'dispatches':[],'shared_report_modified':False,'root_actual_shared_report_integration_build_readback_and_independent_reviews_required':True,'source_pins':{'discopt':'8740242d1688072bd9b444cc106a5b2370ccad86','scip':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','harness_head_recorded_at_closeout':'255831890a6a446257916e8f9e2df039976a9456','report_head_read_only_context':'a0234554e6d7906b4a3f6e89085dc95883e3253a'},'actual_targeted_results':{'corpus_members_authenticate':1609,'selected_default_reader_models':164,'expanded_objectives':155,'objective_checker_refusals':9,'structural_center_row_matches':88,'finite_residual_matches':64,'inherited_exact_arrangement_comparisons':[44,55],'additional_historical_polygon_checks':8,'original_source_domains':24,'original_source_rows':10,'complete_original_objective_terms':48,'native_equivalent_lp_rows':116,'exact_lp_upper':'14439','exact_lp_bracket_width':'70947/175921860444160','complete_objective_partition_bounds':['11760','14115','13875'],'row1_support':'6387','row1_lifted_early_lp_value':'5967','row1_minimum_normalized_leaf_types':2,'one_type_supplied_support_query_violation':False,'standalone_report_pages':5,'standalone_pdf_sha256':sha(R/'standalone.pdf'),'standalone_latex_build_and_readback':'PASS; independent component only'},'preserved_failures':['nine unsupported objective polynomial expressions and row-level failures','unbounded residual interval attempts','first SCIP CLI entered advanced menu and read no model despite exit zero','official Kiwiel PDF fetch timeout; frozen local primary text used','missing full text Li2023 and Edirisinghe2017 remains a priority limit','reviewer B initial exact-ideal-square-bounds assertion failed; corrected to check actual outward nextafter bounds, with original partial output and correction retained'],'earlier_failed_final_reviews':[],'correction_requirement':'No fresh final reviewer required a packet correction; immutable scientific content unchanged. Reviewer-owned checker corrections are recorded in their receipts.','original_attainer_absence_rejects_lower_only_consumer':False,'limits':['Authentic nonzero source is diagonal, with no authenticated nonzero center-leaf interaction in this bounded screen.','One early LP point violation does not prove improved LP optimum, post-default gain, total saved solve work or native speed.','Actual post-OBBT Discopt and post-root SCIP query/owner comparison remains pending.','Linear native export requires actual graph/one-sided auxiliary authority and directed numerical publication; none is qualified here.','Types must be counted after normalization and presolve; t=2 lead is outside the proposed t=1 cap.','The screen does not exhaust larger models, linear-objective constraint directions, implied equalities or presolved representations.','Standalone report build does not satisfy root actual shared-report release.'],'reopening_diagnostic':'Read-only capture actual post-OBBT Discopt and post-root SCIP LP/auxiliary mappings for ex2_1_8 row1; test exact6387 support against current query and simpler row-hull alternatives, then cost a tiny diagonal specialization if consequential. No production release is implied.','additional_administrative_access_error':'One unqualified git rev-parse was run from this non-Git output directory and failed; corrected explicit git -C reads identify the harness/report heads above.'}
(R/'FINAL-SEAL.json').write_text(json.dumps(seal,indent=2)+'\n')
files=[]
for p in sorted(R.rglob('*')):
 if p.is_file() and p.name!='final-artifacts-manifest.json':files.append({'path':str(p.relative_to(R)),'sha256':sha(p),'bytes':p.stat().st_size})
(R/'final-artifacts-manifest.json').write_text(json.dumps({'scope':'Complete final directory after review; manifest excludes itself. Includes immutable scientific manifest, both independent reviews, preserved reviewer failures and administrative seal.','files':files},indent=2)+'\n')
print('SEALED: two fresh independent entire-packet PASS reviews on identical 274-file manifest.')
print('Mathematics/report accepted; capped one-type native source/cost gate deferred; ready_for_code=false.')
print('Complete final artifact count:',len(files))
