from pathlib import Path
import json,hashlib,subprocess,copy,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'report-final-three-jc10-dc05-dc09-proposal-20261031';D=B/'final-three-DATA-integration-20261031';O=D/'postimages';N='report/data/final-three-DATA-actual-integration-20261031';REL=N.removeprefix('report/');HEAD='da4bda3c1621c1fbb9724018f53f392b81df1712'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def put(n,b,origin='ROOT current reconciliation'):
 p=O/n;assert not p.exists() and not p.is_symlink();p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b if isinstance(b,bytes) else b.encode());ops[n]={'kind':'file','before_sha256':h(R/n) if (R/n).exists() else None,'origin':origin}
def edit(n,old,new):
 if n not in ops:put(n,(R/n).read_bytes())
 p=O/n;s=p.read_text();assert s.count(old)==1,(n,old[:130],s.count(old));p.write_text(s.replace(old,new))
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD;assert not O.exists();O.mkdir();ops={}
assert h(P/'SEAL.json')=='38cfed2f05b9f2c0d98af86b09f5f53b21639886f6c4a5c02634fc6f2e8224d0';a=json.loads((P/'application-UNAPPLIED.json').read_text());assert a['expected_HEAD']==HEAD and h(R/'report/main.tex')==a['expected_main_tex_sha256']
for x in a['operations']:
 src=P/x['source'];dst=R/x['target'];assert not dst.exists() and not dst.is_symlink();assert src.stat().st_size==x['bytes'] and h(src)==x['sha256'];put(x['target'],src.read_bytes(),P.name)
inc=(P/a['main_edit']['source']).read_text();assert h(P/a['main_edit']['source'])==a['main_edit']['sha256'];s=(R/'report/main.tex').read_text();assert s.count('\\appendix\n')==1;put('report/main.tex',s.replace('\\appendix\n',inc+'\\appendix\n'),'ROOT three includes after intact SCIP comparison')
oldcontext='''This is an unapplied private chapter proposal against the published report
checkpoint \\nolinkurl{da4bda3c1621c1fbb9724018f53f392b81df1712}.
ROOT accepted the surviving final evidence for private report preparation only.
The complete frozen body below retains its preparation-time pending flags,
source revisions, counters and historical statements. Those statements do not
record actual adoption. ROOT owns composition, actual-report build,
changed-and-affected review and publication. The two existing final scoped
mathematical/contract votes are reused; this preparation supplies no third
proof, SOURCE, DATA, native-speed or release vote.'''
newcontext=r'''ROOT adopts the surviving final evidence against published checkpoint
\nolinkurl{da4bda3c1621c1fbb9724018f53f392b81df1712}.
The complete frozen body below retains preparation-time pending flags,
source revisions, counters and historical statements. Current adoption is
governed by the later ROOT application, actual build, affected review and
publication record. Two existing final scoped mathematical/contract reviews
retain their authority; this adoption supplies no third proof, SOURCE,
native-speed or implementation-release vote.

This private report preparation lost its first-pass LaTeX PDF and auxiliary
versions before the second pass. The saved console streams, source and final
versions survive. Those missing intermediate originals remain unauthenticated;
strict complete preparation history is not asserted or waived. This loss is
separate from each family's historical limits below.'''
oldscip='''The already integrated four chapters and complete UNACCEPTED SCIP comparison
remain authoritative at their existing scope. Official SCIP DATA acceptance,
ROOT outcome judgment and baseline transition approval are still pending.'''
newscip=r'''The earlier four chapters and complete SCIP comparison retain their scopes.
Both fresh official SCIP DATA reviews passed; ROOT accepts the comparison's
accuracy and completeness under the separate DATA judgment. It establishes no
speed gain or global correctness. The impact/action plan, exact baseline
transition authorization, corrected-source self/freeze and feature release
remain separate. Neither native hold is released.'''
for fam in ['jc10','dc05','dc09']:
 n='report/chapters/'+fam+'-final-evidence.tex';edit(n,'\\section*{Private proposal context and evidence limits}','\\section*{Current adoption and evidence limits}');edit(n,oldcontext,newcontext);edit(n,oldscip,newscip)
# Preserve complete official review originals directly; ROOT captures metadata separately at publication.
for key in ['a','b']:
 root=B/f'official-data-reviews/scip-allocation-correction-41167673425-{key}-r1'
 for p in root.rglob('*'):
  if p.is_file():assert not p.is_symlink();put(N+'/official-DATA/'+key+'/'+str(p.relative_to(root)),p.read_bytes(),'Official NEW-run review '+key.upper())
put(N+'/ROOT-SCIP-DATA-judgment.json',(D/'ROOT-SCIP-DATA-judgment.json').read_bytes(),'ROOT combined official DATA acceptance only')
edit('report/README.md','**42 of 45 notes families**,\nwith 3 remaining to integrate as completed current packets.','**all 45 notes families**,\nwith no remaining theory/source packet to integrate in this inventory.')
edit('report/README.md','measurement, 77 other reviewed slots and six slots in unreviewed families.','measurement, 83 other reviewed slots and zero slots in unreviewed families.')
edit('report/README.md','not promised PRs.\nThe [current snapshot]','''not promised PRs. JC10 adds the exact quadratic contact-hull staircase;
DC05 adds certified local-response tables; DC09 adds fixed-charge-flow
approximation and exact-recovery contracts. All six native ports remain
deferred, and their historical and new preparation losses remain explicit.
The [current snapshot]''')
edit('report/README.md','data/four-family-correction-actual-integration-20261031/work-remaining.json',REL+'/work-remaining.json')
edit('report/README.md',"outcomes. Official DATA acceptance and ROOT's judgment remain pending;\nserver binary/cache physical identity and timing causality remain unproved.","""outcomes. Both fresh independent official DATA reviews passed; ROOT accepted
recorded DATA accuracy and completeness. No speed gain or global correctness
is established. The source-impact/action plan and exact transition authorization
remain pending; server binary/cache physical identity and timing causality
remain unproved.""")
edit('report/chapters/development-status.tex','42 complete theory/source families and 3 remaining.','all 45 complete theory/source families and none remaining in this inventory.')
edit('report/chapters/development-status.tex','acceptance pending and no baseline transition or feature release.','''accuracy accepted after both complete official reviews, with no baseline
transition or feature release. JC10, DC05 and DC09 complete the theory inventory;
all six native ports remain deferred for useful consumer and total-payoff
qualification. Historical and first-pass preparation losses remain explicit.''')
edit('report/chapters/features.tex','records 42 complete notes families\nand 3 remaining.','records all 45 complete notes families\nand no remaining theory packet in this inventory.')
n='report/chapters/evidence/current-work-remaining.tex';edit(n,'cover 42 of the\n45 families:','cover all\n45 families:');edit(n,'JC08, JC09; DC01, DC02, DC03, DC04, DC06, DC07, DC08, DC10;','JC08, JC09, JC10; DC01, DC02, DC03, DC04, DC05, DC06, DC07, DC08, DC09, DC10;');edit(n,'Three families lack an integrated completed current full packet here.','No family in this inventory lacks an integrated completed current full packet.');edit(n,'DC07, DC10, IM09, OT03 and OT06 each defer both native','DC05, DC07, DC09, DC10, JC10, IM09, OT03 and OT06 each defer both native');edit(n,'& 38 & 39 & 77','& 41 & 42 & 83');edit(n,'Port slots in the 3 remaining families & 3 & 3 & 6','Port slots in remaining theory families & 0 & 0 & 0');edit(n,'data/four-family-correction-actual-integration-20261031/work-remaining.json',REL+'/work-remaining.json')
n='report/chapters/evidence/shared-core-correction-progress-20261031.tex';edit(n,'42 of 45 notes families are integrated, with 3 remaining.','all 45 notes families are integrated, with none remaining in this inventory.');edit(n,'77 other reviewed and six unreviewed.','83 other reviewed and zero unreviewed.')
# Current context supersedes the dated private/pending statements in the unchanged comparison body.
n='report/chapters/scip-correction-results-41167673425.tex';edit(n,'\\section*{Current integration and pending DATA authority}','\\section*{Current integration and accepted DATA authority}')
edit(n,'''Results are complete but official
DATA acceptance and ROOT's outcome judgment remain pending; the actual
integration record governs the current build and affected review.
The two fresh independent NEW-run DATA reviews and any exact user-authorized
baseline transition remain separate. Both feature-comparison holds remain.''',r'''Both fresh independent official NEW-run DATA reviews passed; ROOT accepts
recorded comparison accuracy and completeness under
\href{data/final-three-DATA-actual-integration-20261031/ROOT-SCIP-DATA-judgment.json}{the separate DATA judgment}.
The private/pending wording in the preserved earlier body describes capture time.
This accuracy acceptance does not move a baseline, waive wrong flags or approve
an optional feature. The conditional source-impact/action plan, exact user
transition authorization, new-source fresh self/freeze and feature requalification
remain separate. Both feature-comparison holds remain.''')
n='report/chapters/evidence/root-four-family-correction-adoption-20261031.tex';edit(n,'The current snapshot has 42 of 45 complete families and three remaining:','At the four-family checkpoint the snapshot had 42 of 45 complete families and three remaining:');edit(n,'Their separately completed private packets are not counted\nintegrated here.','Those separately completed private packets were not counted\nintegrated at that checkpoint; the later current inventory is in\nSection~\\ref{sec:current-work-remaining}.');edit(n,'''Official DATA accuracy acceptance, ROOT's outcome judgment and any exact
user-authorized baseline transition remain separate and pending.''','''At that checkpoint, official DATA accuracy acceptance, ROOT's outcome
judgment and any exact user-authorized transition were separate and pending.
The later ROOT adoption records current DATA authority and remaining gates.''')
leaf=r'''\section{Completed 45-family theory inventory and accepted SCIP DATA}
\label{sec:root-final-three-DATA-adoption-20261031}
ROOT adopts the complete final JC10, DC05 and DC09 evidence in
Chapters~\ref{final-three-jc10-chapter}, \ref{final-three-dc05-chapter} and
\ref{final-three-dc09-chapter}. Six existing final independent scoped
mathematical/contract reviews retain their authority. All three full bodies,
model maps, improvements, costs, solver dispositions and adverse histories
remain unchanged. JC10's compressed lift has the same projection as full pair
perspectives; its zero-inclusive scalar staircase removes an auxiliary LP
under exact premises. DC05 keeps affine, SOC and LMI queries, strict charts
and centers, all-mode conditioning and complete response/replay costs distinct.
DC09 preserves original flows, openings and exact recovery, with minimum-lot
inventory as one specialization. Useful native admission, accepting numerical
consumers and inclusive payoff remain unqualified independently for all six
ports; code readiness remains false and neither feature hold is released.

Family-specific missing discovery/render streams remain unauthenticated.
JC10's second reviewer sampled three pages, without expanding that visual
scope. DC05 generated no random native values. DC09's wrong-prefix negative
establishes no global absence. The private report preparation also lost its
first-pass PDF/auxiliary versions before pass two; saved streams, source and
final versions survive. These losses are disclosed outside the exact bodies.
No historical-original reconstruction or strict retention waiver is claimed.

The current inventory now contains all 45 complete theory/source packets,
with no remaining theory family to integrate. Its 90 conditional first-port
slots are seven accepted OFF, zero qualified without accepted measurement,
83 other reviewed and zero unreviewed: Discopt is 4/0/41/0 and SCIP 3/0/42/0.
Other 42 family records, their order and seven first admissions remain exact.
These are conditional opportunities, not 83 ready PRs, engineering durations
or additive speed gains. Native source/consumer/cost work can still justify
deferral. Measured 26 topics, 47 assessments, 13 ON/34 OFF, 69 matrix records
and 80 ledger rows are unchanged.

Both fresh official independent DATA reviews of SCIP comparison
\nolinkurl{41167673425} passed their complete NEW-run and affected report
accuracy scopes. ROOT accepts the recorded old-to-fixed comparison as accurate
and complete within its retained limits. It demonstrates no speed improvement:
completion classes are unchanged, aggregate times and most scalar quality are
adverse, and the added candidate kill remains. Current returned points, runtime
hashes, allocation traces and corrected-source variability remain unproved;
wrong/error flags and missing historical bytes are not waived. This is a
shared-core correctness prerequisite, not an optional-feature ON/OFF decision
or an added mathematical family. The source-impact/action plan, exact user
transition authorization, new-source fresh self/freeze and required feature
requalification remain pending. No baseline, default, tag, source epoch,
ledger, dispatch or merge changes. Changed and affected parts are reviewed;
unchanged mathematical, SOURCE, DATA and report authority retains its scope.
'''
put('report/chapters/evidence/root-final-three-DATA-adoption-20261031.tex',leaf)
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/root-four-family-correction-adoption-20261031}','\\input{chapters/evidence/root-four-family-correction-adoption-20261031}\n\n\\input{chapters/evidence/root-final-three-DATA-adoption-20261031}')
# Preserve shared-core original account; add current DATA authority as a separate final pointer.
n='report/chapters/evidence/shared-core-correction-progress-20261031.tex';p=O/n;p.write_text(p.read_text()+r'''
\subsection*{Later official DATA accuracy acceptance}
Both complete fresh independent official NEW-run DATA reviews of comparison
\nolinkurl{41167673425} passed. ROOT's current
\href{data/final-three-DATA-actual-integration-20261031/ROOT-SCIP-DATA-judgment.json}{DATA judgment}
accepts record accuracy and completeness while preserving every adverse outcome
and evidence limit. The earlier pending statements above remain dated history.
No baseline transition, corrected-source self/freeze, requalification, feature
comparison, wrong-flag waiver or speed claim follows from DATA acceptance.
''')
f=P/'proposal/report/data/final-three-jc10-dc05-dc09-20261031/family-row-replacements-UNAPPLIED.json';fp=json.loads(f.read_text());parent=fp['target_current_snapshot'];assert h(R/parent)==fp['expected_snapshot_sha256'];old=json.loads((R/parent).read_text());v=copy.deepcopy(old)
for x in fp['replacements']:
 i=next(i for i,q in enumerate(v['families']) if q['family']==x['family']);assert v['families'][i]==x['expected_current_row'];q=copy.deepcopy(x['proposed_row_if_ROOT_adopts']);q['report_preparation_history_qualification']='First-pass PDF/auxiliary versions missing; saved streams/source/final versions retained. Strict complete preparation history is not met or waived.';v['families'][i]=q
v['scope']='All45 complete final theory/source evidence families integrated. Native payoff is not established by theory; separate SCIP comparison DATA accuracy accepted without baseline transition.';v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)};v['counts'].update(completed_report_theory_packets=45,remaining_family_theory_source_packets=0,other_unmeasured_ports_in_reviewed_families=83,port_slots_in_remaining_families=0)
for s,k in [('discopt',41),('scip',42)]:v['counts']['per_solver'][s].update(reviewed_family_without_accepted_measurement=k,family_theory_source_packet_not_completed_here=0)
v['not_a_PR_commitment']='83 conditional first-port opportunities lack accepted measurements; they include native deferrals, not83readyPRs or additive speed/duration forecasts.'
assert [q for q in v['families'] if q['family'] not in ['JC10','DC05','DC09']]==[q for q in old['families'] if q['family'] not in ['JC10','DC05','DC09']];assert sum(q['full_report_theory_packet'] for q in v['families'])==45
put(N+'/work-remaining.json',json.dumps(v,indent=2)+'\n')
for n,x in ops.items():p=O/n;x.update(target=n,source=str(p.relative_to(D)),bytes=p.stat().st_size,sha256=h(p))
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'original_application_sha256':h(P/'application-UNAPPLIED.json'),'operations':list(ops.values()),'actual_report_reviewed':False,'official_DATA_accepted_by_ROOT':True,'baseline_transition_approved':False,'both_holds_remain':True})
print('PREPARED',len(ops),h(D/'composed-application.json'))
