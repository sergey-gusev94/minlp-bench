from pathlib import Path
import subprocess, json, hashlib, difflib, datetime

ROOT = Path('/home/sgusev/work/minlp-campaign/report-current-state-audit-20261029/overview-final/v2')
W = Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE = '44591c27d4471dbb220201f92168cd4068d063b4'
N = Path('/home/sgusev/work/minlp-campaign/report-amendments/no-port-status-20261029-v3')

def sha(x): return hashlib.sha256(x).hexdigest()
def old(path): return subprocess.check_output(['git', 'show', BASE+':'+path], cwd=W).decode()

targets = {}
relocations = []
for p in ['report/chapters/features.tex', 'report/chapters/final.tex', 'report/README.md']:
    # Validate the preceding unapplied proposal before superseding its summaries.
    original = old(p)
    nr = next(x for x in json.loads((N/'proposal.json').read_text())['targets'] if x['target'] == p)
    assert sha(original.encode()) == nr['before_sha256']
    assert sha((N/nr['proposed_path']).read_bytes()) == nr['proposed_sha256']

features = old('report/chapters/features.tex')
table_at = features.index('\\small\n\\begin{longtable}')
features_prefix = r'''\chapter{Mathematical topics}
\label{ch:features}

The report presents 23 mathematical topics with 42 measured solver
implementations. Each topic states the theory and expected reduction in
solver work, gives the separate solver contracts and results, and compares
their benefits and limits. Incumbent-only work is retained in the separate
\href{heuristics.pdf}{heuristic archive}.

\section{Current recommendations}

The accepted recommendations are 14 ON and 28 OFF: eight ON and fourteen
OFF for Discopt, and six ON and fourteen OFF for SCIP. All 42 recommendations
are bound to their current qualified sources. The twenty SCIP implementations
use the corrected frozen AB5 baseline; their required comparisons and
reviews are complete. The evidence retains 21 distinct AB5 feature
comparisons and 22 source-specific judgments. The master has 60 judgment
records and the ledger has 68 rows, including preserved earlier records
and baseline events. Detailed chronology is supporting provenance, not a
different current recommendation.

One further eligible Discopt binary-aliases port is in development and
qualification. It has no qualified implementation or measured result and
is not included in these 42 recommendations. Section~\ref{sec:scope-port-coverage}
states its current scope and the reasons for the three solver-specific
SCIP omissions. No comparison with an obsolete SCIP baseline remains to be
rerun. All PRs remain unmerged and runtime defaults remain unchanged.

\input{features/generated/decision-impact}

The Discopt aggregate-row entry retains a clear finish also observed in an
unchanged-baseline control. Its OFF judgment weighs that context without
adjusting the measured gain count or time ratio or assigning a unique cause.

\section{Topic coverage}

ON and OFF are accepted performance recommendations for measured
implementations. In development marks the unmeasured Discopt alias
candidate. No port marks the three SCIP omissions explained in
Section~\ref{sec:scope-port-coverage}; it is not an OFF measurement.

'''
fafter = features_prefix + features[table_at:]
fafter = fafter.replace(r'\hyperref[ch:topic-binary-aliases]{Binary aliases and strict domination} & No port & On \\', r'\hyperref[ch:topic-binary-aliases]{Binary aliases and strict domination} & In development & On \\')
fafter = fafter.replace(r'\hyperref[ch:topic-integer-aggregate-row]{Integer aggregate-row cuts} & Off & Off (a61) \\', r'\hyperref[ch:topic-integer-aggregate-row]{Integer aggregate-row cuts} & Off & Off \\')
assert 'In development & On' in fafter and 'Off (a61)' not in fafter
targets['report/chapters/features.tex'] = fafter
overview_block = features[features.index('The active document scope'):features.index('\\input{features/generated/decision-impact}')]
relocations.append(('earlier-overview', 'report/chapters/features.tex', overview_block))

final = old('report/chapters/final.tex')
table_start = final.index('% Generated from data/campaign-decisions/')
table_end = final.index('\\endgroup', table_start) + len('\\endgroup')
table = final[table_start:table_end]
intro = r'''\chapter{Campaign outcomes and limitations}
\label{ch:final}

The measured methods cover 42 solver implementations across 23 mathematical
topics. Their current recommendations are 14 ON and 28 OFF: eight ON and
fourteen OFF for Discopt, and six ON and fourteen OFF for corrected SCIP.
All 42 have completed source-specific qualification, measurement and review.
One further Discopt binary-aliases port is in development and qualification,
with no qualified implementation or measured result yet; see
Section~\ref{sec:scope-port-coverage}. Incumbent-only work remains in the
separate heuristic archive.

\section{Current isolated recommendations}

Table~\ref{tab:final-decision-impact} records each method against its own
solver source, baseline and options. Clear finishes, timing savings and
node reductions from overlapping cases or separate comparisons are not
added into a campaign gain count. The table is not a combined-feature result.

'''
largest_start = final.index('The largest clear completion effects')
alias_start = final.index('The native aliases ON judgment')
alias_end = final.index('Native integer quadratic is ON', alias_start)
agg_start = final.index('Native aggregate-row now measures')
agg_end = final.index('\\section{The four temporal controls}', agg_start)
iq = final[alias_end:agg_start]
largest = final[largest_start:alias_start]
alias = r'''SCIP binary aliases is ON because its three clear target completions
remain substantial, while both unchanged-source controls reproduce its
two cutoff proof losses. This is a bounded baseline-level explanation,
not a unique runtime cause or a replacement noise reference. Full and
common-finished timing remain worse, and all 247 adverse quality cases,
the telecom elapsed cost and the new 25k watchdog risk remain. The
\hyperref[ch:topic-binary-aliases]{aliases topic} gives the complete tradeoff.

'''
agg = r'''SCIP aggregate-row cuts are OFF. Their original 848-name exposure
retains both borderline losses and all current deficits. The eight-counter
refusal avoids proved-unproductive setup work, but the comparison supplies
no isolated marginal elapsed benefit. SCIP count-frontier is also OFF:
its original ten-case cohort has no new completion or official scored
timing gain. Its full losses, costs, adverse quality, finite-bound
availability loss and unknown process risk remain. The
\hyperref[ch:topic-integer-aggregate-row]{aggregate-row} and
\hyperref[ch:topic-count-frontier]{frontier} topics retain the exact current
methods, sources and evidence.

'''
controls_start = final.index('\\section{The four temporal controls}')
limits_start = final.index('\\section{Limits of the conclusions}')
controls = final[controls_start:limits_start]
controls = controls.replace(r'Unchanged-source observation; \texttt{40655812264} recovered its original bytes only.', 'First unchanged-source temporal observation.')
count_start = controls.index('The corrected-SCIP campaign retains')
count_end = controls.index('The controls neither refresh', count_start)
old_count_block = controls[count_start:count_end]
controls = controls[:count_start] + r'''The corrected-SCIP record contains twenty measured implementations,
21 distinct feature comparisons and 22 accepted source-specific judgments.
Their source and run accounting is retained in
Appendix~\ref{app:campaign-summary-provenance}. The
\hyperref[ch:baselines]{baseline and control evidence} records actual
profiles, cache origins, timestamps, scalar/process differences, costs and
quality. Submission order does not establish execution order.

''' + controls[count_end:]
limits = final[limits_start:final.index('\\section{Publication and reproducibility}')]
pub_start = final.index('\\section{Publication and reproducibility}')
integration_start = final.index('\\section{Integration remains outside this campaign}')
publication = r'''\section{Publication and reproducibility}

The \href{data/campaign-execution/publication-snapshot-final-v1/manifest.json}{dated publication manifest}
retains 53 exact PR bodies: 42 measured features, ten correctness changes
and the closed archival development. Current qualified-source approvals
and declarations are retained. Thirteen earlier Discopt body-publication
metadata gaps limit reconstruction of those earlier publication states;
they are not current source-approval gaps. Appendix~\ref{app:campaign-summary-provenance}
retains the detailed scope of that disclosure and earlier summary records.

'''
integration = final[integration_start:]
integration = integration.replace('required to close this no-merge campaign.', 'required by this no-merge scope or by the new Discopt port.')
targets['report/chapters/final.tex'] = intro + table + '\n\n' + largest + alias + iq + agg + controls + limits + publication + integration
relocations += [('aliases-prior-advice-summary','report/chapters/final.tex',final[alias_start:alias_end]), ('aggregate-prior-source-summary','report/chapters/final.tex',final[agg_start:agg_end]), ('comparison-and-workflow-accounting','report/chapters/final.tex',old_count_block), ('publication-metadata-disclosure','report/chapters/final.tex',final[pub_start:integration_start])]

readme = old('report/README.md')
prefix_end = readme.index('Compiled documents:')
readme_prefix = '''# Report

The report is organized into 23 mathematical topics with 42 measured
solver implementations. Each topic explains the theory and expected
reduction in solver work, gives the separate solver implementations and
results, and discusses their benefits and limits together. The separate
[heuristic archive](heuristics.pdf) preserves excluded incumbent-only work.
[PROTOCOL.md](../PROTOCOL.md) defines development and measurement.

The current recommendations are 14 ON and 28 OFF: Discopt has eight ON
and fourteen OFF; corrected SCIP has six ON and fourteen OFF. All 42
recommendations match qualified measured sources. The
[topic summary and impact table](chapters/features.tex) retains each
isolated comparison, including gains, losses, costs and uncertainty.
Native [integer quadratic](topics/integer-quadratic.tex) is ON by an
explicit override of numerical OFF; its full ratio remains above the
unchanged 1.01 guard. ON advice does not mean every case improves.

One further eligible Discopt binary-aliases port is in development and
qualification. It has no qualified implementation or measured result and
does not add a 43rd recommendation. One full-set 60-second decision
comparison is planned after its protocol qualification. The
[scope chapter](chapters/scope.tex) explains this work and the three
architecture-specific SCIP omissions. No old-baseline comparison remains
to be rerun. The theorem-only C11 gap remains unimplemented and outside
the selected speed scope.

SCIP's benchmark baseline contains the reviewed fixes and is frozen at
`ab5d7f0d7f94588f9112b5a2800e53da1a855bcf` (AB5). Its annotated tag and
holding branch contain that source; solver `main` remains at historical
a767 under the no-merge instruction. All fifteen earlier native
comparisons were repeated on AB5, and five other implementations received
their first AB5 comparison. The [baseline chapter](chapters/baselines.tex)
states the current fixes, source-bound BASE/noise reference and remaining
limitations. Neither freeze nor finite validation establishes global
solver correctness or a unique runtime cause.

The four requested temporal controls are complete: two per solver.
Discopt has three fresh 24-worker baseline observations; SCIP has four
fresh baseline arms across three dedicated workflows. Cached BASE copies
count once. These are descriptive observations, not independent timing
distributions or a refreshed noise reference. The
[control evidence](baselines/execution-and-controls.tex) retains all
profiles, cache origins, adverse observations and administrative recovery
roles. Discopt's feature results retain their actual mixed 48/24-worker
profiles; current AB5 feature comparisons use 24 automatic workers.

All results are isolated by solver, source, baseline, options and
measurement role. Gains are not added across methods. All solver PRs
remain unmerged and branch defaults unchanged. Feature interactions and
an integrated configuration have not been measured. Later integration
and its full-set 60/600-second comparisons require separate user
authorization.

The [dated publication manifest](data/campaign-execution/publication-snapshot-final-v1/manifest.json)
retains 53 exact PR bodies and current qualified-source approvals. Thirteen
older Discopt publication-metadata limits affect reconstruction of earlier
bodies, not current approval or declaration coverage. The
[supporting provenance](provenance/campaign-summary-history.tex) preserves
the full disclosure, earlier summaries and source/run accounting.

'''
targets['report/README.md'] = readme_prefix + readme[prefix_end:]

# The protocol child provides exact bounded changes to the two root guides.
C = ROOT.parent/'protocol-child'
child = json.loads((C/'proposal-manifest.json').read_text())
for p in ['PROTOCOL.md', 'README.md']:
    assert (C/'before'/p).read_text() == old(p)
    targets[p] = (C/'proposed'/p).read_text()

history = r'''\section{Earlier summaries and publication records}
\label{app:campaign-summary-provenance}

The following text is retained from report source
\path{44591c27d4471dbb220201f92168cd4068d063b4}. It records earlier
summary wording and the evidence-accounting roles at that cutoff. It does
not replace the current methods, recommendations or development status.
In particular, completion of 42 measured implementations does not close
the eligible Discopt binary-aliases port now in development.

'''
titles = {'earlier-overview':'Earlier measured-overview summary','aliases-prior-advice-summary':'Aliases advice chronology','aggregate-prior-source-summary':'Aggregate-row source chronology','comparison-and-workflow-accounting':'Comparison and workflow accounting','publication-metadata-disclosure':'Dated publication and metadata disclosure'}
relmap = []
for ident, source, block in relocations:
    bp = ROOT/'relocated-blocks'/(ident+'.tex'); bp.parent.mkdir(parents=True,exist_ok=True); bp.write_text(block)
    history += '\\subsection{'+titles[ident]+'}\n\n'+block+'\n'
    relmap.append({'id':ident,'source':source,'sha256':sha(block.encode()),'bytes':len(block.encode()),'external_exact_block':str(bp.relative_to(ROOT)),'destination':'report/provenance/campaign-summary-history.tex','verbatim_occurrences':history.count(block)})
history += r'''\subsection{Earlier guide and protocol summaries}

The \href{data/campaign-summary-history/report-guide-44591c27.md}{earlier report guide}
and \href{data/campaign-summary-history/protocol-root-guide-blocks-44591c27.md}{earlier protocol and harness-guide blocks}
retain their exact original wording. They are documentary history, not
instructions to repeat completed comparisons or to reinstate a superseded
source. The current baseline chapter, scope section and protocol govern
new work.
'''
targets['report/provenance/campaign-summary-history.tex'] = history
targets['report/data/campaign-summary-history/report-guide-44591c27.md'] = readme[:prefix_end]
targets['report/data/campaign-summary-history/protocol-root-guide-blocks-44591c27.md'] = (C/'relocated-prior-summary-blocks.md').read_text()
measurement = old('report/chapters/measurement-provenance.tex')
targets['report/chapters/measurement-provenance.tex'] = measurement + '\n\\input{provenance/campaign-summary-history}\n'

entries=[]; patch=[]
new_paths={'report/provenance/campaign-summary-history.tex','report/data/campaign-summary-history/report-guide-44591c27.md','report/data/campaign-summary-history/protocol-root-guide-blocks-44591c27.md'}
for path, after in targets.items():
    before = '' if path in new_paths else old(path)
    for prefix, contents in [('before',before),('proposed',after)]:
        p=ROOT/prefix/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(contents)
    pdelta = ''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile=('/dev/null' if path in new_paths else 'a/'+path),tofile='b/'+path))
    patch.append(pdelta)
    entries.append({'target':path,'exists_in_parent':path not in new_paths,'before_path':'before/'+path,'before_sha256':sha(before.encode()),'proposed_path':'proposed/'+path,'proposed_sha256':sha(after.encode()),'before_bytes':len(before.encode()),'proposed_bytes':len(after.encode())})
(ROOT/'proposal.patch').write_text(''.join(patch))
(ROOT/'relocation-map.json').write_text(json.dumps(relmap,indent=2)+'\n')
preserve = ['report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/features/generated/decision-impact.tex','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-execution/topic-map.json','report/heuristics.pdf']
manifest={'kind':'EXTERNAL current-state prose proposal only; not applied or built','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'published_parent':BASE,'previous_proposal':{'path':str(ROOT.parent/'proposal.json'),'sha256':sha((ROOT.parent/'proposal.json').read_bytes()),'preserved':True},'revision_role':'Patch packaging only: added-file hunks use /dev/null so reverse deletes newly added files; all proposed substantive file bytes unchanged.','scope':'Overview/final/report guide and current protocol/root-harness guide summaries only. Detailed port scope is owned by opening reader; exact current mathematical method, source, measurements and decisions are unchanged.','supersedes_unapplied_noport_v3_targets':['report/chapters/features.tex','report/chapters/final.tex','report/README.md'],'noport_v3_input':{'path':str(N/'proposal.json'),'sha256':sha((N/'proposal.json').read_bytes())},'composes_with_opening_scope':{'required_label':'sec:scope-port-coverage','proposal_root':'report-current-state-audit-20261029/opening/final-v1','role':'One detailed port-scope explanation only; overview/final/guide link to it.'},'current_port_stage':'Design/consumer critiques and qualification development in progress; isolated baseline874 worktree exists, no solver edit/build/test or qualified source/result at root-confirmed cutoff. Refresh this line at owner freeze if lead advances.','current_counts':{'mathematical_topics':23,'measured_implementations':42,'recommendations_on':14,'recommendations_off':28,'Discopt_on':8,'Discopt_off':14,'SCIP_on':6,'SCIP_off':14,'master_records':60,'ledger_rows':68,'current_AB5_topics':20,'current_AB5_comparisons':21,'current_AB5_judgments':22,'eligible_unmeasured_ports_under_development':1,'planned_decision_runs_after_qualification':1,'old_baseline_reruns_left':0},'targets':entries,'relocations':{'map':'relocation-map.json','sha256':sha((ROOT/'relocation-map.json').read_bytes()),'all_blocks_verbatim':all(x['verbatim_occurrences']==1 for x in relmap)},'protocol_child':{'manifest':str(C/'proposal-manifest.json'),'sha256':sha((C/'proposal-manifest.json').read_bytes()),'focused_check':str(C/'focused-proposal-check-v1.json'),'focused_check_sha256':sha((C/'focused-proposal-check-v1.json').read_bytes())},'preserved_current_artifacts':{p:sha(subprocess.check_output(['git','show',BASE+':'+p],cwd=W)) for p in preserve},'preserved_final_table':{'sha256':sha(table.encode()),'exact_occurrences':targets['report/chapters/final.tex'].count(table)},'new_labels':['app:campaign-summary-provenance'],'old_labels_removed':[],'operations':{'worktree_edits':False,'builds_tests_jobs_remote_source_math_data_default_merge_changes':False},'owner_apply_boundary':'Exclusive owner composes reviewed opening and topic packets, refreshes actual port stage, applies only after root review, preserves source/data/history bytes, then builds and checks links/labels/status. This external draft claims neither publication nor readiness.'}
(ROOT/'proposal.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'manifest':str(ROOT/'proposal.json'),'sha256':sha((ROOT/'proposal.json').read_bytes()),'targets':len(entries),'relocated_blocks':len(relmap),'patch_sha256':sha((ROOT/'proposal.patch').read_bytes())}))
