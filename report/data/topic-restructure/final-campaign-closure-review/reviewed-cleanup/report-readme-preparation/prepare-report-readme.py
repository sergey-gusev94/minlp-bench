"""External final-current README authoring proposal; no W writes or review."""
from pathlib import Path
import difflib
import hashlib
import json
import subprocess

W=Path('/home/sgusev/worktrees/minlp-campaign-report')
C=Path('/home/sgusev/work/minlp-campaign')
OUT=Path(__file__).parent
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def rec(p):return {'path':str(p),'sha256':sha(p)}
assert not (OUT/'report-readme-after.md').exists(), 'Preserve any current author files.'
before=(W/'report/README.md').read_text()
body_start=before.index('The recorded main view has ')
body_end=before.index('Compiled documents:')
old_body=before[body_start:body_end]
new_body='''The accepted main view has 42 performance recommendations: 14 `on` and 28
`off`. The [current topic summary and impact table](chapters/features.tex)
retains each isolated comparison. All 42 implementations now have advice
bound to their qualified heads. Earlier recommendations, including native
Boolean OFF, aliases OFF and aggregate e304 OFF, remain history in the
[measured master](data/campaign-decisions/measured-decisions.json) and
[append-only ledger](decisions.csv).

Discopt supplies 22 recommendations, eight ON and fourteen OFF, against its
unchanged baseline. Twenty native AB5 topics supply six ON and fourteen
OFF, with 21 distinct source-specific feature comparisons and 22 judgment
records. [Aliases](topics/binary-aliases.tex) is ON after its accepted
late-controls reassessment of the unchanged run `40809990538`; that advice
adds no comparison or workflow. [Aggregate-row a61](topics/integer-aggregate-row.tex)
and the corrected-source [count-frontier](topics/count-frontier.tex) are OFF.
Their earlier source-specific evidence remains separate. Native
[integer quadratic](topics/integer-quadratic.tex) is ON by explicit override
of strict numerical OFF; its full ratio remains above the unchanged 1.01
guard. Each topic retains its positive results, losses, costs and limits.

The corrected SCIP baseline is frozen at
`ab5d7f0d7f94588f9112b5a2800e53da1a855bcf`, through annotated tag
`b0175d15e49f19ee8fde6ecb7bcd66b28cd6edfb`. Accepted source comparison
`40771432260` and fresh self-comparison `40779254550` retain their different
roles. The [baseline chapter](chapters/baselines.tex) binds the actual move,
freeze, BASE/cache origin and source-bound noise. It preserves every
inherited wrong/error flag, actual elapsed cost, quality change, process
risk and source limitation. Old a767 and failed-source evidence remains
historical. Neither freeze nor finite validation establishes global solver
correctness, a timing distribution or a unique runtime cause.

All four requested logical temporal controls are incorporated: two per
solver. The [baseline/control evidence](baselines/execution-and-controls.tex)
retains their actual profiles, ordering and individual favorable and
adverse observations without a FIFO assumption. Discopt has three fresh
24-worker baseline observations: the origin BASE and two control CANDs.
Native AB5 has four fresh baseline arms across three dedicated workflows:
self BASE, self CAND and the two control CANDs. Cached BASE copies count
once. The six derived native contrasts are not six independent observations
or a timing distribution. Administrative recovery preserves original bytes
and adds no control slot, workflow measurement or fresh solve. The
post-freeze AB5 record has 24 measurement workflows: 21 feature comparisons,
the self-comparison and two controls. Control context supplies no automatic
rescore, noise refresh, unique causal diagnosis or risk waiver.

All results remain isolated by solver, source, baseline, options and
measurement role. Gains and savings are not summed across comparisons, and
ON advice does not establish the performance of an assembled configuration.
The [selection boundary](chapters/scope.tex) and 65-contract catalog remain
unchanged; the theorem-only C11 gap is unimplemented and not selected for
the 42-implementation scope. Its exclusion creates no open implementation
or experiment task. Incumbent-only work remains in the separate archive.

All solver PRs remain unmerged under the user's instruction. Recommendations
change neither branch defaults nor merge status. No combined-feature or
integrated-configuration comparison has been performed in this no-merge
scope. Any later integration and its full-set 60/600-second comparisons
require later explicit user authorization; they are not extra jobs promised
by this report.

'''
changes=[{'role':'Replace transient progress body with direct accepted-current outcomes and stable owning evidence links','before':old_body,'after':new_body}]
after=before[:body_start]+new_body+before[body_end:]
old_integration='''Joint discussion compares the separate observations without adding isolated
gains or claiming combined performance. State supported explanations and causal
unknowns, including missing expected speedups and adverse outcomes. The final
integrated comparison is the evidence for feature interactions. Keep complete
provenance available in supporting sections without allowing obsolete methods or
historical status statements to replace the current method and decision.'''
new_integration='''Joint discussion compares the separate observations without adding isolated
gains or claiming combined performance. State supported explanations and causal
unknowns, including missing expected speedups and adverse outcomes. These
isolated comparisons do not measure feature interactions. Any later integrated
comparison requires later explicit user authorization to integrate and define
its configuration. Keep complete provenance available in supporting sections
without allowing obsolete methods or historical status statements to replace
the current method and decision.'''
old_publication='''code default nor merge status. Publication retains the protocol limitations:
development-exposed sets, one solve per arm, reused earlier baselines and
unmeasured combinations outside the final integrated comparison.'''
new_publication='''code default nor merge status. Publication retains the protocol limitations:
development-exposed sets, one solve per arm, reused earlier baselines and
unmeasured feature combinations. No integrated comparison has been performed
within the current no-merge scope.'''
for role,a,b in [('Make later integration explicitly conditional in topic-writing guidance',old_integration,new_integration),('Remove presumed integrated-comparison result from publication limitations',old_publication,new_publication)]:
    assert after.count(a)==1
    after=after.replace(a,b,1)
    changes.append({'role':role,'before':a,'after':b})
for name,text in [('before',before),('after',after)]:
    (OUT/f'report-readme-{name}.md').write_text(text)
for direction,a,b in [('forward',before,after),('reverse',after,before)]:
    (OUT/f'report-readme-{direction}.patch').write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='report/README.md',tofile='report/README.md')))
x=before
for c in changes:
    assert x.count(c['before'])==1
    x=x.replace(c['before'],c['after'],1)
assert x==after
for c in reversed(changes):
    assert x.count(c['after'])==1
    x=x.replace(c['after'],c['before'],1)
assert x==before
frontier=C/'count-frontier/scip-corrected-ab5d7f0d/decision-delegated-final-40909287519-v1.json'
frontier_accepted=C/'campaign-adjudication/scip-count-frontier-scip-corrected-ab5d7f0d-40909287519/accepted-final-packet-v1.json'
aliases=C/'campaign-adjudication/scip-binary-aliases-scip-corrected-ab5d7f0d-40809990538/late-controls-final-v1/accepted-final-packet-v1.json'
assert sha(frontier)=='58407a17a511e40a4f51a91dad4adacbb1be584dd4400df7ada6e5abd061eb73'
assert sha(frontier_accepted)=='3378593fa538555cd61c685d8ae1f321eeebda36086319cf206bec1b15ed35d6'
assert sha(aliases)=='b6f777b10fb62deb2ca48ca8959f193baaf8ddea01b927f446bae2d81348704a'
manifest={
 'kind':'External report README final-current authoring proposal; not independent review or shared publication',
 'status':'AUTHORING PROPOSAL; await actual owner final matrix/bodybundle binding and one later batched factual/editorial review',
 'observed_parent':subprocess.check_output(['git','rev-parse','HEAD'],cwd=W,text=True).strip(),
 'target':str(W/'report/README.md'),
 'observed_target':rec(W/'report/README.md'),
 'changes':changes,
 'application':'Rebase exactly these three declared fragments if owner edited README; replace no other bytes. Complete before/after and forward/reverse supplied. No current introduction or other counts file is supplied.',
 'known_parent_final_facts':{'main_implementations':42,'main_ON':14,'main_OFF':28,'Discopt':{'records':22,'ON':8,'OFF':14},'native_AB5':{'topics':20,'ON':6,'OFF':14,'feature_comparisons':21,'judgment_records':22,'postfreeze_measurement_workflows':24,'self_workflows':1,'control_workflows':2,'fresh_baseline_arms':4,'dedicated_baseline_workflows':3,'derived_native_pair_views':6}},
 'unresolved_external_bindings_only':{'owner_final_matrix_and_bodybundle':None,'final_master_and_ledger_snapshot_receipts':None,'actual_report_readiness_record':None},
 'omitted_live_totals':'Master/ledger totals are unnecessary here and deliberately omitted until actual owner final snapshot binding. No readiness claim, pending macro or unbound field appears in live prose.',
 'inputs':{str(p):sha(p) for p in [W/'report/baselines/execution-and-controls.tex',W/'report/chapters/baselines.tex',frontier,frontier_accepted,aliases]},
 'preservation':{'opening_topic_intro_literal':after[:body_start]==before[:body_start],'building_layout_and_guidance_literal_except_two_declared_integration_clauses':True,'historical_status_body_preserved_in_before_file':True,'all_historical_data_source_qualification_math_algorithms_publication_authority_untouched':True,'Discopt_three_native_four_baseline_observations_distinct':True,'no_FIFO_or_distribution_or_causality_claim':True,'no_source_default_merge_readiness_change':True,'no_PROTOCOL_delta':True},
 'mechanical_checks':'Exactly three declared fragments reconstruct the after file and reverse exactly. This is not a factual review.',
 'actions':'No W edit/build, source/math/proof/raw/test/calculator/solver replay, experiment, independent review, readiness or merge action.',
 'producer':rec(Path(__file__)),
 'outputs':{str(p):sha(p) for p in sorted(OUT.iterdir()) if p.is_file()},
}
(OUT/'report-readme-proposal.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(json.dumps({'before':rec(OUT/'report-readme-before.md'),'after':rec(OUT/'report-readme-after.md'),'manifest':rec(OUT/'report-readme-proposal.json'),'forward':rec(OUT/'report-readme-forward.patch'),'reverse':rec(OUT/'report-readme-reverse.patch'),'observed_target':manifest['observed_target']},indent=2))
