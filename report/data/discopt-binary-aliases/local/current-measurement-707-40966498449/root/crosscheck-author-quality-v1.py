from pathlib import Path
import hashlib
import json

O = Path(__file__).parent
A = O.parent / 'revision-707e3597/decision-investigation/40966498449/author-audit/audit-data.json'
M, Q = O / 'root-metrics-prejudgment-v1.json', O / 'root-paired-limit-quality-v1.json'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(A) == 'f3a7f35040fe42b64447f9b3e28687196e6f8bcd336bb89d72aedc750dc7fceb'
assert sha(M) == '2816319f44d11aae400ad0c10707b94c560c9b060d4c62816043ad1ffe214358'
assert sha(Q) == '8280645d2d5efa04c802620da375f83baf50f29252bcc754b40247160b371ece'
a, m, q = [json.loads(p.read_text()) for p in [A, M, Q]]
r, other = q['all_rows'], {e['instance']: e for e in a['all_paired_limit_rows']}
assert set(r) == set(other) and len(r) == 999
maxdiff = 0.
fields = ['wall', 'status', 'objective', 'bound', 'nodes', 'rc', 'killed', 'cpu', 'raw_line',
          'solver_time', 'load_time', 'discopt_version', 'milp_concurrent_cross']
for name, e in r.items():
    z = other[name]
    assert e['incumbent_change'] == z['incumbent_change'] and e['bound_change'] == z['bound_change'], name
    assert e['sense'] == z['reference']['objsense'] and e['reference_primal'] == z['reference']['primalbound'] and e['reference_dual'] == z['reference']['dualbound'], name
    for i, arm in enumerate(['base', 'cand']):
        assert all(e['raw'][arm].get(k) == z[arm].get(k) for k in fields), name
        for key in ['final_gap', 'primal_gap', 'dual_gap']:
            x, y = e[key][arm], z[key][i] if z[key] is not None else None
            assert (x is None) == (y is None), (name, key)
            if x is not None:
                diff = abs(x-y); maxdiff = max(maxdiff, diff)
                assert diff < 1e-14, (name, key, x, y)
assert q['summary'] == a['paired_limit_summary']
assert {e['instance'] for e in q['all_adverse_rows']} == {e['instance'] for e in a['all_adverse_rows']}
for view, key in [(m['full'], 'full_CSV_crosscheck'), (m['original_cohort']['metrics'], 'original_cohort_CSV_crosscheck')]:
    b = a[key]
    assert view['counts'] == {arm: {k: v[i] for k, v in b['counts'].items()} for i, arm in enumerate(['base', 'cand'])}
    assert [view['finished'][arm] for arm in ['base', 'cand']] == b['finished']
    assert abs(view['sgm_ratio']-b['ratio_csv']) < 1e-14 and abs(view['both_finished_sgm_ratio']-b['common_ratio_csv']) < 1e-14
assert {e['instance'] for e in m['uncapped_all_class_raw_walls']['all_increases_over5s']} == {e['instance'] for e in a['actual_wall_increases_over5']}
for field, present_before, present_after in [('objective', True, False), ('objective', False, True), ('bound', True, False), ('bound', False, True)]:
    names = sorted(n for n, e in other.items() if (e['base'][field] is not None) == present_before and (e['cand'][field] is not None) == present_after)
    key = {('objective', True): 'incumbent_disappearances', ('objective', False): 'incumbent_appearances', ('bound', True): 'finite_bound_disappearances', ('bound', False): 'finite_bound_appearances'}[field, present_before]
    assert names == sorted(q[key]), key
p = O / 'author-quality-crosscheck-v1.json'
result = {'kind': 'Independent ROOT-author saved scalar/reference/quality reconciliation for separate Discopt aliases',
          'run_id': 40966498449, 'status': 'PASS_NUMERICAL_CONSISTENCY_ONLY',
          'input_hashes': {str(p): sha(p) for p in [A, M, Q, Path(__file__)]},
          'paired_rows': 999, 'all_scalar_reference_process_and_directions_exact': True,
          'all_quality_summary_values_exact': True, 'all188_adverse_names_exact': True,
          'all_availability_lists_exact': True, 'max_per_row_gap_difference': maxdiff,
          'tolerance': 1e-14, 'full_original147_counts_exact_ratios_within_tolerance': True,
          'all21_uncapped_over5_cost_names_exact': True,
          'raw_process_individual_dispositions_and_final_DATA_remain_separate': True,
          'recommendation': None, 'new_gate': False}
with p.open('x') as out:
    json.dump(result, out, indent=2); out.write('\n')
print(sha(p), 'maxgap', maxdiff)
