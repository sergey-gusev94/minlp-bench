"""Explicit successors for first-admitted extension features; no DATA is inferred.

The independent pin approves the complete chain and its current selection. v1
continues to own first admissions; its registries retain their original meaning.
"""
import hashlib
import json
import re
import subprocess

import measured_extension as v1

CHECKPOINT_COMMIT = 'a0234554e6d7906b4a3f6e89085dc95883e3253a'
DESCRIPTOR = 'report/data/source-history/revisions.json'
# None means no successor is authorized. Root must install and pin an exact
# descriptor after reviewing migration and DATA. There is no CLI/env override.
INTERLEAVING_COMMIT = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
HISTORY_SHA256 = 'e908d45ae3265145df61ce37c71a359fd426e6fb099734be8ccbee8a8438fc53'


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


def physical_positions(history, tranche, matrix_start, ledger_start):
    """Schema 2 keeps its suffix contract; schema 3 names every physical row."""
    if history['schema'] == 2:
        members = [{'kind': 'first', 'feature': a['feature']} for a in tranche['admissions']]
        members += [{'kind': 'successor', 'acceptance': e['acceptance']}
                    for c in history['chains'] for e in c['events']]
        return [dict(p, matrix_index=matrix_start + i, ledger_index=ledger_start + i)
                for i, p in enumerate(members)]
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


def validate_positions(history, tranche, positions, matrix_start, ledger_start, matrix, ledger):
    v1.require(len(positions) == len(matrix) - matrix_start == len(ledger) - ledger_start,
               'physical event membership')
    first, successors = [], []
    seen_first = set()
    for i, position in enumerate(positions):
        kind = position.get('kind')
        fields = {'kind', 'matrix_index', 'ledger_index', 'feature' if kind == 'first' else 'acceptance'}
        v1.require(kind in ('first', 'successor') and set(position) == fields, 'physical event fields')
        v1.require(type(position['matrix_index']) is int and type(position['ledger_index']) is int
                   and position['matrix_index'] == matrix_start + i
                   and position['ledger_index'] == ledger_start + i, 'physical event order')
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
    for chain in history['chains']:
        v1.require(chain['feature'] in initial, 'successor requires a first-admitted extension feature')
        previous = initial[chain['feature']]
        for e in chain['events']:
            current = found[e['acceptance']['path']]
            v1.require(current[0] > previous[0] and current[1] > previous[1], 'forward or out-of-order predecessor')
            previous = current
    return [(p['matrix_index'], p['ledger_index']) for p in first], found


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
    _, ledger = v1.ledger_bytes(v1.path_in(root, v1.REGISTRIES[3]).read_bytes())
    matrix_start = len(json.loads(v1.git_bytes(root, v1.REGISTRIES[2])))
    ledger_start = len(v1.ledger_bytes(v1.git_bytes(root, v1.REGISTRIES[3]))[1])
    positions = physical_positions(history, tranche, matrix_start, ledger_start)
    first_positions, event_positions = validate_positions(history, tranche, positions, matrix_start, ledger_start, matrix, ledger)
    if history['schema'] == 3:
        interleaving_checkpoint(root, history, positions)
        campaign = v1.load_first_admissions(report, frozen=frozen, first_positions=first_positions)
    else:
        campaign = v1.load_first_admissions(report, len(entries), frozen)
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
    for chain in chains:
        v1.require(set(chain) == {'feature', 'origin_commit', 'events', 'current'} and chain['events'], 'successor chain fields')
        fid = chain['feature']
        v1.require(fid in features, 'successor requires a first-admitted extension feature')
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
                v1.require(snap_rows == ledger[:ledger_index + 1] and v1.path_in(root, v1.REGISTRIES[3]).read_bytes().startswith(snap_ledger), 'snapshot ledger prefix')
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
                    successor_events=len(entries), extension_measurements=len(measurements))
    return campaign
