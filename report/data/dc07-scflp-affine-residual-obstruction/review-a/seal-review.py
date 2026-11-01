"""Create-only administrative packaging. No scientific/historical execution."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import sys
import traceback

OUT = Path(__file__).resolve().parent
def info(p):
    b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def load(name):
    return json.loads((OUT / name).read_bytes())
def write(name, obj):
    with (OUT / name).open('x') as f:
        json.dump(obj, f, indent=2)
        f.write('\n')
def verify(r):
    actual = info(Path(r['path']))
    assert actual['bytes'] == r['bytes'] and actual['sha256'] == r['sha256'], r['path']
    return actual

try:
    before, after = load('custody-before.stdout.json'), load('custody-after.stdout.json')
    replay, scope, verdict = load('exact-replay.stdout.json'), load('scope-read.stdout.json'), load('verdict.json')
    for obj in [before, after, replay, scope]:
        assert obj['passed'] is True
    for obj in [before, after]:
        assert obj['protected_count'] == 476 and obj['protected_staged_count'] == 0
        assert obj['H']['head'] == '255831890a6a446257916e8f9e2df039976a9456' and obj['H']['porcelain'] == ''
        assert obj['program'] == info(OUT / 'custody.py')
    assert before['protected'] == after['protected']
    assert verdict['verdict'] == 'PASS' and verdict['full_scope'] is True
    assert replay['tensor'] == '-4825/2' and replay['probability_scaled_tensor'] == '-4825/8'
    for key in ['ready_for_code','actual_report_integration_reviewed','performance_qualified','native_numeric_transfer_qualified']:
        assert verdict[key] is False and replay[key] is False
    assert scope['program_sha256'] == info(OUT / 'scope-read.py')['sha256']
    ri = load('replay-inputs.json')
    assert ri['program_sha256'] == info(OUT / 'exact-replay.py')['sha256']
    attempts = []
    for stem, program, args, extension in [
        ('custody-before', 'custody.py', ['before'], 'json'),
        ('exact-replay', 'exact-replay.py', [], 'json'),
        ('scope-read', 'scope-read.py', [], 'json'),
        ('custody-after', 'custody.py', ['after'], 'json')]:
        assert (OUT / (stem+'.status.txt')).read_bytes() == b'0\n'
        assert (OUT / (stem+'.stderr.txt')).read_bytes() == b''
        attempts.append(dict(command=['python3','-B',str(OUT/program),*args],
            program=info(OUT/program), status=0,
            stdout=info(OUT/(stem+'.stdout.'+extension)), stderr=info(OUT/(stem+'.stderr.txt')),
            status_receipt=info(OUT/(stem+'.status.txt'))))
    assert (OUT/'seal-run.stdout.txt').read_bytes() == (OUT/'seal-run.stderr.txt').read_bytes() == b''
    assert not (OUT/'seal-run.status.txt').exists()
    external = {}
    for group in [before['pinned'], before['payload'], before['external'], before['review_briefs'],
                  before['protected'], [before['preserved_inventory'],before['root_additional_evidence']],
                  ri['external_inputs'], scope['inputs']]:
        for r in group:
            p = Path(r['path'])
            if p.parent != OUT:
                external[str(p)] = verify(r)
    expected_status = dict(path='seal-run.status.txt', bytes=2, sha256=hashlib.sha256(b'0\n').hexdigest())
    write('receipt.json', dict(status='INDEPENDENT_BOUNDED_REVIEW_PASS', full_scope=True,
        created_utc=datetime.now(timezone.utc).isoformat(), python=sys.version, executable=sys.executable,
        attempts=attempts, packaging=dict(command=['python3','-B',str(OUT/'seal-review.py')],
            program=info(OUT/'seal-review.py'), stdout='seal-run.stdout.txt', stderr='seal-run.stderr.txt',
            status_receipt=expected_status, status_binding='Actual exit status written by create-only shell wrapper after return; checked at handoff'),
        input_receipts=['custody-before.stdout.json','scope-read.stdout.json','replay-inputs.json'],
        protection_before_and_after=dict(exact_protected=476, protected_staged=0,
            H_clean_at='255831890a6a446257916e8f9e2df039976a9456', global_R_immutability_claim=False),
        required_findings=[], new_reviewer_failures=[],
        preserved_author_exception='Discovery receipt is fresh replay, not original historical execution',
        cleanup=dict(exact_inventory='MANIFEST.json', deleted_files=[], actual_bytes_freed=0),
        ready_for_code=False, actual_report_integration_reviewed=False,
        performance_qualified=False, native_numeric_transfer_qualified=False))
    payload = []
    for p in sorted(OUT.iterdir()):
        assert p.is_file() and not p.is_symlink(), str(p)
        assert p.name not in ('MANIFEST.json','seal.json')
        r = info(p)
        r['path'] = p.name
        payload.append(r)
    payload.append(expected_status)
    payload.sort(key=lambda r:r['path'])
    write('MANIFEST.json', dict(scope='Independent entire bounded DC07 tensor source/math review A only',
        convention='All regular local files except MANIFEST.json and seal.json; successful actual shell status 0\\n is precommitted and read back after return; seal binds manifest without self-hash',
        files=payload, payload_file_count=len(payload), payload_bytes=sum(r['bytes'] for r in payload),
        external_exact_references=sorted(external.values(),key=lambda r:r['path']),
        immutable_sources=before['immutable_sources'],
        recovery='execution-and-recovery.md; all unique files retained; no deletion or historical execution'))
    manifest = info(OUT/'MANIFEST.json')
    manifest['path'] = 'MANIFEST.json'
    write('seal.json', dict(status='SEALED_INDEPENDENT_REVIEW_PASS_STOP',
        created_utc=datetime.now(timezone.utc).isoformat(), verdict='PASS', independent=True, full_scope=True,
        task_sha256=info(OUT/'TASK.md')['sha256'], common_sha256=before['review_briefs'][1]['sha256'],
        reviewed_author_manifest_sha256=verdict['reviewed_manifest_sha256'],
        reviewed_author_seal_sha256=verdict['reviewed_seal_sha256'], manifest=manifest,
        payload_files=len(payload), payload_bytes=sum(r['bytes'] for r in payload),
        external_reference_files=len(external), immutable_sources=20,
        exact_certificate_pairs_replayed=16, original_physical_completions=4,
        tensor='-4825/2', probability_scaled_tensor='-4825/8',
        protected_originals_exact_and_unstaged_before_and_after=476,
        H_clean_at='255831890a6a446257916e8f9e2df039976a9456',
        ready_for_code=False, actual_report_integration_reviewed=False,
        performance_qualified=False, native_numeric_transfer_qualified=False,
        ROOT_adoption=False, native_SOURCE_DATA_vote=False, universal_correctness_authority=False,
        actual_bytes_freed=0, terminal_status_binding=expected_status,
        stop='All gates held; ROOT owns corrections, later affected closure and report adoption/publication'))
    # Validate every completed binding. The shell writes the actual status after return.
    m = load('MANIFEST.json')
    for r in m['files']:
        if r['path'] != expected_status['path']:
            verify(dict(r,path=str(OUT/r['path'])))
    assert info(OUT/'MANIFEST.json')['sha256'] == load('seal.json')['manifest']['sha256']
    assert {p.name for p in OUT.iterdir()} | {'seal-run.status.txt'} == {r['path'] for r in payload} | {'MANIFEST.json','seal.json'}
except BaseException:
    write('seal-failure.json', dict(status=1, python=sys.version, traceback=traceback.format_exc()))
    raise
