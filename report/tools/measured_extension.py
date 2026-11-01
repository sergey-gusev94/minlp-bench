"""Authority-bound additions to the sealed 2026-10 campaign (no metric replay).

Historical registries are projected only after their complete immutable prefixes
and metadata have been checked. New receipts are trusted root DATA acceptances,
not substitutes for scientific review or proof of remote PR state.
"""
import csv
import hashlib
import io
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

HISTORICAL_COMMIT = '8e5d98d82bf4d466caff7554a9fce2cf8d4eb734'
# ROOT-approved published engineering archive; registries retain HISTORICAL_COMMIT.
ENGINEERING_ARCHIVE_COMMIT = '13bc9a5487e4f7cfbbd802aa0918472f772d649f'
REGISTRIES = (
    'report/data/campaign-execution/topic-map.json',
    'report/data/campaign-execution/current-source-chapters.json',
    'report/data/campaign-decisions/measured-decisions.json',
    'report/decisions.csv',
)
HISTORICAL_HASHES = (
    'a9a02dd9cf9519de66231749baa0fc3d333bbd3f7c700cd2d4f28979843278a7',
    '0ae195ee8c3126a68e060350dc5e89a0eeb41c98fadc9dc57279f8b59fa97daf',
    '4cc9dcd20d9674ffdf91498e07b0d77e50be6ca60dcfabcf7687fb25ff3a659a',
    '273c228593a28c4b41039735156c5bc24f262ec02d845ea7af613ceafe419827',
)
DESCRIPTOR = 'report/data/measured-topic-extension/tranche.json'
# Root pins exact reviewed tranche metadata, including any new DATA admissions.
TRANCHE_SHA256 = 'eda933967cd1ea16eba8cb0bec0aa047600c8a93ac08d5111501037649cf5246'
AUTHORITY_SHA256 = 'fc503555233a2ae1e62e24f13ebb82b1c4e59c2c25f713470035962ea20ed3c5'
BASELINES = {'discopt': '8740242d1688072bd9b444cc106a5b2370ccad86',
             'scip': 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'}
BASE_REFS = {'discopt': 'main', 'scip': 'baseline/corrected-20261028'}
LAYERS = ('chapter', 'theory', 'discussion', 'implementation', 'results', 'provenance')


def digest(data):
    return hashlib.sha256(data).hexdigest()


def object_hash(value):
    return digest(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode())


def require(condition, message):
    if not condition:
        raise ValueError(message)


def path_in(root, name):
    p = Path(name)
    require(not p.is_absolute() and p.as_posix() == name and '..' not in p.parts
            and p.parts and p.parts[0] == 'report', 'noncanonical report path: ' + str(name))
    path = (root / p).resolve()
    require(path.is_relative_to((root / 'report').resolve()), 'path escapes report: ' + name)
    return path


def bound_bytes(root, ref):
    require(set(ref) == {'path', 'sha256'} and re.fullmatch('[0-9a-f]{64}', ref['sha256']),
            'invalid bound input')
    data = path_in(root, ref['path']).read_bytes()
    require(digest(data) == ref['sha256'], 'bound input hash: ' + ref['path'])
    return data


def bound(root, ref):
    return json.loads(bound_bytes(root, ref))


def git_bytes(root, path, commit=HISTORICAL_COMMIT):
    return subprocess.check_output(['git', '-C', str(root), 'show', commit + ':' + path])


def ledger_bytes(data):
    reader = csv.DictReader(io.StringIO(data.decode(), newline=''))
    return reader.fieldnames, list(reader)


def counts(topics):
    return {document: {'topics': sum(t['document'] == document for t in topics),
                       'solver_features': sum(len(t['features']) for t in topics if t['document'] == document)}
            for document in ('main', 'heuristics', 'engineering')}


def check_append(current, historical, list_key, count_keys):
    require(object_hash({k: v for k, v in current.items() if k not in (list_key, *count_keys)}) ==
            object_hash({k: v for k, v in historical.items() if k not in (list_key, *count_keys)}),
            'historical registry metadata changed')
    require(object_hash(current[list_key][:len(historical[list_key])]) == object_hash(historical[list_key]),
            'historical registry prefix changed: ' + list_key)


def load_first_admissions(report, revision_count=0, frozen=None, *, first_positions=None):
    """Validate live append-only metadata/receipts; return both historical and live views."""
    root = report.resolve().parent
    raw = [git_bytes(root, p) for p in REGISTRIES]
    require([digest(b) for b in raw] == list(HISTORICAL_HASHES), 'historical Git objects changed')
    old_map, old_source, old_matrix = [json.loads(b) for b in raw[:3]]
    fields, old_ledger = ledger_bytes(raw[3])
    mapping, source, matrix = [json.loads(path_in(root, p).read_bytes()) for p in REGISTRIES[:3]]
    live_ledger_bytes = path_in(root, REGISTRIES[3]).read_bytes()
    if revision_count:
        matrix = matrix[:-revision_count]
    live_fields, ledger = ledger_bytes(live_ledger_bytes)
    if revision_count:
        ledger = ledger[:-revision_count]
    if first_positions is not None:
        require(not revision_count, 'mixed event projection')
        # source_history owns the pinned complete physical ordering. v1 still
        # owns all first-admission semantics after selecting those exact rows.
        matrix = old_matrix + [matrix[m] for m, _ in first_positions]
        ledger = old_ledger + [ledger[l] for _, l in first_positions]
    require(live_fields == fields and live_ledger_bytes.startswith(raw[3]), 'historical ledger byte prefix changed')
    check_append(mapping, old_map, 'topics', ('topic_count', 'solver_feature_count', 'document_counts'))
    check_append(source, old_source, 'features', ('topic_count', 'document_counts'))
    require(object_hash(matrix[:len(old_matrix)]) == object_hash(old_matrix), 'historical performance prefix changed')

    descriptor_bytes = path_in(root, DESCRIPTOR).read_bytes()
    require(digest(descriptor_bytes) == TRANCHE_SHA256, 'unapproved tranche descriptor')
    tranche = json.loads(descriptor_bytes)
    require(set(tranche) == {'schema', 'historical_commit', 'authority', 'admissions', 'pending'}, 'tranche fields')
    require(tranche['schema'] == 1 and tranche['historical_commit'] == HISTORICAL_COMMIT, 'tranche history')
    require(tranche['authority']['sha256'] == AUTHORITY_SHA256, 'tranche authority')
    authority = bound(root, tranche['authority'])
    require(authority['merges_authorized'] is False and authority['default_flip_authorized'] is False
            and authority['qualified_isolated_experiments_authorized'] is True, 'authority scope')

    new_topics = mapping['topics'][len(old_map['topics']):]
    new_sources = source['features'][len(old_source['features']):]
    new_matrix = matrix[len(old_matrix):]
    new_ledger = ledger[len(old_ledger):]
    require([t['order'] for t in mapping['topics']] == list(range(1, len(mapping['topics']) + 1)), 'topic order')
    require(len({t['id'] for t in mapping['topics']}) == len(mapping['topics']), 'duplicate topic ID')
    all_ids = [f['id'] for t in mapping['topics'] for f in t['features']]
    require(len(all_ids) == len(set(all_ids)), 'duplicate feature ID')
    expected_counts = counts(mapping['topics'])
    require(object_hash(mapping['document_counts']) == object_hash(source['document_counts']) == object_hash(expected_counts)
            and mapping['topic_count'] == source['topic_count'] == len(mapping['topics'])
            and mapping['solver_feature_count'] == len(all_ids), 'derived registry counts')
    require(all(t['document'] == 'main' and t['features'] for t in new_topics), 'only measured main topics may be appended')
    features = {f['id']: (t, f) for t in new_topics for f in t['features']}
    ids = set(features)
    for rows, key in ((new_sources, lambda r: r['solver'] + '-' + r['feature']),
                      (new_matrix, lambda r: r['feature']),
                      (new_ledger, lambda r: r['solver'] + '-' + r['name']),
                      (tranche['admissions'], lambda r: r['feature'])):
        require(len(rows) == len(ids) and {key(r) for r in rows} == ids, 'extension membership/duplicate mismatch')
    # v1 owns exactly one first admission per feature. Source successors are
    # separately pinned by source_history, retaining every v1 entry unchanged.
    sources = {r['solver'] + '-' + r['feature']: r for r in new_sources}
    decisions = {r['feature']: r for r in new_matrix}
    events = {r['solver'] + '-' + r['name']: r for r in new_ledger}
    admissions = {r['feature']: r for r in tranche['admissions']}
    accepted_receipts = {}
    historical_paths = {r[k] for r in old_source['features'] for k in LAYERS if k in r}
    owned_paths = {}
    for fid, (topic, feature) in features.items():
        record, src, event = decisions[fid], sources[fid], events[fid]
        receipt_ref = admissions[fid]['acceptance']
        read = (frozen or {}).get(fid)
        receipt = bound(root, receipt_ref)
        accepted_receipts[fid] = receipt
        validate_admission(root, topic, feature, src, record, event, receipt_ref,
                           receipt, historical_paths, owned_paths, read)
    for pending in tranche['pending']:
        require(set(pending) == {'topic_id', 'solvers'} and pending['solvers'], 'pending registry fields')
        for solver, status in pending['solvers'].items():
            require(solver in BASELINES and status in ('theory-only', 'qualified-unmeasured', 'deferred'), 'pending status')
            require(not any(t['id'] == pending['topic_id'] and f['solver'] == solver for t, f in features.values()), 'pending topic counted as measured')
    return {'historical': (old_map, old_source, old_matrix, fields, old_ledger),
            'mapping': mapping, 'source': source, 'matrix': matrix, 'ledger': ledger,
            'new_topics': new_topics, 'pending': tranche['pending'], 'root': root,
            'historical_matrix_sha256': digest(raw[2]), 'accepted_receipts': accepted_receipts}


def validate_admission(root, topic, feature, src, record, event, receipt_ref,
                       receipt, historical_paths, owned_paths, read=None):
    fid = feature['id']
    solver = feature['solver']
    require(solver in BASELINES and fid == solver + '-' + feature['feature']
            and re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', fid), 'solver feature identity')
    qualification = bound(root, receipt['qualification'])
    require(receipt['schema'] == 1 and receipt['status'] == 'ACCEPTED', 'missing accepted DATA decision')
    identity = {k: record[k] for k in ('solver', 'candidate', 'baseline', 'run', 'candidate_options')}
    identity.update(feature=fid, pr=src['pr'])
    require(all(receipt[k] == v for k, v in identity.items()), 'stale accepted decision identity')
    require(all(qualification[k] == v for k, v in identity.items() if k != 'run'), 'stale source qualification')
    require(qualification['status'] == 'QUALIFIED' and qualification['default_enabled'] is False
            and qualification['branch'] == 'feat/' + feature['feature']
            and qualification['base_ref'] == BASE_REFS[solver], 'qualification/default/base roles')
    require(record['solver'] == solver and record['baseline'] == BASELINES[solver]
            and re.fullmatch('[0-9a-f]{40}', record['candidate'])
            and record['candidate'] != record['baseline'] and re.fullmatch('[1-9][0-9]*', str(record['run']))
            and re.fullmatch(r'https://github.com/sergey-gusev94/' + solver + r'-dev/pull/[1-9][0-9]*', src['pr']), 'source/run/PR roles')
    require(bool(record['candidate_options']) and
            all(isinstance(k, str) and isinstance(v, str) for k, v in record['candidate_options'].items())
            and (solver != 'discopt' or all(k.startswith('DISCOPT_') for k in record['candidate_options'])), 'feature-on options')
    require(record['merged'] is False and record['branch_switch_default'] == 'off'
            and receipt['merged'] is False and receipt['default_enabled'] is False, 'no merge/default changes')
    require(record['accepted_recommendation'] in ('on', 'off') and record['numerical_default'] in ('on', 'off')
            and record['judgment_override'] == (record['accepted_recommendation'] != record['numerical_default'])
            and bool(record['judgment_reason'].strip()), 'decision judgment')
    require(receipt['correctness_passed'] is True
            and (record['accepted_recommendation'] != 'on' or receipt['losses_explained'] is True), 'correctness/loss acceptance gate')
    require(record['root_receipt'] == receipt_ref['path'] and record['root_receipt_sha256'] == receipt_ref['sha256'], 'current receipt link')
    for key, value in {'topic_sha256': {k: v for k, v in topic.items() if k != 'features'},
                       'feature_map_sha256': feature, 'source_sha256': src,
                       'record_sha256': {k: v for k, v in record.items() if k not in ('root_receipt', 'root_receipt_sha256')},
                       'ledger_sha256': event}.items():
        require(receipt[key] == object_hash(value), 'accepted content binding: ' + key)
    require(src['solver'] == solver and src['feature'] == feature['feature']
            and src['candidate'] == record['candidate'] and src['topic'] == topic['id']
            and src['document'] == topic['document'] and src['topic_label'] == topic['chapter_label']
            and src['implementation_labels'] == feature['implementation_labels'], 'source registry identity')
    require(record['chapter'] == topic['chapter'] and record['chapter_label'] == topic['chapter_label'], 'decision topic')
    require(event['solver'] == solver and event['name'] == feature['feature']
            and event['kind'] == 'feature' and event['outcome'] == record['accepted_recommendation']
            and event['commit'] == record['candidate'] and event['baseline'] == record['baseline']
            and event['pr'] == src['pr'] and event['runs'].split() == record['runs']
            and str(record['run']) in record['runs'] and event['chapter'] == topic['chapter'].removeprefix('report/'), 'ledger/decision correspondence')
    for key in LAYERS:
        name = topic[key] if key in ('chapter', 'theory', 'discussion') else feature[key]
        require(src[key] == name and name not in historical_paths, 'source layer ownership')
        owner = topic['id'] if key in ('chapter', 'theory', 'discussion') else fid
        require(owned_paths.get(name, (owner, key)) == (owner, key), 'shared extension layer ownership')
        owned_paths[name] = (owner, key)
        require(digest(read(name) if read else path_in(root, name).read_bytes()) == src[key + '_sha256'], 'source layer hash: ' + name)
    for name, sha256 in receipt['source_dependencies'].items():
        require(name not in {src[k] for k in LAYERS}, 'duplicate source dependency binding')
        bound_bytes(root, {'path': name, 'sha256': sha256})
    validate_measurement(root, solver, record, receipt, identity)


def validate_measurement(root, solver, record, receipt, identity):
    """Shared bound DATA contract; callers own source and baseline authority."""
    # The accepted receipt binds exact canonical artifacts and the independently
    # reviewed analysis; it does not infer data correctness from a run number.
    evidence = receipt['evidence']
    require(set(evidence) == {'run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl', 'analysis.json'}, 'complete DATA inputs')
    for name, ref in evidence.items():
        require(Path(ref['path']).name == name, 'DATA input role')
        bound_bytes(root, ref)
    require(Path(record['artifacts']).name == str(record['run'])
            and record['artifacts'] == str(Path(evidence['run.json']['path']).parent)
            and all(str(Path(evidence[n]['path']).parent) == record['artifacts']
                    for n in ('summary.json', 'instances.csv', 'report.md', 'results.jsonl')), 'canonical artifact directory')
    run = bound(root, evidence['run.json'])
    analysis = bound(root, evidence['analysis.json'])
    require(run['solver'] == solver and run['arms']['base']['sha'] == record['baseline']
            and run['arms']['cand']['sha'] == record['candidate'] and run['arms']['base']['opts'] == {}
            and run['arms']['cand']['opts'] == record['candidate_options']
            and run['set'] == 'full' and run['time_limit'] == 60 and run['shift'] == 1, 'measured run identity')
    require(analysis['solver'] == solver and analysis['arms'] == run['arms'] and analysis['time_limit'] == 60
            and record['full'] == analysis['full'] and record['affected'] == analysis['affected']
            and record['full']['instances'] == 1609, 'accepted analysis binding')
    reviews = [bound(root, ref) for ref in receipt['data_reviews']]
    require(len(reviews) == 2 and len({r['reviewer_id'] for r in reviews}) == 2
            and any(r['model'] == 'gpt-6.1-sol' for r in reviews), 'two independent DATA reviews')
    require(all(r['verdict'] == 'PASS' and r['evidence'] == evidence and r['identity'] == identity for r in reviews), 'stale DATA review')


def source_dependencies(root, topic, feature, graph):
    """Return every transitive TeX input not already sealed as a mapped layer."""
    layers = {path_in(root, topic[k] if k in ('chapter', 'theory', 'discussion') else feature[k]) for k in LAYERS}
    visited = set()

    def walk(path):
        if path in visited:
            return
        visited.add(path)
        require(path in graph['texts'], 'component include membership: ' + str(path))
        for name in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}', graph['texts'][path]):
            target = 'report/' + (name if Path(name).suffix else name + '.tex')
            walk(path_in(root, target))

    for path in layers:
        walk(path)
    return visited - layers


def check_graphs(campaign, graphs, *, archive_checkpoints=None):
    # Existing captured fixtures/callers keep their explicit historical context.
    # Only these two source-approved archive contexts are supported, never HEAD
    # or a checkpoint supplied by serialized campaign metadata.
    if archive_checkpoints is None:
        archive_checkpoints = {'heuristics': HISTORICAL_COMMIT, 'engineering': HISTORICAL_COMMIT}
    require(isinstance(archive_checkpoints, dict)
            and set(archive_checkpoints) == {'heuristics', 'engineering'}
            and archive_checkpoints['heuristics'] == HISTORICAL_COMMIT
            and archive_checkpoints['engineering'] in (HISTORICAL_COMMIT, ENGINEERING_ARCHIVE_COMMIT),
            'unapproved archive checkpoints')
    require(set(graphs) == {'main', 'heuristics', 'engineering'}, 'complete document graphs')
    root = campaign['root']
    mapping = campaign['mapping']
    for document, graph in graphs.items():
        chapters = [p for p in graph['visited'] if p.parent == root / 'report/topics']
        require(chapters == [path_in(root, t['chapter']) for t in mapping['topics'] if t['document'] == document], 'complete chapter membership/order')
        if document != 'main':
            # Exact roots/parents fix the reachable input set; no membership skip.
            paths = {*graph['visited'], root / 'report' / (document + '.tex'),
                     root / 'report' / (document + '.pdf')}
            for path in sorted(paths):
                name = path.relative_to(root).as_posix()
                require(path.read_bytes() == git_bytes(root, name, archive_checkpoints[document]),
                        'immutable archive: ' + name)
    for topic in campaign['new_topics']:
        check_topic_graph(root, topic, campaign['accepted_receipts'],
                          campaign.get('first_graphs', {}).get(topic['id'], graphs))
    for topic, receipt, snapshot_graphs in campaign.get('revision_graphs', []):
        check_topic_graph(root, topic, {topic['features'][0]['id']: receipt}, snapshot_graphs or graphs)
    latest = campaign.get('current_decisions') or {r['feature']: r for r in campaign['matrix']}
    results = {}
    for document, expected in counts(mapping['topics']).items():
        own = [latest[f['id']] for t in mapping['topics'] if t['document'] == document for f in t['features']]
        advice = Counter(r['accepted_recommendation'] for r in own)
        results[document] = {**expected, 'current_recommendations': len(own), 'on': advice['on'], 'off': advice['off']}
    return {'historical_commit': HISTORICAL_COMMIT, 'documents': results,
            'master_topics': len(mapping['topics']), 'master_solver_features': mapping['solver_feature_count'],
            'master_performance_records': len(campaign['matrix']), 'ledger_rows': len(campaign['ledger']),
            'successor_events': campaign.get('successor_events', 0),
            'extension_measurements': campaign.get('extension_measurements', 0),
            'pending': campaign['pending'], 'new_measured_implementations': sum(len(t['features']) for t in campaign['new_topics'])}


def check_topic_graph(root, topic, receipts, graphs):
    main = graphs['main']
    wrapper = path_in(root, topic['chapter'])
    require(topic['chapter_label'] in re.findall(r'\\label\s*\{([^}]+)\}', main['texts'][wrapper]), 'missing wrapper topic label')
    for feature in topic['features']:
        receipt = receipts[feature['id']]
        dependencies = source_dependencies(root, topic, feature, main)
        require(receipt['source_dependencies'] == {p.relative_to(root).as_posix(): digest(main['read'](p.relative_to(root).as_posix()) if main.get('read') else p.read_bytes()) for p in dependencies}, 'transitive source dependency binding')
        require(all(main['counts'][p] == 1 and all(graphs[d]['counts'][p] == 0 for d in ('heuristics', 'engineering')) for p in dependencies), 'source dependency membership')
        require(feature['implementation_labels'] and set(feature['implementation_labels']) <=
                set(re.findall(r'\\label\s*\{([^}]+)\}', main['texts'][wrapper])), 'missing implementation label')
        for key in LAYERS:
            name = topic[key] if key in ('chapter', 'theory', 'discussion') else feature[key]
            path = path_in(root, name)
            require(main['counts'][path] == 1 and all(graphs[d]['counts'][path] == 0 for d in ('heuristics', 'engineering')), 'component include membership: ' + name)
            owner = root / 'report/chapters/measurement-provenance.tex' if key == 'provenance' else wrapper
            if key != 'chapter':
                names = re.findall(r'\\(?:input|include)\s*\{([^}]+)\}', main['texts'][owner])
                direct = {(root / 'report' / (n if Path(n).suffix else n + '.tex')).resolve() for n in names}
                require(path in direct, 'component missing from owning wrapper/provenance appendix: ' + name)


def load_campaign(report):
    from source_history import load_history
    return load_history(report)
