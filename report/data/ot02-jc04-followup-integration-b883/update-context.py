"""Update ROOT-owned current prose after exact proposal application."""
from pathlib import Path
import json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;N=R/'report/data/ot02-jc04-followup-integration-b883';owned=set(json.loads((D/'publication-paths.json').read_text()))
def edit(name,old,new):
 p=R/name;s=p.read_text();assert s.count(old)==1,(name,old);p.write_text(s.replace(old,new));owned.add(name)
edit('report/chapters/development-status.tex',r'''A separate
observation-only acquisition task seeks an authentic post-fixed-row LP
checkpoint; its outputs are outside this report's frozen evidence. The
fixed-source OFF decision and Discopt's independent source/cost deferral
remain unchanged.''',r'''The authentic first post-one-row LP checkpoint has now been acquired
twice with matching ordinary controls. The complete source, primal, rows,
bounds, maps, native chronology, all five methods and costs are preserved.
Thirteen significant centered directions survive on triples satisfying
their own fixed pair; 41 fixed gaps elsewhere remain. Full-family implication
is unknown. Native centered publication and speed remain unqualified. The
fixed-source OFF decision and Discopt's independent source/cost deferral
remain unchanged. The next conditional SCIP hypothesis is to select an
existing fixed row by finite native efficacy over the eligible bounded
prefix. It keeps the existing cumulative caps and one-row latch. The saved
offline winner is not the actual first-callback winner. ROOT's actual-report
publication gate and separate code release still precede that pilot.''')
edit('report/chapters/development-status.tex',r'''The results are UNACCEPTED pending full results-report integration, fresh
DATA reviews and ROOT judgment. Local qualification does not establish
server activation or speed. The owning chapter retains the earlier queue
snapshot as history and dates this completed-intake boundary separately.''',r'''The complete results exposition, full paired cost/status/node and fixed-limit
quality tables, original adverse/favorable registers, process failures,
source costs and provenance now appear in the owning chapter and its data.
The results are UNACCEPTED pending fresh official DATA reviews and ROOT
judgment. Local qualification does not establish server activation or speed.
The owning chapter retains its earlier queue and intake statements as dated
checkpoints. The static cost audit identifies no concrete correctness bug
or demonstrated material production optimization; it does not establish
why the comparison failed to improve completed solves.''')
edit('report/chapters/evidence/current-work-remaining.tex',r'''\texttt{41097288193} awaits full results-report integration, official DATA
reviews and ROOT judgment.''',r'''\texttt{41097288193} now has a complete unaccepted results report; official
DATA reviews and ROOT judgment remain pending.''')
edit('report/chapters/evidence/current-work-remaining.tex',r'''\path{data/three-component-integration-b883/work-remaining.json}.''',r'''\path{data/ot02-jc04-followup-integration-b883/work-remaining.json}.''')
edit('report/chapters/introduction.tex',r'''has a qualified default-OFF source and a completed comparison whose results
remain UNACCEPTED.''',r'''has a qualified default-OFF source and a complete results report whose
comparison remains UNACCEPTED.''')
edit('report/chapters/final.tex',r'''has a qualified default-OFF source and a completed comparison with results
still UNACCEPTED.''',r'''has a qualified default-OFF source and a complete results report whose
comparison remains UNACCEPTED.''')
p=R/'report/chapters/development-status.tex';p.write_text(p.read_text()+r'''
\section{Current integration and retained capture-time statements}
The complete OT02 results and JC04 native acquisition are included in this
combined subject. Their private-proposal, unaccepted, earlier registry and
report-pending sentences retain their original capture-time meanings.
The matrix, append-only ledger and separate ROOT gate control current
admissions; no result or code permission is inferred from a packet vote.
All earlier plans, gates, official DATA, accepted mapped layers and exact
scientific bodies remain unchanged. The combined custody record is
\path{data/ot02-jc04-followup-integration-b883/ROOT-application.json}.
The later official DATA decision and final actual-report publication gate
remain separate authority. No PR is merged and no runtime default, tag or
baseline moves.
''');owned.add(p.relative_to(R).as_posix())
p=R/'report/README.md';s=p.read_text();old='''The current draft contains complete reviewed theory/source packets for 27 of
45 inventory families, with 18 remaining. The published b883 gate below still
binds its earlier 26-family subject; this draft needs two fresh whole-report
reviews before publication.''';new='''This combined subject contains complete reviewed theory/source packets for
27 of 45 inventory families, with 18 remaining. The published b883 gate below
binds its earlier 26-family subject. This combined subject requires its own
two fresh whole-report PASS reviews before publication; packet and preliminary
readback votes cannot replace them.''';assert s.count(old)==1;s=s.replace(old,new)
old='''and completed run `41097288193`. Its sealed intake remains UNACCEPTED pending
full results-report integration, fresh official DATA reviews and ROOT judgment.''';new='''and completed run `41097288193`. Its complete results report, full paired and
quality tables, original registers, exceptional process evidence and source-cost
investigation are now included. The results remain UNACCEPTED pending fresh
official DATA reviews and ROOT judgment.''';assert s.count(old)==1;s=s.replace(old,new)
old='''[new draft plan](data/three-component-integration-b883/work-remaining.json) and''';new='''[combined plan](data/ot02-jc04-followup-integration-b883/work-remaining.json) and''';assert s.count(old)==1;s=s.replace(old,new)
anchor='''remain unchanged.

[Budget-star support]''';replacement='''remain unchanged.

JC04's authentic first post-one-row LP acquisition is now documented in full.
It closes that acquisition gap while retaining the full-family implication,
native centered publication and speed limits. A conditional bounded fixed-row
selection attempt follows the actual-report gate and a separate code release.
The [combined custody record](data/ot02-jc04-followup-integration-b883/ROOT-application.json)
and [recovery guide](data/ot02-jc04-followup-integration-b883/README.md) distinguish
archived private-preimage tools from current validation. Earlier capture-time
pending/count statements are preserved rather than silently rewritten.

[Budget-star support]''';assert s.count(anchor)==1;s=s.replace(anchor,replacement);p.write_text(s);owned.add('report/README.md')
# Clarify archival tool roles and immutable handoff-control locations without
# editing any sealed private README, script, manifest or scientific leaf.
text='''This is ROOT's combined custody namespace for the full unaccepted OT02 results and authentic JC04 post-fixed checkpoint. Its exact application record and original transport map preserve both complete private proposals. No file here is an official DATA vote, speed judgment or code release unless a later explicit authority says so.\n\nThe original eight OT02 controls excluded from the author's install list are retained under ot02-private-controls/, including application-manifest.json, seal.json, ready.json, exact owner suffix/postimage, duplicate staged README and final self-check records. Every other original private path resolves through private-originals-transport.json to its installed bytes. JC04's uninstalled controls, support, preview and original owner postimage are likewise retained under jc04-private-controls/. This custody is immutable history, not mutable report status.\n\nArchival author verify.py --sealed and verify-proposal.py checks require their original private layout and frozen pre-application owner/source/index state. Retain them as exact preparation evidence; they are not validators of a legitimately changed current report. The original private proposals remain at their recorded local paths. After application, use ROOT's current validation and the exact transport mappings, not a weakened old guard.\n\nFor lossless installed JC04 evidence recovery, its data verifier's default mode authenticates its complete storage without private preimages. Use --report-root with the repository containing the pinned prior archive. Add --originals only against the original frozen private-preimage state. --recover or --historical emits authenticated bytes to stdout and never extracts archive paths. The OT02 archival verifier's --recover mode also emits an exact inherited stream before its frozen-context checks; its default and --sealed modes are pre-application checks. Current recovery still depends on the explicitly named immutable Git objects and archived prior parts, with external runtime limitations preserved. Do not execute captured native, scientific or model programs as custody verification.\n\nAll original adverse/favorable registers, canonical five artifacts and raw precision remain unchanged. The new body preserves unaccepted rule arithmetic and unknown causes; official DATA, ROOT performance/admission judgment and final whole-actual publication are separate gates. Existing 8cb OFF/no override and independent Discopt deferral remain. No merge/default/tag/baseline event is authorized.\n'''
p=N/'README.md';p.write_text(text);owned.add(p.relative_to(R).as_posix())
p=N/'update-context.py';shutil.copyfile(Path(__file__),p);owned.add(p.relative_to(R).as_posix());(D/'publication-paths.json').write_text(json.dumps(sorted(owned),indent=2)+'\n');print(json.dumps({'current_context_updated':True,'owned_paths':len(owned),'data_admission_or_speed_judgment':False}))
