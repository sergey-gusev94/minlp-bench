"""Read-only pending-R2 publication preflight. Writes only this directory."""
from pathlib import Path
import collections, datetime, difflib, gzip, hashlib, json, subprocess

OUT=Path(__file__).resolve().parent
PROPOSAL=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/benchmark-41010901828/report-proposal')
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030')
EXPECTED_HEAD='a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
COMMANDS=[]

def sha(data):return hashlib.sha256(data).hexdigest()
def fsha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def git(*args):
    COMMANDS.append({'cwd':str(REPORT),'argv':['git',*args]})
    return subprocess.check_output(['git',*args],cwd=REPORT)
def dump(name,value):
    target=OUT/name
    assert target.resolve().is_relative_to(OUT)
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(json.dumps(value,indent=2)+'\n')
def write(name,value):
    target=OUT/name
    assert target.resolve().is_relative_to(OUT)
    target.write_text(value)

started=datetime.datetime.now(datetime.timezone.utc).isoformat()
head=git('rev-parse','HEAD').decode().strip();assert head==EXPECTED_HEAD
initial_status=git('status','--porcelain=v1','--untracked-files=all','-z')
ready=json.loads((PROPOSAL/'ready-for-root.json').read_text())
manifest=json.loads((PROPOSAL/'candidate-manifest.json').read_text())
apply=json.loads((PROPOSAL/'root-apply-manifest.json').read_text())
seal=json.loads((PROPOSAL/'seal.json').read_text())
assert fsha(PROPOSAL/'candidate-manifest.json')==ready['core_manifest_sha256']==seal['candidate_manifest_sha256']
assert fsha(PROPOSAL/'seal.json')==ready['seal_sha256']
assert fsha(PROPOSAL/'standalone.pdf')==ready['standalone_PDF']['sha256']==seal['standalone_pdf_sha256']
assert ready['standalone_PDF']['pages']==45
assert ready['accepted_R2_performance_judgment'] is None and ready['official_R2_DATA_reviews']==[]
assert manifest['accepted_R2_judgment'] is None and manifest['official_DATA_reviews']==[]
core={}
for rel,item in manifest['files'].items():
    p=PROPOSAL/rel;assert p.is_file()
    assert p.stat().st_size==item['bytes'] and fsha(p)==item['sha256'],rel
    core[rel]=item
assert len(core)==150

review_checks=[]
for item in ready['proposal_reviews']:
    directory=PROPOSAL/item['directory'];receipt=directory/'receipt.json';review=directory/'review.md'
    assert fsha(receipt)==item['receipt_sha256']
    assert fsha(review)==item['report_sha256']
    d=json.loads(receipt.read_text())
    assert d==item['receipt']
    assert d.get('candidate_manifest_sha256',d.get('core_manifest_sha256'))==ready['core_manifest_sha256']
    verdict_key='official_R2_DATA_verdict' if 'official_R2_DATA_verdict' in d else 'official_DATA_verdict'
    assert d[verdict_key] is None and d['accepted_R2_performance_judgment'] is None
    review_checks.append({'directory':item['directory'],'reviewer':d.get('reviewer',d.get('identity')),'model':d.get('model'),'verdict':d['verdict'],'receipt_sha256':fsha(receipt),'review_sha256':fsha(review),'official_DATA_verdict':None})
assert len(review_checks)==2

inventory=json.loads((PROPOSAL/'copy-omission-inventory.json').read_text())['files']
counts=collections.Counter();git_cache={};inventory_checks=[]
for item in inventory:
    source=Path(item['source']);assert source.is_file(),str(source)
    assert source.stat().st_size==item['bytes'] and fsha(source)==item['sha256'],str(source)
    counts[item['action']]+=1
    if item['action']=='reference':
        key=(item['commit'],item['path'])
        if key not in git_cache:git_cache[key]=git('show',item['commit']+':'+item['path'])
        stored=git_cache[key]
    elif item['action']=='copy':stored=(PROPOSAL/item['path']).read_bytes()
    else:
        assert item['action']=='omit' and item['reason']
        inventory_checks.append({'source':str(source),'action':'omit','source_sha256':item['sha256'],'verified':True})
        continue
    assert len(stored)==item['stored_bytes'] and sha(stored)==item['stored_sha256'],item['path']
    decoded=gzip.decompress(stored) if item['encoding']=='gzip' else stored
    assert item['encoding'] in ['identity','gzip'] and sha(decoded)==item['sha256']
    assert len(decoded)==item['bytes']
    inventory_checks.append({'source':str(source),'action':item['action'],'path':item['path'],'encoding':item['encoding'],'source_sha256':item['sha256'],'verified':True})
assert len(inventory)==191 and dict(counts)=={'reference':172,'copy':17,'omit':2}

adds=[];destination_states=[]
for item in apply['operations']:
    source=PROPOSAL/item['source'];assert fsha(source)==item['sha256'] and source.stat().st_size==item['bytes']
    if item['operation']=='replace':
        assert item['destination']=='report/main.tex' and item['source']=='main-proposed.tex'
        continue
    assert item['operation']=='add' and item['preimage']=='ABSENT'
    dest=REPORT/item['destination']
    destination_states.append({'destination':item['destination'],'present':dest.exists(),'sha256':fsha(dest) if dest.is_file() else None})
    adds.append({'source':str(source),'destination':item['destination'],'sha256':item['sha256'],'bytes':item['bytes'],'required_preimage':'ABSENT','role':'Original hash-bound application addition'})
assert len(adds)==146
for item in ready['publication_supplement']:
    source=PROPOSAL/item['source'];assert fsha(source)==item['sha256'] and source.stat().st_size==item['bytes']
    dest=REPORT/item['destination']
    destination_states.append({'destination':item['destination'],'present':dest.exists(),'sha256':fsha(dest) if dest.is_file() else None})
    adds.append({'source':str(source),'destination':item['destination'],'sha256':item['sha256'],'bytes':item['bytes'],'required_preimage':'ABSENT','role':'Original hash-bound final proposal seal/review publication supplement'})
assert len(ready['publication_supplement'])==42
for name in ['root-apply-manifest.json','ready-for-root.json']:
    source=PROPOSAL/name;destination='report/data/pending-book-r2/'+name
    dest=REPORT/destination
    destination_states.append({'destination':destination,'present':dest.exists(),'sha256':fsha(dest) if dest.is_file() else None})
    adds.append({'source':str(source),'destination':destination,'sha256':fsha(source),'bytes':source.stat().st_size,'required_preimage':'ABSENT','role':'Explicit self-description completion; excluded from own original operations/supplement to avoid circular hashes'})
assert len(adds)==190 and len({x['destination'] for x in adds})==190
assert set(core)<=set(Path(x['source']).relative_to(PROPOSAL).as_posix() for x in adds)

original_main=(PROPOSAL/'main-preimage.tex').read_bytes()
proposed_main=(PROPOSAL/'main-proposed.tex').read_bytes()
current_main=(REPORT/'report/main.tex').read_bytes()
head_main=git('show',head+':report/main.tex')
base_main=git('show',apply['base_report_commit']+':report/main.tex')
include=b'\\include{chapters/pending-book-r2}\n'
assert original_main.count(b'\\appendix')==1 and include not in original_main
assert proposed_main==original_main.replace(b'\\appendix',include+b'\n\\appendix')
assert current_main.count(b'\\appendix')==1 and include not in current_main
current_post=current_main.replace(b'\\appendix',include+b'\n\\appendix')
write('main-with-pending-r2.tex',current_post.decode())
write('current-main-diff.patch',''.join(difflib.unified_diff(current_main.decode().splitlines(True),current_post.decode().splitlines(True),fromfile='a/report/main.tex',tofile='b/report/main.tex')))
main_plan={'contextual_proposal_base_commit':apply['base_report_commit'],'captured_preimage_sha256':sha(original_main),'base_commit_main_sha256':sha(base_main),'current_head':head,'current_HEAD_main_sha256':sha(head_main),'current_disk_main_sha256':sha(current_main),'current_disk_equals_captured_preimage':current_main==original_main,'current_HEAD_equals_captured_preimage':head_main==original_main,'base_commit_equals_captured_preimage':base_main==original_main,'prepared_current_postimage_sha256':sha(current_post),'prepared_postimage':str(OUT/'main-with-pending-r2.tex'),'operation':'Insert one literal include plus blank line immediately before the single appendix anchor; apply only if recorded current main hash still matches. If ROOT inserts other batch includes first, re-splice against its new main and record that new preimage, never overwrite it.','explanation':'The contextual base is977, but captured preimage already contains then-uncommittedJC07/BT04 additions and currently matchesa1b8; byte identity, not contextual commit text, governs replacement safety.'}

canonical={}
download=PROPOSAL.parent/'download/bench-41010901828'
for name in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
    rel='report/data/discopt-book-star-cuts/41010901828/'+name
    disk=(REPORT/rel).read_bytes();published=git('show',head+':'+rel);old=git('show',manifest['report_input_commit']+':'+rel)
    assert disk==published==old==(download/name).read_bytes()
    canonical[rel]=sha(disk)
r1_layers=ready['proposal_reviews'][0]['receipt']['independent_checks']['R1_six_layers_unchanged']
for rel,expected in r1_layers.items():
    assert fsha(REPORT/rel)==expected and sha(git('show',head+':'+rel))==expected
    assert sha(git('show',manifest['report_input_commit']+':'+rel))==expected
prior_tranche=json.loads(git('show',manifest['report_input_commit']+':report/data/measured-topic-extension/tranche.json'))
current_tranche=json.loads((REPORT/'report/data/measured-topic-extension/tranche.json').read_text())
assert prior_tranche['admissions']==current_tranche['admissions']
authority_paths=['report/data/campaign-decisions/measured-decisions.json','report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/decisions.csv','report/tools/source_history.py']
authority={}
for rel in authority_paths:
    data=(REPORT/rel).read_bytes();assert data==git('show',head+':'+rel)==git('show',manifest['report_input_commit']+':'+rel)
    authority[rel]=sha(data)
assert 'HISTORY_SHA256 = None' in (REPORT/'report/tools/source_history.py').read_text()
assert not (REPORT/'report/data/source-history/revisions.json').exists()
protected=json.loads((BASE/'preserved-worktree.json').read_text())['files']
assert len(protected)==476 and all(fsha(REPORT/rel)==h for rel,h in protected.items())
assert not {x['destination'] for x in adds}&set(protected)
assert not set(git('diff','--cached','--name-only','-z').decode().split('\0'))&set(protected)

# Record current state without assuming that concurrent ROOT integration is ours.
final_status=git('status','--porcelain=v1','--untracked-files=all','-z')
write('git-status-before.txt',initial_status.decode().replace('\0','\n'))
write('git-status-after.txt',final_status.decode().replace('\0','\n'))
dump('publication-plan.json',{'schema':1,'status':'PREPARATION_ONLY_NO_WRITES_TO_REPORT','input_report_head':head,'new_file_additions':adds,'main':main_plan,'root_prose_clarification':{'classification':'Minor nonblocking wording; ROOT acknowledged it will preserve the original and record the exact applied correction.','source':'pending-r2-results.tex','old':'No wrong/error flag establishes no new recorded solver-attributed wrong\nresult, not global correctness.','recommended':'Neither arm has a recorded wrong/error flag; the scalar-reference audit\ndoes not establish global solver correctness.','original_source_sha256':fsha(PROPOSAL/'pending-r2-results.tex'),'required_preservation':'Copy original sealed leaf to a separate original-proposal path before editing applied copy; record old/new hash and exact diff; fresh actual reviewers bind applied bytes.'}})
dump('inventory-verification.json',{'entries':inventory_checks,'actions':dict(counts),'immutable_reference_objects_read':len(git_cache)})
dump('destination-preimages.json',destination_states)
dump('commands.json',COMMANDS)
receipt={'schema':1,'status':'PASS_FOR_PENDING_REPORT_APPLICATION','reviewer':'/root/pending_r2_apply_preflight','model':'gpt-6.1-sol','model_basis':'Inherited parent runtime metadata; no override or provider introspection.','started_utc':started,'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_report_head':head,'proposal_root':str(PROPOSAL),'proposal_ready_sha256':fsha(PROPOSAL/'ready-for-root.json'),'core_manifest_sha256':fsha(PROPOSAL/'candidate-manifest.json'),'core_files_verified':150,'seal_sha256':fsha(PROPOSAL/'seal.json'),'proposal_final_reviews':review_checks,'source_inventory_entries_verified':191,'source_inventory_actions':dict(counts),'reference_objects_read':len(git_cache),'original_additions_verified':146,'publication_supplement_verified':42,'explicit_audit_self_descriptions_added_to_plan':2,'planned_new_files':190,'current_main':main_plan,'new_destinations_absent_at_preflight':all(not e['present'] for e in destination_states),'R2_canonical_download_HEAD_old_Git_exact':canonical,'R1_six_layers_unchanged':r1_layers,'accepted_admissions_unchanged':True,'matrix_ledger_registry_source_history_unchanged':authority,'HISTORY_SHA256':None,'successor_descriptor_present':False,'protected_files_unchanged_and_unstaged':476,'status_fingerprint_unchanged_during_verifier':initial_status==final_status,'official_R2_DATA_verdict':None,'accepted_R2_judgment':None,'calculated_numerical_default':'OFF','native_or_speed_claim':False,'blocking_findings':[],'minor_findings':[{'id':'wording-no-wrong-error','status':'ROOT acknowledged planned applied-copy clarification; no sealed bytes changed.','meaning':'Clarify recorded absence of wrong/error flags versus global correctness.'}],'scope':'Whole pending results/provenance exposition, immutable proposal/application/evidence/source/history transport preflight only. No fresh complete raw numerical recomputation or official DATA review.','operations':{'children':0,'shared_report_index_or_proposal_writes':0,'solver_build_native_probe_or_frozen_checker_runs':0,'remote_PR_workflow_merge_default_baseline_tag_actions':0,'writes_confined_to':str(OUT)},'planning_files':{'publication-plan.json':fsha(OUT/'publication-plan.json'),'inventory-verification.json':fsha(OUT/'inventory-verification.json'),'destination-preimages.json':fsha(OUT/'destination-preimages.json'),'commands.json':fsha(OUT/'commands.json')}}
dump('receipt.json',receipt)
print(json.dumps({'status':receipt['status'],'core_files':150,'inventory_entries':191,'new_publication_files':190,'main_preimage_matches_current':main_plan['current_disk_equals_captured_preimage'],'new_destinations_absent':receipt['new_destinations_absent_at_preflight'],'protected':476,'official_DATA':None,'shared_writes':0}))
