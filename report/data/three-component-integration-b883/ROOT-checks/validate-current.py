"""Read-only report validation; no solver or scientific producer execution."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,subprocess,sys
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;N=R/'report/data/three-component-integration-b883';P=B/'report-ot02-ot04-jc04-proposal-b883';C='b88359fc660a6f595e92334c5240b6a87ca0bff8'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
def old(p):return git('show',C+':'+p)
checks=[]
def ok(v,label):
 if not v:raise ValueError(label)
 checks.append(label)
sys.path.insert(0,str(R/'report/tools'));from check_topic_report import check,include_graph
current=check(R/'report')['current']
ok(current['documents']['main']==dict(topics=24,solver_features=45,current_recommendations=45,on=13,off=32),'unchanged main24/45/13/32')
ok(tuple(current[k] for k in ['master_topics','master_solver_features','master_performance_records','ledger_rows','successor_events','extension_measurements','new_measured_implementations'])==(28,49,67,78,1,6,5),'unchanged master and accepted event counts')
plan=j(N/'work-remaining.json');families=plan['families'];cnt=plan['counts'];ok(len(families)==45 and len({f['family'] for f in families})==45,'45 unique families')
ok(sum(f['full_report_theory_packet'] for f in families)==27 and cnt['completed_report_theory_packets']==27 and cnt['remaining_family_theory_source_packets']==18,'27complete/18remaining under pending actual gate')
expected={'accepted_measured_OFF':5,'separate_authorized_investigation_without_accepted_measurement':1,'reviewed_family_without_accepted_measurement':48,'family_theory_source_packet_not_completed_here':36}
ok(Counter(v for f in families for v in f['ports'].values())==expected,'all90disjointslots/85withoutacceptedfirstmeasurement')
for solver in ['discopt','scip']:
 ok(Counter(f['ports'][solver] for f in families)=={k:v for k,v in cnt['per_solver'][solver].items() if v},'per solver '+solver)
for f in families:
 ok(set(f['ports'])=={'discopt','scip'},'two slots '+f['family'])
 if f['full_report_theory_packet']:
  for ref in [f['report_leaf']]+f.get('report_followups',[]):ok(sha(R/ref['path'])==ref['sha256'],'scientific leaf '+ref['path'])
tranche=j(R/'report/data/measured-topic-extension/tranche.json');prior=json.loads(old('report/data/measured-topic-extension/tranche.json'))
ok(tranche['admissions']==prior['admissions'] and plan['accepted_first_admissions']==[x['feature'] for x in tranche['admissions']],'five exact accepted admissions unchanged')
for name in ['report/data/source-history/revisions.json','report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/decisions.csv']:
 ok((R/name).read_bytes()==old(name),'entire published history/registry/ledger '+name)
# Old receipt/gate namespaces and all six admission layer files are protected
# by an allowed-change check over every previously tracked file, below.
for name in ['report/tools/measured_extension.py','report/tools/source_history.py']:
 a=old(name).decode();b=(R/name).read_text();const='TRANCHE_SHA256' if name.endswith('measured_extension.py') else 'HISTORY_SHA256';pattern=r"(?m)^"+const+r" = '[0-9a-f]{64}'$"
 ok(re.sub(pattern,const+' = PIN',a)==re.sub(pattern,const+' = PIN',b),'tool algorithms exact '+name)
 data='report/data/measured-topic-extension/tranche.json' if const=='TRANCHE_SHA256' else 'report/data/source-history/revisions.json'
 ok(re.search(pattern,b).group()==const+" = '"+sha(R/data)+"'",'compiled pin '+const)
for row in j(P/'application-manifest.json')['files']:
 dest=R/row['path']
 if row['action']=='new_file':
  if row['path']=='report/chapters/quadratic-intersection-ray-normalization.tex':
   correction=j(D/'OT04-presentation-correction.json');original=(P/'proposed'/row['path']).read_text();ok(dest.read_text()==original.replace(correction['old_literal'],correction['new_literal']) and sha(dest)==correction['after_sha256'],'exact ROOT space-preserving OT04 wrapper correction')
  else:ok(sha(dest)==row['sha256'],'exact application new file '+row['path'])
 else:ok(dest.read_bytes().startswith((P/'proposed'/row['path']).read_bytes()),'exact original and proposal owner prefix '+row['path'])
oldplan=json.loads(old('report/data/jc01-certificate-integration-636ec01/work-remaining.json'))
for f in oldplan['families']:
 if f['full_report_theory_packet']:
  for ref in [f['report_leaf']]+f.get('report_followups',[]):ok(sha(R/ref['path'])==ref['sha256'],'allold26scientificbindings '+ref['path'])
for ns in ['report/data/jc01-certificate-integration-636ec01','report/data/measured-topic-extension/jc04-r1','report/data/measured-topic-extension/im02-r1']:
 ok(not git('diff','--name-only',C,'--',ns).strip(),'old gate/plan/admission namespace unchanged '+ns)
# Verify the completed intake boundary and every sealed byte without re-running
# its preparation, mathematical or native programs.
I=B/'benchmarks/scip-ot02-41097288193';ready=j(I/'ready.json');ok(sha(I/'ready.json')=='40979fd05fc5997f7b0274d5c090a1a6af3aa9fec348f6bdc23da5a5eb63e92e','sealed preliminary intake ready')
ok(sha(I/'seal.json')==ready['seal_sha256'] and ready['official_DATA_vote'] is None and ready['ROOT_performance_judgment'] is None and not ready['admission'],'intake UNACCEPTED noDATA/ROOTjudgment')
for name,ref in j(I/'seal.json')['files'].items():ok((I/name).stat().st_size==ref['bytes'] and sha(I/name)==ref['sha256'],'preliminary sealed intake '+name)
for name in ['ready.json','seal.json','canonical-manifest.json']:ok((N/'completed-intake-boundary'/name).read_bytes()==(I/name).read_bytes(),'intake copied boundary '+name)
protected=j(B/'preserved-worktree.json')['files'];owned=set(j(D/'publication-paths.json'));ok(len(protected)==476 and not owned&set(protected),'476protected outsideROOTownership');ok(all(sha(R/p)==h for p,h in protected.items()),'476protectedbytesexact')
staged=set(git('diff','--cached','--name-only','-z').decode().strip('\0').split('\0'));ok(not staged&set(protected),'476protectedunstaged')
tracked=set(git('diff','--name-only',C,'-z').decode().strip('\0').split('\0'));ok(not tracked-set(protected)-owned-{'report/main.pdf'},'all previously tracked changes accounted for')
untracked=set(git('ls-files','--others','--exclude-standard','-z').decode().strip('\0').split('\0'));ok(not untracked-set(protected)-owned,'all untracked changes accounted for')
log=(R/'report/main.log').read_text();bad=[l for l in log.splitlines() if any(x in l for x in ['Overfull','undefined references','multiply defined','Missing character'])];ok(not bad,'no overflow/unresolved references/duplicate labels/missing glyph warnings')
oldlog=(B/'report-jc01-integration-636ec01/combined-build-r3.log').read_text();ok('Foreign command \\over' in oldlog,'single foreign-over notation warning predates this batch')
graph=include_graph(R/'report','main.tex');paths={p.relative_to(R/'report').as_posix() for p in graph['texts']};ok('chapters/evidence/ot04-ray-normalization.tex' in paths and 'chapters/evidence/scip-ot02-source-r2-implementation.tex' in paths,'new OT04/OT02 leaves in actual main graph')
# The centered leaf is loaded through the reviewed local presentation helper;
# compiler recorder and actual PDF readback provide the corresponding check.
rec=(R/'report/main.fls').read_text();ok('chapters/evidence/jc04-centered-cost-strength.tex' in rec,'centered exact leaf in actual compiler inputs')
out={'status':'PASS','checks':len(checks),'current':current,'planning':{'complete':27,'remaining':18,'slots':90,'accepted_OFF':5,'qualified_without_accepted_measurement':1,'other_reviewed':48,'unreviewed':36},'published_b883_admissions_history_and_old_scientific_leaves_unchanged':True,'protected476_unchanged_unstaged':True,'intake':'PRELIMINARY_UNACCEPTED','actual_report_integration_reviewed':False,'scope':'Source/metadata/custody/build checks only; fresh whole-actual and official DATA gates remain pending.'}
(D/'current-validation.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='current'},indent=2))
