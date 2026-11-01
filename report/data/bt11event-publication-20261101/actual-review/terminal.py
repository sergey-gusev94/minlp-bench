from reader import *
def require(v,label):
 if not v:raise RuntimeError(label)
subject_path=Q/'bt11event-actual-review-subject-01.json'
subject_bytes=read(subject_path)
require(hashlib.sha256(subject_bytes).hexdigest()=='ea15f4400ccff98f9842ec2158383096f8c04f0c8fffb68bee1fcdfd9a00dde1','frozen subject JSON changed')
owned_path=Q/'bt11event-owned-with-build.json'
require(hashlib.sha256(read(owned_path)).hexdigest()=='a059fc6175269ef06073ea97b3a3ea5cde3d53a5761188384e6143ffe459c48e','owned map changed')
subject=json.loads(subject_bytes);results=[bound(R/n,x) for n,x in subject['files'].items()]
require(all(x['match'] and x['regular'] for x in results),'subject postimage')
require(read(R/'report/main.pdf')==read(Q/'final-main-build-08/pass-03/main.pdf'),'PDF final build identity')
dump('terminal-subject-files.json',results)
source=j(Q/'final-main-build-08/source-bindings.json');source_results=[bound(R/n,x) for n,x in source.items()]
require(all(x['match'] for x in source_results),'active source change')
dump('terminal-active-source-files.json',source_results)
protected=j('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
pr=[bound(R/n,{'sha256':h}) for n,h in protected['files'].items()]
require(len(pr)==476 and all(x['match'] and x['regular'] for x in pr),'476 protected bytes')
dump('terminal-all476-originals.json',pr)
states={}
for repo,label in [(R,'R'),(H,'H')]:
 for key,args in [('head',['git','rev-parse','HEAD']),('status',['git','status','--porcelain=v1','-z','--untracked-files=all']),('index',['git','diff','--cached','--name-only','-z'])]:
  p=run('terminal-'+label+'-'+key,args,repo);require(p.returncode==0,label+' '+key)
  states[label+'_'+key]={'bytes':len(p.stdout),'sha256':hashlib.sha256(p.stdout).hexdigest(),'exact_initial_equal':p.stdout==(O/('initial-'+label+'-'+key+'.stdout')).read_bytes()}
  require(states[label+'_'+key]['exact_initial_equal'],label+' '+key+' changed')
  if key=='index':require(not p.stdout,label+' nonempty index')
  if label=='H' and key=='status':require(not p.stdout,'H dirty')
  if key=='head':require(p.stdout.decode().strip()==(subject['HEAD'] if label=='R' else '255831890a6a446257916e8f9e2df039976a9456'),label+' HEAD')
checks={}
units=j(O/'all114-prose-table-fidelity-final.json')
checks['all114_source_render']=len(units)==114 and all(x['source_preserved'] and x['render_preserved_after_exact_footer_exclusion'] for x in units)
checks['all114_ordered']=all(x['ordered'] for x in j(O/'all114-ordered-render-locations.json'))
checks['all4_complete_JSON_ordered']=all(x['complete_ordered_JSON_matches_after_only_whitespace_and_display_marker_removal'] for x in j(O/'all4-full-JSON-fidelity-final.json'))
contracts=j(O/'contract-checks.json')
checks['new14unique']=all(len(v)==1 for v in contracts['new14_labels'].values()) and len(contracts['new14_labels'])==14
checks['same7inherited_duplicates']=contracts['duplicates_equal_prior'] and len(contracts['duplicates'])==7
checks['dependencies12mapped']=len(contracts['new_dependencies'])==12 and all(x['in_map'] for x in contracts['new_dependencies'])
checks['packages13present']=all(contracts['required_packages_present'].values())
checks['ranges29']=len(contracts['29_ranges'])==29 and all(x['raw_matches'] for x in contracts['29_ranges'])
checks['objects9']=len(contracts['new_source_objects_custody'])==9 and all(x['sha256_match'] and x['Git_blob_match'] for x in contracts['new_source_objects_custody'])
pdf=j(O/'pdf-summary.json');checks['native17pages']=pdf['pages']==2327 and pdf['new_range']==[1419,1435]
checks['eightsidecartargets']=len(j(O/'all-navigation-actions.json')['new_actions'])==8 and all(x['local_exists'] for x in j(O/'all-navigation-actions.json')['new_actions'])
checks['all88Forms']=all(x['Form_exact'] and x['proof_hash_match'] for x in j(O/'all88-original-Forms.json'))
checks['all88fontsgeometry']=all(x['rotation']==0 and x['UserUnit']==1 and list(map(float,x['form_matrix']))==[1,0,0,1,0,0] and x['form_box']==x['original_box'] and all(y['family_subtype_match'] and y['all_original_character_widths_match'] for y in x['fonts']) for x in j(O/'all88-native-geometry-font-widths-final.json'))
checks['DC07all32reused']=all(x['same_text_except_counters'] and x['same_text_positions_font_sizes_except_counters'] and x['same_boxes'] for x in j(O/'DC07-corrected-complete32-reuse.json')['rows'])
views=j(O/'page-specific-visual-receipts.json');checks['all17actualindividuallyviewed']=set(range(1419,1436))<={x['physical_page'] for x in views if x['viewed_individually']}
checks['qpdf']=j(O/'qpdf-current.receipt.json')['exit']==0
require(all(checks.values()),'affected gate '+str({k:v for k,v in checks.items() if not v}))
dump('terminal-guards.json',{'states':states,'checks':checks,'476_exact_unstaged':True,'R_READ_ONLY':True,'only_output_writes':str(O),'Git_environment':'Every inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0','strict_parent_reviewer_permission_or_retention_vote':False})
receipt={'verdict':'PASS','complete_assigned_actual_scope':True,'required_findings':[],'new_unresolved_objections':[],'historical_objections_unwaived':True,'subject':str(subject_path),'subject_sha256':hashlib.sha256(subject_bytes).hexdigest(),'HEAD':subject['HEAD'],'main_pdf_sha256':'eedee57db1aef874856ebf436476e979ff72ee36479dd81b36539593915a035b','main_pages':2327,'actual_new_chapter':70,'actual_physical_pages':[1419,1435],'actual_printed_pages':[1401,1417],'all17new_pages_individually_viewed':True,'total_individual_views':len(views),'private18_pages_not_substituted':True,'mapped_payloads':124,'mapped_bytes':1548856,'all114original_prose_table_units':True,'both_full_original_JSON_and_all10histories':True,'all14labels':True,'all8sidecars':True,'all88originalForms':True,'current_counts':[85,98,51,2],'new_science_SOURCE_math_DATA_admin_vote':False,'fresh_loader_run':False,'new_whole_build':False,'existing_build_passes':[{'pass':1,'pages':2325},{'pass':2,'pages':2327},{'pass':3,'pages':2327}],'old_review_reuse':['review-bt11-01','review-dc07-01','review-bt11audit-01'],'whole_label_check':'FAIL inherited seven duplicate groups unchanged; checker not rerun','apparent_local_URI_limits':10,'source_native_solver_test_science_benchmark_runtime_install_default_baseline_experiment_dispatch_actions':0,'children_repairs_network_PR_message_watch_cleanup':0,'source_publisher_ROOT_retained_program_execution_import':0,'all476_originals_exact_unstaged':True,'R_HEAD_status_subject_empty_index_unchanged':True,'H_clean_at':'255831890a6a446257916e8f9e2df039976a9456','strict_parent_reviewer_permissions_full_retention_global_clean_zero_parent_deletion_or_savings_claim':False,'receipt_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'terminal_guards':'terminal-guards.json','input_map':'exact-input-map.json','reuse_map':'exact-prior-review-reuse-map.json','review':'review.md','visual_receipts':'page-specific-visual-receipts.json','retained_programs':'DATA ONLY after closure','next_owner':'Parent publisher only; stop sealed'}
dump('receipt.json',receipt)
print('PASS: terminal frozen subject, active source,476 originals,R/H and complete affected report checks.')
