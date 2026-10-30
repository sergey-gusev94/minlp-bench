from pathlib import Path
import json
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=Path(__file__).parent
owned=set(json.loads((D/'publication-paths.json').read_text()))
def edit(name,old,new):
 p=R/name;s=p.read_text();assert s.count(old)==1,(name,old);p.write_text(s.replace(old,new));owned.add(name)
edit('report/chapters/development-status.tex','26 complete theory/source families and 19 remaining.','27 complete theory/source families and 18 remaining.')
edit('report/chapters/development-status.tex',r'''A bounded Discopt source-certificate pilot is the
current hypothesis after this report's final gate and a separate release.''',r'''The published b883 actual-report gate preceded ROOT's separate bounded
Discopt source-certificate implementation release. That task is still in
progress and its outputs are outside this report's frozen evidence. The
release supplies permission, not native qualification. SCIP's source/cost
and payoff disposition remains independent.''')
edit('report/chapters/development-status.tex',r'''The fuller centered cubic localizers already appear in the accepted theory.
The fixed-row pilot did not test them. Any stronger-row follow-up needs its
own incremental-strength, numerical, lifecycle and total-cost evidence;
it does not change this source's OFF decision. Discopt remains independently
source/cost deferred for this family.''',r'''The complete centered cubic diagnostic now follows in the theory owner.
It checks all 1,560 finite method outcomes and their actual exported bytes.
Centered rows can distinguish a query from its own two fixed rows, but both
saved queries violate other fixed rows. They do not establish added strength
after the full fixed-row baseline, native acceptance or speed. A separate
observation-only acquisition task seeks an authentic post-fixed-row LP
checkpoint; its outputs are outside this report's frozen evidence. The
fixed-source OFF decision and Discopt's independent source/cost deferral
remain unchanged.''')
edit('report/chapters/development-status.tex',r'''OT02's latest bounded native investigation qualified neither a full source
recognizer nor a legal bound consumer and created no production change or PR.
Its offline checks and read/transform/reset observations remain deferral
evidence. A separate independent stopping audit found authentic difficult
baseline work and an existing indexed discovery route; ROOT releases one
further bounded native engineering attempt under the already accepted F1
price proof. The prior flags remain false. A future candidate still needs
complete source, cost, arithmetic, ownership and actual ON/OFF qualification,
two fresh whole-source reviews and a separate experiment gate.''',r'''OT02's earlier failed native attempts remain dated deferral evidence.
The later SCIP continuation qualifies a complete bounded original
F1 recognizer and legal directed bound consumer at \texttt{d0faf8be},
unmerged PR~33, default OFF. Native activation, controls, cost guards and
two fresh whole-source reviews passed. The stored cap is
$1.2020200000000016$, weaker than the separate historical eight-CW cap;
it supplies neither an optimum nor an incumbent. Discopt remains
independently deferred. Full comparison \texttt{41097288193} completed,
and all five original artifacts and complete preliminary intake are sealed.
The results are UNACCEPTED pending full results-report integration, fresh
DATA reviews and ROOT judgment. Local qualification does not establish
server activation or speed. The owning chapter retains the earlier queue
snapshot as history and dates this completed-intake boundary separately.

OT04 adds the complete safe ray-normalization derivation, numerical return
and export contracts, exact retained-ray checks and improvement assessment.
All 371 retained rays and earlier failures are preserved. The tested scaling
changes recovered no native cut. AB5 intersection cuts are disabled by
default; current-route usefulness and cost remain unqualified separately for
SCIP and Discopt. Both ports are deferred. This mathematical packet adds
one documented family and no measured implementation or speed claim.''')
p=R/'report/chapters/evidence/current-work-remaining.tex'
p.write_text(r'''\section{Current work remaining in the 45-family inventory}
\label{sec:current-work-remaining}
This inventory is separate from the original 20-topic campaign. Complete
reviewed theory/source packets cover 27 of the 45 families: BT01,
BT02, BT03, BT04, BT05, BT10, BT12; JC01, JC02, JC03, JC04, JC05, JC06,
JC07, JC08, JC09; DC08; IM02, IM03, IM04, IM06, IM07, IM08, IM10;
OT02, OT04 and OT05. Eighteen families lack a completed current full packet
here. Completed theory can still conclude source/cost deferral.

The five admitted first ports are Discopt book/star, both quadratic-path
ports, Discopt IM02 and SCIP JC04, all OFF. Book R2 adds a later source
measurement of the same feature, with no extra family or first port.
The categories below are disjoint; each family contributes at most one first
slot per solver. A completed but unaccepted experiment is still outside the
accepted-measurement category.
\begin{center}\small
\begin{tabular}{p{.58\linewidth}rrr}
\hline
Inventory category & Discopt & SCIP & Total\\
\hline
Admitted measured first ports & 3 & 2 & 5\\
Qualified port without accepted measurement & 0 & 1 & 1\\
Other ports in reviewed families without accepted measurements & 24 & 24 & 48\\
Port slots in the 18 remaining families & 18 & 18 & 36\\
\hline
Conditional first-port ceiling & 45 & 45 & 90\\
\hline
\end{tabular}
\end{center}
The qualified slot is SCIP OT02 at \texttt{d0faf8be}. Its completed run
\texttt{41097288193} awaits full results-report integration, official DATA
reviews and ROOT judgment. This category does not mean that no experiment
has run. The 48 other slots in documented families still lack accepted
measurements. Native deferrals and ongoing permission-only tasks remain
within those slots until their separate gates pass.

The 85 conditional slots without accepted first measurements are not promised
implementations or PRs. They include possible deferrals. Existing native
consequences, source ownership, numerical authority, acquisition and full
solve cost can rule out a port. No engineering-week or speed forecast follows.
Source revisions, engineering repairs and the compact IM02 follow-up do not
increase the family or first-port counts. All 45 classifications and exact
scientific-leaf bindings are retained in
\path{data/three-component-integration-b883/work-remaining.json}.
The preceding b883 26-family plan remains unchanged as a dated checkpoint.
''')
owned.add(p.relative_to(R).as_posix())
edit('report/chapters/introduction.tex',r'''Chapter~\ref{ch:development-status} records 26 complete notes families
and 19 remaining. Native source/cost gates remain independent. JC01's
direct source certificate, the compact IM02 theory and bounded OT02
continuation establish no native speed result. No isolated gains are pooled.''',r'''Chapter~\ref{ch:development-status} records 27 complete notes families
and 18 remaining. Native source/cost gates remain independent. SCIP OT02
has a qualified default-OFF source and a completed comparison whose results
remain UNACCEPTED. JC01's direct source certificate, the compact IM02
theory, the full OT04 ray-normalization packet and the centered JC04
diagnostic establish no native speed result. No isolated gains are pooled.''')
edit('report/chapters/introduction.tex',r'''checkpoint; the current theory total includes JC01 and is 26. Its original
source-specific measurement and OFF recommendation are unchanged.''',r'''checkpoint. The retained SCIP JC04 first-admission discussion records the
later b883 26-family checkpoint. The current theory total includes JC01
and OT04 and is 27. Both source-specific measurements, OFF recommendations,
original admission receipts and earlier plans remain unchanged.''')
edit('report/README.md',r'''Complete reviewed theory/source packets cover 26 of the 45 inventory families;
19 remain. The IM08, BT02, BT10, OT05 and new JC01 chapters retain independent
native source/cost deferrals. JC01 additionally has a reviewed direct source
certificate; native recognition, consumer and full cost remain unqualified.
SCIP JC04 retains all four unexplained completion losses and all 331 adverse
cases. OT02's completed
native attempt remains deferred, with a separate bounded continuation released
following the stopping audit. The compact IM02 reformulation is theory work only.
[Current status](chapters/development-status.tex) and the
[actual integration record](data/jc01-certificate-integration-636ec01/root-integration.json)
keep those gates separate. No PR is merged and defaults/baselines/tags are unchanged.''',r'''The current draft contains complete reviewed theory/source packets for 27 of
45 inventory families, with 18 remaining. The published b883 gate below still
binds its earlier 26-family subject; this draft needs two fresh whole-report
reviews before publication. OT04 adds the full ray-normalization theory and
separate native deferrals. The complete centered JC04 diagnostic establishes
no full post-fixed-row strength or native speed; its fixed-source OFF decision,
four unexplained completion losses and 331 adverse cases remain unchanged.

SCIP OT02 now has a qualified default-OFF source at `d0faf8be`, unmerged PR33,
and completed run `41097288193`. Its sealed intake remains UNACCEPTED pending
full results-report integration, fresh official DATA reviews and ROOT judgment.
Local qualification does not establish server activation. The compact IM02
reformulation remains theory work. JC01's direct certificate has a separate
ongoing Discopt implementation task after the published b883 gate; its permission
is not native qualification. SCIP remains independently deferred.
[Current status](chapters/development-status.tex), the
[new draft plan](data/three-component-integration-b883/work-remaining.json) and
the [published b883 gate](data/jc01-certificate-integration-636ec01/root-integration.json)
keep these boundaries separate. No PR is merged; defaults, baselines and tags
remain unchanged.''')
edit('report/README.md',r'''The current follow-up checkpoint has 26 complete theory/source families.
Its actual report gate binds the IM02 and SCIP JC04 OFF admissions, complete
results, JC01 source-certificate theory, separate deadline repair and new
mathematical packets. Additional
source/cost and experimental gates remain separate.''',r'''The published b883 checkpoint has 26 complete theory/source families.
Its actual report gate binds the IM02 and SCIP JC04 OFF admissions, complete
results, JC01 source-certificate theory, separate deadline repair and earlier
mathematical packets. The current 27-family draft adds OT04, qualified OT02
implementation evidence and the complete centered JC04 diagnostic. It still
requires its own actual-report gate. Native and experimental gates remain
separate.''')
p=R/'report/chapters/nuclear-root-bounds.tex'
p.write_text(p.read_text()+r'''
\section{Completed comparison: preliminary intake boundary}
\label{sec:ot02-completed-preliminary-boundary}
Run \texttt{41097288193} later completed successfully. ROOT preserved all
five canonical artifacts. The sealed intake reconciles their complete raw
records, CSV, summaries, calculator replay and exact reused corrected BASE.
Its receipt is bound separately in the current integration record. The queue
snapshot above retains its earlier date and meaning. This is a completed
comparison with UNACCEPTED results, not an accepted performance assessment.
Full results-report integration, fresh whole-DATA reviews, separate ROOT
judgment and the actual-report publication gate remain pending. No measured
registry, ledger, recommendation or runtime-default event follows here.
''');owned.add(p.relative_to(R).as_posix())
p=R/'report/chapters/coverage-appendix.tex'
p.write_text(p.read_text()+r'''
\paragraph{OT04 ray normalization.}
The complete reviewed ray-normalization theory is now retained in
Chapter~\ref{ch:quadratic-intersection-ray-normalization}. None of the 371
retained rays yielded a newly recovered native cut in the tested checks.
Frozen AB5 disables intersection cuts by default; enabled historical dumps
do not establish current default-route reach. SCIP and Discopt ports remain
independently deferred. The centered JC04 diagnostic likewise establishes
neither a complete post-fixed-row gap nor a native centered-row speed gain.
''');owned.add(p.relative_to(R).as_posix())
# Keep the completed intake controls as explicit context, without importing its
# unaccepted numerical evidence into an accepted registry or decision.
import shutil,hashlib
src=Path('/home/sgusev/work/minlp-theory-speed-20261030/benchmarks/scip-ot02-41097288193')
N=R/'report/data/three-component-integration-b883'
for name in ['ready.json','seal.json','canonical-manifest.json']:
 dst=N/'completed-intake-boundary'/name;dst.parent.mkdir(parents=True,exist_ok=True);assert not dst.exists();shutil.copyfile(src/name,dst);owned.add(dst.relative_to(R).as_posix())
# Correct chapter label in the added coverage text from its actual owner.
owner=(R/'report/chapters/quadratic-intersection-ray-normalization.tex').read_text()
import re
label=re.search(r'\\label\{([^}]+)\}',owner).group(1)
p=R/'report/chapters/coverage-appendix.tex';p.write_text(p.read_text().replace('ch:quadratic-intersection-ray-normalization',label))
(D/'publication-paths.json').write_text(json.dumps(sorted(owned),indent=2)+'\n')
shutil.copyfile(Path(__file__),N/'update-context.py');owned.add((N/'update-context.py').relative_to(R).as_posix())
(D/'publication-paths.json').write_text(json.dumps(sorted(owned),indent=2)+'\n')
print(json.dumps({'updated_contexts':True,'owned_paths':len(owned),'accepted_decision_layers_changed':False}))
