"""Pinned source history for extension successors and first released b4 legacy events.

The independent pin approves the complete chain and its current selection. v1
continues to own first admissions; its registries retain their original meaning.
"""
import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path

import measured_extension as v1

CHECKPOINT_COMMIT = 'a0234554e6d7906b4a3f6e89085dc95883e3253a'
DESCRIPTOR = 'report/data/source-history/revisions.json'
# None means no successor is authorized. Root must install and pin an exact
# descriptor after reviewing migration and DATA. There is no CLI/env override.
INTERLEAVING_COMMIT = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
HISTORY_SHA256 = '86c9d4aae094a14a31b1860f6130594f2f8083a8aaa52c51a74c88583b25e9e2'
# Independent from feature/DATA history. ROOT installs this pin only after
# checking actual move/freeze receipts. Tooling alone authorizes no baseline event.
BASELINE_DESCRIPTOR = 'report/data/source-history/baseline-events.json'
BASELINE_SHA256 = '34fe52e9a4eef597f08df6e21b5d11aa022c5b4264cffaa2aa5300e460820d66'


def baseline_events(root, fields, ledger, ledger_start):
    """Own ledger-only moves without changing any historical feature baseline.

    A freeze requires a prior validated move and independently pinned ROOT
    acceptance of the completed fresh self and its own BASE/noise evidence.
    """
    path = v1.path_in(root, BASELINE_DESCRIPTOR)
    if BASELINE_SHA256 is None:
        v1.require(not path.exists(), 'unapproved baseline descriptor')
        return [], {}
    raw = path.read_bytes()
    v1.require(v1.digest(raw) == BASELINE_SHA256, 'unapproved baseline descriptor')
    descriptor = json.loads(raw)
    v1.require(isinstance(descriptor, dict) and set(descriptor) == {'schema', 'events'}
               and type(descriptor['schema']) is int and descriptor['schema'] == 1
               and isinstance(descriptor['events'], list), 'baseline descriptor schema')
    v1.require(fields == ['date', 'solver', 'kind', 'name', 'pr', 'commit', 'baseline',
                          'runs', 'outcome', 'chapter', 'note'], 'baseline ledger schema')
    indices, receipts, hashes, context = [], set(), set(), {}
    moves = {}
    for entry in descriptor['events']:
        v1.require(isinstance(entry, dict) and set(entry) == {
            'ledger_index', 'ledger_sha256', 'receipt', 'authority'}, 'baseline event fields')
        index = entry['ledger_index']
        v1.require(type(index) is int and ledger_start <= index < len(ledger)
                   and (not indices or index > indices[-1]), 'baseline physical index/order')
        row = ledger[index]
        v1.require(set(row) == set(fields) and all(type(v) is str for v in row.values()),
                   'baseline row fields/types')
        row_hash = v1.object_hash(row)
        v1.require(type(entry['ledger_sha256']) is str
                   and re.fullmatch('[0-9a-f]{64}', entry['ledger_sha256'])
                   and entry['ledger_sha256'] == row_hash, 'baseline row hash')
        receipt = v1.bound(root, entry['receipt'])
        authority = v1.bound(root, entry['authority'])
        v1.require(entry['receipt']['path'] not in receipts and row_hash not in hashes,
                   'duplicate baseline event')
        solver = row['solver']
        v1.require(solver in v1.BASELINES and row['kind'] == 'baseline'
                   and row['name'] == solver + '-baseline' and row['pr'] == ''
                   and row['outcome'] in ('moved', 'frozen') and row['chapter'] == 'chapters/baselines.tex',
                   'baseline row identity/outcome')
        if row['outcome'] == 'frozen':
            validate_freeze(root, row, entry, receipt, authority, context.get(solver), moves.get(solver))
            context[solver] = dict(context[solver], frozen=True)
        else:
            for key in ('old_commit', 'new_commit', 'old_annotated_tag_object', 'new_annotated_tag_object'):
                v1.require(type(receipt.get(key)) is str and re.fullmatch('[0-9a-f]{40}', receipt[key]),
                           'baseline source/tag type')
            prior = context.get(solver)
            v1.require(receipt['old_commit'] == (prior['commit'] if prior else v1.BASELINES[solver])
                       and receipt['new_commit'] != receipt['old_commit']
                       and receipt['new_annotated_tag_object'] != receipt['old_annotated_tag_object']
                       and (not prior or receipt['old_annotated_tag_object'] == prior['annotated_tag']),
                       'baseline source transition')
            v1.require(receipt.get('status') == 'ACTUAL_REMOTE_ANNOTATED_BASELINE_MOVED_NOT_FROZEN'
                       and receipt.get('actual_push_atomic_and_expected_old_leases') is True
                       and receipt.get('old_holding_branch_preserved_at_AB5') is True
                       and receipt.get('main_official_feature_heads_or_PR_merge_changed') is False
                       and receipt.get('baseline_frozen') is False
                       and receipt.get('feature_comparisons_released') is False, 'actual baseline move receipt')
            v1.require(authority.get('status') == 'ROOT_ACCEPTS_EXACT_CORRECTED_SOURCE_FOR_BASELINE_TRANSITION_AND_NEW_SELF_NOT_FREEZE'
                       and authority.get('old_baseline_commit') == receipt['old_commit']
                       and authority.get('new_baseline_commit') == receipt['new_commit']
                       and authority.get('old_annotated_tag_object') == receipt['old_annotated_tag_object']
                       and authority.get('completed_old_to_fixed_comparison') == receipt.get('old_to_fixed_run')
                       and authority.get('baseline_frozen') is False
                       and authority.get('feature_benchmarks_released') is False
                       and receipt.get('ROOT_adoption_sha256') == entry['authority']['sha256'],
                       'baseline ROOT authority')
            remote = receipt.get('remote_after', {})
            holding = receipt.get('new_holding_branch')
            v1.require(type(holding) is str and holding.startswith('refs/heads/baseline/')
                       and remote.get(holding) == receipt['new_commit']
                       and remote.get('refs/tags/baseline') == receipt['new_annotated_tag_object']
                       and remote.get('refs/tags/baseline^{}') == receipt['new_commit'], 'baseline actual refs')
            v1.require(row['baseline'] == receipt['old_commit'] and row['commit'] == receipt['new_commit']
                       and re.fullmatch('[1-9][0-9]*', row['runs'])
                       and row['runs'] == receipt.get('old_to_fixed_run')
                       and re.fullmatch(r'\d{4}-\d{2}-\d{2}', row['date'])
                       and row['date'] == str(receipt.get('recorded_UTC', ''))[:10]
                       and 'Receipt: ' + entry['receipt']['path'].removeprefix('report/') + '.' in row['note'],
                       'baseline row/receipt correspondence')
            context[solver] = {'commit': receipt['new_commit'],
                               'annotated_tag': receipt['new_annotated_tag_object'], 'frozen': False}
            moves[solver] = (entry['receipt'], receipt)
        indices.append(index)
        receipts.add(entry['receipt']['path'])
        hashes.add(row_hash)
    return indices, context


def utc_record(value):
    """Receipt clocks are explicit UTC; raw harness clocks retain their own role."""
    v1.require(type(value) is str, 'freeze UTC timestamp')
    result = datetime.fromisoformat(value)
    v1.require(result.tzinfo is not None and result.utcoffset().total_seconds() == 0,
               'freeze UTC timestamp')
    return result


def validate_freeze(root, row, entry, receipt, authority, prior, move):
    """Check bound facts; ROOT owns the human DATA/noise/correctness assessment."""
    v1.require(prior is not None and not prior['frozen'] and move is not None,
               'freeze requires an unfrozen validated move')
    move_ref, moved = move
    v1.require(type(receipt.get('schema')) is int and receipt['schema'] == 1
               and receipt.get('status') == 'ACTUAL_REVIEWED_BASELINE_FROZEN'
               and receipt.get('moved_receipt') == move_ref
               and receipt.get('solver') == row['solver']
               and receipt.get('commit') == prior['commit']
               and receipt.get('annotated_tag') == prior['annotated_tag'], 'freeze source/move identity')
    run_id = receipt.get('self_run')
    v1.require(type(run_id) is str and re.fullmatch('[1-9][0-9]*', run_id)
               and run_id != moved['old_to_fixed_run'], 'freeze fresh self identity')
    profile = receipt.get('profile')
    keys = {'solver', 'set', 'time_limit', 'memory_mb', 'workers', 'cpus', 'shift',
            'bench_commit', 'results_recipe', 'host', 'platform'}
    v1.require(isinstance(profile, dict) and set(profile) == keys
               and profile['solver'] == row['solver'] and profile['set'] == 'full'
               and type(profile['time_limit']) in (int, float) and profile['time_limit'] == 60
               and type(profile['shift']) in (int, float) and profile['shift'] == 1
               and type(profile['workers']) is int and profile['workers'] == 24
               and type(profile['memory_mb']) is int and profile['memory_mb'] == 16000
               and profile['cpus'] is None
               and type(profile['bench_commit']) is str and re.fullmatch('[0-9a-f]{40}', profile['bench_commit'])
               and type(profile['results_recipe']) is str and re.fullmatch('[0-9a-f]{12}', profile['results_recipe'])
               and all(type(profile[k]) is str and profile[k].strip() for k in ('host', 'platform')),
               'freeze self profile')
    identity = {k: receipt[k] for k in ('solver', 'commit', 'annotated_tag', 'self_run', 'profile')}
    evidence = receipt.get('evidence')
    v1.require(isinstance(evidence, dict) and set(evidence) == {
        'run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl',
        'own-base.json', 'self-noise.json'}, 'freeze complete evidence')
    for name, ref in evidence.items():
        v1.require(Path(ref['path']).name == name, 'freeze evidence role')
        v1.bound_bytes(root, ref)
    v1.require(len({ref['path'] for ref in evidence.values()}) == len(evidence), 'freeze evidence aliases')
    run = v1.bound(root, evidence['run.json'])
    v1.require(v1.object_hash({k: run.get(k) for k in keys}) == v1.object_hash(profile)
               and all(run.get('arms', {}).get(arm, {}).get('sha') == prior['commit']
                       and run['arms'][arm].get('opts') == {} for arm in ('base', 'cand')),
               'freeze same-source/profile self')
    v1.require('base_reused_from' in run and run['base_reused_from'] is None
               and type(run.get('dir')) is str and Path(run['dir']).is_absolute()
               and Path(run['dir']).name == run_id + '-' + row['solver'] + '-full', 'freeze own fresh BASE')
    v1.require(run.get('status', 'completed') == 'completed'
               and run.get('conclusion', 'success') == 'success'
               and type(run.get('started')) is str and type(run.get('finished')) is str
               and datetime.fromisoformat(run['started']) < datetime.fromisoformat(run['finished']),
               'freeze completed self')
    own = v1.bound(root, evidence['own-base.json'])
    noise = v1.bound(root, evidence['self-noise.json'])
    v1.require(v1.object_hash(own.get('identity')) == v1.object_hash(identity) and own.get('run') == evidence['run.json']
               and own.get('run_directory') == run['dir'] and own.get('measured') == run['finished']
               and 'base_reused_from' in own and own['base_reused_from'] is None
               and own.get('raw') == evidence['results.jsonl'] and own.get('csv') == evidence['instances.csv'],
               'freeze own BASE origin')
    v1.require(v1.object_hash(noise.get('identity')) == v1.object_hash(identity) and noise.get('run') == evidence['run.json']
               and noise.get('own_base') == evidence['own-base.json']
               and noise.get('raw') == evidence['results.jsonl'] and noise.get('csv') == evidence['instances.csv'],
               'freeze self noise origin')
    v1.require(type(authority.get('schema')) is int and authority['schema'] == 1
               and authority.get('status') == 'ROOT_ACCEPTS_COMPLETED_FRESH_SELF_OWN_BASE_NOISE_AND_ACTUAL_FREEZE'
               and v1.object_hash(authority.get('identity')) == v1.object_hash(identity) and authority.get('moved_receipt') == move_ref
               and authority.get('evidence') == evidence and authority.get('baseline_frozen') is True
               and authority.get('self_started_after_move') is True
               and receipt.get('ROOT_authority_sha256') == entry['authority']['sha256'], 'freeze ROOT acceptance')
    refs = authority.get('data_reviews')
    v1.require(isinstance(refs, list) and len(refs) == 2
               and len({ref['path'] for ref in refs}) == 2
               and len({ref['sha256'] for ref in refs}) == 2, 'freeze two distinct complete DATA passes')
    reviews = [v1.bound(root, ref) for ref in refs]
    v1.require(all(type(r.get('reviewer_id')) is str and r['reviewer_id'].strip()
                   and r.get('verdict') == 'PASS' and r.get('complete') is True
                   and r.get('scope') == 'complete-official-DATA'
                   and v1.object_hash(r.get('identity')) == v1.object_hash(identity) and r.get('evidence') == evidence for r in reviews)
               and reviews[0]['reviewer_id'] != reviews[1]['reviewer_id'],
               'freeze two distinct complete DATA passes')
    remote = receipt.get('remote_after', {})
    v1.require(remote.get(moved['new_holding_branch']) == prior['commit']
               and remote.get('refs/tags/baseline') == prior['annotated_tag']
               and remote.get('refs/tags/baseline^{}') == prior['commit'], 'freeze actual refs')
    recorded = utc_record(receipt.get('recorded_UTC'))
    v1.require(utc_record(moved['recorded_UTC']) <= utc_record(authority.get('accepted_UTC')) <= recorded,
               'freeze receipt ordering')
    v1.require(row['commit'] == prior['commit'] and row['baseline'] == '' and row['runs'] == run_id
               and row['date'] == recorded.date().isoformat()
               and 'Receipt: ' + entry['receipt']['path'].removeprefix('report/') + '.' in row['note'],
               'freeze row/receipt correspondence')


class Snapshot:
    """Read exact report blobs from a root-approved, immutable Git commit."""
    def __init__(self, root, commit):
        v1.require(re.fullmatch('[0-9a-f]{40}', commit), 'snapshot commit')
        actual = subprocess.check_output(['git', '-C', str(root), 'rev-parse', commit + '^{commit}'], text=True).strip()
        v1.require(actual == commit, 'snapshot must name a full commit')
        self.root, self.commit = root, commit
        self.cache = {}

    def __call__(self, name):
        v1.path_in(self.root, name)
        if name not in self.cache:
            self.cache[name] = subprocess.check_output(['git', '-C', str(self.root), 'show', self.commit + ':' + name])
        return self.cache[name]

    def json(self, name):
        return json.loads(self(name))


def checkpoint(root):
    """Seal the entire accepted R1 registry/event prefix, beyond the 8e5 prefix."""
    old = Snapshot(root, CHECKPOINT_COMMIT)
    for name, key, counts in ((v1.REGISTRIES[0], 'topics', ('topic_count', 'solver_feature_count', 'document_counts')),
                              (v1.REGISTRIES[1], 'features', ('topic_count', 'document_counts'))):
        v1.check_append(json.loads(v1.path_in(root, name).read_bytes()), old.json(name), key, counts)
    matrix = json.loads(v1.path_in(root, v1.REGISTRIES[2]).read_bytes())
    prefix = old.json(v1.REGISTRIES[2])
    v1.require(v1.object_hash(matrix[:len(prefix)]) == v1.object_hash(prefix), 'historical R1 performance prefix changed')
    v1.require(v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(old(v1.REGISTRIES[3])), 'R1 ledger byte prefix changed')
    tranche = json.loads(v1.path_in(root, v1.DESCRIPTOR).read_bytes())
    original = old.json(v1.DESCRIPTOR) if CHECKPOINT_COMMIT != v1.HISTORICAL_COMMIT else {'admissions': []}
    v1.require(tranche['admissions'][:len(original['admissions'])] == original['admissions'], 'R1 admission authority changed')
    # Keep original normalized AND original scientific/DATA/qualification/integration
    # receipts byte-identical in place. Mutable six-layer bodies remain available
    # in old Git snapshots and are never validated through new text.
    protected = ('report/data/measured-topic-extension/book-r1/',
                 'report/data/next-results-integration/',
                 'report/data/next-results-evidence/book-star-cuts/',
                 'report/data/theory-development/jc03-solver-qualification/',
                 'report/data/discopt-book-star-cuts/40995788260/',
                 'report/features/generated/book-star-r1/')
    tree = subprocess.check_output(['git', '-C', str(root), 'ls-tree', '-rz', CHECKPOINT_COMMIT, '--', *protected])
    for entry in tree.split(b'\0'):
        if not entry:
            continue
        meta, name = entry.decode().split('\t')
        data = v1.path_in(root, name).read_bytes()
        blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
        v1.require(blob == meta.split()[2], 'immutable R1 evidence: ' + name)
    return old


def physical_positions(history, tranche, matrix_start, ledger_start, baseline_indices=()):
    """Schema 2 keeps its suffix contract; schema 3 names every physical row."""
    if history['schema'] == 2:
        members = [{'kind': 'first', 'feature': a['feature']} for a in tranche['admissions']]
        members += [{'kind': 'successor', 'acceptance': e['acceptance']}
                    for c in history['chains'] for e in c['events']]
        positions, ledger_index = [], ledger_start
        for i, member in enumerate(members):
            while ledger_index in baseline_indices:
                ledger_index += 1
            positions.append(dict(member, matrix_index=matrix_start + i, ledger_index=ledger_index))
            ledger_index += 1
        return positions
    return history['positions']


def interleaving_checkpoint(root, history, positions):
    """Schema 3 extends the exact published schema 2 history, never replaces it."""
    old = Snapshot(root, INTERLEAVING_COMMIT)
    for name, key, counts in ((v1.REGISTRIES[0], 'topics', ('topic_count', 'solver_feature_count', 'document_counts')),
                              (v1.REGISTRIES[1], 'features', ('topic_count', 'document_counts'))):
        v1.check_append(json.loads(v1.path_in(root, name).read_bytes()), old.json(name), key, counts)
    matrix = json.loads(v1.path_in(root, v1.REGISTRIES[2]).read_bytes())
    prefix = old.json(v1.REGISTRIES[2])
    v1.require(v1.object_hash(matrix[:len(prefix)]) == v1.object_hash(prefix), 'published performance prefix changed')
    v1.require(v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(old(v1.REGISTRIES[3])), 'published ledger byte prefix changed')
    tranche = json.loads(v1.path_in(root, v1.DESCRIPTOR).read_bytes())
    accepted_tranche = old.json(v1.DESCRIPTOR)
    v1.require(tranche['admissions'][:len(accepted_tranche['admissions'])] == accepted_tranche['admissions'], 'published first-admission authority changed')
    accepted = old.json(DESCRIPTOR)
    mstart = len(json.loads(v1.git_bytes(root, v1.REGISTRIES[2])))
    lstart = len(v1.ledger_bytes(v1.git_bytes(root, v1.REGISTRIES[3]))[1])
    old_positions = physical_positions(accepted, accepted_tranche, mstart, lstart)
    v1.require(positions[:len(old_positions)] == old_positions, 'published event positions changed')
    by_feature = {c['feature']: c for c in history['chains']}
    for chain in accepted['chains']:
        now = by_feature.get(chain['feature'])
        v1.require(now is not None and now['origin_commit'] == chain['origin_commit']
                   and len(now['events']) >= len(chain['events']), 'published chain truncated')
        for i, event in enumerate(chain['events']):
            actual = dict(now['events'][i])
            # A superseded live version gains an immutable snapshot, while all
            # accepted event authority stays identical. Full prefixes are checked below.
            if event['snapshot_commit'] is None and len(now['events']) > len(chain['events']):
                actual['snapshot_commit'] = None
            v1.require(actual == event, 'published successor authority changed')
    protected = ['report/data/next-theory-im02-integration/' + name for name in (
        'root-integration.json', 'publication-inputs.json',
        'actual-reviews/a/receipt.json', 'actual-reviews/a/review.md',
        'actual-reviews/b/receipt.json', 'actual-reviews/b/review.md')]
    for name in protected:
        v1.require(v1.path_in(root, name).read_bytes() == old(name), 'immutable actual report gate: ' + name)


def validate_positions(history, tranche, positions, matrix_start, ledger_start, matrix, ledger, baseline_indices=()):
    feature_ledger = [i for i in range(ledger_start, len(ledger)) if i not in baseline_indices]
    v1.require(len(positions) == len(matrix) - matrix_start == len(feature_ledger),
               'physical event membership')
    first, successors = [], []
    seen_first = set()
    for i, position in enumerate(positions):
        kind = position.get('kind')
        fields = {'kind', 'matrix_index', 'ledger_index', 'feature' if kind == 'first' else 'acceptance'}
        v1.require(kind in ('first', 'successor') and set(position) == fields, 'physical event fields')
        v1.require(type(position['matrix_index']) is int and type(position['ledger_index']) is int
                   and position['matrix_index'] == matrix_start + i
                   and position['ledger_index'] == feature_ledger[i], 'physical event order')
        if kind == 'first':
            record = matrix[position['matrix_index']]
            event = ledger[position['ledger_index']]
            v1.require(record['feature'] == position['feature']
                       and event['solver'] + '-' + event['name'] == position['feature'], 'physical first row ownership')
            v1.require(history['schema'] == 2 or str(record['run']) not in {str(r['run']) for r in matrix[:position['matrix_index']]}, 'first admission requires unused measurement')
            v1.require(position['feature'] not in seen_first, 'duplicate physical first admission')
            seen_first.add(position['feature'])
            first.append(position)
        else:
            successors.append(position)
    v1.require([p['feature'] for p in first] == [a['feature'] for a in tranche['admissions']], 'physical first membership/order')
    expected = {e['acceptance']['path']: (c['feature'], e['acceptance'])
                for c in history['chains'] for e in c['events']}
    v1.require(len(successors) == len(expected) and
               {p['acceptance']['path'] for p in successors} == set(expected), 'physical successor membership')
    found = {}
    for p in successors:
        _, ref = expected[p['acceptance']['path']]
        v1.require(p['acceptance'] == ref, 'physical successor acceptance')
        found[ref['path']] = (p['matrix_index'], p['ledger_index'])
    initial = {p['feature']: (p['matrix_index'], p['ledger_index']) for p in first}
    # Legacy chains start in the immutable historical matrix, not the tranche.
    legacy_ids = {r['feature'] for r in matrix[:matrix_start]}
    for chain in history['chains']:
        if chain['feature'] in legacy_ids:
            initial[chain['feature']] = (-1, -1)
        v1.require(chain['feature'] in initial, 'successor requires a first-admitted extension feature')
        previous = initial[chain['feature']]
        for e in chain['events']:
            current = found[e['acceptance']['path']]
            v1.require(current[0] > previous[0] and current[1] > previous[1], 'forward or out-of-order predecessor')
            previous = current
    return [(p['matrix_index'], p['ledger_index']) for p in first], found


# This checkpoint seals the actual 69-record/82-row state including b4 freeze.
# Only the six already released first legacy comparisons can use this path.
LEGACY_CHECKPOINT_COMMIT = 'b93753a46fe0f4ea0bc9d5338bed83bf2f8c0418'
LEGACY_RELEASES = 'report/data/scip-b4-actual-freeze-20261031/six-publication-dispatch-receipts.json'
# Later releases use a separate ROOT-reviewed pin. The frozen six stay exact.
LATER_LEGACY_RELEASES = {
    'path': 'report/data/source-history/later-legacy-releases.json',
    'sha256': '41fe7fc4623bc2b2e6bef6ad9063176c274f63f6e5526da59088ccfb04f34239',
}


def legacy_release(root, origin, record):
    """Resolve one published release without replacing the checkpoint authority."""
    frozen = origin.json(LEGACY_RELEASES)
    fid = record['feature']
    release = next((r for r in frozen if 'scip-' + r['feature'] == fid), None)
    if release is not None:
        return release
    later = v1.bound(root, LATER_LEGACY_RELEASES)
    v1.require(isinstance(later, dict) and set(later) == {'schema', 'releases'}
               and type(later['schema']) is int and later['schema'] == 1
               and isinstance(later['releases'], list), 'later legacy release schema')
    entries = later['releases']
    v1.require(all(isinstance(e, dict) and set(e) == {'feature', 'publication', 'dispatch'}
                   and type(e['feature']) is str for e in entries), 'later legacy release fields')
    names = [e['feature'] for e in entries]
    v1.require(len(set(names)) == len(names)
               and not set(names).intersection('scip-' + r['feature'] for r in frozen),
               'later legacy duplicate or checkpoint replacement')
    entry = next((e for e in entries if e['feature'] == fid), None)
    v1.require(entry is not None, 'legacy exact release')
    publication = v1.bound(root, entry['publication'])
    dispatch = v1.bound(root, entry['dispatch'])
    request = dispatch.get('request', {})
    v1.require(publication.get('head') == record['candidate']
               and publication.get('base') == record['baseline']
               and publication.get('base_ref') == 'baseline/corrected-20261031'
               and publication.get('merged') is False and publication.get('default_OFF') is True
               and dispatch.get('feature') == fid.removeprefix('scip-')
               and dispatch.get('run_id') == record['run']
               and dispatch.get('HTTP_status') == 204 and dispatch.get('gh_returncode') == 0
               and dispatch.get('resubmissions') == 0
               and request.get('inputs', {}).get('solver') == record['solver']
               and request['inputs'].get('candidate') == record['candidate'],
               'later legacy publication/dispatch identity')
    return {'published_head': publication['head'], 'run_id': dispatch['run_id'],
            'PR': publication['url'], 'request': request,
            'SOURCE_reviews': publication['SOURCE_reviews']}


def legacy_checkpoint(root, history):
    old = Snapshot(root, LEGACY_CHECKPOINT_COMMIT)
    for name in v1.REGISTRIES[:2]:
        v1.require(v1.path_in(root, name).read_bytes() == old(name), 'legacy registry changed')
    prefix = old.json(v1.REGISTRIES[2])
    matrix = json.loads(v1.path_in(root, v1.REGISTRIES[2]).read_bytes())
    v1.require(matrix[:len(prefix)] == prefix, 'legacy matrix prefix changed')
    v1.require(v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(old(v1.REGISTRIES[3])),
               'legacy ledger byte prefix changed')
    accepted = old.json(DESCRIPTOR)
    v1.require(history['schema'] == 3 and history['positions'][:len(accepted['positions'])] == accepted['positions']
               and history['chains'][:len(accepted['chains'])] == accepted['chains'],
               'legacy published history changed')
    v1.require(v1.path_in(root, BASELINE_DESCRIPTOR).read_bytes() == old(BASELINE_DESCRIPTOR)
               and v1.path_in(root, v1.DESCRIPTOR).read_bytes() == old(v1.DESCRIPTOR),
               'legacy frozen authority changed')
    return old



def legacy_source_layers(source, feature):
    """Use exactly the layer schema recorded at the immutable checkpoint."""
    layers = tuple(key for key in v1.LAYERS if key in source)
    required = set(v1.LAYERS) - {'provenance'}
    v1.require(required <= set(layers)
               and all(key + '_sha256' in source for key in layers)
               and ('provenance' in source) == ('provenance_sha256' in source)
               and ('provenance' in source) == (feature.get('provenance') is not None)
               and source.get('provenance') == feature.get('provenance'),
               'legacy frozen layer schema')
    return layers


def frozen_legacy_layers(root, src, origin, layers):
    """Preserve the exact legacy include closure without changing graph policy."""
    from check_topic_report import uncomment
    visited = set()
    def walk(name):
        if name in visited:
            return
        visited.add(name)
        data = origin(name)
        v1.require(v1.path_in(root, name).read_bytes() == data, 'legacy frozen transitive source')
        for child in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}', uncomment(data.decode())):
            walk('report/' + (child if Path(child).suffix else child + '.tex'))
    for key in layers:
        walk(src[key])


def validate_legacy(root, chain, origin, topic, feature, src, record, row, entry,
                    receipt, ledger_index, baseline_indices, ledger):
    """First released b4 frozen comparison; receipts are ROOT-normalized facts.

    Checkpoint layers remain live and frozen, including measured-extension layers.
    This path appends evidence and
    projects advice; it cannot revise old science or admit another source epoch.
    """
    fid = feature['id']
    v1.require(chain['origin_commit'] == LEGACY_CHECKPOINT_COMMIT
               and len(chain['events']) == 1 and entry['kind'] == 'source'
               and entry['snapshot_commit'] is None and chain['current'] == entry['acceptance'],
               'first legacy source event only')
    release = legacy_release(root, origin, record)
    v1.require(release is not None and record['candidate'] == release['published_head']
               and record['run'] == release['run_id'] and src['pr'] == release['PR'], 'legacy exact release')
    prior = next(r for r in reversed(origin.json(v1.REGISTRIES[2])) if r['feature'] == fid)
    v1.require(receipt['predecessor'] == {'path': prior['root_receipt'], 'sha256': prior['root_receipt_sha256']}
               and receipt['revision_kind'] == 'source' and record['candidate'] != prior['candidate'],
               'legacy predecessor')
    v1.bound(root, receipt['predecessor'])
    identity = {k: record[k] for k in ('solver', 'feature', 'candidate', 'baseline', 'run', 'candidate_options')}
    identity['pr'] = src['pr']
    source_identity = {k: v for k, v in identity.items() if k != 'run'}
    v1.require(record['solver'] == feature['solver'] == 'scip'
               and receipt.get('schema') == 1 and receipt.get('status') == 'ACCEPTED'
               and all(receipt.get(k) == v for k, v in identity.items()), 'legacy acceptance identity')
    context = receipt['measurement_context']
    q = v1.bound(root, receipt['qualification'])
    v1.require(q.get('status') == 'QUALIFIED' and q.get('default_enabled') is False
               and q.get('branch') == 'feat/' + feature['feature']
               and q.get('base_ref') == 'baseline/corrected-20261031'
               and all(q.get(k) == v for k, v in source_identity.items())
               and q.get('cohort') == context['cohort'], 'legacy source qualification')
    # Resolve the last actual baseline event physically before this feature row.
    frozen_entries = origin.json(BASELINE_DESCRIPTOR)['events']
    preceding = [e for e in frozen_entries if e['ledger_index'] < ledger_index
                 and ledger[e['ledger_index']]['solver'] == record['solver']]
    v1.require(preceding and preceding[-1]['ledger_index'] in baseline_indices
               and ledger[preceding[-1]['ledger_index']]['outcome'] == 'frozen'
               and context['freeze'] == preceding[-1]['receipt'], 'legacy prior actual freeze')
    freeze = v1.bound(root, context['freeze'])
    v1.require(record['baseline'] == freeze['commit'], 'legacy frozen baseline source')
    workflow = v1.bound(root, context['workflow'])
    v1.require(str(workflow.get('id')) == record['run'] and workflow.get('status') == 'completed'
               and workflow.get('conclusion') == 'success' and workflow.get('event') == 'workflow_dispatch'
               and workflow.get('head_sha') == freeze['profile']['bench_commit']
               and workflow.get('head_branch') == release['request']['ref'], 'legacy completed runner identity')
    started, finished = utc_record(workflow['run_started_at']), utc_record(workflow['updated_at'])
    v1.require(utc_record(freeze['recorded_UTC']) <= started <= finished
               <= utc_record(receipt['accepted_UTC']) and row['date'] == utc_record(receipt['accepted_UTC']).date().isoformat(),
               'legacy freeze/run/acceptance UTC order')
    v1.require(record['merged'] is False and record['branch_switch_default'] == 'off'
               and receipt['merged'] is False and receipt['default_enabled'] is False, 'legacy no merge/default changes')
    v1.require(record['accepted_recommendation'] in ('on', 'off') and record['numerical_default'] in ('on', 'off')
               and record['judgment_override'] == (record['accepted_recommendation'] != record['numerical_default'])
               and record['judgment_reason'].strip() and receipt['correctness_passed'] is True
               and (record['accepted_recommendation'] != 'on' or receipt['losses_explained'] is True), 'legacy judgment gate')
    v1.require(record['root_receipt'] == entry['acceptance']['path']
               and record['root_receipt_sha256'] == entry['acceptance']['sha256'], 'legacy receipt link')
    for key, value in {'topic_sha256': topic, 'feature_map_sha256': feature, 'source_sha256': src,
                       'record_sha256': {k: v for k, v in record.items() if k not in ('root_receipt', 'root_receipt_sha256')},
                       'ledger_sha256': row}.items():
        v1.require(receipt[key] == v1.object_hash(value), 'legacy content binding: ' + key)
    old_source = next(s for s in origin.json(v1.REGISTRIES[1])['features']
                      if s['solver'] + '-' + s['feature'] == fid)
    layers = legacy_source_layers(old_source, feature)
    source_keys = ('solver', 'feature', 'pr', 'topic', 'document', 'topic_label', 'implementation_labels',
                   *layers, *(k + '_sha256' for k in layers))
    v1.require(src == dict({k: old_source[k] for k in source_keys}, candidate=record['candidate']),
               'legacy source record projection')
    for key in layers:
        v1.require(v1.digest(v1.path_in(root, src[key]).read_bytes()) == src[key + '_sha256'],
                   'legacy frozen source layer')
    frozen_legacy_layers(root, src, origin, layers)
    v1.require(record['chapter'] == topic['chapter'] and record['chapter_label'] == topic['chapter_label']
               and row['solver'] == record['solver'] and row['name'] == feature['feature'] and row['kind'] == 'feature'
               and row['outcome'] == record['accepted_recommendation'] and row['commit'] == record['candidate']
               and row['baseline'] == record['baseline'] and row['pr'] == src['pr']
               and row['runs'].split() == record['runs'] == [record['run']]
               and row['chapter'] == topic['chapter'].removeprefix('report/'), 'legacy ledger correspondence')
    v1.validate_measurement(root, 'scip', record, receipt, identity)
    run = v1.bound(root, receipt['evidence']['run.json'])
    v1.require(v1.object_hash({k: run.get(k) for k in freeze['profile']}) == v1.object_hash(freeze['profile'])
               and record['candidate_options'] == prior['candidate_options'], 'legacy profile/options')
    own = v1.bound(root, freeze['evidence']['own-base.json'])
    expected_origin = {'run': own['run_directory'], 'measured': own['measured']}
    v1.require(run.get('base_reused_from') == expected_origin, 'legacy own BASE origin')
    base_match = v1.bound(root, context['base_match'])
    noise = v1.bound(root, context['noise'])
    v1.bound_bytes(root, context['cohort'])
    canonical = own['canonical_BASE']
    hashes = {k: canonical[k] for k in ('BASE_canonical_raw_sha256', 'BASE_reference_CSV_sha256')}
    v1.require(base_match.get('identity') == identity and base_match.get('evidence') == receipt['evidence']
               and base_match.get('own_base') == freeze['evidence']['own-base.json']
               and base_match.get('canonical_BASE') == hashes, 'legacy own BASE match')
    v1.require(noise.get('identity') == identity and noise.get('evidence') == receipt['evidence']
               and noise.get('self_noise') == freeze['evidence']['self-noise.json']
               and noise.get('cohort') == context['cohort'], 'legacy cohort noise')
    sources = [v1.bound(root, ref) for ref in receipt['source_reviews']]
    v1.require(len(sources) == 2 and len({r['reviewer_id'] for r in sources}) == 2
               and {r['original']['sha256'] for r in sources} == {r['sha256'] for r in release['SOURCE_reviews']}
               and all(r.get('complete') is True and r.get('scope') == 'complete-candidate-SOURCE'
                       and r.get('verdict') == 'PASS' and r.get('identity') == source_identity
                       and r.get('cohort') == context['cohort'] for r in sources), 'legacy two exact SOURCE reviews')
    data = [v1.bound(root, ref) for ref in receipt['data_reviews']]
    v1.require(len({r['original']['sha256'] for r in data}) == 2
               and all(r.get('complete') is True and r.get('scope') == 'complete-new-run-DATA'
                       and r.get('measurement_context') == context for r in data), 'legacy two complete new DATA reviews')
    for review in sources + data:
        v1.require(type(review.get('reviewer_id')) is str and review['reviewer_id'].strip(), 'legacy reviewer identity')
        v1.bound_bytes(root, review['original'])
    v1.require(all(finished <= utc_record(r['completed_UTC']) <= utc_record(receipt['accepted_UTC']) for r in data),
               'legacy new DATA chronology')
    authority = v1.bound(root, receipt['root_authority'])
    v1.require(authority.get('status') == 'ROOT_ACCEPTS_NEW_RUN_ACCURACY_AND_JUDGMENT'
               and authority.get('accuracy_accepted') is True and authority.get('identity') == identity
               and authority.get('measurement_context') == context and authority.get('evidence') == receipt['evidence']
               and authority.get('source_reviews') == receipt['source_reviews']
               and authority.get('data_reviews') == receipt['data_reviews']
               and authority.get('record_sha256') == receipt['record_sha256']
               and authority.get('accepted_UTC') == receipt['accepted_UTC'], 'legacy explicit ROOT authority')


def load_history(report):
    root = report.resolve().parent
    checkpoint(root)
    path = v1.path_in(root, DESCRIPTOR)
    if HISTORY_SHA256 is None:
        v1.require(not path.exists(), 'unapproved successor descriptor')
        history = {'schema': 2, 'chains': []}
    else:
        raw = path.read_bytes()
        v1.require(v1.digest(raw) == HISTORY_SHA256, 'unapproved successor descriptor')
        history = json.loads(raw)
    v1.require(type(history['schema']) is int and history['schema'] in (2, 3)
               and set(history) == ({'schema', 'chains'} if history['schema'] == 2 else {'schema', 'chains', 'positions'}), 'successor schema')
    chains = history['chains']
    v1.require(len({c['feature'] for c in chains}) == len(chains), 'duplicate successor chain')
    # Every successor has one owned physical matrix/ledger pair.
    entries = [e for c in chains for e in c['events']]
    v1.require(len({e['acceptance']['path'] for e in entries}) == len(entries), 'duplicate successor event')
    frozen = {c['feature']: Snapshot(root, c['origin_commit']) for c in chains}
    tranche = json.loads(v1.path_in(root, v1.DESCRIPTOR).read_bytes())
    matrix = json.loads(v1.path_in(root, v1.REGISTRIES[2]).read_bytes())
    fields, ledger = v1.ledger_bytes(v1.path_in(root, v1.REGISTRIES[3]).read_bytes())
    matrix_start = len(json.loads(v1.git_bytes(root, v1.REGISTRIES[2])))
    ledger_start = len(v1.ledger_bytes(v1.git_bytes(root, v1.REGISTRIES[3]))[1])
    baseline_indices, baseline_context = baseline_events(root, fields, ledger, ledger_start)
    positions = physical_positions(history, tranche, matrix_start, ledger_start, baseline_indices)
    first_positions, event_positions = validate_positions(history, tranche, positions, matrix_start, ledger_start, matrix, ledger, baseline_indices)
    if history['schema'] == 3:
        interleaving_checkpoint(root, history, positions)
    campaign = v1.load_first_admissions(report, frozen=frozen, first_positions=first_positions)
    features = {f['id']: (t, f) for t in campaign['new_topics'] for f in t['features']}
    sources = {s['solver'] + '-' + s['feature']: s for s in campaign['source']['features']}
    current = {r['feature']: r for r in campaign['matrix']}
    source_current = dict(sources)
    first_graphs, revision_graphs = {}, []
    event_hashes = {v1.object_hash(row) for row in campaign['ledger']}
    historical_paths = {r[k] for r in campaign['historical'][1]['features'] for k in v1.LAYERS if k in r}
    measurements = {(r['feature'], r['candidate'], str(r['run'])) for r in campaign['matrix'] if r['feature'] in features}
    # Source ownership is shared with the existing first-admission contracts.
    owned = {}
    for topic in campaign['new_topics']:
        for f in topic['features']:
            for key in v1.LAYERS:
                name = topic[key] if key in ('chapter', 'theory', 'discussion') else f[key]
                owned[name] = (topic['id'] if key in ('chapter', 'theory', 'discussion') else f['id'], key)
    legacy_origin = None
    for chain in chains:
        v1.require(set(chain) == {'feature', 'origin_commit', 'events', 'current'} and chain['events'], 'successor chain fields')
        fid = chain['feature']
        # A released corrected-baseline comparison may keep every report layer
        # frozen even when the feature first entered through the extension map.
        # Reuse the strict released/frozen-source contract in that case. Initial
        # baseline extension successors retain their existing v1 path.
        first_entry = chain['events'][0]
        frozen_extension = (fid in features
                            and chain['origin_commit'] == LEGACY_CHECKPOINT_COMMIT
                            and first_entry['kind'] == 'source'
                            and matrix[event_positions[first_entry['acceptance']['path']][0]]['baseline']
                            != v1.BASELINES[features[fid][1]['solver']])
        if fid not in features or frozen_extension:
            if legacy_origin is None:
                legacy_origin = legacy_checkpoint(root, history)
            historical = {f['id']: (t, f) for t in campaign['historical'][0]['topics'] for f in t['features']}
            known = historical | features
            v1.require(fid in known, 'unknown frozen feature')
            topic, feature = known[fid]
            v1.require(set(chain['events'][0]) == {'acceptance', 'source', 'kind', 'snapshot_commit'}, 'legacy event fields')
            entry = chain['events'][0]
            receipt = v1.bound(root, entry['acceptance'])
            src = v1.bound(root, entry['source'])
            index, ledger_index = event_positions[entry['acceptance']['path']]
            record, row = matrix[index], ledger[ledger_index]
            v1.require(record['feature'] == fid and v1.object_hash(row) not in event_hashes,
                       'duplicate legacy event or feature mismatch')
            v1.require(str(record['run']) not in {str(r['run']) for r in matrix[:index]}, 'legacy unused measurement')
            validate_legacy(root, chain, legacy_origin, topic, feature, src, record, row, entry,
                            receipt, ledger_index, baseline_indices, ledger)
            current[fid], source_current[fid] = record, src
            event_hashes.add(v1.object_hash(row))
            measurements.add((fid, record['candidate'], str(record['run'])))
            continue
        topic, feature = features[fid]
        v1.require(len(topic['features']) == 1, 'successor topic must have one solver feature')
        origin = frozen[fid]
        # All first-version content bindings must refer to the same frozen v1
        # authority, never a convenient unrelated commit with similar text.
        old_topics = origin.json(v1.REGISTRIES[0])['topics']
        old_sources = origin.json(v1.REGISTRIES[1])['features']
        first = current[fid]
        v1.require(topic in old_topics and sources[fid] in old_sources and first in origin.json(v1.REGISTRIES[2]), 'first snapshot identity')
        _, old_ledger = v1.ledger_bytes(origin(v1.REGISTRIES[3]))
        first_event = next(r for r in campaign['ledger'] if r['solver'] + '-' + r['name'] == fid)
        v1.require(first_event in old_ledger, 'first snapshot ledger')
        from check_topic_report import include_graph
        def graphs(read):
            return {d: include_graph(report, d + '.tex', read) for d in ('main', 'heuristics', 'engineering')}
        if history['schema'] == 3:
            origin_matrix = origin.json(v1.REGISTRIES[2])
            v1.require(v1.object_hash(origin_matrix) == v1.object_hash(matrix[:len(origin_matrix)])
                       and old_ledger == ledger[:len(old_ledger)]
                       and v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(origin(v1.REGISTRIES[3])), 'first snapshot physical prefix')
        first_graphs[topic['id']] = graphs(origin)
        predecessor = {'path': first['root_receipt'], 'sha256': first['root_receipt_sha256']}
        previous_source = sources[fid]
        previous_record = first
        for event_index, entry in enumerate(chain['events']):
            v1.require(set(entry) == {'acceptance', 'source', 'kind', 'snapshot_commit'}, 'successor event fields')
            # Last event is current and read live. Intermediate accepted versions
            # are read from their exact pinned snapshot; root preserves those blobs.
            last = event_index == len(chain['events']) - 1
            v1.require((entry['snapshot_commit'] is None) == last, 'current/snapshot selection')
            read = None if last else Snapshot(root, entry['snapshot_commit'])
            receipt = v1.bound(root, entry['acceptance'])
            src = v1.bound(root, entry['source'])
            index, ledger_index = event_positions[entry['acceptance']['path']]
            record, event = matrix[index], ledger[ledger_index]
            event_hash = v1.object_hash(event)
            v1.require(event_hash not in event_hashes, 'duplicate successor ledger event')
            event_hashes.add(event_hash)
            v1.require(record['feature'] == fid and src['pr'] == sources[fid]['pr'], 'same feature/PR successor')
            v1.require(receipt['predecessor'] == predecessor and receipt['revision_kind'] == entry['kind'], 'successor predecessor')
            v1.validate_admission(root, topic, feature, src, record, event, entry['acceptance'], receipt, historical_paths, owned, read)
            # An intermediate snapshot must contain its actual historical event,
            # source receipt and the entire accepted append-only prefix.
            if read:
                v1.require(v1.object_hash(read.json(v1.REGISTRIES[2])) == v1.object_hash(matrix[:index + 1]), 'snapshot matrix prefix')
                snap_ledger = read(v1.REGISTRIES[3])
                _, snap_rows = v1.ledger_bytes(snap_ledger)
                # A source snapshot may have been captured after a ledger-only
                # move. Its complete physical prefix must still be exact; only
                # independently validated baseline rows may follow this event.
                v1.require(len(snap_rows) >= ledger_index + 1
                           and snap_rows == ledger[:len(snap_rows)]
                           and all(i in baseline_indices for i in range(ledger_index + 1, len(snap_rows)))
                           and v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(snap_ledger), 'snapshot ledger prefix')
            measurement = (fid, record['candidate'], str(record['run']))
            if entry['kind'] == 'source':
                v1.require(record['candidate'] != previous_record['candidate'] and measurement not in measurements
                           and str(record['run']) not in {m[2] for m in measurements}, 'new source requires new measurement')
                v1.require(receipt['qualification'] != v1.bound(root, predecessor)['qualification'], 'new source qualification')
                measurements.add(measurement)
            else:
                v1.require(entry['kind'] == 'judgment', 'successor kind')
                prior = v1.bound(root, predecessor)
                v1.require(all(record[k] == previous_record[k] for k in ('candidate', 'baseline', 'run', 'runs', 'candidate_options', 'artifacts', 'full', 'affected', 'numerical_default'))
                           and receipt['evidence'] == prior['evidence'] and receipt['qualification'] == prior['qualification']
                           and src == previous_source, 'judgment cannot create source/measurement')
            # Root's pin approves this exact acceptance including predecessor,
            # correct/loss gates, DATA votes and explicit reason. No author claim
            # or queued run alone can select a successor.
            predecessor = entry['acceptance']
            previous_source, previous_record = src, record
            current[fid], source_current[fid] = record, src
            revision_graphs.append((topic, receipt, graphs(read) if read else None))
        v1.require(chain['current'] == predecessor, 'ambiguous current successor')
    campaign.update(matrix=matrix, ledger=ledger, current_decisions=current,
                    current_sources=source_current, first_graphs=first_graphs,
                    revision_graphs=revision_graphs,
                    baseline_events=len(baseline_indices), baseline_context=baseline_context,
                    successor_events=len(entries), extension_measurements=len(measurements))
    return campaign
