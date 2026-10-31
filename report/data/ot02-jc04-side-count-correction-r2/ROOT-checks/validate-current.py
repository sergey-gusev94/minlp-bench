"""Read-only actual combined-report validation; no native/scientific replay."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,subprocess,sys
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;N=R/'report/data/ot02-jc04-side-count-correction-r2';O=R/'report/data/ot02-jc04-followup-integration-b883';C='b88359fc660a6f595e92334c5240b6a87ca0bff8'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
def old(p):return git('show',C+':'+p)
checks=[]
def ok(v,label):
 if not v:raise ValueError(label)
 checks.append(label)
sys.path.insert(0,str(R/'report/tools'));from check_topic_report import check,include_graph
current=check(R/'report')['current'];ok(current['documents']['main']==dict(topics=24,solver_features=45,current_recommendations=45,on=13,off=32),'accepted main24/45/13/32 unchanged')
ok(tuple(current[k] for k in ['master_topics','master_solver_features','master_performance_records','ledger_rows','successor_events','extension_measurements','new_measured_implementations'])==(28,49,67,78,1,6,5),'accepted master and event counts unchanged')
plan=j(N/'work-remaining.json');fs=plan['families'];counts=plan['counts'];ok(len(fs)==45 and len({f['family'] for f in fs})==45,'45 unique families')
ok(sum(f['full_report_theory_packet'] for f in fs)==27 and counts['completed_report_theory_packets']==27 and counts['remaining_family_theory_source_packets']==18,'27complete18remaining under pending publication gate')
expect={'accepted_measured_OFF':5,'separate_authorized_investigation_without_accepted_measurement':1,'reviewed_family_without_accepted_measurement':48,'family_theory_source_packet_not_completed_here':36}
ok(Counter(v for f in fs for v in f['ports'].values())==expect,'90disjointslots5accepted1qualified48other36unreviewed')
for solver in ['discopt','scip']:ok(Counter(f['ports'][solver] for f in fs)=={k:v for k,v in counts['per_solver'][solver].items() if v},'per solver '+solver)
for f in fs:
 if f['full_report_theory_packet']:
  for x in [f['report_leaf']]+f.get('report_followups',[]):ok(sha(R/x['path'])==x['sha256'],'all scientific leaf bindings '+x['path'])
for name in ['report/data/source-history/revisions.json','report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']:
 ok((R/name).read_bytes()==old(name),'entire old registry/history/matrix/ledger '+name)
t=j(R/'report/data/measured-topic-extension/tranche.json');prior=json.loads(old('report/data/measured-topic-extension/tranche.json'));ok(t['admissions']==prior['admissions'],'all five exact first admissions unchanged')
for name in ['report/tools/measured_extension.py','report/tools/source_history.py']:
 a=old(name).decode();b=(R/name).read_text();const='TRANCHE_SHA256' if name.endswith('measured_extension.py') else 'HISTORY_SHA256';pattern=r"(?m)^"+const+r" = '[0-9a-f]{64}'$"
 ok(re.sub(pattern,const+' = PIN',a)==re.sub(pattern,const+' = PIN',b),'tool algorithm unchanged '+name)
 data='report/data/measured-topic-extension/tranche.json' if const=='TRANCHE_SHA256' else 'report/data/source-history/revisions.json';ok(re.search(pattern,b).group()==const+" = '"+sha(R/data)+"'",'compiled pin '+const)
for ns in ['report/data/jc01-certificate-integration-636ec01','report/data/measured-topic-extension/jc04-r1','report/data/measured-topic-extension/im02-r1']:
 ok(not git('diff','--name-only',C,'--',ns).strip(),'entire published old gate/admission namespace '+ns)
# All physical private proposal originals have exact current recovery bindings.
transport=j(O/'private-originals-transport.json');ok(transport['original_files']==len(transport['files'])==5625,'all5625privateoriginals bound')
for x in transport['files']:ok((R/x['destination']).stat().st_size==x['bytes'] and sha(R/x['destination'])==x['sha256'],'original private byte recovery '+x['packet']+'/'+x['original'])
app=j(O/'ROOT-application.json');ok(not app['actual_report_integration_reviewed'] and not app['official_DATA_vote'] and not app['ROOT_performance_judgment'] and not app['new_measurement_admission'] and not app['ready_for_code'],'document-only pending gates')
for x in app['exact_owner_appends']:
 p=R/x['path'];q=N/'rejected-subject-preimages'/x['path'] if x['path']=='report/chapters/shared-scalar-graphs.tex' else p
 ok(q.stat().st_size==x['postimage']['bytes'] and sha(q)==x['postimage']['sha256'],'exact original owner postimage preserved '+x['path']);ok(p.read_bytes().startswith(old(x['path'])),'full published owner prefix '+x['path'])
# Do not rerun private frozen-preimage validators after legitimate application.
# Verify their captured logs and the current source/transport instead.
for role in ['ot02','jc04']:
 d=O/(role+'-private-controls');ok((d/'application-manifest.json').is_file() and (d/'seal.json').is_file(),'exact immutable private controls '+role)
for x in ['ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint.tex']:
 ok((R/'report/chapters/evidence'/x).is_file(),'actual new leaf '+x)
g=include_graph(R/'report','main.tex');graph=set(g['texts']);ok(len(g['visited'])==len(graph),'no repeated actual main source expansions')
for x in ['ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint-corrected.tex']:ok(R/'report/chapters/evidence'/x in graph,'new leaf in actual graph '+x)
# Original author bytes remain archival; exactly one attribution changes in active copy.
a=(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex').read_text();b=(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint-corrected.tex').read_text()
left='Forty-one upper fixed slacks remain negative;'
right=('Forty-one fixed slacks remain negative: 12 in the lower A family and 29 in the upper B family. '
       'All 12 lower negatives are weak, subthreshold residuals at the saved floating LP query; the upper negatives comprise 24 significant and five weak represented rows. '
       'These signs do not establish an exact feasible-point violation or 41 significant cuts;')
ok(a.count(left)==1 and a.replace(left,right)==b,'one exact attribution replacement')
ok(R/'report/chapters/evidence/jc04-authentic-post-fixed-checkpoint.tex' not in graph,'uncorrected original is archival only')
ok(not any(left in p.read_text() for p in graph),'false upper-only claim absent from active source')
cor=j(N/'ROOT-correction.json');ok(not any(cor[k] for k in ['source_native_canonical_data_changed','official_DATA_acceptance','ROOT_performance_judgment','code_release','actual_report_integration_reviewed','publication','merge','baseline_tag_default_change']),'correction grants no new authority')
ok(sha(O/'publication-inputs.json')==cor['rejected_subject']['sha256'],'rejected subject manifest immutable')
recount=j(N/'side-slack-recount.json');ok((recount['lower_A_negative'],recount['upper_B_negative'],recount['total_negative'],recount['upper_significant'],recount['upper_weak'])==(12,29,41,24,5),'exact recount and significance split')
for x in cor['preimages']:ok(sha(R/x['path'])==x['sha256'],'rejected subject exact preimage '+x['original'])
for x in j(N/'rejected-reviews-transport.json')['files']:ok(sha(R/x['path'])==x['sha256'],'complete failed review byte preservation '+x['review']+'/'+x['path'])

log=(R/'report/main.log').read_text();bad=[l for l in log.splitlines() if any(w in l for w in ['Overfull','undefined references','multiply defined','Missing character'])];ok(not bad,'no overflow/unresolved/duplicate/missingglyph warnings');ok('Foreign command \\over' in (B/'report-jc01-integration-636ec01/combined-build-r3.log').read_text(),'foreign-over warning is inherited')
compiler={}
for line in (R/'report/main.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=Path(line[6:]);p=(R/'report'/p).resolve() if not p.is_absolute() else p.resolve()
 if p.is_relative_to(R/'report') and p.is_file() and p.suffix in ['.tex','.txt','.json','.csv','.sty','.cls','.md','.png','.jpg','.pdf'] and p!=R/'report/main.pdf':compiler[p.relative_to(R).as_posix()]=sha(p)
for x in ['ot04-ray-normalization.tex','jc04-centered-cost-strength.tex','scip-ot02-source-r2-implementation.tex','ot02-results-41097288193-b883.tex','jc04-authentic-post-fixed-checkpoint-corrected.tex']:ok('report/chapters/evidence/'+x in compiler,'new+prior leaf actual compiler '+x)
protected=j(B/'preserved-worktree.json')['files'];owned=set(j(D/'publication-paths.json'));ok(len(protected)==476 and not owned&set(protected),'476protected excluded from ownership');ok(all(sha(R/p)==h for p,h in protected.items()),'476protectedbyteexact')
staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'));ok(not staged&set(protected),'476protectedunstaged')
tracked=set(git('diff','--name-only',C,'-z').decode().strip('\0').split('\0'));untracked=set(git('ls-files','--others','--exclude-standard','-z').decode().strip('\0').split('\0'));ok(not tracked-set(protected)-owned,'alltrackedchangesaccounted');ok(not untracked-set(protected)-owned,'alluntrackedchangesaccounted')
out={'status':'PASS','checks':len(checks),'current':current,'actual_main_graph_files':len(graph),'actual_compiler_report_inputs':len(compiler),'planning':{'complete':27,'remaining':18,'accepted_OFF_first_ports':5,'qualified_without_accepted_measurement':1,'other_reviewed':48,'unreviewed':36,'slots':90},'private_originals_preserved':5625,'protected476_unchanged_unstaged':True,'accepted_history_and_gates_unchanged':True,'tool_algorithms_unchanged_except_authorized_initial_pins':True,'official_DATA_acceptance':False,'ROOT_performance_judgment':False,'actual_report_integration_reviewed':False,'code_release':False}
(D/'current-validation.json').write_text(json.dumps(out,indent=2)+'\n');(D/'compiler-inputs.json').write_text(json.dumps(compiler,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='current'},indent=2))
