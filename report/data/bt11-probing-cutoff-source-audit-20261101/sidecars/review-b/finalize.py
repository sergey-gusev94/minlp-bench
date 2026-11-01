import contextlib
import datetime
import hashlib
import io
import json
import os
from pathlib import Path
import sys
import traceback

OUT = Path(__file__).resolve().parent
AUDIT = OUT.parent.parent / 'ROOT-bt11-dc07-adoptions-and-followups-20261101' / 'bt11-probing-cutoff-source-audit'

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def encoded(value):
    return (json.dumps(value, indent=2, sort_keys=True) + '\n').encode()

def put(path, raw):
    with path.open('xb') as f:
        f.write(raw if isinstance(raw, bytes) else encoded(raw))

def ref(path):
    raw = path.read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'sha256': sha(raw)}

def load(path):
    return json.loads(path.read_bytes())

def payload_body():
    verdict = load(OUT / 'verdict.json')
    assert verdict['verdict'] == 'PASS' and verdict['full_scope'] is True
    flags = ['ready_for_code', 'observer_ready', 'current_snapshot_acquired',
             'native_numeric_transfer_qualified', 'actual_report_integration_reviewed', 'performance_qualified']
    assert all(verdict[k] is False for k in flags)
    custody = {}
    for name in ['attempt-001-before', 'attempt-012-after']:
        data = load(OUT / name / 'stdout.txt')
        assert data['count'] == 476 and data['all_exact'] and data['protected_unstaged'] and data['H_ok']
        assert load(OUT / name / 'status.json')['exit_status'] == 0
        custody[name] = {'receipt': ref(OUT / name / 'stdout.txt'), 'count': data['count'],
                         'all_exact': True, 'protected_staged': [], 'H_ok': True,
                         'H_head': data['H_head_receipt']['stdout'].strip(),
                         'H_status': data['H_status_receipt']['stdout']}
    instructions = [ref(OUT / 'TASK.md'), ref(OUT.parent / 'BT11-review-common.md')]
    assert instructions[0]['sha256'] == '9256c5fe2eccbfa0139f58888cd5e3602fb9332f2a158adce55fb3ab26d6f771'
    assert instructions[1]['sha256'] == '7bff4f611a16df22aef1034de271091a9b0721dfa035fa769862409e3641f0b5'
    names = ['TASK.md', 'HANDOFF.md', 'DEVELOPMENT.md', 'SYMBOL-CONTRACTS.md', 'NATIVE-STATE-MATRIX.md',
             'ECONOMIC-LEDGER.md', 'CAPTURE-CONTRACT-REFINEMENT.md', 'HELD-DEPENDENCIES.md', 'Findings.json',
             'COST-LIMITS-RECOVERY.md', 'MANIFEST.json', 'seal.json', 'source-bindings.json', 'input-bindings.json',
             'semantic-bindings.json', 'cost.json', 'recovery.json', 'failures-refusals-limits.json',
             'bootstrap-commands.json', 'bootstrap-failure.json', 'reader-001/source.txt', 'reader-001/source.py',
             'reader-002/source.py', 'reader-002/stderr.txt', 'reader-002/status.json',
             'reader-003/source.py', 'reader-003/status.json', 'reader-010/stdout.txt', 'reader-014/stdout.txt']
    bindings = {'subject_root': str(AUDIT), 'instructions': instructions,
                'subject_documents_and_retention_evidence': [ref(AUDIT / n) for n in names],
                'external_input_references': load(AUDIT / 'input-bindings.json')['references'],
                'source_bindings': load(AUDIT / 'source-bindings.json'),
                'semantic_bindings': load(AUDIT / 'semantic-bindings.json'),
                'authentication_receipt': ref(OUT / 'attempt-011-authentication-complete' / 'stdout.txt'),
                'custody': custody,
                'authority': 'Captured bytes authenticated against immutable b4 pins; no moving source checkout read.',
                'old_scope': 'ROOT adoption and previous two reviews reused only at their exact accepted scope; no new theory/BT06 scan.',
                'no_other_new_review_read': True}
    put(OUT / 'bindings.json', bindings)
    attempts = []
    for p in sorted(OUT.glob('attempt-*')):
        if p.name == 'attempt-013-metadata':
            continue
        command = load(p / 'command.json')
        status = load(p / 'status.json')
        assert status['exit_status'] == 0
        assert sha((p / 'stdout.txt').read_bytes()) == status['stdout_sha256']
        assert sha((p / 'stderr.txt').read_bytes()) == status['stderr_sha256']
        attempts.append({'attempt': p.name, 'command': command, 'status': status,
                         'source': ref(p / 'source.py'), 'stdout': ref(p / 'stdout.txt'),
                         'stderr': ref(p / 'stderr.txt')})
    assert len(attempts) == 12
    put(OUT / 'execution-ledger.json', {
        'reader_attempts': attempts,
        'fresh_standard_library_readers_only': True,
        'git': 'Only explicit protected index and H HEAD/status reads; inherited GIT_* removed, GIT_OPTIONAL_LOCKS=0.',
        'attempt_003_limitation': 'Process succeeded but references key was wrong; zero external inputs checked. Preserved as incomplete authentication, not complete PASS.',
        'attempt_004_recovery': 'Distinct corrected reader authenticated all 11 references. No earlier output overwritten.',
        'attempt_011_completion': 'Distinct reader additionally checked exact author inventory, root source-table equality, instruction pins and 221 indexed source lines.',
        'initial_administrative_commands': [
            {'tool_chunk': '4967bb', 'command': 'pwd && ls -ld ' + str(OUT) + ' && sha256sum ' + str(OUT/'TASK.md') + ' ' + str(OUT.parent/'BT11-review-common.md') + ' && cat ' + str(OUT/'TASK.md') + ' ' + str(OUT.parent/'BT11-review-common.md'),
             'inputs': instructions, 'exit_status': 0, 'stderr': '',
             'output_retention': 'Original tool transcript, complete visible instruction/hash output; not relabeled as a locally archived raw stdout receipt.'},
            {'tool_chunk': '1277dc', 'command': 'cat /home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json; ls -la ' + str(AUDIT) + '; ls -la ' + str(OUT),
             'exit_status': 0, 'stderr': '',
             'output_retention': 'Original tool transcript is truncated. No original complete stdout was archived by this shell display. Protected facts independently checked in attempt-001 and attempt-012; directory/source authority checked in later fresh readers. No original stdout reconstruction or retention waiver.'}
        ],
        'display_policy': 'Subsequent cat/sed/head/tail/rg/wc displays are read-only administrative projections of bound files and retained reader outputs, present in the tool transcript. Some combined displays were truncated; material prose and source claims were read in focused overlapping ranges. Full fresh-reader stdout stays in attempt paths. Deterministic re-display is recovery of content, not missing original tool-stream recovery.',
        'source_versions': 'reader.py changed during task; each attempt has the exact source.py snapshot actually used. No snapshot overwritten. Final current reader.py remains data after seal.',
        'metadata_attempt': 'attempt-013-metadata captures this fresh metadata reader/writer body. Its body status precedes terminal sealing; outer sealing exit status/output are in the original tool transcript.',
        'forbidden_actions': {'children': 0, 'native_solver_build_test_calls': 0, 'retained_program_executions': 0,
                              'shared_source_writes': 0, 'additional_source_files': 0, 'network': 0,
                              'report_PDF_actions': 0, 'poll_watch_sleep_external_messages': 0,
                              'runtime_ref_index_link_PR_baseline_default_experiment_dispatch_merge_publication_actions': 0}
    })
    put(OUT / 'cost-limits-recovery.json', {
        'scope': verdict['scope'], 'full_scope': True, 'verdict': 'PASS',
        'review_required_findings': [], 'nonblocking_correction': verdict['nonblocking_corrections'],
        'retention': {
            'author_reader_001': 'Exact body reconstruction from command transcript is labeled; source.txt alone was descriptive.',
            'author_reader_002': 'Body completed; wrapper replaced stdout buffer with dict; getvalue failed, exit 1. In-memory body stdout lost before emission. Bound source, subprocess/protection evidence and error/status survive.',
            'author_reader_003': 'Fresh distinct successful reread, never recovery of missing original body stdout.',
            'historical_complete_retention_PASS': False, 'waiver': False,
            'own_limitations': 'Initial administrative tool display truncation and attempt-003 incomplete input check preserved in execution-ledger.json; no missing original receipt manufactured.',
            'all_fresh_reader_attempts_preserved': True
        },
        'refusals_and_holds': [
            'No implementation outside the eighteen pinned source files read; missing guarantees remain held.',
            'No native invocation, observer or capture acquisition; no current complete snapshot.',
            'No optional-output loss accepted; no state/point/dual/basis preservation qualification.',
            'No exact adapter, paid optimum anchor/replay/export or directed numerical transfer qualified.',
            'No workload, avoided solve count or native performance/payoff established.',
            'F01 has no established authentic reachability or native consequence; no patch or baseline/experiment inference.',
            'No adoption/readiness/report/publication authority.'
        ],
        'cost': {'native_time': 'not measured', 'native_peak_memory': 'not measured',
                 'compatible_avoided_solves': 'unknown', 'net_payoff': 'unknown',
                 'reader_elapsed_times': 'Per-attempt status.json; administrative only, not experiment timings.',
                 'research_cost': 'All acquisition/hash/copy/read/reasoning/custody/sealing and retained duplicates are paid research work; no complete CPU/peak-memory experiment.',
                 'storage': 'Exact payload logical bytes in MANIFEST.json; manifest and seal overhead excluded from payload total.'},
        'recovery': {'local_inventory': 'MANIFEST.json: all payload path/size/SHA256; terminal seal.json binds manifest.',
                     'source': 'bindings.json contains repository/revision/path/blob/size/SHA256 and range pins. Complete captured input bytes remain in subject sources/ and subject reader-005 copies. DATA ONLY; do not execute.',
                     'external_inputs': 'Absolute paths/sizes/SHA256 in bindings.json; recover data without executing retained programs.',
                     'reader_attempts': 'Each create-only attempt retains exact fresh source, argv/inputs, stdout/stderr/status; earlier versions and incomplete attempt kept.',
                     'unique_evidence_removed': False, 'deleted_files': [], 'net_freed_bytes': 0},
        'readiness': {k: False for k in flags}, 'ROOT_adoption': False,
        'native_solver_calls': 0, 'shared_writes': 0, 'children': 0, 'net_freed_bytes': 0
    })
    print(json.dumps({'payload_body_complete': True, 'full_scope': True, 'verdict': 'PASS',
                      'readers_preserved': 12, 'protected_before_after': 476, 'H_clean_before_after': True,
                      'required_findings': 0, 'nonblocking_corrections': 1}))

if __name__ == '__main__':
    attempt = OUT / 'attempt-013-metadata'
    attempt.mkdir()
    put(attempt / 'source.py', Path(__file__).read_bytes())
    put(attempt / 'command.json', {'argv': sys.argv, 'cwd': os.getcwd(), 'python_version': sys.version,
                                   'python_executable': sys.executable,
                                   'inputs': ['verdict.json', 'attempt-001-before', 'attempt-012-after',
                                              'author source/input/semantic bindings and bound metadata',
                                              'own complete attempt receipts'],
                                   'source_scope': 'No source acquisition; metadata/custody/own-output reads only.'})
    stdout, stderr = io.StringIO(), io.StringIO()
    code = 0
    with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
        try:
            payload_body()
        except BaseException:
            code = 1
            traceback.print_exc()
    put(attempt / 'stdout.txt', stdout.getvalue().encode())
    put(attempt / 'stderr.txt', stderr.getvalue().encode())
    put(attempt / 'status.json', {'exit_status': code, 'scope': 'metadata reader/writer body before terminal sealing',
                                 'stdout_sha256': sha(stdout.getvalue().encode()),
                                 'stderr_sha256': sha(stderr.getvalue().encode()),
                                 'outer_sealing_status': 'Original tool transcript; no predeclared outer process completion receipt.'})
    if code:
        print(stderr.getvalue(), file=sys.stderr)
        sys.exit(code)
    inventory = []
    for path in sorted(OUT.rglob('*')):
        if path.is_file():
            assert path.name not in ['MANIFEST.json', 'seal.json'], 'Refuse overwriting a terminal packet'
            item = ref(path)
            item['path'] = str(path.relative_to(OUT))
            inventory.append(item)
    manifest = {'schema': 1, 'status': 'SEALED_PRIVATE_FULL_SCOPE_REVIEW', 'root': str(OUT),
                'full_scope': True, 'verdict': 'PASS', 'inventory_excludes': ['MANIFEST.json', 'seal.json'],
                'payload_file_count': len(inventory), 'payload_bytes': sum(p['bytes'] for p in inventory),
                'files': inventory}
    put(OUT / 'MANIFEST.json', manifest)
    manifest_ref = ref(OUT / 'MANIFEST.json')
    seal = {'schema': 1, 'status': 'STOP_SEALED_FOR_ROOT',
            'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'full_scope': True, 'verdict': 'PASS', 'required_findings': [], 'nonblocking_corrections': ['N01'],
            'manifest': manifest_ref, 'payload_file_count': len(inventory), 'payload_bytes': manifest['payload_bytes'],
            'protected_files_before_after_exact_unstaged': 476,
            'H_clean_before_after_at': '255831890a6a446257916e8f9e2df039976a9456',
            'subject_manifest_sha256': 'f5341d95ec4d4e1bf81e9f0a98782cfe0d3f287b5390207f01e47d183b7217df',
            'subject_seal_sha256': '31b8d8241dc29334f13ba8a5c13f3a9ebc425dff57180a779c26528d6312b1c2',
            'ready_for_code': False, 'observer_ready': False, 'current_snapshot_acquired': False,
            'native_numeric_transfer_qualified': False, 'actual_report_integration_reviewed': False,
            'performance_qualified': False, 'ROOT_adoption': False, 'publication_authorized': False,
            'historical_complete_retention_PASS': False, 'retention_waiver': False,
            'native_solver_calls': 0, 'shared_writes': 0, 'children': 0, 'net_freed_bytes': 0,
            'next_owner': 'ROOT; no later authority granted', 'all_retained_programs': 'DATA ONLY after sealing'}
    put(OUT / 'seal.json', seal)
    print(json.dumps({'sealed': str(OUT), 'verdict': 'PASS', 'full_scope': True,
                      'manifest_sha256': manifest_ref['sha256'],
                      'seal_sha256': sha((OUT / 'seal.json').read_bytes()),
                      'payload_file_count': len(inventory), 'payload_bytes': manifest['payload_bytes']}))
