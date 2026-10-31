from pathlib import Path
import hashlib,json,re,shutil,datetime

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'bt11-dc02-integration-20261031'
O=B/'bt11-dc02-actual-review-20261031'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(n,x):(O/n).write_text(json.dumps(x,indent=2)+'\n')
def meta(p):return {'bytes':p.stat().st_size,'sha256':sha(p)}

reused=[]
for family,prefix,manifest,field in [
    ('BT11','bt11-laminar-derivative-screening','core-manifest.json','core_manifest_sha256'),
    ('DC02','dc02-ordered-scalar-guard-network','content-manifest.json','content_manifest_sha256')]:
    packet=R/'report/data'/prefix/'packet'
    for reviewer in ['A','B']:
        receipt=packet/'reviews'/reviewer/('binding.json' if family=='BT11' else 'final-review.json')
        prose=packet/'reviews'/reviewer/('final.md' if family=='BT11' else 'final-review.md')
        x=json.loads(receipt.read_text())
        assert x.get('status',x.get('disposition'))=='PASS'
        assert x[field]==sha(packet/manifest)
        if 'review_sha256' in x:assert x['review_sha256']==sha(prose)
        dest=O/'reused'/family/reviewer;dest.mkdir(parents=True,exist_ok=True)
        shutil.copy2(receipt,dest/receipt.name);shutil.copy2(prose,dest/prose.name)
        reused.append({'family':family,'reviewer':reviewer,'receipt_path':str(receipt),'receipt':meta(receipt),'prose_path':str(prose),'prose':meta(prose),'reviewed_manifest_path':str(packet/manifest),'reviewed_manifest':meta(packet/manifest),'authority_reused':True,'new_math_review':False})

preflight=B/'bt11-dc02-root-preflight-20261031/independent'
dest=O/'reused/preflight';dest.mkdir(parents=True,exist_ok=True)
for name in ['review.md','receipt.json','SEAL.json']:shutil.copy2(preflight/name,dest/name)
save('reused-authorities.json',{'mathematical_reviews':reused,'bounded_preflight':{n:meta(preflight/n) for n in ['review.md','receipt.json','SEAL.json']},'unchanged_prior_report_SOURCE_DATA_reviews':'Retain prior scopes; no transferred/new vote.'})

scope=json.loads((O/'ROOT-affected-pages.json').read_text())
coverage=[]
for page in scope['physical_pages_one_based']:
    text=O/'pages'/f'page-{page:04d}.txt';raster=O/'images'/f'page-{page:04d}.png'
    assert text.is_file() and raster.is_file()
    coverage.append({'physical_page_one_based':page,'text':{'path':str(text.relative_to(O)),**meta(text)},'raster':{'path':str(raster.relative_to(O)),**meta(raster)},'complete_text_personally_read':True,'raster_personally_visually_inspected':True})
assert len(coverage)==42
save('coverage.json',{'PDF_sha256':sha(D/'actual-report.pdf'),'PDF_pages':1728,'review_scope':'Complete assigned changed/affected 42-page scope; not 1728-page whole report','all_selected_text_read':True,'all_selected_rasters_personally_inspected':True,'pages':coverage})

primary=json.loads((O/'checks.json').read_text());supplemental=json.loads((O/'supplemental-checks.json').read_text())
assert all(x['pass'] for x in primary+supplemental)
receipt={
 'schema':1,'reviewer':'/root/bt11_dc02_actual_delta_review','status':'PASS','full_scope':True,
 'scope':'Independent complete changed/affected actual-report integration review for BT11 and DC02, current inventory/adoption/context and DC10 metadata boundary.',
 'whole_report_review':False,'new_mathematical_review':False,'new_SOURCE_vote':False,'new_DATA_vote':False,'native_or_speed_approval':False,'code_release':False,
 'blocking_findings':[],'conditions':[],
 'nonblocking_observation':{'id':'CUSTOM_ALIAS_PRECEDING_PAGE','count':4,'ordinary_label_and_TOC_destinations_correct':True,'body_references_using_custom_aliases':0,'root_disposition':'Retain bound source/PDF unchanged; no current navigation impact, no new layout machinery/rebuild or review gate.','detail':'anchor-mappings.json'},
 'frozen_actual_PDF':{'path':str(D/'actual-report.pdf'),'actual_report_path':str(R/'report/main.pdf'),'pages':1728,'sha256':sha(D/'actual-report.pdf'),'actual_report_sha256':sha(R/'report/main.pdf')},
 'bound_inputs':{n:meta(D/n) for n in ['composed-application.json','actual-input-binding.json','entry.json','integration-checks.json','affected-pages.json']},
 'actual_source_inputs':834,'same_prior_source_inputs':820,'declared_changed_prior_inputs':8,'exact_composed_postimages':423,
 'selected_physical_pages':[x['physical_page_one_based'] for x in coverage],'all_42_complete_text_read':True,'all_42_personally_visually_inspected':True,'new_chapter_pages':19,
 'namespaced_label_and_alias_pairs':{'BT11':13,'DC02':10},'ordinary_label_and_TOC_all_correct':True,'group_counter_restoration_and_appendix_checked':True,
 'counts':{'families':45,'complete':32,'remaining':13,'accepted_OFF':7,'qualified':0,'other_reviewed':57,'unreviewed':26,'slots':90,'discopt':[4,0,28,13],'scip':[3,0,29,13],'measured_topics':26,'assessments':47,'ON':13,'OFF':34,'matrix':69,'ledger':80},
 'same_other_43_families_and_seven_admissions':True,'both_solvers_each_family':'DEFERRED','ready_for_code':False,'both_feature_holds_preserved':True,
 'checks':{'primary':len(primary),'supplemental':len(supplemental),'total':len(primary)+len(supplemental),'all_pass':True},
 'preparation_preservation':{'logical_originals':3532,'all_published_byte_size_maps_checked':True,'fresh_full_metadata_reconstruction_repeated':False,'existing_reconstruction_scope_retained':True,'detail':'preparation-binding.json'},
 'protected_originals':{'count':476,'exact':True,'UNSTAGED':True},
 'saved_program_execution_or_import':False,'native_solver_build_execution':False,'mutable_solver_read':False,'external_or_experiment_query':False,'shared_or_Git_mutation':False,'child_agents':0,
 'review_md_sha256':sha(O/'review.md'),'coverage_sha256':sha(O/'coverage.json'),'authorities_sha256':sha(O/'reused-authorities.json'),'anchor_mappings_sha256':sha(O/'anchor-mappings.json'),
 'incidents':'incidents.md','created_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'root_retains':'Publication and every future code, native, DATA, baseline, tag/default, dispatch and merge decision.'
}
assert receipt['frozen_actual_PDF']['sha256']==receipt['frozen_actual_PDF']['actual_report_sha256']=='3bc76515288b2ea022cf3919f86076717d290cd1550cc2f7389009457621e1dd'
save('receipt.json',receipt)
files={str(p.relative_to(O)):meta(p) for p in sorted(O.rglob('*')) if p.is_file() and str(p.relative_to(O)) not in ['output-manifest.json','SEAL.json']}
save('output-manifest.json',{'schema':1,'files':files,'exact_controls_outside_manifest':['output-manifest.json','SEAL.json'],'acyclic':True})
save('SEAL.json',{'schema':1,'status':'SEALED_PASS_COMPLETE_AFFECTED_SCOPE','whole_report_review':False,'manifest_sha256':sha(O/'output-manifest.json'),'receipt_sha256':sha(O/'receipt.json'),'review_sha256':sha(O/'review.md'),'coverage_sha256':sha(O/'coverage.json'),'frozen_actual_PDF_sha256':receipt['frozen_actual_PDF']['sha256'],'actual_input_binding_sha256':sha(D/'actual-input-binding.json'),'files_bound':len(files),'acyclic':True})
print(json.dumps({'status':'SEALED_PASS','receipt_sha256':sha(O/'receipt.json'),'manifest_sha256':sha(O/'output-manifest.json'),'seal_sha256':sha(O/'SEAL.json'),'bound_files':len(files),'reviewed_pages':42}))
