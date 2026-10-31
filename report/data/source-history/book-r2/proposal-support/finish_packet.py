"""Seal proposal controls after private checks; no publication or shared writes."""
from pathlib import Path
import collections
import gzip
import hashlib
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
OUT = HERE / 'proposed'
PREFIX = 'report/data/source-history/book-r2'
REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
ORIGIN = '9b332a9fed93a04c11213296581c923cbefb78e5'
def sha(b): return hashlib.sha256(b).hexdigest()
def encode(x): return (json.dumps(x, indent=2) + '\n').encode()
def save(name, x):
    p=HERE/name; p.parent.mkdir(parents=True,exist_ok=True); p.write_bytes(encode(x)); return sha(p.read_bytes())
def git(name): return subprocess.check_output(['git','-C',str(REPO),'show',ORIGIN+':'+name], stderr=subprocess.DEVNULL)

# Recheck source scientific inputs and every copied/reference/omitted item at seal.
inventory_path=OUT/PREFIX/'copy-omission-inventory.json'
inventory=json.loads(inventory_path.read_bytes())
for entry in inventory['entries']:
    original=Path(entry['source']).read_bytes()
    assert sha(original)==entry['source_sha256'] and len(original)==entry['source_bytes']
    if entry['action']=='immutable-Git-reference':
        assert git(entry['path'])==original
    elif entry['action']!='explicit-omission':
        b=(OUT/entry['path']).read_bytes()
        assert sha(b)==entry['stored_sha256'] and len(b)==entry['stored_bytes']
        assert (gzip.decompress(b) if entry['action']=='deterministic-gzip' else b)==original
published=json.loads((OUT/PREFIX/'published-evidence.json').read_bytes())
for entry in published:
    b=git(entry['path']);assert sha(b)==entry['sha256'] and len(b)==entry['bytes']
    if 'decompressed_sha256' in entry:
        raw=gzip.decompress(b);assert sha(raw)==entry['decompressed_sha256'] and len(raw)==entry['decompressed_bytes']
assert len(json.loads((OUT/PREFIX/'protected476-verification.json').read_bytes()))==476

for name in ['validation/source-history-tests-after-fixture-fix.stdout','validation/measured-extension-tests.stdout']:
    text=(HERE/name).read_text();assert re.search(r'Ran 19 tests.*\n\nOK',text,re.S), name
check=json.loads((HERE/'validation/actual-proposal-check.json').read_bytes())
assert check['current']['documents']['main']['topics']==22 and check['current']['extension_measurements']==4

# Capture exact disposable fixture identities, then omit their duplication from
# publication; they are transport, not additional original evidence.
fixture_inventory=[]
for p in sorted((HERE/'fixture').rglob('*')):
    if p.is_file():
        b=p.read_bytes();fixture_inventory.append({'path':p.relative_to(HERE/'fixture').as_posix(),'bytes':len(b),'sha256':sha(b)})
save('validation/complete-private-fixture-inventory.json',fixture_inventory)

save('build/visual-inspection.json', dict(author_readback=True,independent_review=False,
    inspected_pages=[38,39,41,42,44,86], pdf_sha256=sha((HERE/'build/standalone.pdf').read_bytes()),
    finding='Accepted R2 wrapper precedes exact pending body; loss, quality, process and provenance tables readable, no clipping observed; no overfull hboxes.',
    added_render_commands=[['pdftoppm','-f',str(n),'-singlefile','-r','95','-png','build/standalone.pdf','build/'+label] for n,label in [(41,'r2-losses'),(44,'r2-costs')]]))
save('failed-attempts.json', dict(
    native_solver_build_test_attempts=0,
    records=[
      dict(phase='private fixture completion',record='validation/fixture-completion-attempts.json',
           result='87 missing immutable transport inputs were loaded by exact 9b path; unchanged checker then passed. No production validation rule was mocked.'),
      dict(phase='standalone readback script r1',record='build-first-attempt.stdout',preserved='attempts/build-r1',
           script='attempts/build_standalone-r1.py',result='PDF compiled; readback script sought an unnecessary author JSON not materialized in the fixture. Removed that unused read; final script checks exact rendered table names.'),
      dict(phase='v1 synthetic metadata tests before fixture pin isolation',record='attempts/measured-extension-tests-original-fixture.stdout',
           result='18 FileNotFound errors: non-None production pin looked for a real descriptor in the synthetic v1 empty-history fixture. Added fixture-only set/restore of None; 19 v1 and 19 successor tests pass. Production behavior unchanged.'),
      dict(phase='first proposal seal control',record='finish-first-attempt.stdout',preserved='attempts/first-seal',
           result='Final status print changed its own redirected stdout after manifest enumeration. Final seal emits no status output; subsequent manifest readback verifies every included file. No scientific input or accepted binding changed.')]))

# Preserve this proposal's own evidence as new publishable support. Controls are
# explicitly excluded from recursion and listed separately below.
support=[]
for name in ['ROOT-APPLY.md','tools-README-addition.md','prepare.py','validate_private.py','build_standalone.py','finish_packet.py',
             'matrix-row.json','ledger-event.json','ledger-suffix.csv','history-pin.json','failed-attempts.json',
             'build-first-attempt.stdout','build-second-attempt.stdout']:
    support.append(HERE/name)
for directory in ['validation','build','attempts']:
    support.extend(p for p in sorted((HERE/directory).rglob('*')) if p.is_file())
support_inventory=[]
for p in sorted(set(support)):
    name=p.relative_to(HERE).as_posix();b=p.read_bytes();stored=b
    dest=PREFIX+'/proposal-support/'+name
    if len(b)>32768 and p.suffix in ('.json','.txt','.stdout','.log','.tex','.aux','.out'):
        stored=gzip.compress(b,mtime=0);dest+='.gz'
    target=OUT/dest;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(stored)
    support_inventory.append(dict(source=name,destination=dest,source_bytes=len(b),source_sha256=sha(b),
                                  stored_bytes=len(stored),stored_sha256=sha(stored),
                                  action='gzip' if stored!=b else 'copy'))
save('proposal-support-inventory.json',support_inventory)
(OUT/PREFIX/'proposal-support-inventory.json').write_bytes((HERE/'proposal-support-inventory.json').read_bytes())

changed=[];new=[];unchanged=[]
for p in sorted(OUT.rglob('*')):
    if not p.is_file():continue
    name=p.relative_to(OUT).as_posix();b=p.read_bytes()
    try:before=git(name)
    except subprocess.CalledProcessError:before=None
    item=dict(path=name,proposal_path='proposed/'+name,postimage_sha256=sha(b),postimage_bytes=len(b))
    if before is None:
        item['precondition']='absent';new.append(item)
    elif before==b:
        item['preimage_sha256']=sha(before);unchanged.append(item)
    else:
        item.update(preimage_sha256=sha(before),preimage_bytes=len(before))
        (HERE/'preimages'/name).parent.mkdir(parents=True,exist_ok=True)
        (HERE/'preimages'/name).write_bytes(before)
        item['application']='pin-hunk-only' if name=='report/tools/source_history.py' else ('append-exact-event' if name in ['report/decisions.csv','report/data/campaign-decisions/measured-decisions.json'] else 'exact-preimage-replacement')
        changed.append(item)
assert len(changed)==9,(len(changed),[x['path'] for x in changed])
rawmatrix=git('report/data/campaign-decisions/measured-decisions.json')
assert (OUT/'report/data/campaign-decisions/measured-decisions.json').read_bytes().startswith(rawmatrix[:-3])
assert (OUT/'report/decisions.csv').read_bytes().startswith(git('report/decisions.csv'))
assert git('report/data/campaign-execution/topic-map.json')==(HERE/'preimages/report/data/campaign-execution/topic-map.json').read_bytes()
assert git('report/data/campaign-execution/current-source-chapters.json')==(HERE/'preimages/report/data/campaign-execution/current-source-chapters.json').read_bytes()
save('application.json',dict(schema=1,status='PRIVATE_PROPOSAL_ONLY_ROOT_ACTUAL_GATE_REQUIRED',origin_commit=ORIGIN,
    changed=changed,new_files=new,unchanged_fixture_inputs=unchanged,
    main_tex_splice=dict(path='report/main.tex',immutable_preimage_sha256=sha(git('report/main.tex')),
        remove_exactly_one='\\include{chapters/pending-book-r2}\n',preserve_current_unrelated_changes=True,
        no_whole_file_postimage_supplied=True),
    tools_README_splice=dict(path='report/tools/README.md',immutable_preimage_sha256=sha(git('report/tools/README.md')),
        append_fragment='tools-README-addition.md',fragment_sha256=sha((HERE/'tools-README-addition.md').read_bytes()),
        preserve_current_unrelated_changes=True),
    unchanged_authority=[{'path':name,'sha256':sha(git(name))} for name in [
        'report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json',
        'report/data/measured-topic-extension/tranche.json','report/tools/measured_extension.py','report/tools/check_topic_report.py']],
    root_owned_pending_tranche_and_global_summary_changes='Do not copy immutable fixture pending statuses or stale whole files over ROOT concurrent work.',
    final_controls_to_publish=[dict(source=name,destination=PREFIX+'/proposal-support/'+name,
        hash_rule='Use ready-receipt.json/packet-manifest.json bound identity; control itself is explicitly self-excluded.') for name in ['application.json','proposal-support-inventory.json','packet-manifest.json','ready-receipt.json']],
    order_limitation='All first admissions precede the successor suffix; future first admissions require separately reviewed migration. No unsupported interleaving.',
    runtime_behavior_changes=False,test_fixture_only_change=True,no_merge_default_baseline_tags_or_remote=True))

payload=[]
for p in sorted(HERE.rglob('*')):
    if not p.is_file() or any(x in p.relative_to(HERE).parts for x in ['fixture','temporary']):continue
    name=p.relative_to(HERE).as_posix()
    if name in ['packet-manifest.json','ready-receipt.json']:continue
    b=p.read_bytes();payload.append(dict(path=name,bytes=len(b),sha256=sha(b)))
manifest=dict(schema=1,status='PRIVATE_READY_FOR_ROOT_REVIEW_NOT_PUBLICATION_ACCEPTED',origin_commit=ORIGIN,files=payload,
    explicit_self_exclusions=['packet-manifest.json','ready-receipt.json'],
    excluded_trees=[dict(path='fixture/',reason='Disposable ordinary-file immutable transport; complete per-file inventory retained in validation/complete-private-fixture-inventory.json and publication support. Not original evidence; no full fixture publication requested.'),
                    dict(path='temporary/',reason='Disposable metadata-test fixtures, cleaned by test suites; no scientific evidence excluded.')],
    original_review_self_excluded_controls='Complete directory enumeration includes receipt.json, receipt.sha256 and every extra control outside reviewer outputs maps; copy-omission inventory records their storage. No reviewer self-seal is presented as covering itself.',
    support_inventory_sha256=sha((HERE/'proposal-support-inventory.json').read_bytes()))
manifest_sha=save('packet-manifest.json',manifest)
save('ready-receipt.json',dict(schema=1,status='PRIVATE_PROPOSAL_READY_FOR_ROOT_APPLICATION_AND_ACTUAL_REVIEW',
    author='/root/book_r2_successor_proposal',independent_review=False,no_children=True,
    origin_commit=ORIGIN,root_R2_DATA_judgment_sha256='c4059d13b074d2278c43f6d1720bd2d665b47727a6513ead0da119a5c1bfa02d',
    application_sha256=sha((HERE/'application.json').read_bytes()),packet_manifest_sha256=manifest_sha,
    history_pin=json.loads((HERE/'history-pin.json').read_bytes()),
    current_counts=check['current'],verified_official_review_outputs=184,verified_protected_local_files=476,
    selected_input_inventory_entries=len(inventory['entries']),published_immutable_reference_entries=len(published),
    storage_actions=dict(collections.Counter(x['action'] for x in inventory['entries'])),
    actual_proposal_checker='PASS in immutable private overlay, no production rule mock',
    tests=dict(source_history=19,first_admission=19,actual_proposal_adversarial=5),
    standalone=dict(pages=87,pdf_sha256=sha((HERE/'build/standalone.pdf').read_bytes()),
                    all1609_names=True,all296_adverse_names=True,no_overfull_hboxes=True,author_visual_inspection=True),
    original_R1_receipt_unchanged=True,shared_files_written=False,remote_actions=False,native_solver_build_test_reruns=False,
    remaining=['ROOT apply exact reviewed proposal and splice main include while preserving concurrent changes',
               'ROOT update actual global summaries/pending tranche and its independent pin',
               'ROOT actual full checker, required metadata regressions, canonical table, build and PDF readback',
               'Two fresh whole-actual-report integration reviews on identical final hashes, including gpt-6.1-sol',
               'ROOT actual acceptance/publication and verification of canonical five-file Git objects'],
    self_exclusion='This ready receipt cannot seal itself; packet-manifest explicitly excludes it. No shared registry event exists until ROOT completes the actual gate.'))
# Keep redirected command logs stable after enumeration. Read the ready receipt
# separately after completion instead of mutating a sealed stdout control.
