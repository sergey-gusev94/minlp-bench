"""Independent final bindings/build/activation/OFF audit; no native execution."""
from pathlib import Path
import hashlib
import json
import subprocess

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
BENCH = Path('/home/sgusev/repo/minlp-bench')
SITE = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
DATA = Path('/home/sgusev/minlp-bench-data/minlplib/nl')
EXPECTED = '897f1d249612e2b82b774154487402c04f4c36b6a1f4626bf290b5b06a160a35'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(REPO), *args])


def main():
    assert sha(ROOT/'candidate-manifest.json') == EXPECTED
    m = json.loads((ROOT/'candidate-manifest.json').read_text())
    for name, expected in m['files'].items():
        assert sha(ROOT/name) == expected, name
    for name, expected in m['external_inputs'].items():
        assert sha(name) == expected, name
    assert len(m['files']) == 95
    assert m['head'] == 'c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
    assert m['base'] == '8740242d1688072bd9b444cc106a5b2370ccad86'
    source = json.loads((ROOT/'repair/source-hashes.json').read_text())
    assert len(source['files']) == 6
    for name, value in source['files'].items():
        assert sha(ROOT/'repair/source'/name) == value
        assert git('show', m['head']+':'+name) == (ROOT/'repair/source'/name).read_bytes()
        assert (REPO/name).read_bytes() == (ROOT/'repair/source'/name).read_bytes()

    build = json.loads((ROOT/'repair/build-receipt.json').read_text())
    prior_record = build['prior_build_receipt']
    assert sha(prior_record['path']) == prior_record['sha256']
    prior = json.loads(Path(prior_record['path']).read_text())
    assert sha(prior['build_log']) == prior['build_log_sha256']
    assert sha(prior['baseline_source_receipt']['path']) == prior['baseline_source_receipt']['sha256']
    assert build['configuration'] == prior['matched_cargo_fingerprint_fields']
    rust = build['unchanged_rust_and_build_source_git_blobs']
    assert len(rust) == 139
    for name, blob in rust.items():
        for head in (m['original_book_head'], m['head']):
            assert git('rev-parse', head+':'+name).decode().strip() == blob
        assert (REPO/name).read_bytes() == git('show', m['head']+':'+name)
    installed = build['baseline_installed_python_sources_sha256']
    assert len(installed) == 377
    for name, expected in installed.items():
        p = SITE/name.removeprefix('python/')
        assert sha(p) == expected
        assert p.read_bytes() == git('show', m['base']+':'+name)
    for extension in (build['candidate_extension'], build['baseline_extension']):
        assert sha(extension['path']) == extension['sha256']
    candidate_sha = build['candidate_extension']['sha256']
    base_sha = build['baseline_extension']['sha256']
    assert candidate_sha == prior['candidate_extension']['sha256']
    assert candidate_sha != base_sha

    qual = json.loads((ROOT/'repair/qualification.json').read_text())
    assert qual['head'] == m['head'] and qual['base'] == m['base']
    assert sha(ROOT/'repair/tests.log') == qual['tests']['log_sha256']
    assert sha(ROOT/'repair/regression-before.log') == qual['tests']['negative_control_log_sha256']
    assert '56 passed, 2 deselected' in (ROOT/'repair/tests.log').read_text()
    assert 'OverflowError' in (ROOT/'repair/regression-before.log').read_text()
    assert '1 failed' in (ROOT/'repair/regression-before.log').read_text()
    cohort = qual['prospective_cohort']
    assert sha(cohort['affected_list']) == cohort['sha256']
    names = Path(cohort['affected_list']).read_text().splitlines()
    full = (BENCH/'sets/full.txt').read_text().splitlines()
    assert names == full and len(names) == 1609
    off_summary = json.loads((ROOT/'repair/off-summary.json').read_text())
    off_count = 0
    keys = ('status', 'objective', 'bound', 'node_count')
    max_off_wall = 0
    for name in ('nvs13', 'nvs03', 'nvs04', 'gear'):
        values = []
        for mode in ('baseline', 'candidate-off'):
            for rep in range(2):
                record = json.loads((ROOT/f'repair/checks/{mode}-{name}-{rep}.json').read_text())
                assert 'error' not in record
                assert record['extension_sha256'] == (base_sha if mode == 'baseline' else candidate_sha)
                assert record['input_sha256'] == sha(DATA/(name+'.nl'))
                assert record['env']['DISCOPT_MILP_CONCURRENT_CROSS'] == '0'
                assert 'DISCOPT_BOOK_CUTS' not in record['env']
                assert record['solve_kwargs'] == dict(time_limit=600, threads=1, deterministic=True, max_nodes=1)
                assert not record['feature_imported']
                assert record['wall_budget_check_s'] < 600
                max_off_wall = max(max_off_wall, record['wall_budget_check_s'])
                values.append([record['outcome'][k] for k in keys])
                off_count += 1
        assert all(value == values[0] for value in values)
        assert values == off_summary[name]['values']
    activations = {}
    for name in ('nvs13', 'nvs18', 'st_iqpbk1'):
        r = json.loads((ROOT/f'repair/checks/activation-{name}-0.json').read_text())
        assert 'error' not in r
        assert r['extension_sha256'] == candidate_sha
        assert r['input_sha256'] == sha(DATA/(name+'.nl'))
        assert r['env']['DISCOPT_BOOK_CUTS'] == '1'
        assert r['env']['DISCOPT_MILP_CONCURRENT_CROSS'] == '0'
        assert r['solve_kwargs'] == dict(time_limit=600, threads=1, deterministic=True, max_nodes=1)
        assert r['wall_budget_check_s'] < 600
        callbacks = [c for source in r['book'] for c in source['calls']]
        assert len(callbacks) == 1 and len(callbacks[0]['rows']) == 8
        assert r['native'][-1]['book_callback']
        if r['outcome']['objective'] is not None:
            assert r['source_point_check']['ok']
        activations[name] = {'callback_count': len(callbacks), 'rows': len(callbacks[0]['rows']),
                             'status': r['outcome']['status']}
    assert not qual['dispatch_authority'] and not qual['path_source_changed']
    result = dict(reviewer='/root/reach_review_b', model='GPT gpt-6.1-sol', head=m['head'],
                  candidate_manifest_sha256=EXPECTED, candidate_file_bindings=len(m['files']),
                  external_input_bindings=len(m['external_inputs']), current_changed_source_files=6,
                  prior_build_and_log_binding=True, unchanged_rust_build_inputs=139,
                  installed_original_baseline_python_sources=377, exact_distinct_binary_identities=True,
                  official_cohort_count=1609, source_bound_off_observations=off_count,
                  all_repeated_off_fields_identical=True, feature_import_absent_when_off=True,
                  max_observed_off_wall_s=max_off_wall, nonbinding_requested_time_limit_s=600,
                  exact_option_activation=activations, native_execution_by_reviewer=False,
                  qualification_accepted_for_scoped_repair=True)
    (OUT/'final-packet-check-results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
