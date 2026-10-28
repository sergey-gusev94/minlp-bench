#!/usr/bin/env python3
"""Check the main report and heuristic archive against the authorized scope split.

The master topic/source registries and performance matrix retain all historical
features. Document membership selects the active report. Only the exact authorized
appended scope event is excluded from performance-history reconciliation; all
other feature outcomes remain decision events, including not-merged/withdrawn.
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


AUTHORIZATION_SHA256 = '680957cf30190640248804956a8caed02cc1e8d8cccaa7094613de4b2921003e'
BEFORE_MAP_SHA256 = '1b257760ee866bf2c74a0307c443388c1a21972b8107ffa486ff6b6a0cd36a15'
BEFORE_COMMIT = '91e1327976801ff37c1e7ede469759226ed0e2a4'
ARCHIVED_ID = 'discopt-functional-repair'
DOCUMENT_COUNTS = {
    'main': {'topics': 23, 'solver_features': 42},
    'heuristics': {'topics': 1, 'solver_features': 1},
}
LAYERS = ('chapter', 'implementation', 'theory', 'results', 'discussion', 'provenance')


def load(path):
    return json.loads(path.read_text())


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_ledger(path):
    with path.open(newline='') as handle:
        reader = csv.DictReader(handle)
        rows = list(reader)
        return reader.fieldnames, rows


def uncomment(text):
    return '\n'.join(re.split(r'(?<!\\)%', line, maxsplit=1)[0]
                     for line in text.splitlines())


def include_graph(report, entry):
    visited = []
    texts = {}
    labels = Counter()
    refs = set()

    def walk(path, stack=()):
        path = path.resolve()
        assert path not in stack, ('include cycle', entry, path)
        assert path.is_file(), ('missing input', entry, path)
        text = uncomment(path.read_text())
        visited.append(path)
        texts[path] = text
        # Count each expansion, not just each distinct file. Repeated inputs
        # must not hide duplicate labels behind a path-keyed text cache.
        labels.update(re.findall(r'\\label\s*\{([^}]+)\}', text))
        refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}', text))
        refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]', text))
        for name in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}', text):
            target = report / name
            if not target.suffix:
                target = target.with_suffix('.tex')
            walk(target, (*stack, path))

    walk(report / entry)
    duplicates = {label: count for label, count in labels.items() if count != 1}
    assert not duplicates, ('duplicate labels', entry, duplicates)
    assert refs <= labels.keys(), ('undefined labels', entry, sorted(refs-labels.keys()))
    for path, text in texts.items():
        if path.parent == report / 'features':
            assert not re.search(r'\\chapter\*?(?:\[[^]]*\])?\s*\{', text), path
    return {'visited': visited, 'counts': Counter(visited), 'labels': labels,
            'references': refs, 'texts': texts}


def latest_feature_decisions(rows, excluded_scope_event=None):
    latest = {}
    for row in rows:
        # Exclude this exact validated scope event only. Do not discard other
        # legitimate not-merged/withdrawn performance decisions by outcome.
        if row['kind'] == 'feature' and row is not excluded_scope_event:
            latest[row['solver']+'-'+row['name']] = row
    return latest


def check(report, scope_before=None, scope_decision=None, scope_map=None):
    if not __debug__:
        raise RuntimeError('Run this checker without Python optimization; its assertions are required.')
    root = report.parent
    data = report / 'data'
    scope_data = data / 'heuristic-scope'
    scope_before = (scope_before or scope_data / 'before-91e13279/report').resolve()
    scope_decision = (scope_decision or scope_data / 'root-scope-decision.json').resolve()
    scope_map = (scope_map or scope_before.parent / 'before-scope-map.json').resolve()
    assert sha256(scope_decision) == AUTHORIZATION_SHA256, 'scope authorization hash'
    assert sha256(scope_map) == BEFORE_MAP_SHA256, 'independent before-scope map hash'
    authority = load(scope_decision)
    before = load(scope_map)
    assert before['commit'] == BEFORE_COMMIT
    assert before['root_authorization']['sha256'] == AUTHORIZATION_SHA256
    assert authority['active_topic_count'] == 23 and authority['active_feature_count'] == 42
    assert len(authority['excluded']) == 1
    excluded = authority['excluded'][0]
    assert excluded['solver']+'-'+excluded['feature'] == ARCHIVED_ID
    assert excluded['scope_disposition'] == 'not-merged'
    assert excluded['prior_performance_recommendation'] == 'off'

    mapping = load(data / 'campaign-execution/topic-map.json')
    source = load(data / 'campaign-execution/current-source-chapters.json')
    matrix_path = data / 'campaign-decisions/measured-decisions.json'
    matrix = load(matrix_path)
    ledger_fields, ledger = read_ledger(report / 'decisions.csv')
    topics = mapping['topics']
    assert len(topics) == mapping['topic_count'] == 24
    assert mapping['solver_feature_count'] == 43
    assert mapping['document_counts'] == DOCUMENT_COUNTS
    assert source['document_counts'] == DOCUMENT_COUNTS
    assert [t['order'] for t in topics] == list(range(1, 25)), 'canonical topic order'
    assert len({t['id'] for t in topics}) == 24, 'duplicate topic id'
    features = {}
    for topic in topics:
        assert topic['document'] in DOCUMENT_COUNTS, ('document field', topic['id'])
        assert (topic['document'] == 'heuristics') == (topic['id'] == 'functional-repair')
        for feature in topic['features']:
            fid = feature['id']
            assert fid == feature['solver']+'-'+feature['feature']
            assert fid not in features, ('duplicate feature id', fid)
            if 'document' in feature:
                assert feature['document'] == topic['document'], fid
            features[fid] = (topic, feature)
    assert len(features) == 43
    for document, expected in DOCUMENT_COUNTS.items():
        own_topics = [t for t in topics if t['document'] == document]
        own_features = [fid for fid, (t, _) in features.items() if t['document'] == document]
        assert len(own_topics) == expected['topics'], (document, 'topic count')
        assert len(own_features) == expected['solver_features'], (document, 'feature count')
    assert {fid for fid, (t, _) in features.items() if t['document'] == 'heuristics'} == {ARCHIVED_ID}
    retained_ids = set(features)-{ARCHIVED_ID}
    assert set(before['retained_active_ids']) == retained_ids
    assert {r['solver']+'-'+r['feature'] for r in authority['retained']} == retained_ids

    graphs = {document: include_graph(report, document+'.tex')
              for document in DOCUMENT_COUNTS}
    label_union = set().union(*(g['labels'] for g in graphs.values()))
    # These are all labels from the frozen pre-scope include graph, including
    # provenance and table labels, rather than only the mapped chapter labels.
    assert set(before['main_labels']) <= label_union, (
        'lost legacy labels', sorted(set(before['main_labels'])-label_union))
    for document, graph in graphs.items():
        chapters = [p for p in graph['visited'] if p.parent == report / 'topics']
        expected = [(root/t['chapter']).resolve() for t in topics
                    if t['document'] == document]
        assert chapters == expected, ('topic include order', document)
        for fid, (topic, feature) in features.items():
            owns = topic['document'] == document
            paths = [topic['chapter'], topic['theory'], topic['discussion'],
                     feature['implementation'], feature['results']]
            if feature['provenance'] is not None:
                paths.append(feature['provenance'])
            for name in paths:
                assert graph['counts'][(root/name).resolve()] == int(owns), (document, fid, name)
            if owns:
                assert topic['chapter_label'] in graph['labels'], (document, fid, 'topic label')
                for label in feature['implementation_labels']:
                    assert label in graph['labels'], (document, fid, label)
    for name in before['functional_main_inputs']:
        path = (root/name).resolve()
        assert graphs['main']['counts'][path] == 0, ('functional input in main', name)
        assert graphs['heuristics']['counts'][path] == 1, ('archive input coverage', name)

    assert len(source['features']) == 43
    before_features = {f['id']: f for f in before['features']}
    assert before_features.keys() == features.keys()
    identities = set()
    for record in source['features']:
        fid = record['solver']+'-'+record['feature']
        assert fid not in identities, ('duplicate source identity', fid)
        identities.add(fid)
        topic, feature = features[fid]
        assert record['document'] == topic['document'], ('source document', fid)
        assert record['chapter'] == topic['chapter'] and record['topic'] == topic['id'], fid
        assert record['topic_label'] == topic['chapter_label'], fid
        assert record['implementation_labels'] == feature['implementation_labels'], fid
        for key in ('candidate', 'pr'):
            assert record[key] == before_features[fid][key], ('source identity mutation', fid, key)
        for key in LAYERS:
            expected = topic[key] if key in ('chapter', 'theory', 'discussion') else feature[key]
            if expected is None:
                assert key not in record and key+'_sha256' not in record, (fid, 'absent layer', key)
                continue
            assert record[key] == expected, ('source path mismatch', fid, key)
            assert sha256(root/record[key]) == record[key+'_sha256'], ('source hash', fid, key)
    assert identities == features.keys()
    retained_hashes = before['all42_retained_theory_implementation_sha256']
    expected_retained_paths = {
        before_features[fid]['layer_bindings'][layer]['path']
        for fid in retained_ids for layer in ('theory', 'implementation')}
    assert set(retained_hashes) == expected_retained_paths
    assert len(retained_hashes) == 65
    for name, digest in retained_hashes.items():
        assert sha256(root/name) == digest, ('retained source-body mutation', name)
    archived_record = before['functional_source_bindings']
    for key in LAYERS:
        assert sha256(root/archived_record[key]) == archived_record[key+'_sha256'], (
            'archive source mutation', key)

    # Bind the retained before-scope metadata to the independent Git91 map.
    required_before = {
        'report/decisions.csv': scope_before / 'decisions.csv',
        'report/data/campaign-decisions/measured-decisions.json':
            scope_before / 'data/campaign-decisions/measured-decisions.json',
        'report/data/campaign-execution/topic-map.json':
            scope_before / 'data/campaign-execution/topic-map.json',
        'report/data/campaign-execution/current-source-chapters.json':
            scope_before / 'data/campaign-execution/current-source-chapters.json',
    }
    for name, path in required_before.items():
        assert sha256(path) == before['metadata_sha256'][name], ('before metadata binding', name)
    before_topics = load(required_before['report/data/campaign-execution/topic-map.json'])['topics']
    current_topic_payloads = []
    for topic in topics:
        payload = {key: value for key, value in topic.items() if key != 'document'}
        payload['features'] = [
            {key: value for key, value in feature.items() if key != 'document'}
            for feature in topic['features']]
        current_topic_payloads.append(payload)
    assert current_topic_payloads == before_topics, 'non-placement topic-map mutation'
    before_fields, before_ledger = read_ledger(required_before['report/decisions.csv'])
    assert ledger_fields == before_fields
    assert len(before_ledger) == 26 and before_ledger == before['ledger_rows']
    assert len(ledger) >= 27 and ledger[:26] == before_ledger, 'scope ledger prefix mutation'
    before_matrix_path = required_before['report/data/campaign-decisions/measured-decisions.json']
    before_matrix = load(before_matrix_path)
    assert matrix[:len(before_matrix)] == before_matrix, 'historical performance master mutation'
    if len(matrix) == len(before_matrix):
        assert sha256(matrix_path) == sha256(before_matrix_path), 'scope-only matrix serialization mutation'

    # Retain the older pre-topic path-only conservation check as well. It has a
    # shorter history and must not stand in for the exact 26-row check above.
    pre_topic = data / 'topic-restructure/pre-migration'
    old_fields, old_ledger = read_ledger(pre_topic / 'decisions.csv')
    old_matrix = load(pre_topic / 'measured-decisions.json')
    assert old_fields == ledger_fields and len(ledger) >= len(old_ledger)
    for old, new in zip(old_ledger, ledger):
        assert {k: v for k, v in old.items() if k != 'chapter'} == {
            k: v for k, v in new.items() if k != 'chapter'}, ('pre-topic ledger mutation', old)
        expected = (features[old['solver']+'-'+old['name']][0]['chapter'].removeprefix('report/')
                    if old['kind'] == 'feature' else old['chapter'])
        assert new['chapter'] == expected, ('pre-topic pointer migration', old)
    assert len(matrix) >= len(old_matrix)
    for old, new in zip(old_matrix, matrix):
        assert {k: v for k, v in old.items() if k != 'chapter'} == {
            k: v for k, v in new.items() if k != 'chapter'}, ('pre-topic matrix mutation', old['feature'])

    feature_events = [row for row in ledger if row['kind'] == 'feature']
    event = ledger[26]
    performance_events = [row for row in feature_events if row is not event]
    scope_events = [event]
    assert len(performance_events) == len(feature_events)-1
    assert len(ledger)-len(feature_events) == 4
    assert event['kind'] == 'feature' and event['outcome'] == 'not-merged'
    assert event['solver']+'-'+event['name'] == ARCHIVED_ID
    assert event['pr'] == excluded['pr'] and event['commit'] == excluded['source']
    old_performance = latest_feature_decisions(before_ledger)[ARCHIVED_ID]
    assert old_performance['outcome'] == 'off'
    assert event['baseline'] == old_performance['baseline']
    assert event['runs'] == old_performance['runs'], 'scope event must not invent a measurement'
    assert event['chapter'] == 'heuristics.tex', 'scope event archive pointer'
    assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', event['date'])
    note = event['note'].lower()
    assert excluded['closure_reason'].lower() in note, 'scope event must state the root reason'
    assert AUTHORIZATION_SHA256[:8] in note, 'scope event authorization reference'
    assert 'closure pending' in note, 'do not imply remote closure before its verification'

    latest = latest_feature_decisions(ledger, excluded_scope_event=event)
    assert len(matrix) == len(latest)
    assert len({record['feature'] for record in matrix}) == len(matrix)
    for record in matrix:
        fid = record['feature']
        row = latest[fid]
        assert row['outcome'] == record['accepted_recommendation'], (fid, 'performance outcome')
        assert row['commit'] == record['candidate'] and row['baseline'] == record['baseline'], fid
        assert record['run'] in row['runs'].split(), (fid, 'measurement run')
        assert row['chapter'] == features[fid][0]['chapter'].removeprefix('report/'), fid
        assert record['chapter'] == features[fid][0]['chapter'], fid
        document = features[fid][0]['document']
        assert record['chapter_label'] in graphs[document]['labels'], (fid, 'result label')
        if record.get('root_receipt'):
            path = root/record['root_receipt']
            assert path.is_file(), (fid, 'missing root receipt')
            if record.get('root_receipt_sha256'):
                assert sha256(path) == record['root_receipt_sha256'], (fid, 'root receipt hash')
    assert latest[ARCHIVED_ID]['outcome'] == 'off'
    assert [x['outcome'] for x in performance_events
            if x['solver'] == 'scip' and x['name'] == 'boolean-lowreach'] == ['off', 'on']

    document_results = {}
    for document, expected in DOCUMENT_COUNTS.items():
        own = [record for record in matrix
               if features[record['feature']][0]['document'] == document]
        outcomes = Counter(record['accepted_recommendation'] for record in own)
        if document == 'heuristics':
            assert dict(outcomes) == {'off': 1}, ('archived performance history', document)
        document_results[document] = {
            **expected, 'current_recommendations': len(own),
            'on': outcomes['on'], 'off': outcomes['off'],
            'reachable_tex_files': len(graphs[document]['visited']),
            'unique_labels': len(graphs[document]['labels']),
        }
    return {
        'master_topics': len(topics), 'master_solver_features': len(features),
        'master_performance_records': len(matrix),
        'documents': document_results,
        'performance_decision_events': len(performance_events), 'scope_events': len(scope_events),
        'feature_decision_events': len(feature_events), 'baseline_events': len(ledger)-len(feature_events),
        'legacy_labels_preserved': len(before['main_labels']),
        'label_union': len(label_union), 'retained_source_bodies_unchanged': 65,
        'archived_source_layers_unchanged': len(LAYERS),
        'historical_performance_prefix_unchanged': True,
        'master_performance_matrix_unchanged': matrix == before_matrix,
        'scope_ledger_prefix_rows_unchanged': 26,
        'historical_field_conservation': True,
        'pre_topic_pointer_only_check': True,
        'scope_authorization_sha256': AUTHORIZATION_SHA256,
        'before_scope_map_sha256': BEFORE_MAP_SHA256,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--out', type=Path)
    parser.add_argument('--scope-before', type=Path,
                        help='immutable pre-scope report directory (default: report/data/heuristic-scope/before-91e13279/report)')
    parser.add_argument('--scope-decision', type=Path,
                        help='authorized root-scope-decision.json (default: report/data/heuristic-scope/root-scope-decision.json)')
    parser.add_argument('--scope-map', type=Path,
                        help='independent before-scope-map.json (default: sibling of the pre-scope report directory)')
    args = parser.parse_args()
    result = check(args.report.resolve(), args.scope_before, args.scope_decision, args.scope_map)
    text = json.dumps(result, indent=2)+'\n'
    if args.out:
        args.out.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
