from pathlib import Path
import json,hashlib,subprocess,copy,os
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';O=D/'postimages';N='report/data/four-family-correction-actual-integration-20261031';HEAD='d6659eeb3f862feebe82fc01ee429d393932c977'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
def put(n,b,origin=None):
 p=O/n;assert not p.exists() and not p.is_symlink(),n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b if isinstance(b,bytes) else b.encode());ops[n]={'kind':'file','before_sha256':h(R/n) if (R/n).exists() else None,'origin':origin}
def edit(n,old,new):
 if n not in ops:put(n,(R/n).read_bytes(),'ROOT current-state reconciliation')
 p=O/n;s=p.read_text();assert s.count(old)==1,(n,old[:90],s.count(old));p.write_text(s.replace(old,new))
def proposed_file(P,n,src,x):
 assert not (R/n).exists() and not (R/n).is_symlink(),n;assert src.is_relative_to(P),src
 assert src.stat().st_size==x['bytes'] and h(src)==x['sha256'],src;put(n,src.read_bytes(),str(P.name))
def link(n,target,origin):
 assert not (R/n).exists() and not (R/n).is_symlink();p=O/n;assert not p.exists() and not p.is_symlink();p.parent.mkdir(parents=True,exist_ok=True);p.symlink_to(target);ops[n]={'kind':'symlink','link_target':target,'before_sha256':None,'origin':origin}
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD;assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only']);assert not O.exists();O.mkdir();ops={};stale=[];includes=[]
# Normalize each immutable application's explicit schema, retaining original guards.
P1=B/'report-dc03-dc06-proposal-20261031';a1=json.loads((P1/'application-manifest.json').read_text())
for x in a1['file_operations']:
 n=x['target'];src=P1/x['payload'];assert src.stat().st_size==x['postimage']['bytes'] and h(src)==x['postimage']['sha256']
 if n=='report/main.tex':stale.append({'proposal':P1.name,'target':n,'original_guard':x['preimage'],'actual_sha256':h(R/n),'disposition':'Compose assigned includes into current main; original stale guard not applied.'});continue
 proposed_file(P1,n,src,x['postimage'])
includes+=['chapters/dc03-final-evidence','chapters/dc06-final-evidence']
P2=B/'report-dc04-dc07-proposal-20261031';a2=json.loads((P2/'application-manifest.json').read_text())
for x in a2['operations']:
 n=x['target_relative'];q=x['postimage']
 if n=='report/main.tex':stale.append({'proposal':P2.name,'target':n,'original_guard':x['preimage'],'actual_sha256':h(R/n),'disposition':'Compose assigned includes into current main.'});continue
 if q['type']=='symlink':
  if 'source' in x:assert os.readlink(x['source'])==q['target']
  link(n,q['target'],P2.name)
 else:proposed_file(P2,n,Path(x['source']),q)
rootapp=json.loads((P2/'ROOT-APPLY.json').read_text())
for x in rootapp['guarded_terminal_creates']:
 n=str(Path(x['target']).relative_to(R));proposed_file(P2,n,Path(x['source']),x['postimage'])
n=str(Path(rootapp['this_terminal_control']['target']).relative_to(R));put(n,(P2/'ROOT-APPLY.json').read_bytes(),P2.name+' terminal control')
includes+=['chapters/dc04-feasible-affine-low-cycle-grids','chapters/dc07-certified-scenario-grouping-completion']
P3=B/'report-scip-correction-results-41167673425';a3=json.loads((P3/'ROOT-APPLY.json').read_text())
for x in a3['operations']:
 n=x['target'];src=P3/x['payload'];assert src.stat().st_size==x['after_bytes'] and h(src)==x['after_sha256'],n
 if x['operation']=='add_absent':proposed_file(P3,n,src,{'bytes':x['after_bytes'],'sha256':x['after_sha256']})
 else:
  stale.append({'proposal':P3.name,'target':n,'original_guard':{k:v for k,v in x.items() if k.startswith('before_')},'actual_sha256':h(R/n),'disposition':'ROOT explicit current-state composition; no stale overwrite.'})
  if x['operation']=='append_exact_prefix':
   old=src.read_bytes()[:x['before_bytes']];tail=src.read_bytes()[x['before_bytes']:];assert hashlib.sha256(old).hexdigest()==x['before_sha256'] and hashlib.sha256(tail).hexdigest()==x['append_sha256'];assert len(tail)==x['append_bytes'];put(n,(R/n).read_bytes()+tail,'ROOT current prefix plus exact proposed append')
includes+=['chapters/scip-correction-results-41167673425']
main='report/main.tex';s=(R/main).read_text();assert s.count('\\appendix')==1
for inc in includes:assert ('\\include{'+inc+'}') not in s
put(main,s.replace('\\appendix',''.join('\\include{'+inc+'}\n' for inc in includes)+'\n\\appendix'),'ROOT five-include composition preserving BT08/DC01')
# Current adoption metadata lives outside unchanged mathematical bodies.
for f in ['dc03-final-evidence','dc06-final-evidence']:
 n='report/chapters/'+f+'.tex'
 edit(n,'This proposed chapter retains','This adopted chapter retains')
 edit(n,'The current published checkpoint is 36 integrated families and 9 remaining, at head','The captured preparation checkpoint had 36 integrated families and 9 remaining, at head')
 edit(n,'; other assigned pairs are not counted here.','; current composition is governed by the later ROOT adoption and inventory.')
 edit(n,'Actual application, affected review and publication remain with ROOT.','ROOT applies this final-evidence chapter against parent \\texttt{\\seqsplit{'+HEAD+'}}; the current actual-build, affected-review and publication record governs adoption. No native gate is released.')
for f in ['dc04-feasible-affine-low-cycle-grids','dc07-certified-scenario-grouping-completion']:
 n='report/chapters/'+f+'.tex';edit(n,'\\section*{Current proposal and evidence limits}','\\section*{Current adoption and evidence limits}')
 edit(n,'This private proposal uses published parent \\nolinkurl{b458640466936c2764738b2d2366c9ae372c155a} and the authenticated ROOT intake. Adoption, actual integration review and publication remain with ROOT.','The private preparation used published parent \\nolinkurl{b458640466936c2764738b2d2366c9ae372c155a}. ROOT adopts its final evidence against later parent \\nolinkurl{'+HEAD+'}, under the current actual-build, affected-review and publication record.')
 edit(n,'this proposal supplies no new mathematical','this adoption supplies no new mathematical')
n='report/chapters/scip-correction-results-41167673425.tex'
edit(n,'\\section{Correctness prerequisite and scope}',r'''\section*{Current integration and pending DATA authority}
ROOT integrates the complete comparison below against report parent
\nolinkurl{d6659eeb3f862feebe82fc01ee429d393932c977}.
The private-proposal wording and 36-family checkpoint in the retained account
describe its earlier preparation. Current family counts are in
Section~\ref{sec:current-work-remaining}. Results are complete but official
DATA acceptance and ROOT's outcome judgment remain pending; the actual
integration record governs the current build and affected review.
The two fresh independent NEW-run DATA reviews and any exact user-authorized
baseline transition remain separate. Both feature-comparison holds remain.
This chapter establishes no speed gain, causal diagnosis or global correctness.

\section{Correctness prerequisite and scope}''')
# Reconcile only current summaries; all measured tables, pins and decisions stay exact.
edit('report/README.md','**38 of 45 notes families**,\nwith 7 remaining','**42 of 45 notes families**,\nwith 3 remaining')
edit('report/README.md','measurement, 69 other reviewed slots and 14 slots in unreviewed families.','measurement, 77 other reviewed slots and six slots in unreviewed families.')
edit('report/README.md','remain bound. These are conditional slots, not promised PRs.','''remain bound. DC03 and DC04 add finite original-feasible grid certificates;
DC06 adds recourse catalogs and guarded master contracts; DC07 adds certified
scenario grouping with complete original completion. All four defer both native
ports. DC03/DC06 missing initial originals and DC07's unauthenticated early
checker reconstruction remain explicitly qualified. These are conditional slots,
not promised PRs.''')
edit('report/README.md','data/bt08-dc01-actual-integration-20261031/work-remaining.json',N+'/work-remaining.json')
edit('report/README.md',"observed `in_progress`; actual settings/cache lineage and DATA judgment remain\npending.","""observed `in_progress` at that earlier checkpoint. The later
[complete comparison](chapters/scip-correction-results-41167673425.tex) retains
all 1,609 pairs, actual settings, observed cached-BASE identity and adverse
outcomes. Official DATA acceptance and ROOT's judgment remain pending;
server binary/cache physical identity and timing causality remain unproved.""")
edit('report/chapters/development-status.tex','38 complete theory/source families and 7 remaining.','42 complete theory/source families and 3 remaining.')
edit('report/chapters/development-status.tex','final\nsource/review evidence is distinct from missing intermediate preparation files.','''final
source/review evidence is distinct from missing intermediate preparation files.
DC03, DC04, DC06 and DC07 add complete final grid, recourse and scenario
contracts, each with separate native source/cost deferrals. Their original
retention limits remain visible outside unchanged mathematical bodies.
The complete SCIP correction comparison is documented separately with DATA
acceptance pending and no baseline transition or feature release.''')
edit('report/chapters/features.tex','records 38 complete notes families\nand 7 remaining.','records 42 complete notes families\nand 3 remaining.')
n='report/chapters/evidence/current-work-remaining.tex';edit(n,'cover 38 of the','cover 42 of the');edit(n,'DC01, DC02, DC08, DC10;','DC01, DC02, DC03, DC04, DC06, DC07, DC08, DC10;');edit(n,'Seven families lack','Three families lack');edit(n,'DC01, DC02, DC10,','DC01, DC02, DC03, DC04, DC06, DC07, DC10,');edit(n,'& 34 & 35 & 69','& 38 & 39 & 77');edit(n,'Port slots in the 7 remaining families & 7 & 7 & 14','Port slots in the 3 remaining families & 3 & 3 & 6');edit(n,'data/bt08-dc01-actual-integration-20261031/work-remaining.json',N+'/work-remaining.json')
n='report/chapters/evidence/shared-core-correction-progress-20261031.tex';edit(n,'38 of 45 notes families are integrated, with 7 remaining.','42 of 45 notes families are integrated, with 3 remaining.');edit(n,'69 other reviewed and 14 unreviewed.','77 other reviewed and six unreviewed.')
n='report/chapters/evidence/root-bt08-dc01-adoption-20261031.tex';edit(n,'''The current inventory preserves 45 identities, seven accepted first admissions
and other 43 family records. It has 38 complete families and seven remaining.
The 90 conditional first slots are seven accepted OFF, zero qualified,
69 other reviewed and 14 unreviewed: Discopt is 4/0/34/7 and SCIP 3/0/35/7.''','''At the BT08/DC01 checkpoint the inventory preserved 45 identities, seven
accepted first admissions and other 43 family records. It had 38 complete
families and seven remaining. The 90 conditional first slots were seven
accepted OFF, zero qualified, 69 other reviewed and 14 unreviewed:
Discopt was 4/0/34/7 and SCIP 3/0/35/7. The later current inventory is in
Section~\\ref{sec:current-work-remaining}.''')
leaf=r'''\section{Four final theory families and the completed SCIP comparison}
\label{sec:root-four-family-correction-adoption-20261031}
ROOT adopts final reviewed DC03, DC06, DC04 and DC07 in
Chapters~\ref{chapter:dc03}, \ref{chapter:dc06},
\ref{chapter:dc04-feasible-affine-low-cycle-grids} and
\ref{chapter:dc07-certified-scenario-grouping-completion}. Eight existing
independent scoped mathematical/contract reviews retain their authority;
this integration adds no proof, SOURCE, DATA or native-speed vote.
DC03's finite-grid certificate does not prove its attributed graded
antecedents. DC04 preserves original affine feasibility and pays network
transfer. DC06 pays full alphabets, resource feasibility and policy replay;
price minimizers alone are not feasible completions. DC07 requires one common
first-stage state and completion of every original scenario. Each family
independently defers both native ports because useful native admission,
accepting consumers and inclusive payoff remain unqualified.

DC03's overwritten early Markdown and unused TeX reconstructions lack original
authentication. DC06's first generated TeX bytes and hash are missing.
DC07's reconstructed initial checker and vacuous old diagnostic are not
original execution evidence. The final mathematics and current bound results
are separate authority. These limitations remain visible outside the exact
scientific bodies; strict complete historical retention is not asserted or
waived. Surviving preparation, failure and review records retain indexed custody.

The current snapshot has 42 of 45 complete families and three remaining:
JC10, DC05 and DC09. Their separately completed private packets are not counted
integrated here. Of 90 conditional first slots, seven are accepted OFF,
zero qualified without accepted measurement, 77 other reviewed and six
unreviewed: Discopt is 4/0/38/3 and SCIP 3/0/39/3. Other 41 family records
and seven first admissions remain exact. Conditional opportunities are not
promised PRs or additive speed gains. The 26 measured topics, 47 assessments,
13 ON/34 OFF, 69 matrix records and 80 ledger rows are unchanged.

Chapter~\ref{chap:scip-correction-results-41167673425} separately preserves
the complete 1,609-pair correction comparison, all scalar quality changes
and adverse cases. The earlier dispatch observation remains dated history.
Official DATA accuracy acceptance, ROOT's outcome judgment and any exact
user-authorized baseline transition remain separate and pending.
A shared-core correctness prerequisite is not an optional-feature ON/OFF
judgment. No new native run, feature release, baseline/default/tag/source-epoch
move or merge follows. Both prospective feature-comparison holds remain.
Reviews cover changed and affected content; unchanged reviews are reused.
'''
put('report/chapters/evidence/root-four-family-correction-adoption-20261031.tex',leaf,'ROOT current disposition')
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/root-bt08-dc01-adoption-20261031}','\\input{chapters/evidence/root-bt08-dc01-adoption-20261031}\n\n\\input{chapters/evidence/root-four-family-correction-adoption-20261031}')
parent='report/data/bt08-dc01-actual-integration-20261031/work-remaining.json';old=json.loads((R/parent).read_text());v=copy.deepcopy(old)
for x in a1['scoped_json_edit']['operations']:
 i=next(i for i,q in enumerate(v['families']) if q['family']==x['family']);assert v['families'][i]==x['old_json'];v['families'][i]=copy.deepcopy(x['new_json'])
for x in json.loads((P2/'family-entry-replacements.json').read_text())['operations']:
 fam=x['id'];i=next(i for i,q in enumerate(v['families']) if q['family']==fam);q=v['families'][i];assert not q['full_report_theory_packet'];binding=x['source_leaf_binding'];q.update(full_report_theory_packet=True,ports={'discopt':'reviewed_family_without_accepted_measurement','scip':'reviewed_family_without_accepted_measurement'},report_leaf={'path':binding['body'],**binding['body_record']},chapter=binding['chapter'],ready_for_code=False,native_speed_established=False,source_cost_dispositions={'discopt':'DEFERRED','scip':'DEFERRED'},source_leaf_binding=binding)
 if fam=='DC07':q['history_qualification']='Initial checker/result reconstruction and vacuous old diagnostic are not authenticated original execution; final results independently bound. No historical retention waiver.'
v['scope']='Current ROOT four-family final-evidence adoption; complete SCIP correction results remain unaccepted DATA, separate from family slots and baseline authority.';v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)};v['counts'].update(completed_report_theory_packets=42,remaining_family_theory_source_packets=3,other_unmeasured_ports_in_reviewed_families=77,port_slots_in_remaining_families=6)
for s,k in [('discopt',38),('scip',39)]:v['counts']['per_solver'][s].update(reviewed_family_without_accepted_measurement=k,family_theory_source_packet_not_completed_here=3)
v['not_a_PR_commitment']='83 conditional first slots lack accepted measurements; they include native deferrals. No promised implementation count or speed prediction.'
assert [x for x in v['families'] if x['family'] not in ['DC03','DC06','DC04','DC07']]==[x for x in old['families'] if x['family'] not in ['DC03','DC06','DC04','DC07']]
put(N+'/work-remaining.json',json.dumps(v,indent=2)+'\n','ROOT 42-family snapshot')
for n,x in ops.items():
 p=O/n;b=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();x.update(target=n,source=str(p.relative_to(D)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
dump(D/'stale-guard-reconciliation.json',{'parent':HEAD,'original_guards_preserved':True,'bounded_compositions':stale,'registry_candidates_unchanged':True,'family_records_only_in_new_snapshot':True,'SCIP_complete_results_DATA_unaccepted':True})
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'original_applications':{P1.name:h(P1/'application-manifest.json'),P2.name:h(P2/'application-manifest.json'),P3.name:h(P3/'ROOT-APPLY.json')},'operations':list(ops.values()),'actual_report_reviewed':False,'official_DATA_accepted':False,'both_holds':True})
print('PREPARED',len(ops),h(D/'composed-application.json'))
