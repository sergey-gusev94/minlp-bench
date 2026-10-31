"""Saved-record comparison only; no solver, harness or report calculator imports."""
from pathlib import Path
import collections
import hashlib
import json
import runpy

ROOT = Path('/home/sgusev/work/minlp-campaign/binary-aliases/structural-revision')
PARENT = ROOT.parent
DATA = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data')
DOWNLOADS = Path('/home/sgusev/work/minlp-campaign/downloads')
INITIAL, REVISED, CONTROL = '40574992593', '40589585949', '40555497107'
SHA = 'a2a18d40c2a6bfaa1f5ee6d5ea43f1af605fac0a'
BASE = 'a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
SNAPSHOT = ROOT / 'decision-root-metrics-prejudgment.json'
assert hashlib.sha256(SNAPSHOT.read_bytes()).hexdigest() == 'b15072adbba6b70f7bb83e836ffac3ccb99ef1830d238474f6514b658a4fd712'
audit = runpy.run_path(str(ROOT / 'decision-raw-audit.py'))
raw, classify, compact, cohort = [audit[k] for k in ['raw', 'classify', 'compact', 'cohort']]

def read_raw(run):
    path = DOWNLOADS / run / ('bench-' + run) / 'results.jsonl'
    result = {}
    for line, text in enumerate(path.read_text().splitlines(), 1):
        row = json.loads(text)
        key = row['name'], row['arm']
        assert key not in result
        result[key] = dict(row, raw_line=line)
    assert len(result) == 3218
    return result

initial, control = read_raw(INITIAL), read_raw(CONTROL)
meta = json.loads((DATA / 'scip-binary-aliases' / REVISED / 'run.json').read_text())
assert meta['solver'] == 'scip' and meta['set'] == 'full'
assert meta['time_limit'] == 60 and meta['workers'] == 48 and meta['memory_mb'] == 16000
assert meta['cpus'] == list(range(48))
assert meta['arms']['base']['sha'] == BASE and meta['arms']['base']['opts'] == {}
assert meta['arms']['cand']['sha'] == SHA
assert meta['arms']['cand']['opts'] == {'presolving/binaryaliases/enabled': 'TRUE'}
assert meta['results_recipe'] == 'ec76801e5129'
assert meta['base_reused_from']['run'].endswith('40077599340-scip-full')
assert meta['base_reused_from']['measured'] == '2026-10-24T05:03:28.471340'
assert meta['host'] == 'dantzig.ecn.purdue.edu'
assert meta['bench_commit'] == 'e8843128c3c362e74ff9658ec190a2cfb4e2a9da'
original_cohort = (PARENT / 'affected.txt').read_bytes()
assert original_cohort == (ROOT / 'affected.txt').read_bytes()
assert original_cohort == (DATA / 'scip-binary-aliases/declaration/affected.txt').read_bytes()

base_differences = []
for (name, arm), record in raw.items():
    assert type(record['killed']) is bool
    assert type(record['rc']) is int and record['rc'] in [0, 255, -9]
    assert type(record['cpu']) is int and 0 <= record['cpu'] < 48
    assert record['wall'] >= 0
    if arm == 'base':
        # Ignore only file position and our derived classification.
        cleaned = {k:v for k,v in record.items() if k not in ['raw_line','class']}
        for label, other in [('initial', initial), ('control', control)]:
            old = {k:v for k,v in other[name,arm].items() if k != 'raw_line'}
            if cleaned != old:
                base_differences.append([name,label])
assert not base_differences

cohort_rows, cohort_classes = [], {arm:collections.Counter() for arm in ['base','cand']}
for name in cohort:
    pair = {'instance':name}
    for arm in ['base','cand']:
        row = raw[name,arm]
        cohort_classes[arm][row['class']] += 1
        pair[arm] = compact(row)
    cohort_rows.append(pair)
fixed_six = ['chimera_k64maxcut-01','chimera_k64maxcut-02','ising2_5-300_5555',
             'chimera_mis-01','chimera_mis-02','crudeoil_pooling_ct2']
fixed_comparisons = []
for name in fixed_six + ['crudeoil_lee2_09','crudeoil_lee3_05','p_ball_30b_5p_3d_m']:
    row = {'instance':name,'in_declared_cohort':name in cohort,
           'base':compact(raw[name,'base'])}
    for label, records in [('initial',initial),('revised',raw),('baseline_control',control)]:
        rec = records[name,'cand']
        rec['class'] = classify(rec,name)
        row[label] = compact(rec)
    row['revised_minus_base_wall'] = raw[name,'cand']['wall']-raw[name,'base']['wall']
    fixed_comparisons.append(row)

summary = json.loads((DATA / 'scip-binary-aliases' / REVISED / 'summary.json').read_text())
quality = json.loads((ROOT / 'decision-raw-audit.json').read_text())['paired_limits']
for field in ['instances','with_reference','incumbents','incumbent_change','bound_change',
              'final_gap','primal_gap','dual_gap']:
    assert quality[field] == summary['limits'][field], (field,quality[field],summary['limits'][field])
assert sorted(summary['gained']) == sorted(z['instance'] for z in audit['gains'])
assert sorted(summary['lost']) == sorted(z['instance'] for z in audit['losses'])
kills = {arm:sorted(name for (name,a),r in raw.items() if a==arm and r['killed']) for arm in ['base','cand']}
assert kills['base'] == kills['cand']
assert all(z['both_arms_identical_semantic_process'] and z['same_original_csv'] for z in audit['inherited'])
assert all(z['records']['base']['error_lines'] == z['records']['cand']['error_lines'] for z in audit['inherited'])
outside_differences = []
for name, arm in raw:
    if arm == 'cand' and name not in cohort:
        current = classify(raw[name,arm],name)
        old_control = classify(control[name,arm],name)
        if current != old_control:
            outside_differences.append({'instance':name,'revised':current,'control':old_control})
assert outside_differences == [{'instance':'crudeoil_lee3_05','revised':'solved','control':'limit'}]

inputs = [SNAPSHOT, ROOT/'decision-raw-audit.json', ROOT/'decision-raw-audit.py',
          Path(__file__), ROOT/'affected.txt', PARENT/'affected.txt',
          ROOT/'qualification-summary.json', ROOT/'local-results.json', ROOT/'root-ready.json',
          ROOT/'review-independent.md', ROOT/'review-gpt-6.1-sol.md',
          PARENT/'decision-investigation.md', PARENT/'decision-review-independent.md']
for run, category in [(INITIAL,'scip-binary-aliases'),(REVISED,'scip-binary-aliases'),(CONTROL,'scip-baseline-diagnostic')]:
    inputs.append(DOWNLOADS/run/('bench-'+run)/'results.jsonl')
    inputs.extend(DATA/category/run/f for f in ['run.json','summary.json','instances.csv','report.md'])
result = {
    'candidate':SHA,'baseline':BASE,'run':REVISED,
    'scope':'Independent saved-data, all-57 cohort and fixed-six comparison. No solver/test/source/remote action.',
    'metadata_assertions':'All passed; exact enabled option, full/60/48, frozen reused baseline.',
    'raw_base_record_differences_to_initial_and_control':base_differences,
    'summary_class_and_all_quality_fields_match':True,
    'cohort_classes':cohort_classes,'cohort_rows':cohort_rows,
    'fixed_six_and_borderline_comparisons':fixed_comparisons,
    'killed_names':kills,
    'all_inherited_wrong_error_semantics_and_error_lines_match':True,
    'outside_cohort_class_differences_from_control':outside_differences,
    'limits':'Original ada measurement remains USED. Local zero reductions do not establish zero copied/runtime activity or zero overhead. Fixed six are diagnostic contrasts, not a new cohort.',
    'input_hashes':{str(path):hashlib.sha256(path.read_bytes()).hexdigest() for path in inputs},
}
(ROOT/'decision-crossrun-audit.json').write_text(json.dumps(result,indent=2)+'\n')
print('CROSSRUN',json.dumps({k:result[k] for k in ['metadata_assertions','raw_base_record_differences_to_initial_and_control','cohort_classes','killed_names']},indent=2))
for row in fixed_comparisons:
    print(row['instance'],[(k,row[k]['wall'],row[k]['nodes'],row[k]['class']) for k in ['base','initial','revised','baseline_control']],row['revised_minus_base_wall'])
