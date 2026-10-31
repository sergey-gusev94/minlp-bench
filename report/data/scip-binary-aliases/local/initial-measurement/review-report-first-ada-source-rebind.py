#!/usr/bin/env python3
"""Narrow saved-note wording rebind; inherit unchanged prior table transcription."""
from pathlib import Path
import hashlib,json
E=Path('/home/sgusev/work/minlp-campaign/binary-aliases');draft=E/'report-first-ada-decision-sections.tex';current=E/'report-decision-sections.tex';note=E/'decision-investigation.md';peer=E/'decision-review-independent.md';prior=E/'report-decision-sections-transcription-review.json';prior_md=E/'report-decision-sections-transcription-review.md'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(draft)==sha(current)=='12306fab8dab39e68d7dea12037e1b091b89d35da6c800b4ceadd57c5a5f0711'
assert sha(note)=='8065830d6deeb3db73dee019e7316596cc01b9731e26efd49d0913483f1c72e9'
assert sha(peer)=='58f3512c1bb4863e566e8097728934daca7274e3854a8ca43f6fdaa32078f0b8'
assert sha(prior)=='e6f372bdf7f794476ddf946b2750eb9ba2ca88a08b9c8e6cf45477b80a3bf677' and sha(prior_md)=='debf87ddb3387b01b8f8ab5485fa62fd1b5ce7db33e0553355814df213d42614'
old=json.loads(prior.read_text());assert old['status']=='PASS' and old['pending_draft_sha256']=='2f6741a231900c388c4fd1419cd2e3126f804b3f41f78f9cec12f72197d3a461'
s=draft.read_text();a=s.index(r'\section{Bounded source investigation and causal limits}');b=s.index(r'\section{Paired-limit solution and bound quality}',a);section=s[a:b]
for phrase in ['61 and 37 domination bonds, with no fixes','degree one and points to the same hub','zero new graph\nedges','graph fill-in explanation is not supported','one\ncomplement, $t_{b355}+t_{b361}=1$','transformed row \\path{lc386}','applicability, not actual server\nactivation or the number of accepted native aggregations','exact adverse mechanism remains unresolved','No numerical source defect is\nestablished. This assessment authorizes no policy change']:
 assert ' '.join(phrase.split()) in ' '.join(section.split()),phrase
for phrase in ['do not\nrecover the absent relation/LP/runtime trace','without\napplying native relations, presolving or solving','Any later separately authorized revision must retain it']:
 assert ' '.join(phrase.split()) in ' '.join(section.split()),phrase
n=note.read_text();p=peer.read_text()
assert '61 / 37 bonds; no fixes' in n and 'every selected vertex has degree one and points to the same hub' in n and 'no new graph edge is created' in n and 't_b355+t_b361=1' in n and 'lc386' in n
assert '61/37 degree-one MIS bond proposals with zero new graph edges' in p and 'not server publication or accepted aggregation counts' in p and 'Actual runtime causes remain unresolved' in p
# Reverse only the newly completed source section and pending-status paragraph.
previous=r'''\section{Source and causal investigation remains pending}

The recommendation awaits the author's bounded source/proposal
investigation and final root judgment. No mechanism is asserted here for
the severe MIS regressions or the other new loss. Cohort membership does
not prove activation, and source guards do not prove nonactivation or
zero integration cost on this execution. All three clear gains and three
new clear losses remain measurements of this exact source. This section
authorizes no implementation change, resource-cap change, feature repeat
or noise refresh. Any later separately authorized revision must preserve
this first measurement and its outcomes for the original commit.

'''
reconstructed=s[:a]+previous+s[b:]
new="No ON or OFF recommendation is inferred before root's final judgment.\nThe completed bounded source assessment leaves runtime causes unresolved. No baseline move, adjusted ratio, runtime\n"
previous="No ON or OFF recommendation is inferred before the pending source/proposal\nassessment and root judgment. No baseline move, adjusted ratio, runtime\n"
assert new in reconstructed;reconstructed=reconstructed.replace(new,previous);assert hashlib.sha256(reconstructed.encode()).hexdigest()=='2f6741a231900c388c4fd1419cd2e3126f804b3f41f78f9cec12f72197d3a461'
assert 'No ON or OFF recommendation is inferred before root\'s final judgment.' in s and 'No numerical source defect, changed policy' not in section
result={'status':'PASS','scope':'Narrow independent saved assigned-note wording and unchanged-data inheritance only. No raw/CSV statistics, implementation source, solver/suite, PDF/build or new policy/judgment review. Prior full table/reference/control/common-mean transcription remains separately bound.','first_run_draft_sha256':sha(draft),'current_draft_identical':True,'assigned_notes_match':True,'mis_proposals':{'counts':[61,37],'selected_degree':1,'fixes':0,'new_graph_edges':0,'scope':'Applicability only; no server publication/accepted aggregation count or runtime/fill-in cause.'},'pooling_ct2_complement':{'expression':'t_b355+t_b361=1','transformed_row':'lc386','scope':'Applicability only.'},'recommendation_pending':True,'first_ada_measurement_preserved':True,'reversing_only_source_section_and_pending_status_reconstructs_prior_2f_draft':True,'prior_data_transcription_receipt_sha256':sha(prior),'input_sha256':{str(x):sha(x) for x in [draft,current,note,peer,prior,prior_md]}}
(E/'report-first-ada-source-note-rebind.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS:narrow source-note facts/causal limits match; reversing only new passages reproduces prior2f data draft.')
