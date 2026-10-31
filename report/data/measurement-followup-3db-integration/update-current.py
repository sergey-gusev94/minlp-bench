from pathlib import Path
import json,hashlib,re,collections,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'report-followup-3dbdf18';O=R/'report/data/measurement-followup-3db-integration'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.write_text(json.dumps(j,indent=2)+'\n')
paths=set(json.loads((D/'publication-paths.json').read_text()))
def put(rel,text):
 p=R/rel;p.write_text(text);paths.add(rel)
plan=json.loads((R/'report/data/next-theory-im02-integration/work-remaining.json').read_text())
leaves={'IM08':'report/chapters/evidence/im08-bt02-bt10-im08.tex','BT02':'report/chapters/evidence/im08-bt02-bt10-bt02.tex','BT10':'report/chapters/evidence/im08-bt02-bt10-bt10.tex','OT05':'report/chapters/evidence/ot05-calibration-body.tex'}
for row in plan['families']:
 if row['family'] in leaves:
  row['full_report_theory_packet']=True;row['report_leaf']={'path':leaves[row['family']],'sha256':sha(R/leaves[row['family']])};row['ports']={s:'reviewed_family_without_accepted_measurement' for s in ['discopt','scip']}
 if row['family']=='IM02':row['ports']['discopt']='accepted_measured_OFF'
assert sum(x['full_report_theory_packet'] for x in plan['families'])==25
c=plan['counts'];c.update(completed_report_theory_packets=25,remaining_family_theory_source_packets=20,accepted_measured_ports=4,authorized_unmeasured_investigations=1,other_unmeasured_ports_in_reviewed_families=45,port_slots_in_remaining_families=40)
for solver in ['discopt','scip']:
 q=collections.Counter(x['ports'][solver] for x in plan['families']);c['per_solver'][solver]={'accepted_measured_OFF':q['accepted_measured_OFF'],'separate_authorized_investigation_without_accepted_measurement':q['separate_authorized_investigation_without_accepted_measurement'],'reviewed_family_without_accepted_measurement':q['reviewed_family_without_accepted_measurement'],'family_theory_source_packet_not_completed_here':q['family_theory_source_packet_not_completed_here']}
assert c['per_solver']['discopt']=={'accepted_measured_OFF':3,'separate_authorized_investigation_without_accepted_measurement':0,'reviewed_family_without_accepted_measurement':22,'family_theory_source_packet_not_completed_here':20}
assert c['per_solver']['scip']=={'accepted_measured_OFF':1,'separate_authorized_investigation_without_accepted_measurement':1,'reviewed_family_without_accepted_measurement':23,'family_theory_source_packet_not_completed_here':20}
plan['scope']='Current ROOT publication checkpoint, separate from the original20-topic campaign; theory acceptance does not qualify a native port or establish speed. Counts become publication authority only under this batch final actual-report gate.'
plan['new_IM02_compact_followup']='Unmeasured theory/source-cost investigation within existingIM02; no extra family or first port.'
dump(O/'work-remaining.json',plan);paths.add(str((O/'work-remaining.json').relative_to(R)))
tranche_path=R/'report/data/measured-topic-extension/tranche.json';tranche=json.loads(tranche_path.read_text())
for topic_id in ['im08-interface-preserving-dominance','bt02-face-first-protected-box','bt10-pooling-floor-event-transfer','ot05-control-calibration']:
 assert not any(p['topic_id']==topic_id for p in tranche['pending']);tranche['pending'].append({'topic_id':topic_id,'solvers':{'discopt':'deferred','scip':'deferred'}})
dump(tranche_path,tranche);paths.add(str(tranche_path.relative_to(R)))
p=R/'report/tools/measured_extension.py';s=p.read_text();s,n=re.subn(r"^TRANCHE_SHA256 = '[0-9a-f]{64}'$","TRANCHE_SHA256 = '"+sha(tranche_path)+"'",s,flags=re.M);assert n==1;p.write_text(s);paths.add(str(p.relative_to(R)))
put('report/chapters/evidence/current-work-remaining.tex',r'''\section{Current work remaining in the 45-family inventory}
\label{sec:current-work-remaining}
This inventory is separate from the original 20-topic campaign. Complete
reviewed theory/source packets now cover 25 of the 45 families: BT01,
BT02, BT03, BT04, BT05, BT10, BT12; JC02, JC03, JC04, JC05, JC06,
JC07, JC08, JC09; DC08; IM02, IM03, IM04, IM06, IM07, IM08, IM10;
OT02 and OT05. Twenty families lack a completed current full packet here.
Completed theory can still conclude source/cost deferral.

The four admitted first ports are Discopt book/star, both quadratic-path
ports and Discopt IM02, all OFF. Book R2 adds a later source measurement
of the same feature. It adds neither a family nor a first port. The following
categories are disjoint; each family contributes at most one first slot per solver.
\begin{center}\small
\begin{tabular}{p{.58\linewidth}rrr}
\hline
Inventory category & Discopt & SCIP & Total\\
\hline
Admitted measured first ports & 3 & 1 & 4\\
Qualified port without accepted measurement (SCIP JC04) & 0 & 1 & 1\\
Other ports in reviewed families without accepted measurements & 22 & 23 & 45\\
Port slots in the 20 remaining families & 20 & 20 & 40\\
\hline
Conditional first-port ceiling & 45 & 45 & 90\\
\hline
\end{tabular}
\end{center}
Thus 46 slots in documented families still lack accepted measurements.
They are not promised implementations or PRs. The 86 unmeasured conditional
slots include the current pilot and possible deferrals. Existing native
consequences, source ownership, numerical authority, acquisition and full
solve cost can rule out a port. No engineering-week or speed forecast follows.
Source revisions, engineering repairs and the compact IM02 follow-up do not
increase the family or first-port counts. The exact 45 classifications and
25 author-leaf hashes are retained in
\path{data/measurement-followup-3db-integration/work-remaining.json}.
''')
put('report/chapters/development-status.tex',r'''\chapter{Current development and qualification status}
\label{ch:development-status}
The main registry contains 23 measured mathematical topics and 44 solver
implementation assessments: 13 ON and 31 OFF. These are source-specific
judgments, not merges or runtime defaults. The original campaign and every
accepted source epoch remain preserved. The separate notes inventory has
25 complete theory/source families and 20 remaining.

\section{Accepted measurements and append-only history}
Discopt book R1 and repaired book R2 remain OFF, as do both quadratic-path
R1 ports. Discopt IM02 run \texttt{41036228871}, source \texttt{90d0dd45},
now has two fresh official whole-DATA PASS reviews and ROOT's OFF judgment,
without override. Its two unexplained borderline completion losses,
adverse quality, process costs, missing activation markers and runtime/noise
limits remain explicit. The valid target floor establishes neither an
original optimum nor a completed solve or causal speed gain.

The reviewed schema 3 mechanism admits this first port after the book R2
successor without reordering old rows or changing old receipts. First
sources remain first sources; the current book source stays \texttt{c16c3f43}.
Four first ports and five extension measurements are accepted. The matrix
has 66 records and the ledger 77 rows. The original 65-record and 76-row
published prefixes remain exact. Original source-qualified reviews, official
DATA votes, correctness/loss gates and explicit ROOT judgment remain required.

\section{SCIP JC04 observation awaiting official DATA review}
SCIP JC04 is qualified at \texttt{8cb28986}, PR~32, default OFF, with
\path{separating/sharedscalar/enabled=TRUE}. Native row acceptance/application,
nonbinding OFF controls, two whole-source reviews and independent ROOT
preflight passed. Full1609 run \texttt{41048856763} completed. Its complete
unaccepted observation, fixed nine-name cohort, all adverse cases, inherited
wrong/error flags, process tails and missing server LP/activation counters
are included in its owning chapter. Official DATA acceptance and ROOT's
performance judgment remain pending. This observation adds no admitted
implementation, recommendation or speed result. Local adverse evidence
and all prior source/dispatch checkpoints remain unchanged.

\section{New theory and independent native dispositions}
IM08 supplies the complete interface-preserving objective-dominance proof;
its optimum-preserving reduction is not a feasibility cut, and both native
ports remain source/cost deferred. BT02 proves greatest protected-box discovery
and limited identical-state reuse; the box is diagnostic, never a replacement
search domain. A paid complete state, cheap exact oracle and useful native
consumer remain unqualified. BT10 proves conditional lower-floor transfer,
with robust, nominal and precision contracts kept distinct; no native
floor-only event with paid supports and remaining endpoint work qualified.

OT05 includes full source-specific calibration theory and exact original
source audit. Historical decimal-model certificates do not certify actual
stored/transformed coefficients or supply a native incumbent. Discopt and
SCIP remain independently deferred for their source, acquisition, consumer
and cost/payoff gates. These four complete packets add no implementation,
measurement or speed approval. The existing theory packets, source screens,
failed findings and independent solver limits remain preserved.

OT02's latest bounded native investigation qualified neither a full source
recognizer nor a legal bound consumer and created no production change or PR.
Its offline checks and read/transform/reset observations remain deferral
evidence. A separate independent stopping audit found authentic difficult
baseline work and an existing indexed discovery route; ROOT releases one
further bounded native engineering attempt under the already accepted F1
price proof. The prior flags remain false. A future candidate still needs
complete source, cost, arithmetic, ownership and actual ON/OFF qualification,
two fresh whole-source reviews and a separate experiment gate.

The IM02 compact threshold reformulation is a separate theory/source-cost
investigation within that existing family. It tests whether exact positive
line-distance structure can reduce lifted LP work. Fewer rows or columns
alone do not establish strength or speed. No production or experiment is
released by that follow-up. Finite scans never establish global absence.

\input{chapters/evidence/current-work-remaining}

\section{Clock qualification and separate upstream repair}
The clock chapter retains the old invalid 600-second nonbinding claims and
16 genuinely nonbinding replacement controls, with actual future deadlines
and source-specific binaries. The normal benchmark route does not enable
deterministic mode; its historical DATA remain unchanged.

Unmerged Discopt PR~28 now covers both the seed and root multistart absolute
consumers at \texttt{784f986e}, preserving the earlier \texttt{fd23b564}
qualification. The 171-case focused suite and two fresh complete-source
reviews passed; 16 slow tests were deselected. The correct duration helper,
normal-mode stage budgets, original failures and qualification limits remain.
Full evidence is a separate engineering component; the frozen engineering
and heuristic archives are unchanged. No complete clock or speed guarantee,
merge, baseline, tag or runtime-default change follows.
''')
oldtail='''The original 20-topic/40-implementation campaign remains preserved history.
Both quadratic-path R1 decisions remain OFF. Book/star now retains its R1
OFF decision and a separately accepted repaired-source R2 OFF decision.
The current work inventory in Chapter~\\ref{ch:development-status} records
21 complete theory/source families and the remaining conditional ports.
Discopt IM02 has complete unaccepted results; SCIP JC04 has a qualified
pilot and a dispatched comparison. Their DATA and performance gates remain
separate. No isolated gains are pooled.'''
newtail=r'''The original 20-topic/40-implementation campaign remains preserved history.
The admitted book, quadratic-path and Discopt IM02 assessments remain OFF;
book R2 retains its separate same-feature source decision. The current
inventory in Chapter~\ref{ch:development-status} records 25 complete
notes families and 20 remaining. SCIP JC04's completed observation remains
unaccepted, and the other native/source/cost gates remain independent.
The compact IM02 and bounded OT02 continuations supply no new speed result.
No isolated gains are pooled.'''
for rel in ['report/chapters/introduction.tex','report/chapters/features.tex','report/chapters/final.tex']:
 p=R/rel;s=p.read_text();assert oldtail in s;s=s.replace(oldtail,newtail)
 if rel.endswith('introduction.tex'):
  s=s.replace('Its 22 measured topic chapters','Its 23 measured topic chapters').replace('covers 43 measured implementations','covers 44 measured implementations').replace('13 ON and 30 OFF recommendations. Discopt contributes seven ON\nand fifteen OFF','13 ON and 31 OFF recommendations. Discopt contributes seven ON\nand sixteen OFF')
 elif rel.endswith('features.tex'):
  s=s.replace('presents 22 mathematical topics with 43 measured solver','presents 23 mathematical topics with 44 measured solver').replace('13 ON and 30 OFF: seven ON and fifteen\nOFF for Discopt','13 ON and 31 OFF: seven ON and sixteen\nOFF for Discopt').replace('All 43 recommendations','All 44 recommendations')
  anchor='\\end{longtable}\n\\normalsize';assert s.count(anchor)==1;s=s.replace(anchor,'\\hyperref[ch:topic-im02-onehot-transport]{One-hot transport integer floor} & Off & Deferred \\\\\n'+anchor)
 else:
  s=s.replace('cover 43 solver implementations across 22 mathematical','cover 44 solver implementations across 23 mathematical').replace('13 ON and 30 OFF: seven ON and\nfifteen OFF for Discopt','13 ON and 31 OFF: seven ON and\nsixteen OFF for Discopt').replace('All 43 have source-specific qualification, measurement and review.','All 44 have source-specific qualification and reviewed assessments; the\nearlier aggregate-row API-only measurement exemption remains explicit.')
  s=s.replace('the extension registry adds the three accepted later\nmeasurements.','the extension registry adds four later first implementations and five\nsource-specific extension measurements.')
 put(rel,s)
# Current README opening; historical guide below remains explicitly historical.
p=R/'report/README.md';s=p.read_text();a=s.index('Current publication scope:');b=s.index('\n[Budget-star support]',a)
s=s[:a]+'''Current publication scope: **23 measured topics, 44 implementation assessments,
13 ON and 31 OFF** (Discopt seven ON/sixteen OFF; SCIP six ON/fifteen OFF).
The original campaign and all accepted source epochs remain preserved.
Book R2 remains an OFF successor of the same feature. Discopt IM02 is now
admitted OFF after two fresh official DATA reviews and ROOT judgment.
Schema 3 preserves the exact published history before appending that first port.

Complete reviewed theory/source packets cover 25 of the 45 inventory families;
20 remain. The new IM08, BT02, BT10 and OT05 chapters retain independent
native source/cost deferrals. SCIP JC04 has a complete unaccepted observation;
its official DATA and performance judgments remain pending. OT02's completed
native attempt remains deferred, with a separate bounded continuation released
following the stopping audit. The compact IM02 reformulation is theory work only.
[Current status](chapters/development-status.tex) and the
[actual integration record](data/measurement-followup-3db-integration/root-integration.json)
keep those gates separate. No PR is merged and defaults/baselines/tags are unchanged.
''' +s[b:]
start=s.find('The current follow-up checkpoint completes 21 of the 45 theory/source')
if start>=0:s=s[:start]+'''The current follow-up checkpoint has 25 complete theory/source families.
Its actual report gate binds the IM02 OFF admission, complete unaccepted SCIP
JC04 results, separate deadline repair and new mathematical packets. Additional
source/cost and experimental gates remain separate.
'''
put('report/README.md',s)
# Correct only ROOT-authored new context, preserving author bytes and old checkpoint prefixes.
p=R/'report/chapters/shared-scalar-graphs.tex';s=p.read_text();anchor='% Append-only completed observation checkpoint; all earlier bytes remain exact.';assert anchor in s;s=s.replace(anchor,anchor+'\n\\paragraph{Registry checkpoint context.}\nThe unchanged observation below captured the earlier 22-topic/43-implementation\nregistry. The current report separately admits Discopt IM02, giving 23 topics\nand 44 assessments. JC04 remains unaccepted; its author counts and pending\nDATA statements retain their capture-time meaning.\n');put(str(p.relative_to(R)),s)
p=R/'report/chapters/ot05-calibration.tex';s=p.read_text();old='''This private proposal supplies no actual ROOT integration
approval. ROOT alone must apply the chapter, build and read the actual
report, obtain two fresh whole-actual-report reviews, publish, and issue
any separate code release.''';new='''ROOT's separate actual-publication gate is recorded in
\\path{data/measurement-followup-3db-integration/root-integration.json}.
It binds integration, full build/readback and two fresh whole-actual-report
reviews; it supplies no automatic code release.''';assert old in s;s=s.replace(old,new);put(str(p.relative_to(R)),s)
# Remove a now-stale current status claim from the new tooling documentation.
p=R/'report/tools/README.md';s=p.read_text();s=s.replace('IM02 and JC04\nremain unaccepted until their separate ROOT-controlled process completes.','Every future admission remains ROOT-controlled. The separately normalized\nIM02 OFF admission is bound by this publication\'s final actual-report gate;\nJC04 remains unaccepted.');put(str(p.relative_to(R)),s)
# Preserve this ROOT updater and explicit current input hashes for review.
script=O/'update-current.py';shutil.copyfile(Path(__file__),script);paths.add(str(script.relative_to(R)))
dump(O/'current-metadata.json',{'schema':1,'theory_families':25,'remaining':20,'main':{'topics':23,'implementations':44,'on':13,'off':31},'first_ports':4,'extension_measurements':5,'successors':1,'master':{'topics':27,'features':48,'performance_records':66,'ledger_rows':77},'tranche_sha256':sha(tranche_path),'history_sha256':sha(R/'report/data/source-history/revisions.json'),'accepted_IM02_normalization_sha256':sha(R/'report/data/measured-topic-extension/im02-r1/acceptance.json'),'scope':'Final-input draft; no publication before actual report checks and two fresh whole-actual reviews.'});paths.add(str((O/'current-metadata.json').relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==h for p,h in protected.items());dump(D/'publication-paths.json',sorted(paths));print(json.dumps({'status':'CURRENT_INPUTS_UPDATED','theory_families':25,'remaining':20,'tranche_sha256':sha(tranche_path),'owned_paths':len(paths)}))
