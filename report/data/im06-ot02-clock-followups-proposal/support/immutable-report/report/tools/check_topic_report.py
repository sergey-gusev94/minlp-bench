#!/usr/bin/env python3
"""Check the archive splits and the accepted Discopt aliases addition.

The master topic/source registries and performance matrix retain all historical
features. Document membership selects the active report. Only the exact authorized
appended scope events are excluded from performance-history reconciliation; all
other feature outcomes remain decision events, including not-merged/withdrawn.
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

from measured_extension import load_campaign, check_graphs


AUTHORIZATION_SHA256 = '680957cf30190640248804956a8caed02cc1e8d8cccaa7094613de4b2921003e'
BEFORE_MAP_SHA256 = '1b257760ee866bf2c74a0307c443388c1a21972b8107ffa486ff6b6a0cd36a15'
BEFORE_COMMIT = '91e1327976801ff37c1e7ede469759226ed0e2a4'
ARCHIVED_ID = 'discopt-functional-repair'
# This single addition becomes active only with the exact accepted scope file.
ADDITION_SCOPE_SHA256 = '06381c4ba21294a74d84b4b5211c38f0dfc985ca4553f580c57f279357e9c013'
ADDITION_PARENT_COMMIT = '925ad18dfe19cc528ce61ec60d33b0a96f30a3fb'
ADDITION_ID = 'discopt-binary-aliases'
QUALIFIED_ALIAS_SHA256 = '321c8975fcb96c2cf45a7b84eb9d0b4d86a3489f5fc901b8e4bfd273e370e9f0'
ALIAS_CANDIDATE = '707e35972e940c53ed439eb907aa02fabc95d846'
DISCOPT_BASELINE = '8740242d1688072bd9b444cc106a5b2370ccad86'
ALIAS_RUN = '40966498449'
ALIAS_PR = 'https://github.com/sergey-gusev94/discopt-dev/pull/24'
DOCUMENT_COUNTS = {
    'main': {'topics': 20, 'solver_features': 40},
    'heuristics': {'topics': 1, 'solver_features': 1},
    'engineering': {'topics': 3, 'solver_features': 3},
}
ENGINEERING_SCOPE_SHA256 = '4f4bc7f17a8ed200bdf78a76d1bffdd242fa93c8b3079c1606cf5922c5b59c8d'
ENGINEERING_PARENT = 'd2f9ba3cac0f59c08ef0dc62d7100e61137a143d'
ENGINEERING_IDS = {'discopt-highs-node-lp-v2', 'discopt-lp-unused-prework',
                   'discopt-separable-refusal'}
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


def include_graph(report, entry, read=None):
    visited = []
    texts = {}
    labels = Counter()
    refs = set()

    def walk(path, stack=()):
        path = path.resolve()
        assert path not in stack, ('include cycle', entry, path)
        if read is None:
            assert path.is_file(), ('missing input', entry, path)
        text = uncomment(read(path.relative_to(report.parent).as_posix()).decode() if read else path.read_text())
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
            'references': refs, 'texts': texts, 'read': read}


def latest_feature_decisions(rows, excluded_scope_events=()):
    latest = {}
    for row in rows:
        # Exclude this exact validated scope event only. Do not discard other
        # legitimate not-merged/withdrawn performance decisions by outcome.
        if row['kind'] == 'feature' and not any(row is event for event in excluded_scope_events):
            latest[row['solver']+'-'+row['name']] = row
    return latest


def load_bound(root, descriptor):
    path = root / descriptor['path']
    assert re.fullmatch(r'[0-9a-f]{64}', descriptor['sha256']), 'unsealed scope input'
    assert sha256(path) == descriptor['sha256'], ('scope input hash', path)
    return load(path)


def check(report, scope_before=None, scope_decision=None, scope_map=None):
    if not __debug__:
        raise RuntimeError('Run this checker without Python optimization; its assertions are required.')
    campaign = load_campaign(report)
    root = report.parent
    data = report / 'data'
    scope_data = data / 'heuristic-scope'
    scope_before = (scope_before or scope_data / 'before-91e13279/report').resolve()
    scope_decision = (scope_decision or scope_data / 'root-scope-decision.json').resolve()
    scope_map = (scope_map or scope_before.parent / 'before-scope-map.json').resolve()
    # The original 42-ID membership/archive authority is never enlarged or rewritten.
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
    original_ids = set(before['retained_active_ids'])
    assert len(original_ids) == 42
    assert {r['solver']+'-'+r['feature'] for r in authority['retained']} == original_ids
    for name, relative in {
        'report/decisions.csv': 'decisions.csv',
        'report/data/campaign-decisions/measured-decisions.json': 'data/campaign-decisions/measured-decisions.json',
        'report/data/campaign-execution/topic-map.json': 'data/campaign-execution/topic-map.json',
        'report/data/campaign-execution/current-source-chapters.json': 'data/campaign-execution/current-source-chapters.json',
    }.items():
        assert sha256(scope_before / relative) == before['metadata_sha256'][name], ('original before metadata', name)

    # One concrete addition only. The final hash is pinned after acceptance/root review.
    addition_path = data / 'campaign-execution/discopt-aliases-scope-addition/accepted-scope-evidence.json'
    assert sha256(addition_path) == ADDITION_SCOPE_SHA256, 'accepted Discopt aliases scope evidence'
    addition = load(addition_path)
    assert addition['status'] == 'ACCEPTED'
    assert addition['parent_commit'] == ADDITION_PARENT_COMMIT
    assert addition['original_scope_authorization_sha256'] == AUTHORIZATION_SHA256
    assert addition['original_before_scope_map_sha256'] == BEFORE_MAP_SHA256
    assert addition['feature_id'] == ADDITION_ID and addition['topic_id'] == 'binary-aliases'
    parent_map = load_bound(root, addition['parent']['topic_map'])
    parent_source = load_bound(root, addition['parent']['source_map'])
    parent_matrix = load_bound(root, addition['parent']['matrix'])
    parent_ledger_path = root / addition['parent']['ledger']['path']
    assert sha256(parent_ledger_path) == addition['parent']['ledger']['sha256']
    parent_fields, parent_ledger = read_ledger(parent_ledger_path)
    assert len(parent_matrix) == 60 and len(parent_ledger) == 68
    parent_ids = {f['id'] for t in parent_map['topics'] for f in t['features']}
    assert parent_ids == original_ids | {ARCHIVED_ID}
    assert len(parent_source['features']) == 43
    accepted = load_bound(root, addition['accepted_packet'])
    canonical = load_bound(root, addition['canonical_judgment'])
    qualified = load_bound(root, addition['qualified_handoff'])
    assert addition['qualified_handoff']['sha256'] == QUALIFIED_ALIAS_SHA256
    assert qualified['candidate'] == ALIAS_CANDIDATE and qualified['baseline'] == DISCOPT_BASELINE
    assert qualified['pull_request'] == ALIAS_PR and qualified['default_enabled'] is False
    assert accepted['solver'] == 'discopt' and accepted['feature'] == 'binary-aliases'
    assert accepted['candidate'] == ALIAS_CANDIDATE and accepted['baseline'] == DISCOPT_BASELINE
    assert str(accepted['run']) == ALIAS_RUN and accepted['pr'] == ALIAS_PR
    assert accepted['accepted_recommendation'] in ('on', 'off')
    assert accepted['packet']['author_current_v2']['sha256'] == addition['canonical_judgment']['sha256']
    root_acceptance = load_bound(root, addition['root_explicit_acceptance'])
    assert root_acceptance['author_decision']['sha256'] == addition['canonical_judgment']['sha256']
    assert root_acceptance['accepted_recommendation'] == accepted['accepted_recommendation']
    assert root_acceptance['numerical_default'] == accepted['numerical_default']
    assert root_acceptance['override'] == accepted['explicit_default_override']
    assert canonical['candidate'] == ALIAS_CANDIDATE and canonical['baseline'] == DISCOPT_BASELINE
    assert str(canonical['run']) == ALIAS_RUN
    assert canonical['proposed_recommendation'] == accepted['accepted_recommendation']

    # All exact legacy checks below still run on the validated sealed prefix.
    mapping, source, matrix, ledger_fields, ledger = campaign['historical']
    assert len(matrix) == 61 and matrix[:60] == parent_matrix, 'unchanged first 60 master records'
    assert ledger_fields == parent_fields and len(ledger) == 72 and ledger[:68] == parent_ledger, 'unchanged first 68 ledger rows'
    engineering_path = data / 'engineering-scope/scope-decision.json'
    assert sha256(engineering_path) == ENGINEERING_SCOPE_SHA256, 'engineering scope authorization'
    engineering = load(engineering_path)
    assert engineering['parent_commit'] == ENGINEERING_PARENT
    assert {entry['id'] for entry in engineering['excluded']} == ENGINEERING_IDS
    assert engineering['document_counts'] == DOCUMENT_COUNTS
    before_engineering = engineering['before']
    before_engineering_map = load_bound(root, before_engineering['report/data/campaign-execution/topic-map.json'])
    before_engineering_source = load_bound(root, before_engineering['report/data/campaign-execution/current-source-chapters.json'])
    # This old authority names the live matrix path; its sealed bytes now
    # come from the pinned historical Git object, not the appended live file.
    assert before_engineering['report/data/campaign-decisions/measured-decisions.json']['path'] == 'report/data/campaign-decisions/measured-decisions.json'
    assert campaign['historical_matrix_sha256'] == before_engineering['report/data/campaign-decisions/measured-decisions.json']['sha256']
    before_engineering_ledger = root / before_engineering['report/decisions.csv']['path']
    assert sha256(before_engineering_ledger) == before_engineering['report/decisions.csv']['sha256']
    _, original_ledger = read_ledger(before_engineering_ledger)
    assert len(original_ledger) == 69 and ledger[:69] == original_ledger
    assert (report / 'decisions.csv').read_bytes().startswith(before_engineering_ledger.read_bytes()), 'ledger byte prefix'
    assert len(ledger[69:]) == len(ENGINEERING_IDS)
    for row, entry in zip(ledger[69:], engineering['excluded']):
        assert row['solver']+'-'+row['name'] == entry['id']
        assert row['kind'] == 'feature' and row['outcome'] == entry['scope_disposition'] == 'not-merged'
        assert row['commit'] == entry['source'] and row['baseline'] == entry['baseline']
        assert row['pr'] == entry['pr'] and row['runs'] == entry['performance_run']
        assert ENGINEERING_SCOPE_SHA256[:8] in row['note']
    assert mapping['scope_authorization'] == parent_map['scope_authorization'], 'original scope authority mutation'
    expected_map = json.loads(json.dumps(parent_map))
    expected_map['solver_feature_count'] = 44
    expected_map['document_counts']['main']['solver_features'] = 43
    alias_topic = next(t for t in expected_map['topics'] if t['id'] == 'binary-aliases')
    feature = addition['feature_map_entry']
    assert feature['id'] == ADDITION_ID and feature['solver'] == 'discopt' and feature['feature'] == 'binary-aliases'
    alias_topic['features'].insert(0, feature)
    assert before_engineering_map == expected_map, 'pre-engineering accepted map'
    expected_map['scope'] = ('Master map across the main mathematical report and the separate heuristic '
                             'and solver engineering archives. Document membership is explicit; '
                             'historical feature identities and component paths remain intact.')
    for topic in expected_map['topics']:
        if any(f['id'] in ENGINEERING_IDS for f in topic['features']):
            topic['document'] = 'engineering'
    expected_map['document_counts'] = DOCUMENT_COUNTS
    expected_map['engineering_scope_authorization'] = 'report/data/engineering-scope/scope-decision.json'
    assert mapping == expected_map, 'only authorized document membership/counts may change'
    assert mapping['topic_count'] == 24 and mapping['document_counts'] == DOCUMENT_COUNTS
    assert source['document_counts'] == DOCUMENT_COUNTS
    topics = mapping['topics']
    assert [t['order'] for t in topics] == list(range(1, 25))
    features = {f['id']: (t, f) for t in topics for f in t['features']}
    assert len(features) == 44
    assert set(features) == original_ids | {ARCHIVED_ID, ADDITION_ID}
    assert {fid for fid, (t, _) in features.items() if t['document'] == 'heuristics'} == {ARCHIVED_ID}
    assert {fid for fid, (t, _) in features.items() if t['document'] == 'engineering'} == ENGINEERING_IDS
    for document, expected in DOCUMENT_COUNTS.items():
        assert sum(t['document'] == document for t in topics) == expected['topics']
        assert sum(t['document'] == document for t, _ in features.values()) == expected['solver_features']

    graphs = {document: include_graph(report, document+'.tex') for document in DOCUMENT_COUNTS}
    current = check_graphs(campaign, graphs)
    label_union = set().union(*(g['labels'] for g in graphs.values()))
    assert set(before['main_labels']) <= label_union, 'lost original labels'
    for document, graph in graphs.items():
        historical_chapters = {(root/t['chapter']).resolve() for t in topics}
        chapters = [p for p in graph['visited'] if p in historical_chapters]
        assert chapters == [(root/t['chapter']).resolve() for t in topics if t['document'] == document]
        for fid, (topic, f) in features.items():
            owns = topic['document'] == document
            paths = [topic['chapter'], topic['theory'], topic['discussion'], f['implementation'], f['results']]
            if f['provenance'] is not None:
                paths.append(f['provenance'])
            for name in paths:
                assert graph['counts'][(root/name).resolve()] == int(owns), (document, fid, name)
            if owns:
                assert topic['chapter_label'] in graph['labels']
                assert set(f['implementation_labels']) <= graph['labels'].keys()
    for name in before['functional_main_inputs']:
        assert graphs['main']['counts'][(root/name).resolve()] == 0
        assert graphs['heuristics']['counts'][(root/name).resolve()] == 1

    original_source = {r['solver']+'-'+r['feature']: r for r in parent_source['features']}
    records = {r['solver']+'-'+r['feature']: r for r in source['features']}
    expected_source = json.loads(json.dumps(before_engineering_source))
    for record in expected_source['features']:
        if record['solver']+'-'+record['feature'] in ENGINEERING_IDS:
            record['document'] = 'engineering'
    expected_source['document_counts'] = DOCUMENT_COUNTS
    expected_source['engineering_scope_authorization'] = {
        'path': 'report/data/engineering-scope/scope-decision.json',
        'sha256': ENGINEERING_SCOPE_SHA256,
    }
    assert source == expected_source, 'source metadata changed beyond document membership'
    assert len(source['features']) == len(records) == 44 and records.keys() == features.keys()
    for fid, old in original_source.items():
        # Only the existing alias topic wrapper/discussion/provenance hashes may change.
        allowed = {'chapter_sha256', 'discussion_sha256', 'provenance_sha256'} if fid == 'scip-binary-aliases' else set()
        if fid in ENGINEERING_IDS:
            allowed.add('document')
        assert {k:v for k,v in old.items() if k not in allowed} == {k:v for k,v in records[fid].items() if k not in allowed}, ('old source identity/value mutation', fid)
    new_source = records[ADDITION_ID]
    assert new_source['candidate'] == ALIAS_CANDIDATE and new_source['pr'] == ALIAS_PR
    assert new_source['current_performance_candidate'] == ALIAS_CANDIDATE
    assert str(new_source['current_performance_run']) == ALIAS_RUN
    assert new_source['current_performance_judgment_sha256'] == addition['canonical_judgment']['sha256']
    assert source['no_merges'] is True and source['no_default_changes'] is True
    for fid, record in records.items():
        topic, f = features[fid]
        assert record['document'] == topic['document'] and record['topic'] == topic['id']
        assert record['topic_label'] == topic['chapter_label']
        assert record['implementation_labels'] == f['implementation_labels']
        for key in LAYERS:
            expected = topic[key] if key in ('chapter', 'theory', 'discussion') else f[key]
            if expected is None:
                assert key not in record and key+'_sha256' not in record
            else:
                assert record[key] == expected and sha256(root/expected) == record[key+'_sha256'], (fid, key)
    frozen_science = {}
    for fid in original_ids:
        for key in ('theory', 'implementation'):
            old = original_source[fid]
            frozen_science[old[key]] = old[key+'_sha256']
    assert len(frozen_science) == 65
    for name, digest in frozen_science.items():
        assert sha256(root/name) == digest, ('925 frozen mathematical/implementation contract', name)
    for key in LAYERS:
        old = original_source[ARCHIVED_ID]
        assert sha256(root/old[key]) == old[key+'_sha256'], ('archive source mutation', key)

    scope_event = ledger[26]
    assert scope_event == parent_ledger[26]
    assert scope_event['kind'] == 'feature' and scope_event['outcome'] == 'not-merged'
    assert scope_event['solver']+'-'+scope_event['name'] == ARCHIVED_ID
    assert scope_event['commit'] == excluded['source'] and scope_event['pr'] == excluded['pr']
    assert AUTHORIZATION_SHA256[:8] in scope_event['note'].lower()
    scope_events = [scope_event, *ledger[69:]]
    performance_events = [r for r in ledger if r['kind'] == 'feature' and not any(r is event for event in scope_events)]
    assert sum(r['kind'] == 'baseline' for r in ledger) == 6
    assert len(performance_events) == 62
    new_record, new_event = matrix[-1], ledger[68]
    assert new_record['feature'] == ADDITION_ID and new_record['candidate'] == ALIAS_CANDIDATE
    assert new_record['baseline'] == DISCOPT_BASELINE and str(new_record['run']) == ALIAS_RUN
    assert new_record['accepted_packet_sha256'] == addition['accepted_packet']['sha256']
    assert new_record['root_receipt_sha256'] == addition['canonical_judgment']['sha256']
    assert new_record['accepted_recommendation'] == accepted['accepted_recommendation']
    assert new_record['numerical_default'] == accepted['numerical_default']
    assert new_record['judgment_override'] == accepted['explicit_default_override']
    assert new_record['runs'] == [str(v) for v in canonical['used_runs']]
    assert new_event['solver'] == 'discopt' and new_event['kind'] == 'feature' and new_event['name'] == 'binary-aliases'
    assert new_event['commit'] == ALIAS_CANDIDATE and new_event['baseline'] == DISCOPT_BASELINE
    assert new_event['pr'] == ALIAS_PR and new_event['runs'].split() == new_record['runs']
    assert new_event['outcome'] == new_record['accepted_recommendation']
    latest_rows = latest_feature_decisions(ledger, excluded_scope_events=scope_events)
    latest_matrix = {}
    for document in DOCUMENT_COUNTS:
        own_history = [record for record in matrix
                       if features[record['feature']][0]['document'] == document]
        latest_matrix.update({record['feature']: record for record in own_history})
    assert latest_matrix.keys() == latest_rows.keys() == features.keys()
    for fid, record in latest_matrix.items():
        row = latest_rows[fid]
        assert row['outcome'] == record['accepted_recommendation']
        assert row['commit'] == record['candidate'] and row['baseline'] == record['baseline']
        assert str(record['run']) in row['runs'].split()
        assert row['chapter'] == features[fid][0]['chapter'].removeprefix('report/')
        assert record['chapter'] == features[fid][0]['chapter']
        assert record['chapter_label'] in graphs[features[fid][0]['document']]['labels']
        if record.get('root_receipt'):
            assert sha256(root/record['root_receipt']) == record['root_receipt_sha256']
    assert latest_matrix[ARCHIVED_ID]['accepted_recommendation'] == 'off'
    document_results = {}
    for document, expected in DOCUMENT_COUNTS.items():
        own = [r for fid, r in latest_matrix.items() if features[fid][0]['document'] == document]
        outcomes = Counter(r['accepted_recommendation'] for r in own)
        document_results[document] = {**expected, 'current_recommendations':len(own), 'on':outcomes['on'], 'off':outcomes['off'], 'reachable_tex_files':len(graphs[document]['visited']), 'unique_labels':len(graphs[document]['labels'])}
    assert (document_results['main']['on'], document_results['main']['off']) == (13, 27)
    assert (document_results['engineering']['on'], document_results['engineering']['off']) == (1, 2)
    closure_record = load(data/'engineering-scope/pr-closures.json')
    closures = closure_record['closures']
    assert len(closures) == 3 and {item['number'] for item in closures} == {5, 13, 17}
    expected_prs = {entry['pr']: entry for entry in engineering['excluded']}
    before_bodies = {item['number']: item for item in closure_record['before']}
    for item in closures:
        expected = expected_prs[item['url']]
        assert item['state'] == 'CLOSED' and item['mergedAt'] is None and item['closedAt']
        assert item['headRefOid'] == item['archival_tag_sha'] == expected['source']
        assert item['source_branch_retained'] is True
        assert 'not planned' in item['closure_reason']
        assert item['closure_comment'] and 'not planned' in item['closure_comment']['body']
        old = before_bodies[item['number']]
        assert sha256(root/old['body_path']) == old['body_sha256']
        assert sha256(root/item['body_path']) == item['body_sha256']
        assert (root/item['body_path']).read_bytes().endswith((root/old['body_path']).read_bytes())
        assert closure_record['archive_pdf'] in (root/item['body_path']).read_text()
    assert graphs['main']['counts'][(report/'chapters/highs-affected.tex').resolve()] == 0
    assert graphs['engineering']['counts'][(report/'chapters/highs-affected.tex').resolve()] == 1
    main_text = '\n'.join(graphs['main']['texts'].values())
    for token in ('DISCOPT_NATIVE_LP', 'DISCOPT_LP_UNUSED_PREWORK',
                  'DISCOPT_SEPARABLE_REFUSAL', '40526250898',
                  '40788712132', '40796984124', *ENGINEERING_IDS):
        assert token not in main_text, ('archived engineering content in main', token)
    assert sha256(report/'heuristics.tex') == '35f41f263938cfc77833215baf304d2aecbaa77386fc6a80221b79cd7bb2be62'
    assert sha256(report/'heuristics.pdf') == '867f0100671e1265755bfb6c6d933f8aa880c486c8496ac1fe5169f42c51f6fb'
    return {'current': current, 'parent_commit':ENGINEERING_PARENT, 'original_scope_authorization_sha256':AUTHORIZATION_SHA256, 'original_before_scope_map_sha256':BEFORE_MAP_SHA256, 'engineering_scope_authorization_sha256':ENGINEERING_SCOPE_SHA256, 'original_feature_identities_preserved':44, 'single_added_id':ADDITION_ID, 'accepted_addition_sha256':ADDITION_SCOPE_SHA256, 'master_topics':len(topics), 'master_solver_features':len(features), 'master_performance_records':len(matrix), 'documents':document_results, 'performance_decision_events':len(performance_events), 'scope_events':len(scope_events), 'feature_decision_events':len(performance_events)+len(scope_events), 'baseline_events':6, 'frozen_925_source_bodies_unchanged':65, 'historical_master_prefix_unchanged':61, 'historical_ledger_prefix_unchanged':69, 'current_scientific_data_or_metric_replay':False}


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
