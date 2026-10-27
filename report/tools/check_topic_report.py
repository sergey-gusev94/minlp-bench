#!/usr/bin/env python3
"""Check topic coverage, navigation, source hashes and decision-history conservation."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


def load(path):
    return json.loads(path.read_text())


def check(report):
    root = report.parent
    data = report / 'data'
    mapping = load(data / 'campaign-execution/topic-map.json')
    source = load(data / 'campaign-execution/current-source-chapters.json')
    matrix = load(data / 'campaign-decisions/measured-decisions.json')
    ledger = list(csv.DictReader((report / 'decisions.csv').open()))
    archive = data / 'topic-restructure/pre-migration'
    old_matrix = load(archive / 'measured-decisions.json')
    old_ledger = list(csv.DictReader((archive / 'decisions.csv').open()))
    topics = mapping['topics']
    features = {f['id']: (t, f) for t in topics for f in t['features']}
    assert len(topics) == 24 and len(features) == 43
    assert sum(len(t['features']) for t in topics) == 43
    visited = []
    texts = {}

    def walk(path, stack=()):
        assert path not in stack, ('include cycle', path)
        text = '\n'.join(re.split(r'(?<!\\)%', line, maxsplit=1)[0]
                         for line in path.read_text().splitlines())
        visited.append(path)
        texts[path] = text
        for name in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}', text):
            target = report / name
            if not target.suffix:
                target = target.with_suffix('.tex')
            assert target.is_file(), ('missing input', path, target)
            walk(target, (*stack, path))

    walk(report / 'main.tex')
    counts = Counter(visited)
    labels = Counter(label for text in texts.values()
                     for label in re.findall(r'\\label\s*\{([^}]+)\}', text))
    assert all(n == 1 for n in labels.values()), ('duplicate labels', labels)
    refs = {label for text in texts.values() for label in
            re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}', text)}
    refs |= {label for text in texts.values() for label in
             re.findall(r'\\hyperref\s*\[([^]]+)\]', text)}
    assert refs <= labels.keys(), ('undefined labels', sorted(refs-labels.keys()))
    current_chapters = [p for p in visited if p.parent == report/'topics']
    assert current_chapters == [root/t['chapter'] for t in topics]
    # An optional title must not hide a nested chapter in a solver input.
    for p in visited:
        if p.parent == report/'features':
            assert not re.search(r'\\chapter(?:\[[^]]*\])?\s*\{', texts[p]), p
    for fid, (topic, feature) in features.items():
        for key in ('implementation', 'results'):
            assert counts[root/feature[key]] == 1, (fid, key)
        assert topic['chapter_label'] in labels
        for label in feature['implementation_labels']:
            assert label in labels
    assert len(source['features']) == 43
    identities = set()
    for record in source['features']:
        fid = record['solver']+'-'+record['feature']
        assert fid not in identities
        identities.add(fid)
        topic, feature = features[fid]
        assert record['chapter'] == topic['chapter']
        for key in ('chapter', 'implementation', 'theory', 'results', 'discussion', 'provenance'):
            if key in record:
                path = root/record[key]
                assert hashlib.sha256(path.read_bytes()).hexdigest() == record[key+'_sha256'], (fid, key)
    assert identities == features.keys()
    # The path-only migration preserves every other historical field and order.
    assert len(ledger) >= len(old_ledger)
    for old, new in zip(old_ledger, ledger):
        assert {k:v for k,v in old.items() if k != 'chapter'} == {
            k:v for k,v in new.items() if k != 'chapter'}, ('ledger mutation', old)
        expected = (features[old['solver']+'-'+old['name']][0]['chapter']
                    .removeprefix('report/') if old['kind']=='feature' else old['chapter'])
        assert new['chapter'] == expected
    assert len(matrix) >= len(old_matrix)
    for old, new in zip(old_matrix, matrix):
        assert {k:v for k,v in old.items() if k != 'chapter'} == {
            k:v for k,v in new.items() if k != 'chapter'}, ('matrix mutation', old['feature'])
    latest = {}
    events = [row for row in ledger if row['kind']=='feature']
    for row in events:
        latest[row['solver']+'-'+row['name']] = row
    assert len(matrix) == len(latest)
    for record in matrix:
        fid = record['feature']
        row = latest[fid]
        assert row['outcome'] == record['accepted_recommendation']
        assert row['commit'] == record['candidate']
        assert row['baseline'] == record['baseline']
        assert row['chapter'] == features[fid][0]['chapter'].removeprefix('report/')
        assert record['chapter'] == features[fid][0]['chapter']
        assert record['chapter_label'] in labels
        if record.get('root_receipt'):
            path = root/record['root_receipt']
            assert path.is_file()
            if record.get('root_receipt_sha256'):
                assert hashlib.sha256(path.read_bytes()).hexdigest() == record['root_receipt_sha256']
    boolean_events = [x['outcome'] for x in events
                      if x['solver']=='scip' and x['name']=='boolean-lowreach']
    assert boolean_events == ['off', 'on'], boolean_events
    return {'topics': len(topics), 'solver_features': len(features),
            'current_recommendations': len(matrix),
            'on': sum(x['accepted_recommendation']=='on' for x in matrix),
            'off': sum(x['accepted_recommendation']=='off' for x in matrix),
            'feature_decision_events': len(events), 'baseline_events': len(ledger)-len(events),
            'reachable_tex_files': len(visited), 'unique_labels': len(labels),
            'historical_field_conservation': True}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    result = check(args.report.resolve())
    text = json.dumps(result, indent=2)+'\n'
    if args.out:
        args.out.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
