"""Update current pending metadata and planning after exact packet application."""
from pathlib import Path
import hashlib,json,re,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent;O=R/'report/data/next-theory-im02-integration'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
paths=set(json.loads((D/'publication-paths.json').read_text()))
def put(rel,s):
    p=R/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s);paths.add(rel)
tr=R/'report/data/measured-topic-extension/tranche.json';t=json.loads(tr.read_text())
before_admissions=json.dumps(t['admissions'],sort_keys=True)
for key in ['bt01-sparse-residual-transport','im03-concave-resource-projections','jc06-low-resource-rank-products','jc08-onecore-submodular-mincut']:
    assert not any(x['topic_id']==key for x in t['pending'])
    t['pending'].append({'topic_id':key,'solvers':{'discopt':'deferred','scip':'deferred'}})
next(x for x in t['pending'] if x['topic_id']=='jc04-shared-scalar-graphs')['solvers']['scip']='qualified-unmeasured'
assert json.dumps(t['admissions'],sort_keys=True)==before_admissions
put(str(tr.relative_to(R)),json.dumps(t,indent=2)+'\n')
pin=sha(tr);p=R/'report/tools/measured_extension.py';s=p.read_text()
s=re.sub(r"TRANCHE_SHA256 = '[0-9a-f]{64}'","TRANCHE_SHA256 = '"+pin+"'",s)
s=s.replace('# Root changes this pin only after reviewing the exact new DATA admissions.','# Root pins exact reviewed tranche metadata, including any new DATA admissions.')
put(str(p.relative_to(R)),s)
old=json.loads((R/'report/data/growth-cutoff-r2-integration/work-remaining.json').read_text())
leaves={r['family']:r['report_leaf']['path'] for r in old['families'] if r['full_report_theory_packet']}
leaves.update(BT01='report/chapters/evidence/sparse-residual-transport.tex',
              IM03='report/data/im03-jc06-jc07-theory/packets/IM03/report-theory.tex',
              JC06='report/data/im03-jc06-jc07-theory/packets/JC06/report-theory.tex',
              JC08='report/chapters/evidence/onecore-submodular-mincut.tex')
assert len(leaves)==21
ports={('JC03','discopt'),('JC02','discopt'),('JC02','scip')};authorized={('IM02','discopt'),('JC04','scip')}
rows=[]
for original in old['families']:
    r={k:v for k,v in original.items() if k not in ['ports','report_leaf','full_report_theory_packet']};ident=r['family'];r['full_report_theory_packet']=ident in leaves;r['ports']={}
    if ident in leaves:r['report_leaf']={'path':leaves[ident],'sha256':sha(R/leaves[ident])}
    for solver in ['discopt','scip']:
        pair=ident,solver;r['ports'][solver]='accepted_measured_OFF' if pair in ports else 'separate_authorized_investigation_without_accepted_measurement' if pair in authorized else 'reviewed_family_without_accepted_measurement' if ident in leaves else 'family_theory_source_packet_not_completed_here'
    rows.append(r)
categories=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
per={solver:{c:sum(r['ports'][solver]==c for r in rows) for c in categories} for solver in ['discopt','scip']}
assert tuple(per['discopt'].values())==(2,1,18,24) and tuple(per['scip'].values())==(1,1,19,24)
counts={'inventory_families':45,'completed_report_theory_packets':21,'remaining_family_theory_source_packets':24,'conditional_first_port_slots':90,'accepted_measured_ports':3,'authorized_unmeasured_investigations':2,'other_unmeasured_ports_in_reviewed_families':37,'port_slots_in_remaining_families':48,'per_solver':per}
data={'schema':2,'scope':'Current planning checkpoint, separate from the original20-topic campaign; completed theory is not code or speed approval.','counts':counts,'families':rows,'accepted_first_admissions':old['accepted_first_admissions'],'original_roadmap_sha256':sha(R/'report/chapters/theory-roadmap.tex'),'book_R2':'Accepted same-feature source successor OFF; adds one source-specific observation, no first port or family.','not_a_PR_commitment':'The87slots without accepted first-port measurements are conditional possibilities, including existing pilots and possible deferrals. No engineering-week or speed forecast follows.'}
put('report/data/next-theory-im02-integration/work-remaining.json',json.dumps(data,indent=2)+'\n')
put('report/chapters/evidence/current-work-remaining.tex',r'''\section{Current work remaining in the 45-family inventory}
\label{sec:current-work-remaining}
This planning checkpoint is separate from the original 20-topic campaign.
The current report contains complete reviewed theory/source packets for 21
of the 45 families: BT01, BT03, BT04, BT05, BT12; JC02, JC03, JC04,
JC05, JC06, JC07, JC08, JC09; DC08; IM02, IM03, IM04, IM06, IM07,
IM10; and OT02. The remaining 24 lack a completed current full packet
here. Completed packets can still conclude source/cost deferral.

The three accepted first ports are Discopt book/star and both quadratic-path
ports, all OFF. Book R2 is an accepted later source of the same feature;
it adds neither a family nor a first port. The following categories are
disjoint and count at most one first port per solver per family.
\begin{center}\small
\begin{tabular}{p{.58\linewidth}rrr}
\hline
Inventory category & Discopt & SCIP & Total\\
\hline
Accepted measured first ports & 2 & 1 & 3\\
Authorized investigations without accepted measurements
(Discopt IM02 and SCIP JC04) & 1 & 1 & 2\\
Other ports in reviewed families without accepted measurements & 18 & 19 & 37\\
Port slots in the 24 remaining families & 24 & 24 & 48\\
\hline
Conditional first-port ceiling & 45 & 45 & 90\\
\hline
\end{tabular}
\end{center}
Thus 39 port slots in documented families still lack accepted measurements.
These are not promised implementations or new PRs. Real source reach,
existing native consequences, numerical authority, ownership and total
cost can rule out a port. The 87 unmeasured slots include current pilots
and many possible deferrals; they are not 87 additional coding tasks.
No engineering-week or speed forecast is inferred. Source-specific
revisions and engineering repairs do not increase these family counts.
The exact classifications and 21 author-leaf hashes are in
\path{data/next-theory-im02-integration/work-remaining.json}.
''')
# Current summary prose is not a frozen scientific body. Preserve the original
# proposal wrappers before removing their application-time pending language.
for name in ['concave-resource-projections','low-resource-rank-products']:
    p=R/f'report/chapters/{name}.tex';archive=O/'root-preserved-proposals'/p.name;archive.parent.mkdir(exist_ok=True);shutil.copyfile(p,archive);paths.add(str(archive.relative_to(R)))
    s=p.read_text();start=s.index('The current proposal is bound');end=s.index('A separate explicit ROOT release')
    s=s[:start]+'The proposal was captured against report commit \\texttt{9b332a9}.\nActual integration authority is recorded in this publication\'s ROOT gate\nat \\path{data/next-theory-im02-integration/root-integration.json}.\n'+s[end:]
    put(str(p.relative_to(R)),s)
tail=r'''The original 20-topic/40-implementation campaign remains preserved history.
Both quadratic-path R1 decisions remain OFF. Book/star now retains its R1
OFF decision and a separately accepted repaired-source R2 OFF decision.
The current work inventory in Chapter~\ref{ch:development-status} records
21 complete theory/source families and the remaining conditional ports.
Discopt IM02 has complete unaccepted results; SCIP JC04 has a qualified
pilot and a dispatched comparison. Their DATA and performance gates remain
separate. No isolated gains are pooled.
'''
for name in ['introduction','features','final']:
    p=R/f'report/chapters/{name}.tex';s=p.read_text();marker='The original 20-topic/40-implementation campaign and book R1 checkpoint\n';assert s.count(marker)==1
    put(str(p.relative_to(R)),s[:s.index(marker)]+tail)
put('report/chapters/development-status.tex',r'''\chapter{Current development and qualification status}
\label{ch:development-status}
The main registry contains 22 measured mathematical topics and 43 solver
implementations, with 13 ON and 30 OFF recommendations. These are
source-specific judgments, not runtime default changes or merged code.
The original campaign and all accepted source epochs remain preserved.
The following checkpoint concerns the separate 45-family inventory.

\section{Accepted source-specific observations}
Discopt book R1 and both quadratic-path ports remain accepted OFF. The
repaired Discopt book source \texttt{c16c3f43}, run \texttt{41010901828}, now
has two fresh official DATA PASS reviews and a ROOT OFF judgment without
override. Its unexplained completion losses and adverse quality/cost
evidence remain in the owning book chapter. Nothing attributes a timing
change between separate candidates to the numerical-refusal repair.

The reviewed source-history mechanism appends one same-feature successor
while preserving R1 source \texttt{e6e0e0e8}, its original receipt, evidence
and event. There are four accepted extension measurements and three first
ports. The matrix has 65 records and the ledger 76 rows; main topic,
implementation and recommendation counts do not change. The existing
ordered history supports this successor suffix. A later first admission
requires a separately reviewed migration before interleaving new events.

\section{Qualified pilots without accepted speed judgments}
Discopt IM02 is qualified at \texttt{90d0dd45}, PR~27, default OFF.
Run \texttt{41036228871} completed on the exact source and option. Its
complete unaccepted results, all adverse cases and source/process limits
follow the original theory and implementation in the IM02 chapter.
Official DATA reviews and ROOT performance judgment remain NOT STARTED.
A stronger numerical target bound does not establish server activation,
causality, an original optimum or speed. The scalar-consumer alternative
remains a separate source/ownership/cost hypothesis, not implemented code.

SCIP JC04 is qualified at \texttt{8cb28986}, PR~32, default OFF, using
\texttt{separating/sharedscalar/enabled=TRUE}. Exact native row acceptance
and application, repeated nonbinding OFF controls and two whole-source
reviews passed. ROOT's independent preflight passed after correcting the
PR's baseline/cohort description. Full1609/60-second/24-auto comparison
\texttt{41048856763} was dispatched at 11:32:56 UTC on 30 October 2026;
its initial status was in progress. No outcome, full activation census,
DATA acceptance or speed judgment is inferred. The local adverse bound
observation stays visible. The full implementation follows its JC04 theory.

\section{New theory and native evidence}
BT01's corrected R2 theory packet passed two fresh whole-final reviews after
the first candidate's seal-validation failure. Complete residual transport,
numeric/source/invalidation contracts and the failed history are retained;
both native source/cost gates remain deferred. IM03's capped minima and
safe projection hulls have no qualified official source in the bounded
screen. JC06's retained directions fail the forest/sign gates. JC08's
conditional min-cut optimizer has no consequential native target established;
its authenticated small source uses the simpler endpoint case. These are
completed investigations, not implementation or speed approvals.

The later JC07 diagnostic independently confirms the small diagonal support
and epigraph alternative, but the inspected facilities do not supply the
complete current LP query and owner map. Acquisition remains deferred;
no redundancy or absence conclusion follows. The IM06 exact-input default
observation finds that existing propagation already supplies nearly all
proposed strength at the captured consumers. A dedicated projection port
is not justified by that evidence. Counterfactual gap, inference cost and
solve-speed benefit were not measured.

OT02 retains its earlier source/build deferral and the complete later
checked-dyadic/directed-price diagnostic. The smaller arithmetic path
avoids the unavailable rational facility, but production source discovery,
transformed mapping and a legal native bound consumer remain unqualified.
ROOT must separately release and review any bounded implementation.
The remaining completed packets retain their individual per-solver deferrals,
failed observations and unresolved costs. Finite source screens establish
neither global absence nor that the existing native solver is redundant.

\input{chapters/evidence/current-work-remaining}

\section{Clock qualification and separate upstream repair}
The dated clock chapter preserves the old deterministic 600-second records
and 16 replacement observations with actual future deadlines, source-specific
native binaries and nonbinding budgets. It does not rewrite historical DATA
or claim every old case skipped seed work. Ordinary benchmark workers do
not enable deterministic mode.

The separate seed-call repair is published unmerged in Discopt PR~28 at
\texttt{fd23b564}, with 32 new passing regressions and two whole-source
reviews. Its full implementation record is a separate engineering component
linked from the clock chapter; the frozen engineering archive is unchanged.
The similar continuous-multistart duration/deadline concern remains outside
that completed repair. No baseline, tag, benchmark default mode or runtime
feature default changed, and no merge is authorized.
''')
put('report/README.md',(R/'report/README.md').read_text()+'''
The current follow-up checkpoint completes 21 of the 45 theory/source
families. It adds the accepted repaired book R2 OFF successor, full unaccepted
IM02 results, qualified/dispatched SCIP JC04, and later native diagnostics.
The source/measurement gates and remaining work are in the current development
status chapter. The separate seed repair is engineering implementation
evidence, with no merge or baseline/default change.
''')
shutil.copyfile(Path(__file__),O/'update-current.py');paths.add(str((O/'update-current.py').relative_to(R)))
(D/'publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'CURRENT_METADATA_UPDATED','tranche_sha256':pin,'full_theory_families':21,'remaining':24,'owned_paths':len(paths)}))
