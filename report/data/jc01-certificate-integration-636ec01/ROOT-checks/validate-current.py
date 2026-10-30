"""Read-only ROOT checks for this exact JC01/JC04 integration."""
from pathlib import Path
from collections import Counter
import csv,hashlib,io,json,re,subprocess,sys
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
D=B/'report-jc01-integration-636ec01'
N=R/'report/data/jc01-certificate-integration-636ec01'
C='636ec0144a52910bc9a98f7e78457dd47e7ba715'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def j(p):return json.loads(p.read_bytes())
def old(p):return subprocess.check_output(['git','-C',str(R),'show',C+':'+p])
checks=[]
def ok(test,label):
    if not test:raise ValueError(label)
    checks.append(label)
sys.path.insert(0,str(R/'report/tools'))
from check_topic_report import check
current=check(R/'report')['current']
ok(current['documents']['main']=={'topics':24,'solver_features':45,'current_recommendations':45,'on':13,'off':32},'main 24/45/13/32')
ok((current['master_topics'],current['master_solver_features'],current['master_performance_records'],current['ledger_rows'],current['successor_events'],current['extension_measurements'],current['new_measured_implementations'])==(28,49,67,78,1,6,5),'master and event counts')
plan=j(N/'work-remaining.json');cnt=plan['counts'];families=plan['families']
ok(len(families)==45 and len({x['family'] for x in families})==45,'45 unique families')
ok(sum(x['full_report_theory_packet'] for x in families)==26 and cnt['completed_report_theory_packets']==26 and cnt['remaining_family_theory_source_packets']==19,'26 complete / 19 remaining')
for f in families:
    ok(set(f['ports'])=={'discopt','scip'},'two slots '+f['family'])
    if f['full_report_theory_packet']:
        for ref in [f['report_leaf']]+f.get('report_followups',[]):ok(sha(R/ref['path'])==ref['sha256'],'author leaf '+ref['path'])
totals=Counter(v for f in families for v in f['ports'].values())
ok(totals=={'accepted_measured_OFF':5,'reviewed_family_without_accepted_measurement':47,'family_theory_source_packet_not_completed_here':38},'all 90 disjoint port slots')
ok(cnt['accepted_measured_ports']==5 and cnt['authorized_unmeasured_investigations']==0 and cnt['other_unmeasured_ports_in_reviewed_families']==47 and cnt['port_slots_in_remaining_families']==38,'count metadata matches family slots')
for solver in ('discopt','scip'):
    actual=Counter(f['ports'][solver] for f in families)
    meta=cnt['per_solver'][solver]
    expected=dict(actual);expected.setdefault('separate_authorized_investigation_without_accepted_measurement',0)
    ok(meta==expected,'per solver '+solver)
tranche=j(R/'report/data/measured-topic-extension/tranche.json')
ok(plan['accepted_first_admissions']==[x['feature'] for x in tranche['admissions']],'current accepted list matches exact tranche')
ok('85 slots' in plan['not_a_PR_commitment'],'85 unmeasured conditional slots')

mapping=j(R/'report/data/campaign-execution/topic-map.json')
sources=j(R/'report/data/campaign-execution/current-source-chapters.json')
matrix=j(R/'report/data/campaign-decisions/measured-decisions.json')
for name,now,key,prefix in (
    ('report/data/campaign-execution/topic-map.json',mapping,'topics',27),
    ('report/data/campaign-execution/current-source-chapters.json',sources,'features',48)):
    ok(now[key][:prefix]==json.loads(old(name))[key],'entire old registry object prefix '+key)
ok(matrix[:66]==json.loads(old('report/data/campaign-decisions/measured-decisions.json')),'all 66 old matrix objects unchanged')
ok((R/'report/decisions.csv').read_bytes().startswith(old('report/decisions.csv')),'exact old 77-row ledger byte prefix')
prev=json.loads(old('report/data/measured-topic-extension/tranche.json'))
ok(tranche['admissions'][:4]==prev['admissions'],'four old admission receipts unchanged')
history=j(R/'report/data/source-history/revisions.json');prev_h=json.loads(old('report/data/source-history/revisions.json'))
ok(history['chains']==prev_h['chains'] and history['positions'][:-1]==prev_h['positions'],'all old source chains and positions unchanged')
ok(history['positions'][-1]=={'kind':'first','feature':'scip-shared-scalar-cubic-cuts','matrix_index':66,'ledger_index':77},'append position 66/77')
old_o='report/data/measurement-followup-3db-integration/'
for p in (R/old_o).rglob('*'):
    if p.is_file():ok(p.read_bytes()==old(p.relative_to(R).as_posix()),'old gate/evidence unchanged '+p.relative_to(R).as_posix())
for name in ('report/chapters/evidence/shared-scalar-graphs.tex','report/chapters/evidence/scip-jc04-implementation.tex','report/results/scip-jc04-41048856763.tex'):
    ok((R/name).read_bytes()==old(name),'old complete scientific leaf '+name)
ok((R/'report/chapters/shared-scalar-graphs.tex').read_bytes().startswith(old('report/chapters/shared-scalar-graphs.tex')),'complete old JC04 owner byte prefix')
for name in ('report/topics/onehot-transport-floor.tex','report/topics/theory/onehot-transport-floor.tex','report/topics/discussion/onehot-transport-floor.tex','report/features/discopt-onehot-transport-floor.tex','report/results/discopt-onehot-transport-floor.tex','report/provenance/discopt-onehot-transport-floor.tex','report/data/measured-topic-extension/im02-r1/acceptance.json','report/chapters/onehot-transport-monge.tex'):
    ok((R/name).read_bytes()==old(name),'old IM02 admission/science '+name)
for name in ('report/main.tex','report/chapters/development-status.tex','report/chapters/evidence/current-work-remaining.tex','report/chapters/introduction.tex','report/chapters/features.tex','report/chapters/final.tex','report/README.md'):
    s=(R/name).read_text()
    ok(not any(x in s for x in ('23 measured topics','44 measured implementations','44 solver implementations','13 ON and 31 OFF','86 unmeasured conditional','48 slots in documented','observation remains\nunaccepted')),'current prose '+name)
previous_freeze=j(R/(old_o+'r2/publication-inputs.json'))
for p,h in previous_freeze['canonical_artifacts'].items():ok(sha(R/p)==h,'canonical unchanged '+p)
for name in ('report/tools/measured_extension.py','report/tools/source_history.py'):
    a=old(name).decode();b=(R/name).read_text()
    const='TRANCHE_SHA256' if name.endswith('measured_extension.py') else 'HISTORY_SHA256'
    pattern=r"(?m)^"+const+r" = '[0-9a-f]{64}'$"
    ok(re.sub(pattern,const+' = PIN',a)==re.sub(pattern,const+' = PIN',b),'tool algorithm unchanged '+name)
    data='report/data/measured-topic-extension/tranche.json' if const=='TRANCHE_SHA256' else 'report/data/source-history/revisions.json'
    ok(re.search(pattern,b).group()==const+" = '"+sha(R/data)+"'",'compiled pin '+const)
protected=j(B/'preserved-worktree.json')['files'];owned=set(j(D/'publication-paths.json'))
ok(len(protected)==476 and not owned&set(protected),'476 protected excluded from ownership')
ok(all(sha(R/p)==h for p,h in protected.items()),'476 protected bytes unchanged')
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().strip('\0').split('\0'))
ok(not staged&set(protected),'476 protected unstaged')
out=dict(status='PASS',checks=len(checks),current=current,planning=dict(families=45,complete=26,remaining=19,slots=90,accepted_OFF=5,qualified_unaccepted=0,other_reviewed=47,unreviewed=38,unmeasured=85),
    old_66_matrix_objects_77_ledger_rows_unchanged=True,old_IM02_layers_and_25_family_gate_unchanged=True,canonical_unchanged=30,protected_unchanged_unstaged=476,tool_algorithms_unchanged_except_authorized_pins=True,scope='Actual combined report metadata/source/custody checks; no scientific/native replay or new code release.')
(D/'current-validation.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='current'},indent=2))
