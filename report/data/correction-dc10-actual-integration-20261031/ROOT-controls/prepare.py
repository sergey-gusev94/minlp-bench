from pathlib import Path
import copy, datetime, hashlib, json, shutil, subprocess

B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
D=B/'correction-dc10-integration-20261031'
P=B/'report-correction-progress-proposal-20261031'
Q=B/'report-dc10-proposal-20261031'
O=D/'postimages'
N='report/data/correction-dc10-actual-integration-20261031'
HEAD='31ac5a4d6a1e1a15b22e210476ae07dd898a74ca'
def h(p):
    z=hashlib.sha256()
    with p.open('rb') as f:
        for block in iter(lambda:f.read(4*1024*1024),b''):z.update(block)
    return z.hexdigest()
def dump(p,v):
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def put(n,data):
    p=O/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data if isinstance(data,bytes) else data.encode());return p
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()==HEAD
assert not O.exists(), 'Prepared postimages already exist; do not overwrite'
O.mkdir()
a=json.loads((P/'application-manifest.json').read_text())
b=json.loads((Q/'APPLICATION-MANIFEST.json').read_text())
ops={};local=[]
for x in a['operations']:
    s=Path(x['source']);s=s if s.is_absolute() else P/s
    t=x['target'];dest=R/t
    if x['before_sha256'] is None:assert not dest.exists(),t
    else:assert h(dest)==x['before_sha256'],t
    assert s.stat().st_size==x['bytes'] and h(s)==x['sha256'],t
    if x['bytes']>32*1024*1024:
        st=s.stat()
        local.append({'logical_original_target':t,'retained_local_source':str(s),'bytes':x['bytes'],'sha256':x['sha256'],'mode':st.st_mode&0o7777,'mtime_ns':st.st_mtime_ns,'original_role':x['role'],'included_in_Git':False})
        continue
    put(t,s.read_bytes());ops[t]={'before_sha256':x['before_sha256'],'source_proposal':'correction-progress','original_postimage_sha256':x['sha256']}
for x in b['operations']:
    s=Q/x['source'];t=x['path'];dest=R/t;v=x['postimage']
    assert s.stat().st_size==v['bytes'] and h(s)==v['sha256'],t
    if x['require_absent']:assert not dest.exists(),t
    else:assert h(dest)==x['preimage']['sha256'],t
    assert t not in ops,t
    put(t,s.read_bytes());ops[t]={'before_sha256':None if x['preimage'] is None else x['preimage']['sha256'],'source_proposal':'DC10','original_postimage_sha256':v['sha256']}
def edit(n,old,new):
    p=O/n
    if not p.exists():
        put(n,(R/n).read_bytes());ops[n]={'before_sha256':h(R/n),'source_proposal':'ROOT-composition'}
    s=p.read_text();assert s.count(old)==1,(n,old[:150],s.count(old));p.write_text(s.replace(old,new))
edit('report/README.md','**29 of 45 notes families**,\nwith 16 remaining','**30 of 45 notes families**,\nwith 15 remaining')
edit('report/README.md','measurement, 51 other reviewed slots and 32 slots in unreviewed families.','measurement, 53 other reviewed slots and 30 slots in unreviewed families.')
edit('report/README.md','BT06 and BT09 add reviewed theory and four source/cost deferrals, with no\nimplementation or speed claim.','BT06, BT09 and DC10 retain reviewed theory with separate source/cost deferrals.\nDC10 adds conditional residual pruning and unconditional comparison envelopes;\nno real component, production consumer or total payoff is qualified in either solver.')
edit('report/README.md','data/bt06-bt09-actual-integration-20261031/work-remaining.json','data/correction-dc10-actual-integration-20261031/work-remaining.json')
edit('report/README.md','The [combined custody map]','The correction progress update publishes source patches, complete review reports,\nqualification and dispatch records. Its [local-capture index](data/correction-dc10-actual-integration-20261031/local-heavy-captures.json)\nidentifies the preserved heavy build/binary archives by exact local path and hash;\nthose archives are not included in Git and are not remotely recoverable from this PR.\nThe original full-application proposal remains preserved and was superseded only\nfor this publication scope. DC10\'s complete packet and portable custody are included.\n\nThe [combined custody map]')
edit('report/chapters/development-status.tex','29 complete theory/source families and 16 remaining. BT06 and BT09 add\nreviewed theory with independent native deferrals; no new measured assessment\nor speed decision follows.','30 complete theory/source families and 15 remaining. BT06, BT09 and DC10 retain\nreviewed theory with independent native deferrals; no new measured assessment\nor speed decision follows. DC10\'s conditional pruning and comparison enclosures\nare in Chapter~\\ref{ch:dc10-passive-mixed-port-gas}.')
edit('report/chapters/development-status.tex','implementation/baseline gates remain explicit; no count or advice changes.','implementation/baseline gates remain explicit; no measured-count or advice changes.\nSection~\\ref{sec:shared-core-progress-20261031} records the qualified SCIP source\nand submitted correction comparison, the unsuccessful Discopt implementation\nand its separate continuation. Neither record clears the feature holds.')
edit('report/chapters/features.tex','records 29 complete notes families\nand 16 remaining.','records 30 complete notes families\nand 15 remaining.')
edit('report/chapters/evidence/current-work-remaining.tex','cover 29 of the','cover 30 of the')
edit('report/chapters/evidence/current-work-remaining.tex','JC01, JC02, JC03, JC04, JC05, JC06, JC07, JC08, JC09; DC08;','JC01, JC02, JC03, JC04, JC05, JC06, JC07, JC08, JC09; DC08, DC10;')
edit('report/chapters/evidence/current-work-remaining.tex','Sixteen families lack','Fifteen families lack')
edit('report/chapters/evidence/current-work-remaining.tex','BT06 and BT09 each defer both native ports; their algorithmic bounds and\nexact reference checks do not establish native usefulness or solver speed.','BT06, BT09 and DC10 each defer both native ports; their algorithmic bounds and\nexact reference checks do not establish native usefulness or solver speed.\nDC10 still needs a complete real component, a safe current consumer/export and\nuseful exclusion beyond existing methods after all acquisition/replay costs.')
edit('report/chapters/evidence/current-work-remaining.tex','& 25 & 26 & 51','& 26 & 27 & 53')
edit('report/chapters/evidence/current-work-remaining.tex','Port slots in the 16 remaining families & 16 & 16 & 32','Port slots in the 15 remaining families & 15 & 15 & 30')
edit('report/chapters/evidence/current-work-remaining.tex','data/bt06-bt09-actual-integration-20261031/work-remaining.json','data/correction-dc10-actual-integration-20261031/work-remaining.json')
edit('report/chapters/evidence/root-bt06-bt09-adoption-20261031.tex','The current inventory in Section~\\ref{sec:current-work-remaining} therefore has','At that adoption checkpoint, the inventory had')
edit('report/chapters/evidence/root-bt06-bt09-adoption-20261031.tex','These conditional counts are not promised implementations or time estimates.','The later DC10 adoption updates the current inventory in\nSection~\\ref{sec:current-work-remaining}. These conditional counts are not\npromised implementations or time estimates.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','29 of 45 notes families are integrated, with 16 remaining.','30 of 45 notes families are integrated, with 15 remaining.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','51 other reviewed and 32 unreviewed.','53 other reviewed and 30 unreviewed.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','this proposal inspects no mutable solver checkout.','this report update inspects no mutable solver checkout.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','every reused archive and its complete member index without executing saved\nprograms.','the retained archives and their complete member indexes without executing saved\nprograms. The heavy build and binary originals remain at the exact local paths\nand hashes in \\path{data/correction-dc10-actual-integration-20261031/local-heavy-captures.json}.\nThey are not included in Git or remotely recoverable from this PR. The original\nfull-application proposal is preserved; this later publication-scope decision\ndoes not claim that all of its 322 operations were applied. Published source\npatches, reviews, qualification, failures, dispatch records and indexes remain\nreadable separately; the old archive recovery map requires those local originals.')
edit('report/chapters/evidence/shared-core-correction-progress-20261031.tex','ROOT retains actual integration, review of changed and affected content,\npublication and all benchmark/data/baseline decisions. This private component\nhas not received actual report-integration review.','The adjacent ROOT integration record governs this report application and\naffected-content review. All benchmark/data/baseline decisions remain separate.')
edit('report/chapters/dc10-passive-mixed-port-gas.tex','passes for private report preparation. This private proposal remains unapplied;\nROOT retains adoption, actual application, affected integration review and\npublication. The wrapper supplies current capture context without changing the\nscientific body.','passes for the authenticated packet. ROOT adopts the complete theory here;\nthe adjacent integration record governs actual application, affected review and\npublication. This wrapper supplies current context without changing the\nscientific body.')
edit('report/chapters/dc10-passive-mixed-port-gas.tex','report \\texttt{31ac5a4d}, with actual report integration still pending.','report \\texttt{31ac5a4d}; the later ROOT integration record governs this application.')
edit('report/chapters/dc10-passive-mixed-port-gas.tex','Planning guidance is separate and unapplied. If ROOT later adopts DC10 alone,\ncompleted theory families would be 30 of 45, with 15 remaining; first-port slots\nwould be 90: 7 accepted OFF, 0 qualified, 53 other reviewed, 30 unreviewed.\nDiscopt would be 4/0/26/15 and SCIP 3/0/27/15 in those categories.','ROOT\'s current versioned inventory adopts DC10 as the thirtieth complete\ntheory/source family, with 15 remaining. Its 90 first-port slots are\n7 accepted OFF, 0 qualified, 53 other reviewed and 30 unreviewed.\nDiscopt is 4/0/26/15 and SCIP 3/0/27/15 in those categories.\nThe original private planning proposal remains unapplied historical evidence.')
parent='report/data/bt06-bt09-actual-integration-20261031/work-remaining.json'
v=json.loads((R/parent).read_text());old=copy.deepcopy(v)
v['scope']='Current ROOT DC10 reviewed-family adoption and shared-core correction progress. Planning only; no new measurement/DATA/speed decision. Earlier checkpoints remain immutable.'
v['parent_checkpoint']={'path':parent,'sha256':h(R/parent)}
row=next(x for x in v['families'] if x['family']=='DC10')
row.update(full_report_theory_packet=True,ports={s:'reviewed_family_without_accepted_measurement' for s in ['discopt','scip']},report_leaf={'path':'report/chapters/evidence/dc10-passive-mixed-port-gas-body.tex','sha256':h(O/'report/chapters/evidence/dc10-passive-mixed-port-gas-body.tex')})
assert [x for x in v['families'] if x['family']!='DC10']==[x for x in old['families'] if x['family']!='DC10']
counts=v['counts'];counts.update(completed_report_theory_packets=30,remaining_family_theory_source_packets=15,other_unmeasured_ports_in_reviewed_families=53,port_slots_in_remaining_families=30)
for s in ['discopt','scip']:
    counts['per_solver'][s]['reviewed_family_without_accepted_measurement']+=1
    counts['per_solver'][s]['family_theory_source_packet_not_completed_here']-=1
assert sum(x['full_report_theory_packet'] for x in v['families'])==30
assert sum(counts[k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families'])==90
v['not_a_PR_commitment']='The83 slots without accepted first measurements remain conditional opportunities. DC10 and both BT06/BT09 ports remain source/cost deferred, without a native speed claim.'
dump(O/N/'work-remaining.json',v)
policy={'ROOT':'/root','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'NARROW_PUBLICATION_SCOPE_RECONCILIATION','original_application_manifest_sha256':h(P/'application-manifest.json'),'original_operations':len(a['operations']),'original_bytes':sum(x['bytes'] for x in a['operations']),'retained_locally_not_in_Git':local,'local_bytes':sum(x['bytes'] for x in local),'reason':'Preserve all original qualification captures locally; publish technical/source-review/failure/dispatch evidence and full hash/member indexes without multi-gigabyte binary archives. Protocol sections2/6 do not require all local build products in Git. No benchmark result artifact is omitted by this correction progress update.','limitations':'Heavy originals are NOT remotely recoverable from this PR. Original full-application manifest remains historical and is NOT claimed fully applied. Its archive recovery map requires these exact locally retained originals.','deletion_recompression_or_source_acceptance_change':False,'both_feature_holds_remain':True}
dump(O/N/'local-heavy-captures.json',policy)
context='''\\section{DC10 adoption and correction publication scope}
\\label{sec:root-dc10-correction-adoption-20261031}
ROOT adopts the complete DC10 theory in Chapter~\\ref{ch:dc10-passive-mixed-port-gas}.
Both independently reviewed mathematical contracts remain distinct: conditional
residual pruning never establishes existence, and unconditional comparison
enclosures supply no rational incumbent or whole-model completion. Both solver
ports remain source/cost deferred. The current inventory is 30 complete families
and 15 remaining; its 90 conditional first slots are seven accepted OFF, zero
qualified, 53 other reviewed and 30 unreviewed. No measured topic, assessment,
decision, source epoch or historical pin changes.

Section~\\ref{sec:shared-core-progress-20261031} records the accepted scoped SCIP
correction source and submitted comparison, alongside Discopt's unqualified first
attempt and authorized continuation. Both feature holds remain. The recorded run
status is a saved observation, not a refreshed result or DATA judgment.

The correction's heavy build/binary originals remain preserved locally with
exact paths, hashes and complete member indexes; they are not committed and are
not remotely recoverable from this PR. The explicit retention map is
\\path{data/correction-dc10-actual-integration-20261031/local-heavy-captures.json}.
The source patches, full reviews, qualification/failure records and dispatch
history are published. DC10's complete original packet and portable custody are
included. This narrow publication-scope reconciliation leaves the original full
proposal and all captures intact, and claims no full application of its archive
operations. It supplies no SOURCE/DATA, baseline, speed or merge authority.
'''
put('report/chapters/evidence/root-dc10-correction-adoption-20261031.tex',context)
edit('report/chapters/evidence/root-adoption-context-20261031.tex','\\input{chapters/evidence/shared-core-correction-progress-20261031}','\\input{chapters/evidence/shared-core-correction-progress-20261031}\n\n\\input{chapters/evidence/root-dc10-correction-adoption-20261031}')
for f in O.rglob('*'):
    if f.is_file():
        n=str(f.relative_to(O))
        if n not in ops:assert not (R/n).exists(),n;ops[n]={'before_sha256':None,'source_proposal':'ROOT-composition'}
entries=[]
for n,x in sorted(ops.items()):
    f=O/n;entries.append(dict(x,target=n,source=str(f.relative_to(D)),bytes=f.stat().st_size,sha256=h(f)))
dump(D/'composed-application.json',{'required_report_HEAD':HEAD,'scope':'Correction progress with explicit local-only heavy capture retention plus DC10 actual theory adoption','proposal_manifests':{'correction':h(P/'application-manifest.json'),'DC10':h(Q/'APPLICATION-MANIFEST.json')},'operations':entries,'local_capture_policy':N+'/local-heavy-captures.json','actual_report_reviewed':False,'source_DATA_speed_or_baseline_decision':False})
print(json.dumps({'prepared':len(entries),'bytes':sum(x['bytes'] for x in entries),'local_heavy_files':len(local),'local_heavy_bytes':sum(x['bytes'] for x in local),'application_sha256':h(D/'composed-application.json')}))
