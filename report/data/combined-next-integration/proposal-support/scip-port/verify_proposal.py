#!/usr/bin/env python3
"""Verify publication copies and hashes; does not replay scientific checkers."""
import gzip
import hashlib
import json
from pathlib import Path
import re

OUT = Path(__file__).resolve().parent
ROOT = Path('/home/sgusev/worktrees/minlp-campaign-report')
RUN = Path('/home/sgusev/work/minlp-theory-speed-20261030/quadratic-path-cuts/scip/benchmark-41010769189')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read_json(path):
    return json.loads(path.read_text())

def publication_path(rel):
    proposed = OUT / 'proposed' / rel
    return proposed if proposed.is_file() else ROOT / rel

manifest = read_json(OUT / 'application-manifest.json')
assert len(manifest['files']) == 116
assert len({r['destination'] for r in manifest['files']}) == 116
for row in manifest['files']:
    path = Path(row['source'])
    assert path.is_relative_to(OUT / 'proposed')
    data = path.read_bytes()
    assert len(data) == row['bytes'] and sha(data) == row['sha256'], row['destination']
    actual = ROOT / row['destination']
    if row['required_input_sha256']:
        # ROOT may already have applied this exact reviewed proposal.
        assert sha(actual.read_bytes()) in (row['required_input_sha256'], row['sha256']), row['destination']
    else:
        assert not actual.exists() or sha(actual.read_bytes()) == row['sha256'], row['destination']
for row in manifest['retained_canonical_publication_inputs']:
    assert sha(Path(row['source']).read_bytes()) == row['sha256']

inventory = read_json(OUT / 'proposed/report/data/scip-path-r1-evidence/copy-omission-manifest.json')
assert len(inventory['files']) == 371
for row in inventory['files']:
    original = Path(row['source']).read_bytes()
    assert len(original) == row['source_bytes'] and sha(original) == row['source_sha256'], row['source']
    assert row.get('reproduction_identity')
    if row['action'] == 'omit':
        assert row.get('reason')
        continue
    published = publication_path(row['destination']).read_bytes()
    assert len(published) == row['destination_bytes'] and sha(published) == row['destination_sha256'], row['destination']
    decoded = gzip.decompress(published) if row.get('encoding') == 'gzip' else published
    assert decoded == original, row['destination']

normalized = OUT / 'proposed/report/data/measured-topic-extension/scip-path-r1'
a = read_json(normalized / 'data-review-a.json')
b = read_json(normalized / 'data-review-b.json')
q = read_json(normalized / 'qualification.json')
assert a['reviewer_id'] != b['reviewer_id']
assert a['original_review']['source_sha256'] != b['original_review']['source_sha256']
assert a['identity'] == b['identity']
assert a['evidence'] == b['evidence']
assert a['identity']['candidate'] == q['candidate'] == '9db9517c01fca08d866fc548565f6a3dfd37fe5e'
assert a['identity']['baseline'] == q['baseline'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert a['identity']['run'] == '41010769189'
assert q['default_enabled'] is False
for review in (a, b):
    assert review['verdict'] == 'PASS' and review['model'] == 'gpt-6.1-sol'
    for ref in review['evidence'].values():
        assert sha(publication_path(ref['path']).read_bytes()) == ref['sha256']

for name in ('analysis.json', 'summary.tex', 'affected.tex'):
    assert (OUT / 'proposed/report/features/generated/scip-path-r1' / name).read_bytes() == (RUN / 'analysis' / name).read_bytes()

results = (OUT / 'proposed/report/results/scip-quadratic-path-cuts.tex').read_text()
required_names = ('blend480','cvxnonsep_pcon40','fo8','p_ball_30b_5p_3d_m','pedigree_ex485','squfl030-150persp',
                  'emfl050_5_5','ex7_3_5','hybriddynamic_fixedcc','hybriddynamic_varcc',
                  'ann_compressor_tanh','ann_cumene_tanh','ann_fermentation_tanh','ann_peaks_tanh','batchs201210m','fuzzy','wastewater12m2')
assert all(name in results for name in required_names)
assert 'ch:scip-quadratic-path-cuts' not in (OUT / 'proposed/report/features/scip-quadratic-path-cuts.tex').read_text()
log = (OUT / 'standalone.log').read_text()
warnings = re.findall(r'Overfull|Underfull|undefined|multiply defined|Warning', log)
assert not warnings, warnings
assert re.search(r'Output written on standalone.pdf \(12 pages', log)
assert 'included native-pilot evidence inventory' in (OUT / 'proposed/report/provenance/scip-quadratic-path-cuts.tex').read_text()

result = {
    'schema': 1,
    'application_files_verified': len(manifest['files']),
    'retained_canonical_files_verified': len(manifest['retained_canonical_publication_inputs']),
    'source_inventory_records_verified': len(inventory['files']),
    'identity_and_distinct_original_DATA_reviews': 'PASS',
    'three_calculator_outputs_byte_identical': True,
    'all_six_losses_four_wrong_seven_errors_present': True,
    'standalone_build': 'PASS',
    'layout_reference_warnings': 0,
    'publication_stage': 'Exact disjoint proposal only; ROOT metadata/sourcegraph/acceptance/final actual review remain separate',
    'no_shared_writes': True,
    'scientific_checker_or_solver_replayed': False,
}
(OUT / 'validation.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result, indent=2))
