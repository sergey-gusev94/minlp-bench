"""Planning accounting only: reviewed theory is not a ready coding backlog."""
from pathlib import Path
import hashlib,json,re
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report')
road=R/'report/chapters/theory-roadmap.tex'
families=dict(re.findall(r'\\paragraph\{([A-Z]{2}\d{2}): ([^}]*)\}',road.read_text()));assert len(families)==45
slugs={'BT03':'bt03-objective-stopping','BT04':'pform-batch-screens','BT05':'coupled-pq-repair','BT12':'integer-cutoff-events','JC04':'shared-scalar-graphs','JC05':'jc05-pump-localizers','JC07':'budget-star-support','JC09':'late-jc09-reviewed','DC08':'onoff-resource-approximation','IM02':'onehot-transport-monge','IM04':'curvature-allocation','IM06':'nonsteady-growth-chains','IM07':'late-im07-reviewed','IM10':'onoff-star-certificate','OT02':'nuclear-root-bounds'}
leaves={key:'report/chapters/evidence/'+slug+'.tex' for key,slug in slugs.items()}
leaves.update(JC02='report/topics/theory/quadratic-path-cuts.tex',JC03='report/topics/theory/book-star-cuts.tex');assert len(leaves)==17
tranche=json.loads((R/'report/data/measured-topic-extension/tranche.json').read_text())
accepted={e['feature'] for e in tranche['admissions']};assert accepted=={'discopt-book-star-cuts','discopt-quadratic-path-cuts','scip-quadratic-path-cuts'}
ports={('JC03','discopt'),('JC02','discopt'),('JC02','scip')};authorized={('IM02','discopt'),('JC04','scip')}
rows=[]
for ident,title in families.items():
    row={'family':ident,'title':title,'full_report_theory_packet':ident in leaves,'ports':{}}
    if ident in leaves:
        p=R/leaves[ident];assert p.is_file();row['report_leaf']={'path':leaves[ident],'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
    for solver in ['discopt','scip']:
        pair=(ident,solver)
        row['ports'][solver]='accepted_measured_OFF' if pair in ports else 'separate_authorized_investigation_without_accepted_measurement' if pair in authorized else 'reviewed_family_without_accepted_measurement' if ident in leaves else 'family_theory_source_packet_not_completed_here'
    rows.append(row)
counts={'inventory_families':45,'completed_report_theory_packets':17,'remaining_family_theory_source_packets':28,'conditional_first_port_slots':90,'accepted_measured_ports':3,'authorized_unmeasured_investigations':2,'other_unmeasured_ports_in_reviewed_families':29,'port_slots_in_remaining_families':56}
categories=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
per_solver={solver:{category:sum(row['ports'][solver]==category for row in rows) for category in categories} for solver in ['discopt','scip']}
assert tuple(per_solver['discopt'].values())==(2,1,14,28)
assert tuple(per_solver['scip'].values())==(1,1,15,28)
counts['per_solver']=per_solver
assert 17+28==45 and 3+2+29+56==90 and 2+29==2*17-3
out={'schema':1,'scope':'Planning checkpoint of the 45-family next-campaign inventory; original 20-topic campaign is separate. Full report theory acceptance, code/source qualification, measurement acceptance and ON advice are different.','counts':counts,'families':rows,'accepted_first_admissions':sorted(accepted),'original_roadmap_sha256':hashlib.sha256(road.read_bytes()).hexdigest(),'not_a_PR_commitment':'The 87 slots without accepted measurements are conditional possibilities. Source reach, native overlap, arithmetic/ownership and cost gates can reject a port; existing PRs or source revisions are not new families. No engineering-week or speed forecast follows.','pending_R2':'Same existing book feature/source epoch, adds no first port or accepted measurement here.','current_implementation_authorizations':'Discopt IM02 and SCIP JC04; exact qualification/dispatch state is documented separately, not inferred from this planning table.'}
O=R/'report/data/growth-cutoff-r2-integration';O.mkdir(parents=True,exist_ok=True);(O/'work-remaining.json').write_text(json.dumps(out,indent=2)+'\n')
tex=r'''\section{Current work remaining in the 45-family inventory}
\label{sec:current-work-remaining}
This is a planning checkpoint for the next-campaign inventory, separate
from the original 20 measured mathematical topics. This publication
contains complete reviewed theory/source packets for 17 of its 45 families:
BT03, BT04, BT05, BT12; JC02, JC03, JC04, JC05, JC07, JC09; DC08;
IM02, IM04, IM06, IM07, IM10; and OT02. The other 28 do not yet have a
completed current full packet in this report. A preliminary source scan
does not count as that completion, and a completed packet can still
recommend source/cost deferral.

The three accepted source-specific measurements are Discopt book/star and
the two quadratic-path ports, all OFF. The repaired book R2 observation is
a later source epoch of the same feature, with acceptance still pending.
It is not a new family or first port. The following port-slot categories
are disjoint and use at most one first port per solver per family.
\begin{center}
\begin{tabular}{p{.58\linewidth}rrr}
\hline
Inventory category & Discopt & SCIP & Total\\
\hline
Accepted measured first ports & 2 & 1 & 3\\
Separately authorized investigations without accepted measurements
(Discopt IM02 and SCIP JC04) & 1 & 1 & 2\\
Other ports in reviewed families without accepted measurements & 14 & 15 & 29\\
Port slots in the 28 remaining families & 28 & 28 & 56\\
\hline
Conditional first-port ceiling & 45 & 45 & 90\\
\hline
\end{tabular}
\end{center}

Thus 31 port slots in documented families still lack accepted
measurements, and 28 families need their current theory/source
investigation completed. These are not counts of promised implementations
or new PRs: real source reach, existing native consequences, arithmetic,
ownership and total cost decide whether each port merits code. A valid
theorem or a completed local implementation supplies no ON advice.
The 87 slots without accepted measurements include already authorized or
locally implemented work and many possible deferrals; they are not 87
additional coding tasks. No engineering-week or speed forecast is inferred.

The near-term priority is to finish native qualification and complete-solve
measurement on the strongest admitted sources. Exact-input Chakra bound
readback, the JC07 small diagonal follow-up and the conditional OT02 dual
certificate have concrete narrower questions. Larger response/session,
general conic and full-precomputation engines remain behind source and
cost evidence. The exact family/port classifications and source hashes
are in \path{data/growth-cutoff-r2-integration/work-remaining.json}.
'''
p=R/'report/chapters/evidence/current-work-remaining.tex';p.write_text(tex)
status=R/'report/chapters/development-status.tex';s=status.read_text()
if '\\input{chapters/evidence/current-work-remaining}' not in s:
    s+='\n\\input{chapters/evidence/current-work-remaining}\n';status.write_text(s)
paths=set(json.loads((B/'report-batch-next/publication-paths.json').read_text()));paths.update([str(p.relative_to(R)),str((O/'work-remaining.json').relative_to(R))]);
script=O/'work_remaining.py';script.write_bytes(Path(__file__).read_bytes());paths.add(str(script.relative_to(R)));(B/'report-batch-next/publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n')
print(json.dumps({'status':'PLANNING_TABLE_ADDED','reviewed_families':17,'remaining_families':28,'accepted_measured_ports':3,'conditional_port_ceiling':90}))
