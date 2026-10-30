from pathlib import Path
import hashlib,json,csv,subprocess,datetime,shutil
ROOT=Path(__file__).parent;FINAL=ROOT/'final-194824b5';CHECK=Path('/home/sgusev/repo/discopt-dev')
HEAD='194824b56f31a1a73c34911c09d44d0a73b7a6cd';BASE='8740242d1688072bd9b444cc106a5b2370ccad86'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ref(p):return {'path':str(p),'sha256':sha(p)}
def cmd(*a):return subprocess.check_output(a,cwd=CHECK,text=True).strip()
assert cmd('git','rev-parse','HEAD')==HEAD and not cmd('git','status','--porcelain')
files={p:sha(CHECK/p) for p in cmd('git','diff','--name-only',BASE,HEAD).splitlines()}
assert len(files)==6
reviews=[]
for label in ['release-a','release-b']:
 p=ROOT/'reviews'/label/'receipt.json';r=json.loads(p.read_text())
 assert r.get('head',r.get('exact_head'))==HEAD,r
 assert r['verdict']=='PASS',r
 hashes=r.get('files_sha256',r.get('source_files_sha256',r.get('files')))
 assert hashes==files,(p,hashes)
 dest=FINAL/'reviews'/label;dest.parent.mkdir(exist_ok=True);shutil.copytree(p.parent,dest,dirs_exist_ok=True)
 reviews.append({**ref(dest/'receipt.json'),'reviewer':r.get('reviewer',r.get('identity')),'model':r.get('model'),'verdict':'PASS','head':HEAD,'files_sha256':hashes,'report':ref(dest/'review.md')})
release=Path('/home/sgusev/work/minlp-theory-speed-20261030/jc02-implementation-release.json');r=json.loads(release.read_text());gate=Path(r['root_report_gate']);theory=Path('/home/sgusev/worktrees/minlp-campaign-report/report/topics/theory/quadratic-path-cuts.tex')
assert sha(theory)==r['exact_theory_sha256'];assert sha(gate)==r['root_report_gate_sha256']
build=json.loads((FINAL/'build-receipt.json').read_text());assert build['head']==HEAD and build['changed_files_sha256']==files
assert sha(build['candidate_extension']['path'])==build['candidate_extension']['sha256']
assert '47 passed, 2 deselected' in (FINAL/'tests.log').read_text()
off=json.loads((FINAL/'off-summary.json').read_text());assert len(off)==4 and all(v['identical'] and v['no_feature_import'] and not v['errors'] for v in off.values())
meta={r['name']:r for r in csv.DictReader(open('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv'),delimiter=';')}
activation=[]
for name in ['nvs13','nvs18']:
 p=FINAL/'checks'/f'activation-{name}-0.json';r=json.loads(p.read_text());assert 'error' not in r
 assert r['extension_sha256']==build['candidate_extension']['sha256']
 assert r['env']['DISCOPT_QUADRATIC_PATH_CUTS']=='1'
 assert r['solve_kwargs']==dict(time_limit=600,threads=1,deterministic=True,max_nodes=1)
 assert r['env']['DISCOPT_MILP_CONCURRENT_CROSS']=='0'
 rows=sum(len(c['rows']) for a in r['path'] for c in a['calls']);assert rows==8
 native=r['native'];assert len(native)==1 and native[0]['result']['n_cuts_added']>=8
 assert r['outcome']['algorithm_route'].startswith('native-spatial:')
 assert r['source_point_check']['ok'] and abs(r['source_point_check']['objective']-r['outcome']['objective'])<1e-6
 reference=float(meta[name]['primalbound']);assert r['outcome']['root_bound']<=reference+1e-6
 assert r['wall_budget_check_s']<600
 activation.append({'name':name,**ref(p),'accepted_rows':rows,'ordinary_root_oa_rounds':30,'total_root_cut_rounds':31,'outcome':r['outcome'],'point_check':r['source_point_check'],'reference':reference,'root_bound_below_reference':True,'strict_root_objective_improvement':False,'speed_measurement':False})
for p in (FINAL/'checks').glob('*.json'):
 r=json.loads(p.read_text());assert 'error' not in r and r['wall_budget_check_s']<600
 if p.name.startswith('candidate-off'):assert r['extension_sha256']==build['candidate_extension']['sha256'] and not r['feature_imported']
 if p.name.startswith('baseline'):assert r['extension_sha256']==build['baseline_extension']['sha256']
cohort=json.loads((FINAL/'structural-census.json').read_text());assert cohort['affected_count']==1609 and cohort['raw_source_leads_count']==45
cost=json.loads((FINAL/'cost-audit.json').read_text());assert len(cost)==2 and all(r['replay_identical'] for r in cost)
packet={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'solver':'discopt','feature':'quadratic-path-cuts','base':BASE,'head':HEAD,'branch':'feat/quadratic-path-cuts','pr_base':'main','cand_opts':'DISCOPT_QUADRATIC_PATH_CUTS=1','actual_default':'OFF','files_sha256':files,'source_theory':{'published_report_commit':'35233f68b69e303a26577f5b8527fabdb91b3cc6','theory':ref(theory),'release':ref(release),'gate':ref(gate),'gate_status':'PASS','pdf_scope':'Release snapshot only; later independent report additions do not change the topic component/gate.'},'reviews':reviews,'build':ref(FINAL/'build-receipt.json'),'tests':{'command':'PYTHONPATH=python /home/sgusev/work/minlp-campaign/constrained-counts/discopt/test-venv/bin/python -B -m pytest python/tests/test_path_cuts.py python/tests/test_spatial_native_kernel.py python/tests/test_1236_native_kernel_root_metrics.py python/tests/test_native_kernel_vector_vars.py -q','result':'47 passed, 2 deselected','log':ref(FINAL/'tests.log')},'activation':activation,'off':{'summary':ref(FINAL/'off-summary.json'),'instances':list(off),'repeats_per_build':2,'identical_status_objective_bound_nodes':True,'feature_module_not_imported':True,'deterministic':True,'threads':1,'max_nodes':1,'time_limit':600,'DISCOPT_MILP_CONCURRENT_CROSS':'0','nonbinding_outer_budget':True,'qualification_limitations':'Finite deterministic reproducibility; original fallback/reported node counts and default internal caps retained. No universal timing guarantee.'},'cohort':{'manifest':ref(FINAL/'structural-census.json'),'affected_list':ref(FINAL/'affected.txt'),'affected_count':1609,'raw_source_leads':ref(FINAL/'raw-source-leads.txt'),'raw_source_lead_count':45,'raw_scan_size_refusals':924,'raw_scan_errors':0,'corpus_byte_verification':ref(FINAL/'corpus-verification.json'),'declaration_precedes_candidate_outcomes':True,'conservative_superset':True},'cost':ref(FINAL/'cost-audit.json'),'runtime_caps':{'originals':32,'columns_and_descriptors':1024,'paths':128,'reflections_per_visited_path':16,'retained_export_proposals':32,'temporary_proposals_max':47,'rows':8,'rational_result_bits':4096,'soft_seconds':1,'root_passes_per_tree':1,'extra_root_lp_solves':1},'improvements':{'adopted':['Exact capped uniform-U scalar stage','All16 reflections','Exact physical coalescing and graph-range reserve plus final square recession signs','Early all-binary source refusal requested by independent review'],'deferred':{'generic31_independent_scales':'Up to496 small exact systems per embedding versus already-activating scalar pricing; no measured missed-strength need.','compact_four_or_one_2x2':'Native arbitrary epigraph queries supply neither exact compact PSD/RLT nor exact consecutive-triple laws.','global_PLQ':'Needs exact compact promises and substantial radical/contact stack; absent native premise and no concrete cost justification.','local_normalization':'Requires fresh local source/bounds and restricted row lifetimes; root-only source already activates.','normalized_scalar_critical_roots':'Adds algebraic recovery and coordinate-ranking work without extra sign discovery; current rational ranking sufficient.'}},'source_audit':ref(ROOT/'diagnostics/route-audit/receipt.json'),'commands':{'runner':ref(FINAL/'run_checks.py'),'one_solve':ref(FINAL/'check_one.py'),'cost_replay':ref(FINAL/'cost_audit.py')},'full_solver_implementation_draft':ref(FINAL/'implementation-draft.tex'),'local_only_no_speed_claim':True,'no_dispatch_by_author':True,'no_merge_watch_default_tag_change':True}
(FINAL/'qualification.json').write_text(json.dumps(packet,indent=2)+'\n')
print('PASS final source/build/tests/reviews/local qualification',HEAD)
