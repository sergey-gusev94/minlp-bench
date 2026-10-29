from pathlib import Path
import hashlib,json,shutil
C=Path('/home/sgusev/work/minlp-campaign')
P=C/'scip-baseline-transition/report-preparation/frontier-wrapper-40909287519-prejudgment-ec02c274-v1'
D=C/'scip-baseline-transition/report-preparation/frontier-wrapper-40909287519-final-v1'
F=C/'campaign-adjudication/scip-count-frontier-scip-corrected-ab5d7f0d-40909287519'
E='data/scip-corrected-ab5d7f0d/scip-count-frontier/local/decision-evidence'
accepted=F/'accepted-final-packet-v1.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,t):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(t)
def js(p,x):write(p,json.dumps(x,ensure_ascii=False,indent=2)+'\n')
x=json.loads(accepted.read_text())
assert sha(accepted)=='3378593fa538555cd61c685d8ae1f321eeebda36086319cf206bec1b15ed35d6'
assert x['accepted_recommendation']=='off'and x['numerical_default']=='off'and not x['explicit_default_override']
for d in ['before','inputs']:shutil.copytree(P/d,D/d,dirs_exist_ok=True)
for n in ['navigation.json','implementation-replacements.json']:shutil.copyfile(P/n,D/n)
for n in ['manifest.json','packet.json','interface.json']:
 q=D/'predecessor'/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(P/n,q)
for n in ['implementation-after.tex','source-status.tex']:
 q=D/'templates'/n;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(P/'templates'/n,q)
new_inputs=[]
# Exact final canonical and its own current result/source-recording dispositions.
for role in ['judgment','narrative','independent_judgment_review','current_source_result_assessment','qspp_bound_loss_investigation','qspp_bound_loss_plain','qspp_bound_loss_independent_review']:
 z=x['packet'][role];p=Path(z['path']);assert sha(p)==z['sha256'];q=D/'inputs'/(z['sha256'][:16]+'-'+p.name);shutil.copyfile(p,q)
 new_inputs.append({'role':role,'path':str(p),'snapshot':str(q.relative_to(D)),'sha256':sha(p)})
q=D/'inputs'/(sha(accepted)[:16]+'-'+accepted.name);shutil.copyfile(accepted,q)
new_inputs.append({'role':'accepted_final_packet','path':str(accepted),'snapshot':str(q.relative_to(D)),'sha256':sha(accepted)})
js(D/'inputs.json',{'inherited_inputs':json.loads((P/'inputs.json').read_text()),'final_inputs':new_inputs,'scope':'Final delegated advice and current bounded source/recording dispositions; no raw/test/source proof or metric computation reopened.'})
text=(P/'templates/results-after-pending.tex').read_text()
text=text.replace('% EXTERNAL PREJUDGMENT TEMPLATE. Replace only after the accepted final packet.','% Final accepted native frontier result wrapper: canonical58407a17/accepted3378593f.').replace('SCIP (AB5) & Pending &','SCIP (AB5) & OFF &').replace('Measurements are not pooled; native advice is pending.','Measurements are not pooled. Both recommendations agree with their numerical defaults.')
assert 'Pending'not in text and 'pending'not in text
write(D/'templates/results-after.tex',text)
text=(P/'templates/discussion-after-pending.tex').read_text()
a='Current native run \\path{40909287519} has complete saved-DATA reviews;\nits final performance recommendation is pending.'
b='The current native recommendation is OFF, agreeing with the numerical\ndefault. Accepted run \\path{40909287519} supplies neither a new completion\nnor a charged-time gain in the original target cohort. The full ratio\n$1.013774673190$ also exceeds the unchanged $1.01$ guard. No override\nis made.'
assert text.count(a)==1;text=text.replace(a,b)
a='its nodes fall from 62 to zero. A missing bound remains distinct from a\nfinite zero. Every individual value, reference, availability change and\nboth original senses remain in the current saved tables.'
b='its nodes fall from 62 to zero. A missing bound remains distinct from a\nfinite zero. Neither unchanged-source control reproduces this disappearance,\nand neither incumbent nor bound direction improves in the current paired\nlimits. Every individual value, reference, availability change and original\nsense remains in the saved tables.\n\nThe particular \\path{qspp_0_14_0_1_10_1} investigation finds no demonstrated\nparser or source defect and no recoverable alternative finite bound.\nThe measured harness saves a normal run\'s terminal fields without its\nstdout; it keeps output tails for missing or error statuses. With recognized\n\\texttt{time\\_limit}, absent, unmatched, nonfinite or sufficiently large\nfinal bound fields can become missing, whereas finite zero remains zero.\nThe unavailable normal text prevents distinguishing those alternatives.\nThe input declares 364 variables, and the native reader adds each one.\nThe frontier guard requires at most 65 current variables \\emph{and}\nequality with the original variable count before capture. Thus the ordinary\nmain problem cannot enter this DP or publish its bound. This exact source\nexclusion does not explain the disappearance or exclude setup, refusal or\ncopied contexts with different original inventories.'
assert text.count(a)==1;text=text.replace(a,b)
a='\\path{acopf_caseactivsg25k_qcqp} watchdog kill is new relative to both\naccepted self arms and remains a real process risk with unknown cause.'
b='\\path{acopf_caseactivsg25k_qcqp} watchdog kill at\n120.13441133615561 seconds is new relative to both accepted self arms and\nremains a real process risk with unknown cause.'
assert text.count(a)==1;text=text.replace(a,b)
a='No global inactivity, zero-overhead, unique timing cause,\npooled effect or superiority of one state order follows.'
b='No global inactivity, zero overhead, unique timing cause,\npooled effect or superiority of one state order follows. The current\nsource-result assessment, including the particular bound-loss investigation,\nfinds no demonstrated bug or supported substantial revision. It justifies\nno parser rewrite, source or baseline change, speculative cap/order/copy\nvariant or extra experiment; unknown causes and all adverse outcomes remain.'
assert text.count(a)==1;text=text.replace(a,b)
write(D/'templates/discussion-after.tex',text)
text=(P/'templates/provenance-after-pending.tex').read_text()
a='Its saved DATA\nreviews are complete; final performance advice remains pending.'
b='Its saved DATA\nreviews and independently reviewed final judgment support OFF, agreeing\nwith the numerical default, with no override. Canonical judgment\n\\texttt{58407a17}, accepted packet \\texttt{3378593f} and narrow review\n\\texttt{485d735f} retain their distinct completed roles.'
assert text.count(a)==1;text=text.replace(a,b)
a='all 303 adverse quality cases and the disappeared finite bound.\nNo prior source\'s values are assigned to this measurement.'
b='all 303 adverse quality cases and the disappeared finite bound.\nNo incumbent or bound direction improves. The outside-cohort\n\\path{qspp_0_14_0_1_10_1} loses lower bound 338.875702272552 while\nincumbent 1426 remains; nodes fall from 62 to zero, and neither control\nreproduces the missing bound. Its particular source/recording investigation\n\\texttt{cc59afcb}, peer \\texttt{0771e909} and current source-result\nassessment \\texttt{44b2bdda} find no demonstrated defect, recoverable\nfinite bound or supported substantial revision. Normal stdout is absent\nunder the measured export contract, so the cause remains unknown. Its\n364-column ordinary main problem fails this method\'s conjunction of at\nmost 65 current variables and equality with original count; that is not\na copied-work exclusion, zero-cost claim or cause. The new 25k watchdog\nlasts exactly 120.13441133615561 seconds and remains an unknown process\nrisk. No prior source\'s values are assigned to this measurement.'
assert text.count(a)==1;text=text.replace(a,b)
write(D/'templates/provenance-after.tex',text)
# Recheck original source bodies and reviewed joint-method introduction by exact reversal/prefix.
y=json.loads((D/'implementation-replacements.json').read_text());s=(D/'templates/implementation-after.tex').read_text()
for z in reversed(y['replacements']):assert s.count(z['after'])==1;s=s.replace(z['after'],z['before'])
assert s==(D/'before/report/features/scip-count-frontier.tex').read_text()
a=(D/'before/report/topics/discussion/count-frontier.tex').read_text();a=a[:a.index('Both final count-frontier recommendations are OFF, agreeing with the\nnumerical defaults.')]
assert (D/'templates/discussion-after.tex').read_text().startswith(a)
js(D/'interface.json',{'status':'FINAL SOURCE/STATUS/DISCUSSION/PROVENANCE WRAPPER; exact accepted OFF recommendation, no override','predecessor':{'path':str(P/'manifest.json'),'sha256':sha(P/'manifest.json')},'numeric_owner':'/root/local_environment/baseline_data','numeric_external_D':'scip-count-frontier-corrected-40909287519','numeric_target_E':E,'numeric_driver':E+'/results.tex','numeric_labels':'tab:scip-frontier-ab5-40909287519-*','wrapper_owns':'Single tab:topic-results-count-frontier table; source-status and provenance. Quantitative driver owns all detailed tables.','numeric_driver_must_not_define':'tab:topic-results-count-frontier','target_mapping':{'templates/implementation-after.tex':'report/features/scip-count-frontier.tex','templates/source-status.tex':'report/'+E+'/source-status.tex','templates/results-after.tex':'report/results/scip-count-frontier.tex','templates/discussion-after.tex':'report/topics/discussion/count-frontier.tex','templates/provenance-after.tex':'report/provenance/scip-count-frontier.tex'},'actual_PR_registry_receipts':'Coordinator owns separate actual publication/registry status; no unobserved completion is claimed here.','one_factual_reader_requested':'Final status/source/contract transcription and navigation only, no source/math reproof or numerical replay.','parent_integration':'Combine separately sealed numeric packet and this wrapper under normal focused checks; report/PDF does not gate operations.'})
js(D/'packet.json',{'role':'External final frontier source/status/discussion/provenance wrapper','recommendation':'off','numerical_default':'off','override':False,'candidate':x['candidate'],'baseline':x['baseline'],'run_id':40909287519,'accepted_final_packet':{'path':str(accepted),'sha256':sha(accepted)},'canonical_judgment':x['packet']['judgment'],'final_narrative':x['packet']['narrative'],'independent_judgment_review':x['packet']['independent_judgment_review'],'method_reversal_verified':True,'reviewed_joint_method_opening_exact':True,'historical_navigation':'Four generated native old table labels retire from live graph only after recorded zero incoming refs; stable app/topic/legacy section anchors kept and old bytes linked.','no_W_changes':True,'source_math_raw_test_solver_network_or_calculator_actions':False,'predecessor':{'path':str(P/'manifest.json'),'sha256':sha(P/'manifest.json')},'remaining':'One bounded final document factual reader and parent integration with separately sealed quantitative outputs; no operator or further root gate.'})
write(D/'README.md','''# Final corrected frontier wrapper\n\nThis external successor binds the accepted OFF judgment for f6a65b on AB5 and run 40909287519. OFF agrees with the numerical default; no override is made. The preceding prejudgment packet remains unchanged. No shared worktree file is changed.\n\nThe final prose retains all losses, weaker cardqp progress, 303 adverse cases, three uncapped costs, the qspp finite-bound disappearance not reproduced by either control, and the genuine new 25k watchdog risk. The particular source/recording investigation supports no demonstrated defect or recoverable bound; its ordinary-main exclusion does not establish copied-work inactivity, zero cost or a cause.\n\nThe source-method body and reviewed joint-method opening remain exact. Source edits are reversible metadata/history/status changes only. The proposed navigation keeps stable topic, appendix and legacy historical section anchors; four unreferenced old native table labels retire only from live includes, while original files/Git values stay unchanged.\n\n`interface.json` maps the five proposals to their report targets. The separate quantitative owner supplies E/results.tex and detailed tables. A single bounded factual reader checks this final wrapper; source/math/raw/test work is not reopened and operations do not wait on documentation.\n''')
manifest={'role':'Immutable external final frontier wrapper; any later correction requires a distinct successor','files':{str(p.relative_to(D)):sha(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='manifest.json'}}
js(D/'manifest.json',manifest)
print(json.dumps({'directory':str(D),'manifest_sha256':sha(D/'manifest.json'),'packet_sha256':sha(D/'packet.json'),'files':len(manifest['files'])},indent=2))
