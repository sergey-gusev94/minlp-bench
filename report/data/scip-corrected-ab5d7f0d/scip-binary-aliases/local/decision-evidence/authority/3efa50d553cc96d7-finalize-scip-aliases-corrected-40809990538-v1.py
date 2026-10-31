"""Add accepted judgment to a separate final aliases report; retain pending bytes."""
from pathlib import Path
import datetime,hashlib,json,re,shutil
C=Path('/home/sgusev/work/minlp-campaign');BASE=C/'scip-baseline-transition/report-preparation';OLD=BASE/'scip-aliases-corrected-40809990538';OUT=BASE/'scip-aliases-corrected-40809990538-final-v1';OUT.mkdir(exist_ok=True)
P=C/'binary-aliases/scip-corrected-ab5d7f0d';JD=C/'campaign-adjudication/scip-binary-aliases-scip-corrected-ab5d7f0d-40809990538';JFILE=P/'decision-delegated-final-40809990538-v1.json';J=json.loads(JFILE.read_text());oldcheck=json.loads((OLD/'checklist.json').read_text());sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(JFILE)=='d9746931bb2c44e140cd06104c264cc6260ca7e302c4cbb744566bbdadcd8ce2'
assert J['numerical_default']=='off' and J['accepted_recommendation']=='off' and J['threshold_only_outcome_without_loss_condition']=='on' and J['explicit_default_override'] is False
assert J['loss_assessment']['loss_explanation_condition_satisfied'] is False
assert J['full']==oldcheck['full'] and J['prospective_cohort']['metrics']==oldcheck['original57_metrics'] and J['paired_limit_quality']==oldcheck['quality_summary']
for s,h in oldcheck['output_hash_manifest'].items():
 assert sha(s)==h
 shutil.copyfile(s,OUT/Path(s).name)
text=(OUT/'results.tex').read_text()
oldintro=r'''\subsection{Current corrected-source aliases evidence; judgment pending}

\textbf{The performance recommendation is pending.} This section preserves
complete recorded DATA for aliases run \texttt{40809990538}; it does not
infer ON or OFF. The measured branch default remains off and PR 6 remains
open and unmerged.'''
newintro=r'''\subsection{Current corrected-source aliases recommendation}

\textbf{Recommend OFF, agreeing with the full protocol default.}
Canonical delegated judgment \texttt{d9746931}, accepted packet
\texttt{9b41ece7}, independent review \texttt{b8ab7455} and narrative
\texttt{608c62d2} bind this advice to aliases run \texttt{40809990538}.
The finish/time threshold branch alone would suggest ON: raw net finishes
increase by one and full time ratio $1.0040672034614975$ is below $1.01$.
The full protocol also requires every lost finish to be explained.
Both actual proof losses remain unexplained, so that required condition
fails and the full protocol default is OFF. This agrees with the accepted
OFF recommendation; it is not an override of an unconditional numerical
ON default. Borderline classification after 55 seconds provides context,
without explaining or erasing either loss.

The measured branch default remains off and PR 6 remains open and unmerged.'''
assert oldintro in text;text=text.replace(oldintro,newintro)
text=text.replace('or assumed in this pending packet.','or assumed by this judgment.')
oldend=r'''A separately accepted adjudicator packet must supply any final
performance recommendation. Until then, these full counts, both proof
losses, the new watchdog risk, telecom cost and all 247 adverse cases are
saved evidence, not an ON/OFF decision. No new queue, root-availability,
PDF or prose gate is introduced, and no merge, branch-default flip,
old-source rescore or combined-feature claim is made.'''
newend=r'''The accepted judgment retains the three clear target completions and
cohort gains, valid endpoint/objective identities and the improved
cohort dual-reference mean. Both unexplained proof losses, the slower
full/common scores, new watchdog risk, telecom cost and 247 adverse cases
remain primary; the broad quality deficits reinforce OFF.

The accepted exact-source assessment \texttt{99728c8d} and independent
static review \texttt{e4a71501} find no concrete implementation or
publication defect, or evidence-supported substantial speed revision.
Recorded large main ACOPF states exceed the heavy-recognition size guards.
That bounded source fact does not establish zero overhead, universal
runtime inactivity or a unique cause: full callback/copy traces and
marginal feature costs are unavailable. Ordinary copies remain eligible.
No speculative main-only, resource-cap, graph-order or publication-policy
change is justified by that accepted assessment. Existing theory and
source contracts remain untouched; no additional experiment is supported.

The full-policy OFF is a recommendation only. The earlier pending report
is retained as immutable drafting provenance, not a separate decision.
No current supplementary control result is used or assumed. No queue,
root-availability, PDF or prose gate is introduced, and no merge,
branch-default flip, old-source rescore or combined-feature claim is made.'''
assert oldend in text;text=text.replace(oldend,newend)
text=text.replace('Inherited failures, warning evidence and pending judgment','Inherited failures, warning evidence and accepted judgment')
assert 'pending judgment' not in text and 'performance recommendation is pending' not in text
(OUT/'results.tex').write_text(text)
p=OUT/'summary.tex';s=p.read_text();assert 'Recommendation remains pending.' in s;p.write_text(s.replace('Recommendation remains pending.','The accepted recommendation agrees with full-protocol OFF because the lost finishes remain unexplained.'))
a=json.loads((OUT/'analysis.json').read_text());a.update({'kind':'External final current-AB5 aliases accepted-OFF saved report; pending numeric packet retained immutably','recommendation':'off','accepted_recommendation':'off','numerical_default':'off','threshold_only_outcome_without_loss_condition':'on','explicit_default_override':False,'loss_explanation_condition_satisfied':False,'accepted_judgment':{'path':str(JFILE),'sha256':sha(JFILE),'judgment':J['judgment'],'used_runs':J['used_runs'],'used_run_roles':J['used_run_roles']},'loss_assessment':J['loss_assessment'],'source_opportunity_assessment':J['source_opportunity_assessment'],'limits':'Full-policy OFF agrees with accepted OFF; threshold-only ON is not an unconditional numerical default or an override. Existing recorded DATA consistency is not harmlessness, global correctness or source-hold release. No new source or experiment supported.'})
a['pending_packet_provenance']={'path':str(OLD),'final_checklist_sha256':sha(OLD/'checklist.json'),'peer':str(BASE/'scip-aliases-corrected-40809990538-peer.json'),'peer_sha256':sha(BASE/'scip-aliases-corrected-40809990538-peer.json'),'scope':'Original1288saved/printed checks; numeric table bodies unchanged, accepted authority/status only.'}
(OUT/'analysis.json').write_text(json.dumps(a,indent=2,allow_nan=False)+'\n')
preferred=[Path(x).name for x in oldcheck['output_hash_manifest']];unchanged=[n for n in preferred if sha(OUT/n)==sha(OLD/n)];changed=[n for n in preferred if n not in unchanged];assert sorted(changed)==['analysis.json','results.tex','summary.tex'] and len(unchanged)==11
stripcaption=lambda s:re.sub(r'\\caption\{[^\n]*\}\\label',lambda m:'CAPTION',s)
assert stripcaption((OUT/'summary.tex').read_text())==stripcaption((OLD/'summary.tex').read_text())
extras=[Path(__file__),JFILE,JD/'accepted-final-packet-v1.json',JD/'review-independent-v1.json',JD/'judgment-narrative-v1.md',JD/'source-assessment-v1.json',JD/'source-assessment-v1.md',JD/'static-work-peer-v1.json',OLD/'checklist.json',OLD/'checklist.md',BASE/'scip-aliases-corrected-40809990538-peer.json',BASE/'scip-aliases-corrected-40809990538-peer.md']
for s,h in oldcheck['input_hash_manifest'].items():assert sha(s)==h,(s,h,sha(s))
inputs=dict(oldcheck['input_hash_manifest']);inputs.update({str(p):sha(p) for p in extras});outputs={str(OUT/n):sha(OUT/n) for n in preferred}
issues=[]
for p in OUT.glob('*.tex'):
 for num,line in enumerate(p.read_text().splitlines(),1):
  clean=re.sub(r'\\(?:path|texttt|label|ref|setlength)\{[^}]*\}|\$[^$]*\$','',line)
  if re.search(r'(?<!\\)_',clean):issues.append((p.name,num))
assert not issues
check=dict(oldcheck);check.update({'prepared_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'External final accepted-OFF successor; narrow independent authority/status rebind pending','recommendation':'off','accepted_recommendation':'off','numerical_default':'off','threshold_only_outcome_without_loss_condition':'on','explicit_default_override':False,'loss_explanation_condition_satisfied':False,'accepted_judgment':a['accepted_judgment'],'source_opportunity_assessment':J['source_opportunity_assessment'],'input_hash_manifest':inputs,'output_hash_manifest':outputs,'exact_values':{'path':str(OUT/'analysis.json'),'sha256':sha(OUT/'analysis.json')},'pending_packet_provenance':a['pending_packet_provenance'],'successor_delta':{'unchanged_preferred_outputs':unchanged,'changed_authority_status_outputs':changed,'all_printed_numeric_table_rows_unchanged':True,'summary_caption_only_changed':True,'full_policy_role':'Full numerical/protocol default OFF because all-losses-explained condition fails; threshold-only ON; accepted OFF agrees, no explicit override.'},'tex_preflight':{'bare_underscore_issues':issues,'plain_prose_spacing':'New accepted-decision prose uses separated counts; established IDs unchanged.'},'peer_review':{'status':'pending narrow authority/status rebind; original1288saved-value PASS retained'}})
(OUT/'checklist.json').write_text(json.dumps(check,indent=2,allow_nan=False)+'\n')
(OUT/'checklist.md').write_text('''# Current AB5 aliases final accepted-OFF packet

Canonical d9746931, accepted packet 9b41ece7, independent b8ab7455 and narrative 608c62d2 supply one final current-source decision for 2bae/AB5 and run 40809990538. Recommend OFF, agreeing with the full protocol default. The finish/time threshold branch alone suggests ON, but both actual lost finishes remain unexplained, so its required all-losses-explained condition fails. `numerical_default=off`, `threshold_only_outcome_without_loss_condition=on`, `accepted_recommendation=off`, `explicit_default_override=false`. This is not an unconditional numerical-ON override.

The complete earlier pending packet remains immutable with final checklist a0e39951107c0844ff29f6b0b99dd2348d19622d42c3c48d04d934c42f115e77 and peer 59dae9850f2401527bb67f827f0f7a0a7e09812174a7e77d719c1667636552f8, PASS 1288. All original 36 inputs are still exact. Eleven of fourteen preferred outputs are byte-identical. Summary changes its caption only; every printed numeric row is unchanged. Results and analysis add accepted authority, correct full-policy/default roles and bounded existing source assessment. No raw, source, proof, test, calculator, solve or shared-report work is repeated.

Retained evidence includes all 57 cohort rows once, three search gains at 1099/1116/20 nodes, both outside-cohort borderline proof losses, all 257 directional entries across 247 adverse cases, mixed subgroup/full quality, inherited eleven failures, six old warning frames plus new 25k warning, real telecom cost and new 25k watchdog process loss. DATA consistency remains distinct from harmlessness, cause, global correctness or hold release. Ordinary copies remain eligible; no Boolean/grid main-only exclusion, zero-node target claim or global inactivity claim is imported. No current supplementary-control result is assumed. Both old pending and old-source records remain history, without another event or rescore.

Existing exact-source assessment and independent static review support no concrete implementation/publication defect or evidence-supported substantial speed revision. Large recorded main ACOPF states exceed heavy-recognition size guards, without establishing all callback/copy activity, zero cost or marginal timing cause. No source, cap, graph-order, copy-policy or additional experiment change is supported.

Include prefix: `data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/decision-evidence/`. Fourteen preferred outputs retain the exact prior table values and correct final judgment. TeX underscores and new prose spacing preflight passed. The branch default remains off and PR 6 open/unmerged. Narrow independent successor authority/status review is pending; the original numerical review remains authoritative for saved values.
''')
print(json.dumps({'directory':str(OUT),'inputs':len(inputs),'outputs':outputs,'checklist_sha256':sha(OUT/'checklist.json'),'changed_outputs':changed,'unchanged_outputs':len(unchanged)},indent=2))
