from pathlib import Path
import csv,hashlib,json,shutil
O=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-aggregate-control')
C=Path('/home/sgusev/work/minlp-campaign')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
ROOT=C/'integer-aggregate-row/discopt/decision-root-independent-final-control1-20261028.json'
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def read(p):return json.loads(Path(p).read_text())
def dump(p,j):Path(p).write_text(json.dumps(j,indent=2)+'\n')
f=read(ROOT);pre=read(O/'authority-records/feature-root-predecision.json')
shutil.copyfile(ROOT,O/'authority-records/feature-root-final-control1-20261028.json')
pending=(O/'discopt-integer-aggregate-row-pending.tex').read_text()
final=pending.replace('% External factual draft. Root recommendation remains pending.','% External current factual result from separately issued final root receipt.\n% Final root e900db39a047e351915261916a8d42c2306c36516af30b82d36d728e9b003a46.')
final=final.replace(r'\subsection{Discopt: measured result, recommendation pending}',r'\subsection{Discopt: current measured result}')
old='''\\path{DISCOPT_INTEGER_AGGREGATE_ROW=1}. The root recommendation is
pending. The recorded feature measurement is retained without an inferred
\\texttt{on} or \\texttt{off} decision. The switch stays off and PR20 remains
open and unmerged.'''
new='''\\path{DISCOPT_INTEGER_AGGREGATE_ROW=1}. Recommendation
\\texttt{off}, explicitly overriding the numerical default
\\texttt{on}. The final root assessment keeps all three observed gains but
does not find enough practical speed evidence to enable this revision.
The switch stays off and PR20 remains open and unmerged.'''
assert old in final;final=final.replace(old,new)
# Preserve all ten entries already selected by the assigned context, not a new exhaustive timing scan.
start=final.index('No strict severe slowdown occurs, but actual costs remain material:')
end=final.index('Among 997 paired limits',start)
final=final[:start]+r'''No strict severe slowdown occurs, but actual costs remain material.
The following ten entries are the assigned context's saved largest
actual-wall increases; this transcription does not run a new exhaustive
threshold scan:
\begin{center}\small
\begin{tabular}{@{}lrr@{}}
\toprule
Instance & Base wall (s) & Feature wall (s) \\
\midrule
\path{gastrans582_cold17_95} & 60.643671 & 90.592149 \\
\path{ghg_3veh} & 63.798731 & 80.976322 \\
\path{elec200} & 61.400754 & 77.467873 \\
\path{acopf_case13659pegase_qcqp} & 74.465246 & 84.228276 \\
\path{watertreatnd_flow} & 61.841850 & 68.612139 \\
\path{portfol_robust100_09} & 66.656656 & 72.869111 \\
\path{tspn08} & 53.789499 & 59.890692 \\
\path{crudeoil_li06} & 60.600056 & 66.352698 \\
\path{ex5_3_2} & 7.223090 & 12.931589 \\
\path{rsyn0810m04m} & 60.547113 & 66.152816 \\
\bottomrule
\end{tabular}
\end{center}
Limited rows are scored at the protocol's 60-second unfinished penalty;
the table preserves their uncapped elapsed costs. Tspn08 and ex5\_3\_2
remain finished with unchanged final objective, bound and node counts,
but cost about 6.10 and 5.71\,s more. Conversely,
\path{gastrans040} falls from 57.789703 to 31.505648\,s with unchanged
zero objective and bound and one node. Matching final tuples do not prove
identical intermediate work. None of these time differences has a traced
feature or unique execution cause.

'''+final[end:]
old='''measurement provenance}. The accepted recommendation awaits the explicit
root judgment and final receipt; no source change or repeat follows from
this pending assessment.
'''
new='''measurement provenance}.

The final root decision weighs the repeated clear MAXCSP finish under the
unchanged baseline, the two still-valid borderline feature finishes, no
clear exposure-screen completion gain and the roughly 2.95\\% extra time
on common full-set finishes. It accepts that these data do not establish
a unique runtime cause or prove no feature effect. The resulting
\\texttt{off} recommendation is a conservative practical override of the
numerical \\texttt{on} default, not rejection of the exact row implication,
a wrong-answer claim or a declaration of no observed benefit. The valid
method and all local qualification remain in the report. No concrete
material safe source improvement follows from the bounded investigation;
no speculative variant or additional feature repeat is warranted by this
assessment.

Used runs are chronological: \\path{40623523333} is the feature decision
measurement and \\path{40644002760} the later unchanged-source temporal
control. Administrative recovery \\path{40655812264} adds no measurement;
\\path{40616068911} supplies the one cached BASE shared by both reports.
The separate final receipt, \\path{decision-root-independent-final-control1-20261028.json},
records this override; the original pending metrics receipt is preserved
unchanged. Source, switch default and merge status do not change.
'''
assert old in final;final=final.replace(old,new)
(O/'discopt-integer-aggregate-row.tex').write_text(final)

pendingjoint=(O/'integer-aggregate-row-discussion-pending.tex').read_text()
old='''quality rows remain in the record. The root recommendation is pending.'''
new='''quality rows remain in the record. The final Discopt recommendation is
\\texttt{off}, explicitly overriding the numerical default \\texttt{on}.
The root weighs the unchanged-baseline MAXCSP finish, absence of a clear
completion gain inside the screen, the two retained borderline gains,
slower common-finished time and mixed quality. This is a practical
assessment, not a causal or statistical theorem or a rejection of the
valid mathematical method.'''
assert old in pendingjoint;joint=pendingjoint.replace(old,new)
joint=joint.replace('''bundle. Its earlier job was canceled before execution; the first
corrected-source decision remains pending.''','''bundle. Its earlier job was canceled before any benchmark step;
the first decision measurement of its corrected source against the new
native baseline remains future work.''')
joint=joint.replace('''The pending decision must
weigh completion and quality outcomes together with full-set and
exposure-screen work; neither local activation nor unchanged-source
control overlap supplies a causal speed claim.''','''The Discopt decision retains completion and quality outcomes together
with full-set and exposure-screen work; the native decision remains
pending. Neither local activation nor unchanged-source control overlap
supplies a causal speed claim. The control is one additional temporal
baseline observation sharing the single cached BASE, not a refreshed
freeze, current-profile noise distribution or adjusted feature score.''')
(O/'integer-aggregate-row-discussion.tex').write_text(joint)
control=(O/'discopt-baseline-control-1-context.tex').read_text()
control=control.replace('''The control provides unchanged-source temporal context for a separate
root assessment. It does not declare a feature effect, decide aggregate
ON/OFF, release a global hold or reinterpret the original 848 exposure
screen. Original feature metrics, classifications, proof and source
policies remain unchanged.''','''The control provides unchanged-source temporal context for the
separately retained final root assessment. That assessment recommends the
aggregate feature \\texttt{off}, overriding its numerical \\texttt{on}
default, while retaining all three feature gains and every adverse
outcome. The control itself has no ON/OFF decision and does not declare
a feature effect, release a global hold or reinterpret the original 848
exposure screen. Original feature metrics, classifications, proof and
source policies remain unchanged.''')
(O/'discopt-baseline-control-1-context-final.tex').write_text(control)
checks=[]
def check(name,ok):
 checks.append({'name':name,'pass':bool(ok)})
 if not ok:raise AssertionError(name)
check('final root exact e900',sha(ROOT)=='e900db39a047e351915261916a8d42c2306c36516af30b82d36d728e9b003a46')
check('final copied root exact',sha(ROOT)==sha(O/'authority-records/feature-root-final-control1-20261028.json'))
check('new root OFF overrides numeric ON',f['accepted_recommendation']=='off' and f['numerical_default']=='on' and f['explicit_default_override'] is True)
check('sole actual decision+control used runs chronological',f['used_runs']==[40623523333,40644002760])
check('admin recovery not a used measurement',40655812264 not in f['used_runs'] and 'zero new measurements' in f['used_run_roles']['40655812264'])
check('origin role one observation',40616068911 not in f['used_runs'] and 'copies count once' in f['used_run_roles']['40616068911'])
check('old canonical and frozen predecision both df75',sha(C/'integer-aggregate-row/discopt/decision-root-independent.json')==sha(C/'integer-aggregate-row/discopt/decision-root-metrics-prejudgment.json')=='df75cfda2310226bd406fefe83c3ebed610d84681507a531653e30a02df8b4c6')
for k in ['run','candidate','full','affected','noise_full','noise_affected','individual_affected_rows','metadata_verification']:
 check('final preserves frozen '+k,f[k]==pre[k])
for p,h in f['audit_input_hashes'].items():check('final bound audit unchanged '+Path(p).name,sha(p)==h)
prior=read(O/'saved-record-reconciliation.json')
check('earlier81 author checks all PASS',prior['check_count']==81 and all(x['pass'] for x in prior['checks']))
with (O/'authority-records/feature-instances.csv').open(newline='') as h:rows={x['instance']:x for x in csv.DictReader(h)}
check('all848 final-root CSV rows literal equality',len(f['individual_affected_rows'])==848 and all(rows[x['instance']]==x for x in f['individual_affected_rows']))
for name in ['discopt-integer-aggregate-row.tex','integer-aggregate-row-discussion.tex']:
 t=(O/name).read_text()
 check(name+' final OFF stated',r'\texttt{off}' in t and 'overrid' in t)
 check(name+' no pending Discopt verdict','root recommendation is pending' not in t and 'recommendation awaits' not in t)
check('native explicitly unmeasured pending', 'first decision measurement' in joint and 'future work' in joint and 'no completed decision measurement' in joint)
check('original two method paragraphs preserved', '\n\n'.join((R/'report/topics/discussion/integer-aggregate-row.tex').read_text().split('\n\n')[:2]) in joint)
ctx=read(O/'authority-records/feature-context.json')
check('all10 saved top elapsed entries in final result',len(ctx['largest_actual_wall_increases'])==10 and all(r'\path{'+x['instance']+'}' in final for x in ctx['largest_actual_wall_increases']))
check('feature50 adverse retained exact',read(O/'feature-adverse-records.json')==read(O/'authority-records/feature-raw-quality-audit.json')['all_adverse_rows'])
check('control38 adverse retained exact',read(O/'control-adverse-records.json')==read(O/'authority-records/control-audit-data.json')['all_adverse_rows'])
check('control no feature ledger verdict', 'control itself has no ON/OFF decision' in control)
receipt={
 'role':'Narrow final-root rebind of external author data prose; saved records only, no new raw/formula/source execution',
 'status':'PASS','checks':checks,'check_count':len(checks),'earlier_author_checks':81,
 'total_author_checks_including_prior':81+len(checks),
 'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,
 'final_root':{'path':str(ROOT),'sha256':sha(ROOT)},
 'original_pending_canonical_retained_sha256':sha(C/'integer-aggregate-row/discopt/decision-root-independent.json'),
 'used_runs':f['used_runs'],'used_run_roles':f['used_run_roles'],
 'earlier_reconciliation':{'path':'saved-record-reconciliation.json','sha256':sha(O/'saved-record-reconciliation.json')},
 'pending_snapshot_manifest_preserved':{'path':'author-pending-manifest.json','sha256':sha(O/'author-pending-manifest.json')},
 'scope_limits':['No raw3218 replay/classification','No metric formula implementation or rerun beyond earlier reviewed standardtool invocations','No source/guards/proofs/tests/solves/remote/shared edits','No native result invented','Ten saved elapsed entries transcribed, no exhaustive >5 scan newly claimed','No unique cause/activation/global inactivity/noise refresh inference']}
dump(O/'final-root-reconciliation.json',receipt)
(O/'final-root-reconciliation.md').write_text(f'''# Aggregate final-root rebind\n\nPASS: {len(checks)} new saved-record author checks, binding the previous81 checks without repeating raw or formulas. Final root e900db39 recommends OFF as an explicit numerical-ON override. Original canonical/predecisiondf75 stays unchanged. Exact final used runs are feature40623523333 then control40644002760; admin40655812264 adds zero measurements and origin40616068911 is one reused BASE observation.\n\nAll848 declared CSV rows match final root literally. Full/cohort metrics, gains and quality do not change. Complete50 feature and38 control adverse records remain; ten saved top elapsed increases are transcribed without a new exhaustiveness claim. Native canceled zero-step measurement remains separate and its first corrected-source comparison pending. No new proof/source/raw/solver/test/shared/remote action.\n''')
outputs=[p for p in O.rglob('*') if p.is_file() and p.name not in ['author-final-manifest.json']]
manifest={
 'author':'/root/local_environment/decision17_check','status':'Final external author bundle; parent owns live assembly/review/publication',
 'feature':'discopt-integer-aggregate-row','candidate':f['candidate'],'accepted_recommendation':'off','numerical_default':'on','explicit_default_override':True,
 'root':{'path':str(ROOT),'sha256':sha(ROOT),'copy':'authority-records/feature-root-final-control1-20261028.json'},
 'used_runs':f['used_runs'],'used_run_roles':f['used_run_roles'],
 'primary_files':['discopt-integer-aggregate-row.tex','integer-aggregate-row-discussion.tex','discopt-baseline-control-1-context-final.tex'],
 'full_tables':['generated-discopt/affected.tex','generated-control/affected.tex'],
 'quality_retention':{'feature_distinct_adverse':50,'control_distinct_adverse':38,'original_audit_data_exactly_copied':True,'adverse_record_csvs':'Saved assigned record transcription; no new numerical quality audit'},
 'native':'No measured native result in this bundle; earlier zero-step canceled; first corrected-source/new-native-baseline comparison pending.',
 'checks':{'new':len(checks),'earlier':81,'total':81+len(checks),'path':'final-root-reconciliation.json','sha256':sha(O/'final-root-reconciliation.json'),'status':'PASS'},
 'pending_snapshot_preserved':{'manifest_sha256':sha(O/'author-pending-manifest.json'),'scope':'History only; use final named files for current assembly.'},
 'outputs':{str(p.relative_to(O)):sha(p) for p in sorted(outputs)},
 'limitations':receipt['scope_limits']}
dump(O/'author-final-manifest.json',manifest)
print(json.dumps({'checks_new':len(checks),'checks_with_prior':81+len(checks),'hashes':{fn:sha(O/fn) for fn in ['discopt-integer-aggregate-row.tex','integer-aggregate-row-discussion.tex','discopt-baseline-control-1-context-final.tex','final-root-reconciliation.json','author-final-manifest.json']}},indent=2))
