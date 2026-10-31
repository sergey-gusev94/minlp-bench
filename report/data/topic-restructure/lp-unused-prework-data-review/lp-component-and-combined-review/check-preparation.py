from pathlib import Path
import json,hashlib,subprocess,csv,io
C=Path('/home/sgusev/work/minlp-campaign');W=Path('/home/sgusev/worktrees/minlp-campaign-report');O=C/'topic-restructure/next-data-discopt-lp-unused-prework';A='fbf13e8648ffe4094ae8c5a9550a987fafc16096';H={}
def rd(p):
 p=Path(p);b=p.read_bytes();H[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def checked(p,h):assert hashlib.sha256(rd(p)).hexdigest()==h,str(p)
p=C/'lp-unused-prework/decision-delegated-final-40788712132-v1.json';r=js(p);checked(p,'dd47884d20a8694caa660d9aa26b4df906b44f3a6e37e36c66953c203a522a54')
assert r['accepted_recommendation']=='off' and r['numerical_default']=='on' and r['explicit_default_override'] is True
assert r['used_runs']==[40788712132,40644002760,40771856920]
assert r['candidate']=='d5fb5860f7352f14b4188de854523091c83e4589' and r['baseline']=='8740242d1688072bd9b444cc106a5b2370ccad86'
for p,h in r['audit_input_hashes'].items():checked(p,h)
assert len(r['audit_input_hashes'])==r['verified_immutable_input_count']==64
ap=C/'campaign-adjudication/discopt-lp-unused-prework-40788712132/accepted-final-packet-v1.json';a=js(ap);checked(ap,'d0681afa7dca5f4550462365290ed70cee8bdedea9b0f035541d320fe82bb4c5')
for v in a['packet'].values():checked(v['path'],v['sha256'])
check=C/'scip-baseline-transition/report-preparation/discopt-lp-unused-prework-40788712132/checklist.json';cl=js(check);checked(check,'bc61e13b0c5a6c627af646b46a92d8d75fea57cafd6dd78521ea7510d7cbd307')
assert cl['peer_review']['status']=='PASS';checked(cl['peer_review']['path'],cl['peer_review']['sha256'])
for p,h in cl['input_hash_manifest'].items():checked(p,h)
for p,h in cl['output_hash_manifest'].items():checked(p,h)
assert r['prospective_cohort']['selector']['count']==1609 and r['prospective_cohort']['rows_are_exactly_full_execution_set'] is True
assert len(r['uncapped_wall_costs']['all_increases_over5s'])==2 and not r['uncapped_wall_costs']['strict_severe']
# Verify the immutable starting point, without reading a mutable future integration.
master=json.loads(subprocess.check_output(['git','show',A+':report/data/campaign-decisions/measured-decisions.json'],cwd=W));ledger=subprocess.check_output(['git','show',A+':report/decisions.csv'],cwd=W)
assert len(master)==36 and len(list(csv.DictReader(io.StringIO(ledger.decode()))))==44
out={'status':'PREPARATION PASS; final live report binding pending','findings':[],'anchor':A,'prior_master_records':36,'prior_ledger_rows':44,'canonical_delegated_final_sha256':H[str(C/'lp-unused-prework/decision-delegated-final-40788712132-v1.json')],'accepted_packet_sha256':H[str(ap)],'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,'candidate':r['candidate'],'baseline':r['baseline'],'canonical_used_order':r['used_runs'],'order_not_claimed_chronological':True,'used_roles':r['used_run_roles'],'original_prospective_coverage_count':1609,'original_LP_source_recognition_count':0,'quality_directional_entries':36,'quality_distinct_cases':35,'actual_costs':2,'independent_review_scope':'Saved authority/hashes/expected table roles only. Final printed and metadata scope awaits parent LIVE notice. No raw3218, formulas, source/kernel/math/tests or shared edits.','input_sha256':H,'checker_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(O/'data-review-preparation.json').write_text(json.dumps(out,indent=2)+'\n');print('PREPARATION PASS',hashlib.sha256((O/'data-review-preparation.json').read_bytes()).hexdigest())
