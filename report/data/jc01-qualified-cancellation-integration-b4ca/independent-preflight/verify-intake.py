"""Independent bounded metadata and small exact-arithmetic intake; stdlib only.

No packet code is imported, no native runtime is loaded, and all authored writes
are confined to this script's own fresh output directory. Git is read-only.
"""
from pathlib import Path, PurePosixPath
from fractions import Fraction
import collections
import hashlib
import json
import math
import os
import stat
import subprocess
import traceback

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
O = Path(__file__).resolve().parent
P = B / 'report-jc01-code-proposal-41125218340'
Q = B / 'report-affine-cancellation-proposal-b4ca'
N = B / 'diagnostics/discopt-affine-native-acquisition'
T = B / 'diagnostics/discopt-affine-cancellation'
S = B / 'native-pilots/discopt-jc01-source-certificate'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
DS = Path('/home/sgusev/repo/discopt-dev')
ANCHOR = 'b4ca89ba883060ac8eca0db0fc93c4c606ad006e'
OWNER = 'report/chapters/jc01-cardinality-anchors.tex'
checked = {}
results = {}

def sha(b):
    return hashlib.sha256(b).hexdigest()

def record(p, role):
    p = Path(p)
    raw = p.read_bytes()
    rec = {'path': str(p), 'bytes': len(raw), 'sha256': sha(raw)}
    previous = checked.setdefault(str(p), {**rec, 'roles': []})
    assert all(previous[k] == rec[k] for k in rec), str(p)
    if role not in previous['roles']:
        previous['roles'].append(role)
    return raw

def load(p, role='metadata'):
    return json.loads(record(p, role))

def check(p, rec, role):
    raw = record(p, role)
    assert len(raw) == rec['bytes'] and sha(raw) == rec['sha256'], str(p)
    return raw

def safe(s):
    p = PurePosixPath(s)
    assert s and not p.is_absolute() and '..' not in p.parts, s

def members(root, manifest, role):
    j = load(root / manifest, role + ' control')
    files = j if isinstance(j, list) else j['files']
    assert len({x['path'] for x in files}) == len(files)
    for x in files:
        safe(x['path'])
        check(root / x['path'], x, role)
    return files

def git(repo, *args):
    return subprocess.check_output(
        ['git', '--no-optional-locks', '-C', str(repo), *args],
        env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})

def proposal(root, expected):
    assert sha(record(root / 'seal.json', 'top seal')) == expected
    assert record(root / 'SEAL.sha256', 'seal digest') == (expected + '  seal.json\n').encode()
    files = members(root, 'seal.json', 'exhaustive private seal')
    actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    assert {x['path'] for x in files} == actual - {'seal.json', 'SEAL.sha256'}
    app = load(root / 'application-manifest.json', 'full application manifest')
    af = app['files']
    assert len({x['path'] for x in af}) == len(af)
    assert {x['path'] for x in af} == {
        p.relative_to(root / 'proposed').as_posix()
        for p in (root / 'proposed').rglob('*') if p.is_file()}
    new = set()
    for x in af:
        safe(x['path'])
        post = check(root / 'proposed' / x['path'], x, 'application postimage')
        if x['action'] == 'new_file':
            assert x.get('required_preimage', x.get('preimage')) == 'ABSENT'
            assert not os.path.lexists(R / x['path']), x['path']
            new.add(x['path'])
        else:
            assert x['path'] == OWNER and x['action'] == 'append_existing_owner_at_eof'
            pre = check(root / x['preimage_path'], x.get('required_preimage', x.get('preimage')), 'owner preimage')
            suffix = check(root / x['append_path'], x['append'], 'exact EOF suffix')
            assert post == pre + suffix
    return {'seal_members': len(files), 'application_files': len(af), 'new_destinations': len(new)}, app, new

def original_metadata(data, label):
    m = load(data / 'physical-recovery-map.json', label + ' complete map')
    assert m['no_basename_exclusions'] is True
    groups = collections.defaultdict(list)
    for x in m['files']:
        p = Path(m['roots'][x['root']]) / x['path']
        st = p.lstat()
        assert stat.S_IMODE(st.st_mode) == x['mode'] and st.st_mtime_ns == x['mtime_ns'], str(p)
        assert (st.st_dev, st.st_ino) == (x['original_device'], x['original_inode']), str(p)
        if x['physical_type'] == 'regular':
            check(p, x, label + ' byte-exact original')
            groups[(st.st_dev, st.st_ino)].append(str(p))
        else:
            assert x['physical_type'] == 'symlink' and os.readlink(p) == x['target']
    for x in m['directories']:
        p = Path(m['roots'][x['root']]) / x['path']
        st = p.lstat()
        assert stat.S_ISDIR(st.st_mode)
        assert stat.S_IMODE(st.st_mode) == x['mode'] and st.st_mtime_ns == x['mtime_ns'], str(p)
        assert (st.st_dev, st.st_ino) == (x['original_device'], x['original_inode']), str(p)
    for root, path in m['roots'].items():
        base = Path(path)
        assert {p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_file() or p.is_symlink()} == {
            x['path'] for x in m['files'] if x['root'] == root}
        assert {p.relative_to(base).as_posix() for p in base.rglob('*') if p.is_dir() and not p.is_symlink()} == {
            x['path'] for x in m['directories'] if x['root'] == root}
    return {
        'physical_files': len(m['files']), 'directories': len(m['directories']),
        'hardlink_groups': [v for v in groups.values() if len(v) > 1],
        'logical_bytes': sum(x.get('bytes', 0) for x in m['files']),
        'all_file_and_directory_modes_mtimes_devices_inodes_match': True,
        'exact_membership': True}

def git_blob_hashes(repo, items):
    # Stream immutable blobs. Never read or require the mutable checkout/index.
    proc = subprocess.Popen(['git', '--no-optional-locks', '-C', str(repo), 'cat-file', '--batch'],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'})
    out = []
    for spec, expected in items:
        proc.stdin.write(spec.encode() + b'\n')
        proc.stdin.flush()
        hdr = proc.stdout.readline().decode().strip().split()
        assert len(hdr) == 3 and hdr[1] == 'blob', (spec, hdr)
        size = int(hdr[2]); remaining = size; h = hashlib.sha256()
        while remaining:
            b = proc.stdout.read(min(1024 * 1024, remaining))
            assert b
            remaining -= len(b); h.update(b)
        assert proc.stdout.read(1) == b'\n'
        assert h.hexdigest() == expected, spec
        out.append({'git_spec': spec, 'git_blob': hdr[0], 'bytes': size, 'sha256': h.hexdigest()})
    proc.stdin.close()
    assert proc.wait() == 0
    return out

def f(v):
    if isinstance(v, dict) and set(v) == {'decimal', 'hex'}:
        return float.fromhex(v['hex'])
    if isinstance(v, list):
        return [f(x) for x in v]
    if isinstance(v, dict):
        return {k: f(x) for k, x in v.items()}
    return v

def number_pairs(v):
    if isinstance(v, dict):
        if set(v) == {'decimal', 'hex'}:
            a, b = float(v['decimal']), float.fromhex(v['hex'])
            assert a.hex() == b.hex() or math.isnan(a) and math.isnan(b)
            return 1
        return sum(number_pairs(x) for x in v.values())
    if isinstance(v, list):
        return sum(number_pairs(x) for x in v)
    return 0

def raw_checks():
    ledger = load(N / 'caps-ledger.json', 'complete cap ledger')
    assert ledger['counts'] == {'native_processes': 8, 'ordinary_solves': 4, 'extra_explicit_calls': 30}
    journal_files = sorted((N / 'raw').glob('*/events.jsonl'))
    assert len(journal_files) == 8
    totals = collections.Counter(); rows = []; all_events = {}; pids = set(); calls = []
    for path in journal_files:
        name = path.parent.name
        events = [json.loads(x) for x in record(path, 'complete raw event journal').splitlines()]
        assert all(a['monotonic'] <= b['monotonic'] for a, b in zip(events, events[1:]))
        n_numeric = sum(number_pairs(e) for e in events)
        kinds = collections.Counter(e['event'] for e in events)
        proc = load(path.parent / 'process.json', 'complete raw process/cost record')
        stdout = record(path.parent / 'stdout', 'complete raw stdout')
        stderr = record(path.parent / 'stderr', 'complete raw stderr')
        pids.add(proc['pid'])
        assert proc['watchdog_seconds'] == 90 and proc['wall_seconds'] < 90
        assert proc['status'] == 'exited'
        assert proc['command'][1:3] == ['-B', '-u']
        assert proc['environment']['PYTHONDONTWRITEBYTECODE'] == '1'
        assert proc['environment']['DISCOPT_MILP_CONCURRENT_CROSS'] == '0'
        assert not any(k.startswith('DISCOPT_') and k != 'DISCOPT_MILP_CONCURRENT_CROSS' for k in proc['environment'])
        ledger_proc = next(x for x in ledger['processes'] if x['name'] == name)
        assert all(ledger_proc[k] == v for k, v in proc.items())
        explicit = [e for e in events if e['event'] == 'explicit_call_start']
        calls.extend({'process': name, 'number': e['number'], 'label': e['label']} for e in explicit)
        stack = []; method_count = collections.Counter()
        for e in events:
            if e['event'] == 'ordinary_callback_enter':
                stack.append(e['method']); method_count[e['method']] += 1
            elif e['event'] == 'ordinary_callback_return':
                assert stack.pop() == e['method']
        assert not stack
        if kinds['ordinary_solve_start']:
            runtime = next(e for e in events if e['event'] == 'runtime')
            assert f(runtime['profile']) == dict(time_limit=1e9, threads=1, deterministic=True, max_nodes=1, crossover='0', feature_flags='all unset')
            result = f(next(e['result'] for e in events if e['event'] == 'ordinary_solve_return'))
            zero = name.startswith('zero')
            assert result['objective'] == (4000 if zero else 5000)
            assert result['status'] == ('feasible' if zero else 'optimal')
            assert result['termination'] == ('node_limit' if zero else 'exhausted')
            assert result['gap_certified'] is (not zero)
            assert result['node_count'] == (3 if zero else 1)
            assert result['bound'] == (3885.618078900645 if zero else 5000)
        totals.update({'events': len(events), 'encoded_numeric_leaves': n_numeric,
                       'ordinary_solves': kinds['ordinary_solve_start'], 'explicit_calls': len(explicit),
                       'callback_entries': kinds['ordinary_callback_enter']})
        rows.append({'process': name, 'events': len(events), 'numeric_leaves': n_numeric,
                     'event_counts': dict(kinds), 'callbacks': dict(method_count),
                     'exit_code': proc['returncode'], 'stdout_bytes': len(stdout), 'stderr_bytes': len(stderr)})
        all_events[name] = events
    assert len(pids) == 8 and totals['events'] == 21068 and totals['encoded_numeric_leaves'] == 128878
    assert totals['ordinary_solves'] == 4 and totals['explicit_calls'] == 30
    assert sorted(calls, key=lambda x: (x['process'], x['number'])) == sorted(ledger['explicit_calls'], key=lambda x: (x['process'], x['number']))
    def get(name, label):
        return f(next(e['result'] for e in all_events[name] if e['event'] == 'explicit_call_return' and e['label'] == label))
    assert get('acquire-original-complete', 'exact4000/arena_cancellation') == -1
    assert get('acquire-original-complete', 'exact5000/arena_cancellation') == 0
    for name, zero in [('acquire-original-tape', False), ('acquire-zero', True)]:
        for point in ['exact4000', 'exact5000']:
            expect = [0, 0, 0, 0, 0, -1 if not zero and point == 'exact4000' else 0]
            assert get(name, point + '/tape_all_rows') == expect
            jac = get(name, point + '/tape_jacobian')
            assert jac[-1] == ([0] * 6 if zero else [0, -1, 0, 0, 0, 0])
            assert get(name, point + '/verify_point')['ok'] is (zero or point == 'exact5000')
    for name in ['original-observed', 'zero-observed']:
        stats = f(next(e['stats'] for e in all_events[name] if e['event'] == 'ordinary_presolve_return'))
        lo, hi = stats['bounds_lo'], stats['bounds_hi']
        if name == 'original-observed':
            assert lo == hi == [6, 0, 1, 3, 1, 0]
            assert stats['bounds_optimality_derived'] is False
        else:
            assert lo == [3, 0, 0, 3, 0, 0] and hi == [6, 1, 1, 6, 1, 1]
    exact_values = [Fraction(6000, x) + Fraction(12000, y) for x, y in [(3, 3), (3, 6), (6, 3), (6, 6)]]
    assert exact_values == [6000, 4000, 5000, 3000]
    minima = [min(Fraction(c, d) + 455 * d for d in (3, 6)) for c in (6000, 12000)]
    assert minima == [3365, 4730] and sum(minima) - 455 * 9 == 4000
    assert ((Fraction(2**53) + 1) - 2**53) - 1 == 0
    assert ((float(2**53) + 1.0) - float(2**53)) - 1.0 == -1
    x1 = Fraction.from_float(3.0000000000000004)
    assert x1 - 3 == Fraction(1, 2**51)
    literal_objective = Fraction(6000, 6) + Fraction(12000) / x1
    assert literal_objective == Fraction(6755399441055744200, 1351079888211149)
    return {'totals': dict(totals), 'native_processes': len(pids), 'processes': rows,
            'exact_optimum': 4000, 'dual_minima': list(map(str, minima)),
            'literal_original_returned_objective': str(literal_objective),
            'literal_original_link_budget_residual': str(x1 - 3),
            'observed_original_root_excludes_optimum': True,
            'zero_control_ordinary_optimality_claim': False,
            'full_post_native_mutable_leaf_content_authenticated': False,
            'first_internal_destructive_inference_authenticated': False}

def main():
    results['P'], pa, pn = proposal(P, '1f6cfc7afbc051923dba0863179222921b7fe2227c7edc9fc35dde9c835a9965')
    results['Q'], qa, qn = proposal(Q, 'f678c26b93111471b32e2dddcaec1128a4ce2e79cc38f601fddac3746661ebe4')
    assert not pn.intersection(qn)
    current = record(R / OWNER, 'current owner precondition')
    assert current == record(P / 'support/owner-preimage.tex', 'P exact current prefix')
    future = record(P / 'proposed' / OWNER, 'P exact future postimage')
    assert len(future) == 7835 and sha(future) == '6f0fcc9a39456c32dfa3d0a8235ff0c3f5356b6d7d88002c1a9d815a6ab390ff'
    assert future == record(Q / 'support/required-future-owner-preimage.tex', 'Q exact future prefix')
    assert current != future and current == record(Q / 'support/published-owner-at-entry.tex', 'Q published capture')
    results['application'] = {'new_destination_overlap': [], 'current_owner_matches_P': True,
        'Q_future_prefix_equals_P_postimage': True, 'Q_immediate_application_to_current_owner_allowed': False,
        'current_owner': {'bytes': len(current), 'sha256': sha(current)},
        'future_owner': {'bytes': len(future), 'sha256': sha(future)}}
    for x in pa['required_existing_files']:
        check(R / x['path'], x, 'P reused published object')
    resolution = collections.Counter()
    for x in qa['required_existing_files_after_code_application']:
        if os.path.lexists(R / x['path']):
            p = R / x['path']; resolution['published_current'] += 1
        else:
            p = P / 'proposed' / x['path']; resolution['unpublished_required_future'] += 1
        check(p, x, 'Q required current/future dependency')
    results['application']['Q_dependency_resolution'] = dict(resolution)
    for p, h in pa['source_dispatch_and_frozen_anchors'].items():
        assert sha(record(p, 'source dispatch/published anchor')) == h
    for p, x in pa['unchanged_scientific_leaves'].items():
        check(R / p, x, 'unchanged published scientific leaf')
    author = record(S / 'report-ready.tex', 'exact original code author leaf')
    assert author == check(P / 'proposed' / pa['scientific_leaf']['path'], pa['scientific_leaf'], 'exact installed code author leaf')
    transforms = load(Q / 'proposed/report/data/jc01-affine-cancellation-b4ca/source-body-transformations.json', 'entire scientific body transformations')
    for x in transforms:
        raw = check(Q / 'proposed' / x['original_path'], x['original'], 'exact original scientific source')
        original = (T if x['root'] == 'theory' else N) / 'report-ready.tex'
        assert raw == record(original, 'actual original scientific source')
        body = check(Q / 'proposed' / x['component_path'], x['component'], 'exact scientific body slice')
        start, end = x['body_byte_start_inclusive'], x['body_byte_end_exclusive']
        assert body == raw[start:end]
        assert len(raw[:start]) == x['preamble']['bytes'] and sha(raw[:start]) == x['preamble']['sha256']
        assert len(raw[end:]) == x['trailer']['bytes'] and sha(raw[end:]) == x['trailer']['sha256']
        assert raw[:start].endswith(b'\\begin{document}') and raw[end:] == b'\\end{document}\n'
    results['scientific_identity'] = {'code_author_leaf_exact': True, 'both_complete_originals_exact': True,
                                     'both_body_slices_exact': True, 'preamble_and_trailer_exact': True}
    pdata = P / 'proposed/report/data/discopt-jc01-qualified-41125218340'
    qdata = Q / 'proposed/report/data/jc01-affine-cancellation-b4ca'
    results['prior_originals'] = original_metadata(pdata, 'prior source/dispatch/preflight')
    results['diagnostic_originals'] = original_metadata(qdata, 'diagnostic/intake')
    assert results['prior_originals']['physical_files'] == 7915 and len(results['prior_originals']['hardlink_groups']) == 14
    assert results['diagnostic_originals']['physical_files'] == 410 and not results['diagnostic_originals']['hardlink_groups']
    closure = {}
    for root, name in [(S, 'CONTENT.json'), (S, 'SEAL.json'), (S, 'test-dependency-inventory.json'),
                       (S / 'reviews/round1/frozen', 'CONTENT.json'), (S / 'reviews/round2/frozen', 'CONTENT.json'),
                       (T, 'SUBJECT.json'), (T, 'MANIFEST.json'), (N, 'SUBJECT.json'), (N, 'MANIFEST.json'),
                       (N / 'history/review-round1', 'SUBJECT.json')]:
        closure[str(root / name)] = len(members(root, name, 'original nested control/dependency closure'))
    dispatch = B / 'native-pilots/discopt-jc01-root-dispatch/ROOT-dispatch-seal.json'
    dj = load(dispatch, 'original complete dispatch seal')
    for x in dj['files']:
        check(Path(x['absolute_path']), x, 'complete dispatch/preflight closure')
    closure[str(dispatch)] = len(dj['files'])
    results['nested_original_controls'] = closure
    protected = load(Q / 'support/protected-before.json', 'protected original inventory')['files']
    assert len(protected) == 476
    assert protected == load(P / 'support/protected-before.json', 'P protected original inventory')['files']
    for p, h in protected.items():
        assert sha(record(R / p, 'protected original')) == h
    staged = set(git(R, 'diff', '--cached', '--name-only', '-z').decode().split('\0'))
    assert not staged.intersection(protected)
    results['protected'] = {'files': 476, 'unchanged': True, 'unstaged': True}
    anchors = load(Q / 'support/published-anchors.json', 'immutable published anchors')
    pub_items = []
    for k in ['PDF', 'reportgate', 'source_manifest']:
        x = anchors[k]
        assert sha(record(R / x['path'], 'current published anchor')) == x['sha256']
        pub_items.append((ANCHOR + ':' + x['path'], x['sha256']))
    pub = load(R / anchors['source_manifest']['path'], 'complete publication manifest')
    pub_items.extend((ANCHOR + ':' + p, h) for p, h in pub['publication_files'].items())
    published = git_blob_hashes(R, pub_items)
    (O / 'immutable-publication-bindings.json').write_text(json.dumps(published, indent=2) + '\n')
    assert len(pub['publication_files']) == 6569
    results['published'] = {'immutable_commit': ANCHOR, 'publication_bindings': 6569,
        'anchors': 3, 'observed_current_HEAD': git(R, 'rev-parse', 'HEAD').decode().strip(),
        'perpetual_HEAD_index_immutability_required': False}
    sources = []
    for root in [T, N]:
        for x in load(root / 'source-manifest.json', 'complete frozen source manifest'):
            raw = check(root / x['copy'], x, 'frozen source full blob custody')
            sources.append((x['commit'] + ':' + x['path'], sha(raw)))
    source_results = git_blob_hashes(DS, sources)
    (O / 'immutable-source-bindings.json').write_text(json.dumps(source_results, indent=2) + '\n')
    assert len(sources) == 55
    results['source_snapshots'] = {'authenticated_against_immutable_git': 55, 'mutable_SCIP_inspected': False}
    assert sha(record(N / 'ready.json', 'new diagnostic readiness')) == '899cd2d042d5e4af68c3675f5958597175c89645c906bd2422e0af5427edcbaf'
    assert sha(record(N / 'SUBJECT.json', 'new diagnostic subject')) == '8f78498a5482f8c26de872c820e7aa7a442a7caa83a5b6026559286c8c879dcd'
    assert sha(record(N / 'SEAL.json', 'new diagnostic seal')) == '5ee181777d56c203312d355900cd1b055821da4e357ce79697a51c3539a47bed'
    ns = load(N / 'SUBJECT.json'); nm = load(N / 'MANIFEST.json'); ne = load(N / 'SEAL.json'); nr = load(N / 'ready.json')
    actual_n = {p.relative_to(N).as_posix() for p in N.rglob('*') if p.is_file()}
    controls = {'SUBJECT.json', 'MANIFEST.json', 'SEAL.json', 'ready.json', 'preservation-final.json'}
    assert {x['path'] for x in ns['files']} == {p for p in actual_n if PurePosixPath(p).parts[0] != 'reviews' and p not in controls}
    assert {x['path'] for x in nm['files']} == actual_n - {'MANIFEST.json', 'SEAL.json', 'ready.json'}
    for x in [ne['subject'], ne['manifest'], nr['subject'], nr['seal']]:
        check(N / x['path'], x, 'acyclic native envelope binding')
    assert nr['ready_for_code'] is False and nr['actual_report_integration_pending'] is True
    votes = []
    for who in ['a', 'b']:
        rc = load(N / f'reviews/round2/{who}/receipt.json', 'complete final round-two receipt')
        review = record(N / f'reviews/round2/{who}/review.md', 'full final round-two review')
        assert rc['subject_sha256'] == sha((N / 'SUBJECT.json').read_bytes())
        assert rc['vote'] == 'PASS' and rc['unconditional'] and rc['whole_packet']
        assert rc['conditions'] == rc['required_findings'] == [] and rc['review_sha256'] == sha(review)
        assert rc['no_children'] and rc['no_native_execution'] and rc['no_saved_program_execution']
        old = load(N / f'reviews/round1/{who}/receipt.json', 'preserved failed first-round receipt')
        assert old['vote'] == 'FAIL'
        votes.append(rc)
    assert votes[0]['reviewer'] != votes[1]['reviewer']
    old_subject = load(N / 'history/review-round1/SUBJECT.json')
    assert len(old_subject['files']) == 119
    unchanged_runtime = 0
    for x in old_subject['files']:
        if x['path'].startswith('raw/') or x['path'] in ['acquire.py', 'solve.py', 'model_diagnostic.py', 'launch.py']:
            check(N / x['path'], x, 'unchanged original native program/raw history')
            unchanged_runtime += 1
    results['native_closure'] = {'subject_payloads': len(ns['files']), 'subject_payload_bytes': sum(x['bytes'] for x in ns['files']),
        'manifest_members': len(nm['files']), 'physical_files': len(actual_n), 'whole_unconditional_passes': 2,
        'failed_round_one_retained': True, 'old_raw_program_members_unchanged': unchanged_runtime,
        'acyclic_exact_top_level_exclusions': True}
    for root in [P, Q]:
        dr = load(root / 'validation/document-receipt.json', 'entire private document receipt')
        for x in dr['project_inputs']:
            check(root / x['path'], x, 'exact final private compiler project input')
        vr = load(root / 'validation/visual-readback.json', 'authenticated entire author all-page receipt')
        if root == P:
            assert vr['all_pages_viewed'] == list(range(1, 24)) and vr['required_corrections'] == []
            for x in vr['files']:
                check(root / x['path'], x, 'authenticated author per-page output')
        else:
            assert vr['all_pages_visually_read'] == list(range(1, 35)) and vr['unresolved_visual_findings'] == []
            for x in vr['pages']:
                for k in ['image', 'text']:
                    if k in x and isinstance(x[k], dict) and 'path' in x[k]:
                        check(root / x[k]['path'], x[k], 'authenticated author per-page output')
    results['raw_sanity'] = raw_checks()
    results['status'] = 'PASS_BOUNDED_PRIVATE_PRECONDITION_AND_NATIVE_INTAKE'
    results['actual_report_integration_reviewed'] = False
    results['code_ready'] = False
    (O / 'independent-checks.json').write_text(json.dumps(results, indent=2) + '\n')
    (O / 'checked-input-manifest.json').write_text(json.dumps({'schema': 1, 'files': sorted(checked.values(), key=lambda x: x['path'])}, indent=2) + '\n')
    print(json.dumps({'status': results['status'], 'unique_checked_files': len(checked),
                      'sealed_members': [results['P']['seal_members'], results['Q']['seal_members']],
                      'raw_events': results['raw_sanity']['totals']['events']}, indent=2))

if __name__ == '__main__':
    try:
        main()
    except BaseException:
        (O / 'independent-checks-failed.json').write_text(json.dumps(results, indent=2) + '\n')
        (O / 'checked-input-manifest-at-failure.json').write_text(json.dumps({'files': sorted(checked.values(), key=lambda x: x['path'])}, indent=2) + '\n')
        raise
