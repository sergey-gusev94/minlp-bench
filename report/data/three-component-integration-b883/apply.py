"""ROOT contextual application of the sealed three-component report proposal."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=B/'report-ot02-ot04-jc04-proposal-b883'
D=Path(__file__).parent
N=R/'report/data/three-component-integration-b883'
C='b88359fc660a6f595e92334c5240b6a87ca0bff8'
def j(p):return json.loads(p.read_bytes())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2,allow_nan=False)+'\n')
def git(repo,*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(repo),*args])
assert sha(P/'seal.json')=='6a4d35eb4352b9086d2fd4a3980d1acbf5fe6a67e41ac814677363129e8808d4'
assert sha(P/'application-manifest.json')=='b7fadeade49fc187b3d0bc0e1b34730f26bb56f65b89f05e9f48baa3071c144a'
assert not N.exists()
audit=B/'three-component-proposal-independent-audit'
vote=j(audit/'receipt.json');assert vote['verdict']=='PASS' and not vote['unresolved_findings'] and not vote['conditions']
assert vote['proposal_seal_sha256']==sha(P/'seal.json') and vote['application_manifest_sha256']==sha(P/'application-manifest.json')
assert sha(audit/'report.md')==vote['report']['sha256']
assert sha(audit/'output-manifest.json')==vote['output_manifest']['sha256']
administrative_namespace='refs/t3/orchestration-v2/checkpoints/'
context=[]
for repo,before in j(P/'support/git-before.json').items():
    assert git(repo,'rev-parse','HEAD').decode().strip()==before['head']
    assert git(repo,'status','--porcelain=v1','--untracked-files=all').decode()==before['status']
    index=Path(git(repo,'rev-parse','--path-format=absolute','--git-path','index').decode().strip())
    assert sha(index)==before['index_sha256']
    old={l.split()[1]:l.split()[0] for l in before['refs'].splitlines()}
    now={l.split()[1]:l.split()[0] for l in git(repo,'show-ref').decode().splitlines()}
    diff={k:{'before':old.get(k),'after':now.get(k)} for k in sorted(old.keys()|now.keys()) if old.get(k)!=now.get(k)}
    for ref,change in diff.items():
        assert ref.startswith(administrative_namespace) and change['before'] is None and change['after'] is not None,(repo,ref,change)
        assert git(repo,'cat-file','-t',change['after']).decode().strip()=='commit',(repo,ref,change)
    context.append({'repository':repo,'HEAD_index_status_unchanged':True,'exact_administrative_ref_additions':diff})
for ref in j(P/'support/context-preimages.json'):
    assert hashlib.sha256(git(R,'show',ref['commit']+':'+ref['path'])).hexdigest()==ref['sha256']
    assert sha(R/ref['path'])==ref['sha256']
protected=j(B/'preserved-worktree.json')['files']
assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items())
app=j(P/'application-manifest.json')
for row in app['files']:
    source=P/'proposed'/row['path'];assert sha(source)==row['sha256'] and source.stat().st_size==row['bytes']
    dest=R/row['path']
    if row['action']=='new_file':assert not dest.exists(),row['path']
    else:
        assert row['action']=='append_existing_owner_at_eof'
        assert sha(dest)==row['preimage_sha256'] and dest.stat().st_size==row['preimage_bytes']
        assert source.read_bytes()==dest.read_bytes()+(P/row['append_path']).read_bytes()
N.mkdir(parents=True)
owned=set()
for row in app['files']:
    dest=R/row['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(P/'proposed'/row['path'],dest);owned.add(row['path'])
# Keep proposal controls, local previews, guidance and original append guards.
for path in sorted(P.rglob('*')):
    if not path.is_file() or path.is_relative_to(P/'proposed'):continue
    dest=N/'proposal-support'/path.relative_to(P);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dest);owned.add(dest.relative_to(R).as_posix())
for path in sorted(audit.rglob('*')):
    if not path.is_file():continue
    dest=N/'independent-storage-audit'/path.relative_to(audit);dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(path,dest);owned.add(dest.relative_to(R).as_posix())
main=R/'report/main.tex';text=main.read_text();anchor='\\include{chapters/jc01-cardinality-anchors}'
assert text.count(anchor)==1 and '\\include{chapters/quadratic-intersection-ray-normalization}' not in text
main.write_text(text.replace(anchor,anchor+'\n\\include{chapters/quadratic-intersection-ray-normalization}'));owned.add('report/main.tex')

# New planning is derived independently; the published b883 plan stays exact.
old_plan=R/'report/data/jc01-certificate-integration-636ec01/work-remaining.json'
plan=j(old_plan);families=plan['families']
replacement=j(P/'guidance/OT04-family-entry.json')
assert next(x for x in families if x['family']=='OT04')==replacement['entry_preimage']
families[families.index(replacement['entry_preimage'])]=replacement['proposed_complete_entry']
ot02=next(x for x in families if x['family']=='OT02')
assert ot02['ports']['scip']=='reviewed_family_without_accepted_measurement'
ot02['ports']['scip']='separate_authorized_investigation_without_accepted_measurement'
ot02.setdefault('report_followups',[]).append({'path':'report/chapters/evidence/scip-ot02-source-r2-implementation.tex','sha256':sha(R/'report/chapters/evidence/scip-ot02-source-r2-implementation.tex')})
jc04=next(x for x in families if x['family']=='JC04')
jc04.setdefault('report_followups',[]).append({'path':'report/chapters/evidence/jc04-centered-cost-strength.tex','sha256':sha(R/'report/chapters/evidence/jc04-centered-cost-strength.tex')})
plan['scope']='ROOT next report draft after immutable b883. Complete OT04 raises the documented theory/source count to27of45 only under this batch actual-report gate. OT02 is locally source-qualified with a completed but UNACCEPTED comparison; no new measured admission or speed judgment.'
counts=plan['counts'];counts.update(completed_report_theory_packets=27,remaining_family_theory_source_packets=18,accepted_measured_ports=5,authorized_unmeasured_investigations=1,other_unmeasured_ports_in_reviewed_families=48,port_slots_in_remaining_families=36)
categories=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
counts['per_solver']={solver:{key:sum(f['ports'][solver]==key for f in families) for key in categories} for solver in ['discopt','scip']}
assert counts['per_solver']['discopt']==dict(zip(categories,[3,0,24,18]))
assert counts['per_solver']['scip']==dict(zip(categories,[2,1,24,18]))
tranche_path=R/'report/data/measured-topic-extension/tranche.json';tranche=j(tranche_path)
plan['accepted_first_admissions']=[x['feature'] for x in tranche['admissions']];assert len(plan['accepted_first_admissions'])==5
plan['qualified_slot_definition']='Legacy authorized_unmeasured category means source-qualified without an accepted first measurement. Completed but unaccepted runs remain here; it is not a claim that no experiment ran.'
plan['not_a_PR_commitment']='The85slots without accepted first-port results are conditional opportunities, including one completed comparison awaiting DATA/ROOT decision and possible deferrals. No promised PR, engineering-week or speed forecast.'
plan['OT02_source_R2']={'source':'d0faf8be54bb91c75d730d9d933c6daedda9af68','PR':'https://github.com/sergey-gusev94/scip-dev/pull/33','run':'41097288193','status':'SOURCE_QUALIFIED_COMPLETED_COMPARISON_UNACCEPTED','speed_judgment':'PENDING_DATA_AND_ROOT'}
plan['OT04_theory']={'complete_packet':True,'native_rows_recovered':0,'ready_for_code':False,'both_solver_ports':'INDEPENDENTLY_DEFERRED'}
plan['JC04_centered_followup']='Complete offline1560-case diagnostic; no full post-fixed gap, centered native acceptance or speed. Existing fixed-source OFF unchanged. Later observation-only acquisition is a separate task.'
dump(N/'work-remaining.json',plan);owned.add((N/'work-remaining.json').relative_to(R).as_posix())
pending=next(x for x in tranche['pending'] if x['topic_id']=='ot02-nuclear-root-bounds')
assert pending['solvers']['scip']=='deferred';pending['solvers']['scip']='qualified-unmeasured'
assert not any(x['topic_id']=='ot04-quadratic-intersection-ray-normalization' for x in tranche['pending'])
tranche['pending'].append({'topic_id':'ot04-quadratic-intersection-ray-normalization','solvers':{'discopt':'deferred','scip':'deferred'}})
dump(tranche_path,tranche);owned.add(tranche_path.relative_to(R).as_posix())
module=R/'report/tools/measured_extension.py';text=module.read_text();text,n=re.subn(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$","TRANCHE_SHA256 = '"+sha(tranche_path)+"'",text);assert n==1;module.write_text(text);owned.add(module.relative_to(R).as_posix())

# Separate already-issued engineering/acquisition permissions are dated context.
for dirname in ['jc01-code-release-b883','jc04-post-on-acquisition-release-b883']:
    for name in ['ROOT-release.json','task.txt']:
        dest=N/'separate-releases'/dirname/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(B/dirname/name,dest);owned.add(dest.relative_to(R).as_posix())
for name in ['preapply-context-differences.json','initial-originals-guard-failure.log','proposal-storage-verification.log','apply-failed-exact-ref-guard.py','application-failed-exact-ref-guard.log']:
    dest=N/'ROOT-checks'/name;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(D/name,dest);owned.add(dest.relative_to(R).as_posix())
bridge={'status':'ROOT_ACCEPTED_EXACT_ADMINISTRATIVE_REF_EXCEPTION','initial_guard':'The original --originals check correctly refused any changed ref. All original physical hashes had passed; later automatic T3 checkpoint refs were added to the shared harness/report Git repository.',
    'exception_rule':{'namespace':administrative_namespace,'allowed':'new refs pointing to existing Git commit objects only','forbidden':'all modifications or deletions, and all additions outside this namespace'},'checked_repositories':context,
    'unchanged':'All HEADs, raw index bytes, full working statuses, source owners/preimages, protected476 and every existing ref, with no additions outside the administrative namespace, including heads/tags/remotes.',
    'proposal_verifier_and_seal_unchanged':True,'independent_storage_audit_not_misrepresented_as_approving_this_exception':True}
dump(N/'ROOT-administrative-ref-bridge.json',bridge);owned.add((N/'ROOT-administrative-ref-bridge.json').relative_to(R).as_posix())
script=N/'apply.py';shutil.copyfile(Path(__file__),script);owned.add(script.relative_to(R).as_posix())
dump(N/'ROOT-application.json',{'status':'APPLIED_PENDING_ACTUAL_REPORT_GATES','proposal_seal_sha256':sha(P/'seal.json'),'application_sha256':sha(P/'application-manifest.json'),'application_files':97,'exact_scientific_leaves':j(P/'support/leaf-identity.json'),'tranche_sha256':sha(tranche_path),'new_complete_family':'OT04','families_draft':27,'remaining_draft':18,'accepted_first_ports_unchanged':5,'new_DATA_admission_or_speed_judgment':False,'actual_report_integration_reviewed':False,'new_native_or_scientific_execution':False,'protected476_unchanged':True})
owned.add((N/'ROOT-application.json').relative_to(R).as_posix())
assert not owned&set(protected) and all(sha(R/p)==h for p,h in protected.items())
dump(D/'publication-paths.json',sorted(owned))
print(json.dumps({'status':'THREE_COMPONENTS_APPLIED_PENDING_ACTUAL_REPORT_GATE','owned_paths':len(owned),'families':27,'remaining':18,'accepted_first_ports':5,'qualified_unaccepted':1,'other_reviewed':48,'unreviewed':36,'new_measurement_admission':False},indent=2))
