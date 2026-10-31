from pathlib import Path
import copy,hashlib,json,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-bt11-dc02-proposal-20261031';D=B/'bt11-dc02-integration-20261031';O=D/'postimages';N='report/data/bt11-dc02-actual-integration-20261031';HEAD='2f11576658e1530b344c488e4b1d0f5e78abfb66'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def put(n,data):p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data if isinstance(data,bytes) else data.encode())
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD
assert not O.exists();O.mkdir();ops={}
app=json.loads((P/'application-manifest.json').read_text())
for x in app['operations']:
    n=x['target'];s=P/x['source'];p=R/n
    assert h(s)==x['sha256'] and s.stat().st_size==x['bytes']
    before=None if x['before'] is None else x['before']['sha256']
    assert (not p.exists()) if before is None else h(p)==before,n
    put(n,s.read_bytes());ops[n]={'before_sha256':before,'proposal_postimage_sha256':x['sha256']}
def edit(n,old,new):
    p=O/n
    if not p.exists():put(n,(R/n).read_bytes());ops[n]={'before_sha256':h(R/n)}
    s=p.read_text();assert s.count(old)==1,(n,old[:100],s.count(old));p.write_text(s.replace(old,new))
for family,stem in [('BT11','bt11'),('DC02','dc02')]:
    n='report/chapters/bt11-dc02-'+stem+'.tex'
    edit(n,'This private integration proposal preserves the complete final scientific\npacket, its two final nonauthor reviews, earlier rejected candidates, failures,\nsource maps and preparation. Bounded metadata and affected-contract intake\npasses. Actual report integration and its changed/affected review remain pending.','ROOT adopts the complete final scientific packet, its two final nonauthor\nreviews, earlier rejected candidates, failures, source maps and preparation.\nBounded metadata and affected-contract intake passes. The adjacent actual\nintegration record governs this application, affected review and publication.')
    edit(n,'with 30 completed families and 15 remaining. Report revisions, old author-review','which had 30 completed families and 15 remaining. This adoption adds BT11 and\nDC02, giving 32 completed families and 13 remaining. Report revisions, old author-review')
    edit(n,'nor additive speed gains. ROOT owns actual application, its affected review,\nand publication. This component supplies no integration approval.','nor additive speed gains. The adjacent ROOT record governs actual application,\naffected review and publication. This adoption supplies no native release.')
edit('report/README.md','**30 of 45 notes families**,\nwith 15 remaining','**32 of 45 notes families**,\nwith 13 remaining')
edit('report/README.md','measurement, 53 other reviewed slots and 30 slots in unreviewed families.','measurement, 57 other reviewed slots and 26 slots in unreviewed families.')
edit('report/README.md','These are conditional slots, not promised PRs.','BT11 adds bounded interval/cutoff screening, with equality possibly unresolved;\nDC02 adds conditional ordered-guard/lattice optimization and two smaller reductions.\nBoth independently defer both native ports for missing consumer and total-payoff\nqualification. These are conditional slots, not promised PRs.')
edit('report/README.md','data/correction-dc10-actual-integration-20261031/work-remaining.json','data/bt11-dc02-actual-integration-20261031/work-remaining.json')
edit('report/chapters/development-status.tex','30 complete theory/source families and 15 remaining. BT06, BT09 and DC10 retain','32 complete theory/source families and 13 remaining. BT06, BT09 and DC10 retain')
edit('report/chapters/development-status.tex',"are in Chapter~\\ref{ch:dc10-passive-mixed-port-gas}.","are in Chapter~\\ref{ch:dc10-passive-mixed-port-gas}. BT11 and DC02 now add\ncomplete theory, exact reference evidence and independent native deferrals in\nChapters~\\ref{ch:bt11-dc02-BT11} and \\ref{ch:bt11-dc02-DC02}. No code or\nspeed recommendation follows from their conditional mathematical contracts.")
edit('report/chapters/features.tex','records 30 complete notes families\nand 15 remaining.','records 32 complete notes families\nand 13 remaining.')
edit('report/chapters/evidence/current-work-remaining.tex','cover 30 of the','cover 32 of the')
edit('report/chapters/evidence/current-work-remaining.tex','BT09, BT10, BT12;','BT09, BT10, BT11, BT12;')
edit('report/chapters/evidence/current-work-remaining.tex','JC09; DC08, DC10;','JC09; DC02, DC08, DC10;')
edit('report/chapters/evidence/current-work-remaining.tex','Fifteen families lack','Thirteen families lack')
edit('report/chapters/evidence/current-work-remaining.tex','The newly added\nBT06, BT09 and DC10 each defer both native ports; their algorithmic bounds and\nexact reference checks do not establish native usefulness or solver speed.','BT06, BT09, BT11, DC02 and DC10 each defer both native\nports; their algorithmic bounds and\nexact reference checks do not establish native usefulness or solver speed.')
edit('report/chapters/evidence/current-work-remaining.tex','& 26 & 27 & 53','& 28 & 29 & 57')
edit('report/chapters/evidence/current-work-remaining.tex','Port slots in the 15 remaining families & 15 & 15 & 30','Port slots in the 13 remaining families & 13 & 13 & 26')
edit('report/chapters/evidence/current-work-remaining.tex','data/correction-dc10-actual-integration-20261031/work-remaining.json','data/bt11-dc02-actual-integration-20261031/work-remaining.json')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','30 of 45 notes families are integrated, with 15 remaining.','32 of 45 notes families are integrated, with 13 remaining.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','53 other reviewed and 30 unreviewed.','57 other reviewed and 26 unreviewed.')
edit('report/chapters/evidence/root-dc10-correction-adoption-20261031.tex','Both solver\nports remain source/cost deferred. The current inventory is 30 complete families\nand 15 remaining; its 90 conditional first slots are seven accepted OFF, zero\nqualified, 53 other reviewed and 30 unreviewed.','Both solver\nports remain source/cost deferred. At the DC10 checkpoint the inventory had\n30 complete families and 15 remaining; its 90 conditional first slots were\nseven accepted OFF, zero qualified, 53 other reviewed and 30 unreviewed.\nThe subsequent BT11/DC02 adoption updates the current inventory in\nSection~\\ref{sec:current-work-remaining}.')
edit('report/chapters/dc10-passive-mixed-port-gas.tex',"ROOT's current versioned inventory adopts DC10 as the thirtieth complete\ntheory/source family, with 15 remaining. Its 90 first-port slots are\n7 accepted OFF, 0 qualified, 53 other reviewed and 30 unreviewed.\nDiscopt is 4/0/26/15 and SCIP 3/0/27/15 in those categories.","At DC10's adoption checkpoint the versioned inventory reached 30 complete\ntheory/source families, with 15 remaining. Its 90 first-port slots were\n7 accepted OFF, 0 qualified, 53 other reviewed and 30 unreviewed.\nDiscopt was 4/0/26/15 and SCIP 3/0/27/15 in those categories.\nThe subsequent current inventory is in Section~\\ref{sec:current-work-remaining}.")
context='''\\section{BT11 and DC02 reviewed-family adoption}
\\label{sec:root-bt11-dc02-adoption-20261031}
ROOT adopts the complete independently reviewed BT11 interval/cutoff and DC02
ordered-guard packets in Chapters~\\ref{ch:bt11-dc02-BT11} and
\\ref{ch:bt11-dc02-DC02}. Their complete derivations, source/numerical/ownership
contracts, cheaper baselines, finite exact evidence, improvement dispositions,
failed candidates and original reviews remain preserved. Both solvers remain
independently source/cost deferred for both families.

BT11 supplies bounded conditional intervals and cutoff predicates, with adaptive
refinement and possible unresolved equality. It supplies no exact value-plus-policy
oracle. The corrected anchor TOTAL charge is cubic, and scan-count examples are
mathematical work illustrations. DC02 requires its complete scalar menus,
coordinate/network/lattice and private-completion assumptions, paying every
exact QP/oracle cost. Propagation, direct enumeration and simpler qualified
methods remain the first comparisons. Neither finite fixtures nor authentic
selected source files establish native consumer support or a net speed gain.

The current versioned snapshot preserves the same 45 family identities, seven
accepted first admissions and all other 43 family records. It now has 32 complete
families and 13 remaining; its 90 conditional first slots are seven accepted OFF,
zero qualified, 57 other reviewed and 26 unreviewed. Discopt is 4/0/28/13 and
SCIP 3/0/29/13. These are not promised PRs, work durations or additive gains.
The measured 26 topics, 47 assessments, 13 ON/34 OFF, matrix69 and ledger80
remain unchanged. Both feature holds and all source-specific decisions remain.

The complete private proposal and its failed/earlier packaging candidates are
retained alongside the indexed original custody. Current adoption is recorded
outside sealed scientific leaves. Reviews cover the changes and affected parts;
unchanged mathematical, SOURCE, DATA and report reviews retain their scopes.
No code, new measurement, baseline/default/tag move, dispatch or merge follows.
'''
put('report/chapters/evidence/root-bt11-dc02-adoption-20261031.tex',context)
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/root-dc10-correction-adoption-20261031}','\\input{chapters/evidence/root-dc10-correction-adoption-20261031}\n\n\\input{chapters/evidence/root-bt11-dc02-adoption-20261031}')
parent='report/data/correction-dc10-actual-integration-20261031/work-remaining.json';old=json.loads((R/parent).read_text());v=copy.deepcopy(old);guide=json.loads((P/'planning/UNAPPLIED-work-remaining.json').read_text())
for family in ['BT11','DC02']:
    i=next(i for i,x in enumerate(v['families']) if x['family']==family);v['families'][i]=next(x for x in guide['families'] if x['family']==family)
v['scope']='Current ROOT BT11/DC02 reviewed-family adoption. No new source/DATA/measurement or speed decision; prior checkpoints remain exact.';v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)};v['counts']=guide['counts']
v['not_a_PR_commitment']='The83 conditional slots without accepted first measurements remain opportunities, not promised implementations or speed gains. Both BT11/DC02 native ports remain deferred.'
assert [x for x in v['families'] if x['family'] not in ['BT11','DC02']]==[x for x in old['families'] if x['family'] not in ['BT11','DC02']]
dump(O/N/'work-remaining.json',v)
for f in O.rglob('*'):
    if f.is_file():
        n=str(f.relative_to(O))
        if n not in ops:assert not (R/n).exists(),n;ops[n]={'before_sha256':None}
entries=[dict(x,target=n,source=str((O/n).relative_to(D)),bytes=(O/n).stat().st_size,sha256=h(O/n)) for n,x in sorted(ops.items())]
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'original_application_sha256':h(P/'application-manifest.json'),'operations':entries,'actual_report_reviewed':False,'source_DATA_speed_or_baseline_decision':False})
print(json.dumps({'prepared':len(entries),'bytes':sum(x['bytes'] for x in entries),'composed_application_sha256':h(D/'composed-application.json')}))
