"""Refresh current summaries without changing dated admission/source layers."""
from pathlib import Path
import hashlib
import json

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'report-jc01-integration-636ec01'
N=R/'report/data/jc01-certificate-integration-636ec01'

def j(p): return json.loads(p.read_bytes())
def dump(p,v): p.write_text(json.dumps(v,indent=2)+'\n')
def change(rel,pairs):
    p=R/rel;s=p.read_text()
    for old,new in pairs:
        assert old in s,(rel,old)
        s=s.replace(old,new)
    p.write_text(s)

change('report/chapters/introduction.tex',[
 ('Its 23 measured topic chapters','Its 24 measured topic chapters'),
 ('covers 44 measured implementations','covers 45 measured implementations'),
 ('13 ON and 31 OFF recommendations','13 ON and 32 OFF recommendations'),
 ('SCIP contributes six ON and fifteen OFF','SCIP contributes six ON and sixteen OFF')])
change('report/chapters/features.tex',[
 ('presents 23 mathematical topics with 44 measured solver','presents 24 mathematical topics with 45 measured solver'),
 ('13 ON and 31 OFF','13 ON and 32 OFF'),
 ('six ON and fifteen OFF for SCIP. All 44 recommendations','six ON and sixteen OFF for SCIP. All 45 recommendations'),
 ('twenty-one current SCIP implementations','twenty-two current SCIP implementations')])
change('report/chapters/final.tex',[
 ('cover 44 solver implementations across 23 mathematical','cover 45 solver implementations across 24 mathematical'),
 ('13 ON and 31 OFF','13 ON and 32 OFF'),
 ('six ON and fifteen OFF for corrected SCIP','six ON and sixteen OFF for corrected SCIP'),
 ('All 44 have source-specific','All 45 have source-specific'),
 ('adds four later first implementations and five\nsource-specific extension measurements','adds five later first implementations and six\nsource-specific extension measurements')])
old='''The admitted book, quadratic-path and Discopt IM02 assessments remain OFF;
book R2 retains its separate same-feature source decision. The current
inventory in Chapter~\\ref{ch:development-status} records 26 complete
notes families and 19 remaining. SCIP JC04's completed observation remains
unaccepted, and the other native/source/cost gates remain independent.
The compact IM02 and bounded OT02 continuations supply no new speed result.
No isolated gains are pooled.'''
new='''The admitted book, quadratic-path, Discopt IM02 and SCIP JC04 assessments
remain OFF; book R2 retains its separate same-feature source decision.
SCIP JC04 has two complete official DATA PASS reviews and ROOT's OFF
judgment, without override. Its four unexplained completion losses and
all adverse evidence remain. The inventory in
Chapter~\\ref{ch:development-status} records 26 complete notes families
and 19 remaining. Native source/cost gates remain independent. JC01's
direct source certificate, the compact IM02 theory and bounded OT02
continuation establish no native speed result. No isolated gains are pooled.'''
for rel in ('report/chapters/introduction.tex','report/chapters/features.tex','report/chapters/final.tex'):
    change(rel,[(old,new)])

p=R/'report/chapters/development-status.tex';s=p.read_text()
s=s.replace('23 measured mathematical topics and 44 solver','24 measured mathematical topics and 45 solver').replace('13 ON and 31 OFF','13 ON and 32 OFF')
start=s.index('The reviewed schema 3 mechanism')
end=s.index('\\section{New theory and independent native dispositions}')
s=s[:start]+r'''The reviewed schema 3 mechanism admits later first ports after the book R2
successor without reordering old rows or changing old receipts. First sources
remain first sources; the current book source stays \texttt{c16c3f43}.
Five first ports and six extension measurements are accepted. The matrix
has 67 records and the ledger 78 rows. All 66 matrix objects and the exact
77-row ledger prefix published at \texttt{636ec014} remain unchanged.
Original source-qualified reviews, official DATA votes, finite correctness
and loss gates, and explicit ROOT judgment keep their separate authority.

\section{SCIP JC04 accepted OFF after complete DATA review}
SCIP JC04 is qualified at \texttt{8cb28986}, PR~32, default OFF, with
\path{separating/sharedscalar/enabled=TRUE}. Native row acceptance/application,
nonbinding OFF controls, two whole-source reviews and independent ROOT
preflight passed. Full1609 run \texttt{41048856763} completed. Both fresh
complete official DATA reviews pass and recommend OFF. ROOT accepts the
finite recorded DATA and recommends OFF, without override: four unexplained
completion losses, adverse quality and process risks remain. Equal inherited
wrong/error names do not establish global correctness. Server activation,
LP counters and complete runtime closure remain missing. The original
119-page observation and all earlier checkpoints remain byte-identical;
the appended owner context and new first-port chapter state the current
decision. No speed benefit or causal explanation is established.

The fuller centered cubic localizers already appear in the accepted theory.
The fixed-row pilot did not test them. Any stronger-row follow-up needs its
own incremental-strength, numerical, lifecycle and total-cost evidence;
it does not change this source's OFF decision. Discopt remains independently
source/cost deferred for this family.

''' + s[end:]
p.write_text(s)

change('report/README.md',[
 ('**23 measured topics, 44 implementation assessments,\n13 ON and 31 OFF** (Discopt seven ON/sixteen OFF; SCIP six ON/fifteen OFF).',
  '**24 measured topics, 45 implementation assessments,\n13 ON and 32 OFF** (Discopt seven ON/sixteen OFF; SCIP six ON/sixteen OFF).'),
 ('Schema 3 preserves the exact published history before appending that first port.',
  'SCIP JC04 is also admitted OFF after two complete official DATA PASS reviews\nand ROOT judgment, without override. Schema 3 preserves the exact published\nhistory before appending both first ports.'),
 ('native source/cost deferrals. SCIP JC04 has a complete unaccepted observation;\nits official DATA and performance judgments remain pending. OT02\'s completed',
  'native source/cost deferrals. JC01 additionally has a reviewed direct source\ncertificate; native recognition, consumer and full cost remain unqualified.\nSCIP JC04 retains all four unexplained completion losses and all 331 adverse\ncases. OT02\'s completed'),
 ('Its actual report gate binds the IM02 OFF admission, complete unaccepted SCIP\nJC04 results, separate deadline repair and new mathematical packets.',
  'Its actual report gate binds the IM02 and SCIP JC04 OFF admissions, complete\nresults, JC01 source-certificate theory, separate deadline repair and new\nmathematical packets.')])

plan=j(N/'work-remaining.json')
plan['scope']='Next ROOT JC01 and JC04 publication draft after immutable 636ec014. The 26 complete families and 19 remaining become publication authority only under this batch final actual-report gate. Theory acceptance alone qualifies neither native code nor speed.'
c=plan['counts'];c['accepted_measured_ports']=5;c['authorized_unmeasured_investigations']=0
sc=c['per_solver']['scip'];sc['accepted_measured_OFF']=2;sc['separate_authorized_investigation_without_accepted_measurement']=0
next(x for x in plan['families'] if x['family']=='JC04')['ports']['scip']='accepted_measured_OFF'
plan['accepted_first_admissions']=[x['feature'] for x in j(R/'report/data/measured-topic-extension/tranche.json')['admissions']]
assert len(plan['accepted_first_admissions'])==5
plan['not_a_PR_commitment']='The 85 slots without accepted first-port measurements are conditional possibilities, including future pilots and possible deferrals. No engineering-week or speed forecast follows.'
plan['JC01_resource_followup']='Completed reviewed mathematical source certificate; price 455 is only an untrusted policy. Both native source/consumer/cost and speed remain unqualified; no new family, first port or measurement.'
plan['new_IM02_compact_followup']=plan['new_IM02_compact_followup'].replace('existingIM02','existing IM02')
plan['JC04_first_admission']='SCIP fixed cubic source 8cb28986, run 41048856763: two complete official DATA PASS reviews and ROOT OFF without override. Existing family, five first ports total; Discopt remains deferred. All old source epochs remain immutable.'
dump(N/'work-remaining.json',plan)
change('report/chapters/evidence/current-work-remaining.tex',[
 ('The four admitted first ports are Discopt book/star, both quadratic-path\nports and Discopt IM02, all OFF.',
  'The five admitted first ports are Discopt book/star, both quadratic-path\nports, Discopt IM02 and SCIP JC04, all OFF.'),
 ('Admitted measured first ports & 3 & 1 & 4','Admitted measured first ports & 3 & 2 & 5'),
 ('Qualified port without accepted measurement (SCIP JC04) & 0 & 1 & 1',
  'Qualified port without accepted measurement & 0 & 0 & 0'),
 ('Thus 48 slots in documented families still lack accepted measurements.',
  'Thus 47 slots in documented families still lack accepted measurements.'),
 ('The 86 unmeasured conditional\nslots include the current pilot and possible deferrals.',
  'The 85 unmeasured conditional\nslots include future pilots and possible deferrals.')])
owned=set(j(D/'publication-paths.json'))
for path in (D/'update-current-status.py',):
    dest=N/path.name;dest.write_bytes(path.read_bytes());owned.add(dest.relative_to(R).as_posix())
dump(D/'publication-paths.json',sorted(owned))
print(json.dumps({'status':'CURRENT_COUNTS_REFRESHED','families':26,'remaining_families':19,
    'first_admissions':plan['accepted_first_admissions'],'conditional_unmeasured':85,
    'published_historical_layers_not_edited':True},indent=2))
