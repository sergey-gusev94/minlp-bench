#!/usr/bin/env python3
"""Bounded document/status/interface checks only; no numerical or source replay."""
import hashlib,json,re,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=Path('/home/sgusev/work/minlp-campaign')
J=json.loads((H/'frozen-inputs-and-delta.json').read_text())
I=json.loads((H/'quantitative-interface-binding.json').read_text())
L=json.loads((H/'label-interface-plan.json').read_text())
M=json.loads((H/'metadata-rebind-plan.json').read_text())
checks=[]
def check(n,b):
    checks.append({'check':n,'pass':bool(b)})
    if not b: raise AssertionError(n)
def sha(b):return hashlib.sha256(b).hexdigest()
def bs(p):return Path(p).read_bytes()
def record(p):return {'path':str(p),'sha256':sha(bs(p))}
def frozen(p):return subprocess.check_output(['git','show',J['frozen_report_commit']+':'+p],cwd=W)
def txt(n):return (H/n).read_text()
# Direct authority records and generated documents, never their underlying raw data.
for p,s in J['input_hash_manifest'].items():check('actual input '+Path(p).name,sha(bs(p))==s)
for p,s in J['input_report_hashes'].items():check('frozen report '+p,sha(frozen(p))==s)
for p,s in J['output_hash_manifest'].items():
    if p not in ('quantitative-interface-binding.json','metadata-rebind-plan.json'):check('generated output '+p,sha(bs(H/p))==s)
check('final actual interface pin',sha(bs(H/'quantitative-interface-binding.json'))=='f489ecd01490359b89227118b94057d27c54d1ff40490b4d91c43e736cf68b00')
check('creation snapshot remains identified',J['output_hash_manifest']['quantitative-interface-binding.json']=='22d1d4501ddb39aee40d92db1f3fd4909d258d77e4f7c9d75bfec449c337b99d')
check('final actual metadata plan pin',sha(bs(H/'metadata-rebind-plan.json'))=='adf6f99e92f3715eae0c4b1634621971c3d050e4486f6c4bc4968e5aa33e899b')
check('label interface pin',sha(bs(H/'label-interface-plan.json'))=='e60f04dae54eb1a7d44c4371454352ab5c7d18c91c780b040f5f09d3eeaead71')
# Exact method and common-method protections.
method=txt('method-after.tex');before=txt('method-before.tex')
row='Current recommendation & ON; protocol default ON after late controls, no override \\\\\n'
check('one header row only',method.replace(row,'',1)==before and method.count(row)==1)
marker='\\subsection{Native model authority and scope}'
check('whole native method body literal',method[method.index(marker):]==before[before.index(marker):])
check('protected native body pin',sha(method[method.index(marker):].encode())==J['protected_native_feature_body_sha256'])
check('shared theory literal frozen pin',sha(frozen('report/topics/theory/binary-aliases.tex'))==J['protected_theory_sha256'])
discussion=txt('discussion-after.tex');dbefore=txt('discussion-before.tex')
prefix=dbefore.split('The current corrected-source recommendation',1)[0]
check('discussion method prefix literal',discussion.startswith(prefix) and sha(prefix.encode())==J['protected_discussion_method_prefix_sha256'])
# All older provenance bytes are recovered by exactly two heading reversals and removing append.
pa=txt('provenance-after.tex');pb=txt('provenance-before.tex')
append='\n\\subsection{Current late-controls successor: unchanged 2bae comparison}\n'
check('one current provenance append',pa.count(append)==1)
oldpart=pa.split(append,1)[0]
oldpart=oldpart.replace('\\subsection{Historical a767 protocol-state snapshot}','\\subsection{Current protocol state}',1)
oldpart=oldpart.replace('\\subsection{Historical initial corrected-source OFF assessment: 40809990538}','\\subsection{Current corrected-source assessment: 40809990538}',1)
check('old provenance exact after two heading reversals',oldpart==pb)
pdelta=json.loads(txt('provenance-delta.json'))
check('only two provenance replacements and one append',[v['kind'] for v in pdelta['changes']]==['replace','replace','insert'])
for k,v in J['immutable_original_OFF_history'].items():
    check('immutable history snapshot '+k,sha(bs(H/v['snapshot']))==v['sha256'] and bs(H/v['snapshot'])==frozen(v['path']))
# Metadata actual document mappings; no fictional provenance or source changes.
for p,s in M['actual_mapped_after_hashes'].items():
    file={'report/features/scip-binary-aliases.tex':'method-after.tex','report/results/scip-binary-aliases.tex':'results-after.tex','report/topics/discussion/binary-aliases.tex':'discussion-after.tex','report/provenance/scip-binary-aliases.tex':'provenance-after.tex'}[p]
    check('actual mapped document hash '+p,sha(bs(H/file))==s)
for p,s in M['unchanged_paths'].items():check('unchanged mapped path '+p,sha(frozen(p))==s)
check('real dedicated provenance path',M['dedicated_provenance_existing']=='report/provenance/scip-binary-aliases.tex')
D=json.loads(bs(J['canonical_judgment']['path']));A=json.loads(bs(J['accepted_packet']['path']))
for name,obj in [('D',D),('accepted',A)]:
    check(name+' ON default ON no override',obj['accepted_recommendation']=='on' and obj['numerical_default']=='on' and obj['explicit_default_override'] is False)
    check(name+' unchanged source/base/run',obj['candidate']==J['candidate'] and obj['baseline']==J['baseline'] and obj['run']==J['run_id'])
    check(name+' exact used run roles',obj['used_runs']==[40809990538,40779254550,40817702688,40876751066])
check('metadata matches accepted advice',M['current_judgment']['recommendation']=='on' and M['current_judgment']['protocol_default']=='on' and M['current_judgment']['explicit_override'] is False)
check('metadata unchanged source and comparison',M['source_unchanged']==J['candidate'] and M['performance_run_unchanged']==J['run_id'])
P=json.loads(bs(I['actual_publication']['path']));R=json.loads(bs(I['actual_registry_event']['path']))
check('actual publication ON/default ON no override',P['recommendation']=='on' and P['numerical_default']=='on' and P['explicit_default_override'] is False)
check('actual publication open unmerged default FALSE',P['verified_open_unmerged'] is True and P['branch_default'] is False)
check('actual publication unchanged comparison',P['candidate']==J['candidate'] and P['baseline']==J['baseline'] and P['run_id']==J['run_id'])
check('actual registry unchanged comparison',R['candidate']==J['candidate'] and R['baseline']==J['baseline'] and R['run_id']==J['run_id'])
updates=M['native_entry_current_field_updates'];hist=M['append_only_initial_OFF_snapshot']
check('current advice and actual publication/body fields updated',updates['current_performance_judgment_sha256']==J['canonical_judgment']['sha256'] and updates['current_measured_PR_publication_sha256']==I['actual_publication']['sha256'] and updates['current_measured_PR_body_sha256']=='4fadea94cece5f37bc84f2eeb7c39eea6cda9cef4b354086bd1b8cbcf3926764')
for field in ['current_status','corrected_candidate_validation_status','current_performance_judgment_sha256','current_measured_PR_body_sha256','current_measured_PR_publication_sha256']:check('original OFF metadata retained '+field,hist[field]==M['frozen_native_entry'][field])
check('original accepted OFF retained in metadata',hist['accepted_packet_sha256']=='9b41ece7f578efe76e11a6fb5ced1f2352f9060df327f8fe80308e561bfc5833')
# Actual interfaces and labels only: separately owned numerical contents are not replayed.
for k in ['our_reserved_source_status','quantitative_results_file','control_context_file','actual_publication','actual_registry_event']:
    v=I[k];check('actual interface '+k,sha(bs(v['path']))==v['sha256'])
for k,v in I['quantitative_owner_seal']['files'].items():check('separate quantitative seal '+k,sha(bs(v['path']))==v['sha256'])
Q=Path(I['external_packet']);qpeer=json.loads(bs(I['quantitative_owner_seal']['files']['review-independent-v1.json']['path']))
check('separate peer PASS331 pin',I['quantitative_owner_seal']['separate_peer_checks_passed']==331 and I['quantitative_owner_seal']['files']['review-independent-v1.json']['sha256']=='103db99d36df8baa027175edeced3599af68e8c3c3bcbc80955c110f490d5815')
newprefix='data/scip-corrected-ab5d7f0d/scip-binary-aliases/local/late-controls-final-v1/decision-evidence/'
entry=txt('results-after.tex');status=txt('source-status.tex')
inputs=re.findall(r'\\input\{([^}]+)\}',entry)
check('only two actual successor inputs',inputs==[newprefix+'source-status',newprefix+'results'])
check('current wrapper and provenance navigation','\\label{tab:topic-results-binary-aliases}' in entry and '\\hyperref[app:scip-binary-aliases]' in entry)
check('distinct reserved status and quantitative results labels',I['our_reserved_source_status']['label']!=I['quantitative_results_file']['label'] and '\\label{'+I['our_reserved_source_status']['label']+'}' in status and '\\label{'+I['quantitative_results_file']['label']+'}' in bs(I['quantitative_results_file']['path']).decode())
seen=[]
for v in L['successor_labels']:
    data=bs(Q/v['prepared_file']);check('actual label file pin '+v['prepared_file'],sha(data)==v['sha256']);check('actual label '+v['label'],'\\label{'+v['label']+'}' in data.decode());seen.append(v['label'])
check('successor labels distinct',len(seen)==len(set(seen)))
check('no old measured label aliased in generated docs',not any('\\label{'+v['label']+'}' in method+entry+discussion+status for v in L['immutable_old_result_labels_not_aliased']))
check('generic table navigation intentionally retained','tab:topic-results-binary-aliases' in L['generic_navigation_preserved'])
check('exact old active measured labels retired',len(L['immutable_old_result_labels_not_aliased'])==12)
check('actual history archive labels remain separate',len(L['inactive_authority_archive_labels'])==2)
# These prose checks corroborate the manual factual reading against saved accepted authority.
for name,needles in {
 'current status authority':['4db15bb5','b6f777b1','ad91eb4d','fffde16a','protocol default ON and no override','branch\ndefault remains FALSE','PR 6 is open and unmerged','ordinary copies\nremain eligible','no main-only policy'],
 'unchanged evidence and real history':['original d974 OFF/9b41','control1-only drafts','same comparison','does not add a feature measurement'],
}.items():
    for needle in needles:check(name+': '+needle,needle in status)
for name,needles in {
 'loss and bounded controls':['blend480','fo8','40817702688','40876751066','all 1552','475 and 482','not a disabled-feature rerun','shared cached\nBASE counts once','No control refreshes that noise','not equal behavior'],
 'adverse and process caveats':['247 adverse','13 cases inside and 234 outside','chimera_selby-c16-01','chimera_selby-c8-onc8-01','chimera_selby-c8-onc8-02','acopf_case6468rte_qcqp','hydroenergy3','5.33644600515254','acopf_caseactivsg25k_qcqp','absent from both accepted\nself kill sets','initial mechanical UNRESOLVED','not published as an accepted point','no\nfresh final-point replay'],
 'advice history and scope':['original \\texttt{d9746931} OFF','\\texttt{9b41ece7}','not rewritten, erased or labeled wrong','Ordinary copies remain eligible','no other method\'s main-only policy','neither whole-solve inactivity nor zero overhead','branch switch remains FALSE','open and unmerged'],
}.items():
    for needle in needles:check(name+': '+needle,needle in discussion)
# Labels already used for navigation remain in their actual mapped documents.
alltext=method+entry+discussion+pa+frozen('report/topics/binary-aliases.tex').decode()
for label in M['preserved_navigation_labels']:check('preserved navigation '+label,'\\label{'+label+'}' in alltext)
result={
 'kind':'Independent bounded factual aliases late-controls documentation review',
 'status':'PASS','findings':[],
 'reviewer':'/root/local_environment/energy_certificate_check/aggregate_intake_peer',
 'frozen_report_commit':J['frozen_report_commit'],
 'scope':'Document/status/performance-interpretation, protected bytes, history, paths, labels and actual saved interface bindings only. No source, mathematical proof, raw records, calculator, quantitative-value replay, solver, tests, build or shared-worktree edit.',
 'checks_passed':len(checks),'checks':checks,
 'manual_factual_read':'The generated current ON/default ON/no-override advice matches the accepted late-controls packet for the same source, feature comparison, metrics and quality. Both losses, adverse and process evidence, control limits and ordinary-copy eligibility remain explicit. Original OFF and control1-only preparation remain immutable history, not incorrect or withdrawn advice. The two provenance heading changes and current append are reversible without changing old body records.',
 'reviewed_creation_snapshot':record(H/'frozen-inputs-and-delta.json'),
 'final_interface':record(H/'quantitative-interface-binding.json'),
 'label_interface':record(H/'label-interface-plan.json'),
 'metadata_rebind_plan':record(H/'metadata-rebind-plan.json'),
 'document_files':{n:record(H/n) for n in ['method-after.tex','results-after.tex','discussion-after.tex','provenance-after.tex','source-status.tex']},
 'accepted_authority':{k:J[k] for k in ['canonical_judgment','accepted_packet','independent58review']},
 'actual_quantitative_interface':{k:I[k] for k in ['quantitative_results_file','control_context_file','quantitative_owner_seal']},
 'actual_publication':I['actual_publication'],'actual_registry_event':I['actual_registry_event'],
 'separate_quantitative_review':'Saved-to-printed values belong to the separate quantitative peer PASS331 (103db99d...). This factual review verifies its actual file/metadata pins and routing, not its numeric rows or underlying data.',
 'planned_sealing_scope':'This approval carries forward through planned status/peer-receipt/combined-manifest sealing additions only, provided the five reviewed TeX files, protected text, actual quantitative interface files and authority hashes remain unchanged. Final seal bookkeeping does not require another factual or source/math/data gate.',
 'creation_snapshot_note':'frozen-inputs-and-delta.json remains its creation snapshot. Its older quantitative-interface and metadata-rebind-plan hashes are intentionally superseded by the exact final interface pin above; no TeX or numerical content changed.',
 'no_extra_gate':True,
}
(H/'review-independent-factual.json').write_text(json.dumps(result,indent=2)+'\n')
md='''# Independent aliases late-controls documentation review\n\nPASS. No factual, LaTeX-routing or protected-text issue was found in the bounded review. The current ON recommendation agrees with protocol default ON, without an override, for the unchanged 2bae source and comparison 40809990538. This is a later decision event, not another feature measurement.\n\nThe native method body and shared theory remain literal; the discussion method prefix is unchanged. Earlier provenance is recovered exactly by reversing two status headings and removing the current append. Original d974 OFF/9b41 and control1-only preparation remain immutable history. The mapped wrapper prints the current successor once, with distinct new measured-table labels, retained generic topic navigation and the real provenance appendix.\n\nThe prose retains both outside cutoff proof losses, all adverse-quality and process counterevidence, common-time slowdown, the two controls' class-versus-nonclock differences and their limited role. It makes no unique-cause, zero-overhead, noise-refresh, risk-waiver, main-only-policy or runtime-default/merge claim. Actual publication and registry records are bound.\n\nThe results file and control-context file are the actual sealed quantitative outputs (83217251... and dfa3f327...). Their separate saved-to-printed peer is PASS331 (103db99d...). I checked file, label and metadata routing; I did not replay quantitative rows, raw records, calculator logic, source, proof, tests, builds or solves. No shared report file was edited.\n\nThe adjacent JSON records all exact hashes and '''+str(len(checks))+''' successful bounded checks. The creation snapshot's earlier interface-metadata hash is superseded explicitly by the final interface binding f489ecd0..., with unchanged document and quantitative bytes. This approval carries forward through only planned status, peer-receipt and combined-seal metadata additions when all reviewed document, interface and authority pins remain unchanged. Those bookkeeping additions do not create another review gate.\n'''
(H/'review-independent-factual.md').write_text(md)
print(json.dumps({'status':'PASS','checks_passed':len(checks),'json':record(H/'review-independent-factual.json'),'markdown':record(H/'review-independent-factual.md'),'script':record(Path(__file__))},indent=2))
