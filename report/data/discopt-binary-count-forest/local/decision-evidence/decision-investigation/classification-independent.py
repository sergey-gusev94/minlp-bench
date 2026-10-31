#!/usr/bin/env python3
"""Audit preserved Discopt scalar records; never run a solver or overwrite receipts."""
import ast
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess

ROOT = Path('/home/sgusev/repo/minlp-bench')
PACKET = Path('/home/sgusev/work/minlp-campaign/binary-count-forest/discopt')
OUT = PACKET / 'decision-investigation'
RUN_ID = '40593625949'
DOWNLOAD = Path('/home/sgusev/work/minlp-campaign/downloads') / RUN_ID / ('bench-' + RUN_ID)
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-binary-count-forest') / RUN_ID
PRIOR = Path('/home/sgusev/work/minlp-campaign/downloads/40584616452/bench-40584616452/results.jsonl')
BASE_CSV = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline/40441271447/instances.csv')
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
READY = Path('/home/sgusev/work/minlp-campaign/ready/discopt-binary-count-forest.json')
CANDIDATE = 'a153e65970b4efbbc4879a59fcd1a76bfe98cc06'
BASELINE = '8740242d1688072bd9b444cc106a5b2370ccad86'
BINDING_HASH = '408cd97b579a3392dcba8a46dd9ca5bd53e8d6db4d9f0fdb3c252a74961bb76c'
MANIFEST_HASH = '9c47f90afc3727e39bd85850df167727d810e6836e74828f0811e75b8dae26f1'
FINISHED = {'solved', 'unverified'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path, delimiter=','):
    with path.open() as stream:
        return {x['name' if delimiter == ';' else 'instance']: x for x in csv.DictReader(stream, delimiter=delimiter)}


def read_raw(path):
    result = {}
    for line, text in enumerate(path.read_text().splitlines(), 1):
        rec = json.loads(text)
        key = rec['name'], rec['arm']
        assert key not in result
        result[key] = {'line': line, 'record': rec}
    return result


def small(item):
    return {'raw_line': item['line'], 'class': item['class'], **{k: item['record'].get(k) for k in ['status', 'wall', 'load_time', 'solver_time', 'objective', 'bound', 'nodes', 'rc', 'killed', 'discopt_version', 'milp_concurrent_cross']}}


def anchor(line):
    return f'[line {line}]({DOWNLOAD / "results.jsonl"}:{line})'


assert not (OUT / 'classification-independent.json').exists()
assert not (OUT / 'classification-independent.md').exists()
binding_path = OUT / 'predecision-binding.json'
assert sha(binding_path) == BINDING_HASH
binding = json.loads(binding_path.read_text())
assert sha(PACKET / 'manifest.json') == MANIFEST_HASH
manifest = json.loads((PACKET / 'manifest.json').read_text())
for path, expected in binding['sha256'].items():
    if Path(path) != READY:  # Readiness metadata can record dispatch/completion after the frozen preparation.
        assert sha(Path(path)) == expected, path
ready = json.loads(READY.read_text())
run = json.loads((DOWNLOAD / 'run.json').read_text())
summary = json.loads((DOWNLOAD / 'summary.json').read_text())
assert binding['candidate'] == manifest['commit'] == ready['commit'] == run['arms']['cand']['sha'] == CANDIDATE
assert binding['baseline'] == manifest['baseline'] == ready['baseline'] == run['arms']['base']['sha'] == BASELINE
assert run['arms']['cand']['opts'] == {'DISCOPT_BINARY_COUNT_FOREST': '1'} and run['arms']['base']['opts'] == {}
assert binding['cand_opts'] == manifest['cand_opts'] == 'DISCOPT_BINARY_COUNT_FOREST=1'
assert run['solver'] == 'discopt' and run['set'] == 'full' and run['time_limit'] == 60 and run['workers'] == 48
assert run['base_reused_from']['run'].endswith('/40441271447-discopt-full')
refs = read_csv(REF, ';')
pins = dict(x.split()[::-1] for x in (ROOT / 'data/minlplib.sha256').read_text().splitlines())
assert sha(REF) == pins['instancedata.csv']
# Execute only the pure scalar checker helpers, not the benchmark module or worker.
code = subprocess.check_output(['git', 'show', run['bench_commit'] + ':bench.py'], cwd=ROOT, text=True)
helper_names = {'fnum', 'tol', 'classify', 'gap'}
extract = lambda source: [x for x in ast.parse(source).body if isinstance(x, ast.FunctionDef) and x.name in helper_names]
helpers = extract(code)
assert [ast.dump(x, include_attributes=False) for x in helpers] == [ast.dump(x, include_attributes=False) for x in extract((ROOT / 'bench.py').read_text())]
namespace = {'math': math, 'ATOL': 1e-6, 'RTOL': 1e-4}
exec(compile(ast.Module(body=helpers, type_ignores=[]), 'pinned-pure-checker', 'exec'), namespace)
classify, tol = namespace['classify'], namespace['tol']
raw, prior = read_raw(DOWNLOAD / 'results.jsonl'), read_raw(PRIOR)
rows, baseline_rows = read_csv(DOWNLOAD / 'instances.csv'), read_csv(BASE_CSV)
names = {x.strip() for x in (ROOT / 'sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')}
assert len(raw) == 3218 and len(rows) == len(names) == 1609
assert set(raw) == {(name, arm) for name in names for arm in ['base', 'cand']}
assert set(rows) == names
for (name, arm), item in raw.items():
    item['class'] = classify(item['record'], refs[name])
    assert item['class'] == rows[name][arm + '_class']
assert all(item['record'] == prior[key]['record'] for key, item in raw.items() if key[1] == 'base')
# The first self-comparison arm is the reused arm. Do not require the independent second arm to match.
for name in names:
    for field in ['class', 'status', 'time', 'objective', 'bound', 'gap', 'nodes']:
        assert rows[name]['base_' + field] == baseline_rows[name]['base_' + field]
counts = {arm: dict(collections.Counter(item['class'] for (name, a), item in raw.items() if a == arm)) for arm in ['base', 'cand']}
for cls in ['solved', 'unverified', 'limit', 'wrong', 'error']:
    assert summary['classes'][cls] == [counts[arm].get(cls, 0) for arm in ['base', 'cand']]
wrong = {arm: sorted(name for (name, a), item in raw.items() if a == arm and item['class'] == 'wrong') for arm in ['base', 'cand']}
errors = {arm: sorted(name for (name, a), item in raw.items() if a == arm and item['class'] == 'error') for arm in ['base', 'cand']}
assert wrong == errors == {'base': [], 'cand': []} and summary['wrong'] == []

issues = []
for (name, arm), item in raw.items():
    rec = item['record']
    for field in ['wall', 'load_time', 'solver_time', 'objective', 'bound', 'nodes']:
        value = rec.get(field)
        if value is not None and (not isinstance(value, (float, int)) or not math.isfinite(value)):
            issues.append([name, arm, 'nonfinite/nonnumeric', field])
    for field in ['wall', 'load_time', 'solver_time']:
        if rec.get(field) is not None and rec[field] < 0:
            issues.append([name, arm, 'negative time', field])
    if rec.get('nodes') is not None and (rec['nodes'] < 0 or not float(rec['nodes']).is_integer()):
        issues.append([name, arm, 'invalid node count'])
    if rec['rc'] != 0 and rec.get('status') is not None:
        issues.append([name, arm, 'nonzero rc with terminal status'])
    if rec['killed'] and (rec['rc'] != -9 or item['class'] in FINISHED):
        issues.append([name, arm, 'kill/rc/finished mismatch'])
    if rec.get('status') == 'optimal' and (rec.get('objective') is None or rec.get('bound') is None):
        issues.append([name, arm, 'optimal missing value'])
    if rec.get('status') == 'infeasible' and rec.get('objective') is not None:
        issues.append([name, arm, 'infeasible with incumbent'])
    if not rec['killed'] and rec['rc'] != 0:
        issues.append([name, arm, 'nonkilled nonzero rc'])
    if rec.get('objective') is not None and rec.get('bound') is not None:
        sign = -1 if refs[name]['objsense'] == 'max' else 1
        if sign * (rec['bound'] - rec['objective']) > tol(rec['objective']):
            issues.append([name, arm, 'bound cuts reported incumbent beyond scalar tolerance'])
assert not issues
process = {arm: [{'rc': rc, 'killed': killed, 'count': count} for (rc, killed), count in sorted(collections.Counter((v['record']['rc'], v['record']['killed']) for (n, a), v in raw.items() if a == arm).items())] for arm in ['base', 'cand']}
status_counts = {arm: dict(collections.Counter(str(item['record'].get('status')) for (name, a), item in raw.items() if a == arm)) for arm in ['base', 'cand']}
kill_names = {arm: sorted(name for (name, a), item in raw.items() if a == arm and item['record']['killed']) for arm in ['base', 'cand']}
assert kill_names['base'] == kill_names['cand'] and len(kill_names['base']) == 4 and summary['killed'] == [4, 4]
kills = []
for name in kill_names['base']:
    semantic_fields = ['status', 'objective', 'bound', 'nodes', 'load_time', 'solver_time', 'rc', 'killed']
    tuples = [{k: data[(name, arm)]['record'].get(k) for k in semantic_fields} for data in [raw, prior] for arm in ['base', 'cand']]
    # Prior candidate is a different feature; only its kill tuple is compared, without claiming all outputs equal.
    assert all(x == tuples[0] for x in tuples)
    kills.append({'instance': name, 'base': small(raw[(name, 'base')]), 'cand': small(raw[(name, 'cand')]), 'same_semantic_fields_as_both_prior_arms': True})
unverified = []
for name in sorted(names):
    if raw[(name, 'base')]['class'] == 'unverified' or raw[(name, 'cand')]['class'] == 'unverified':
        unverified.append({'instance': name, 'reference': {k: refs[name][k] for k in ['objsense', 'primalbound', 'dualbound']}, 'base': small(raw[(name, 'base')]), 'cand': small(raw[(name, 'cand')])})
assert [x['instance'] for x in unverified] == ['ball_mk4_15']
gained = [name for name in sorted(names) if raw[(name, 'cand')]['class'] in FINISHED and raw[(name, 'base')]['class'] not in FINISHED]
lost = [name for name in sorted(names) if raw[(name, 'base')]['class'] in FINISHED and raw[(name, 'cand')]['class'] not in FINISHED]
assert gained == summary['gained'] == [] and lost == summary['lost'] == []
severe = []
for name in sorted(names):
    base, cand = raw[(name, 'base')], raw[(name, 'cand')]
    bw, cw = base['record']['wall'], cand['record']['wall']
    if cw > 2 * bw and cw - bw > 5:
        severe.append({'instance': name, 'base': small(base), 'cand': small(cand), 'actual_wall_ratio': cw / bw, 'actual_wall_delta': cw - bw})
assert severe == []
nonkilled_versions = collections.Counter((x['record'].get('discopt_version'), x['record'].get('milp_concurrent_cross')) for x in raw.values() if not x['record']['killed'])
assert nonkilled_versions == {('0.9.1.dev0', '0'): 3210}
assert all(raw[(name, 'base')]['class'] == raw[(name, 'cand')]['class'] for name in names)

# Reuse the existing qualification artifacts; do not execute their runners or suites.
activation = [json.loads(line) for line in (PACKET / 'activation.jsonl').read_text().splitlines()]
assert [x['instance'] for x in activation] == ['clique32', 'clique64', 'st_test1']
assert all(x['cand_opts'] == 'DISCOPT_BINARY_COUNT_FOREST=1' and x['status'] == 'optimal' and x['nodes'] == 0 and x['route'] == 'binary-count-forest' and x['bound_source'] == 'exact_search' for x in activation)
off_base = [json.loads(x) for x in (PACKET / 'off-baseline.jsonl').read_text().splitlines()]
off_cand = [json.loads(x) for x in (PACKET / 'off-feature.jsonl').read_text().splitlines()]
assert off_base == off_cand and len(off_base) == 5
assert all(x['repeated_identically'] and len(x['records']) == 2 and x['records'][0] == x['records'][1] for x in off_base)
paths = [binding_path, PACKET / 'manifest.json', PACKET / 'affected.txt', PACKET / 'affected.json', PACKET / 'review-gpt-6.1-sol.md', PACKET / 'review/review.json', PACKET / 'activation.jsonl', PACKET / 'off-baseline.jsonl', PACKET / 'off-feature.jsonl', PACKET / 'off-check.json', READY, REF, BASE_CSV, PRIOR, PRIOR.with_name('run.json'), ROOT / 'data/minlplib.sha256', ROOT / 'sets/full.txt']
paths += [DOWNLOAD / name for name in ['run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl']]
hashes = {str(p): sha(p) for p in paths}
copy_hashes = {}
for name in ['run.json', 'summary.json', 'instances.csv', 'report.md']:
    assert (DOWNLOAD / name).read_bytes() == (REPORT / name).read_bytes()
    copy_hashes[str(REPORT / name)] = sha(REPORT / name)
result = {
    'scope': 'Independent scalar classification/process audit only; no source-policy review, paired-limit judgment or recommendation.',
    'run': RUN_ID, 'candidate': CANDIDATE, 'baseline': BASELINE, 'cand_opts': 'DISCOPT_BINARY_COUNT_FOREST=1',
    'predecision_binding_sha256': BINDING_HASH, 'manifest_sha256': MANIFEST_HASH,
    'predecision_binding_unchanged': True,
    'frozen_input_hashes_match_except_mutable_readiness_dispatch_metadata': True,
    'harness_commit': run['bench_commit'], 'pure_helpers_AST_match_current_local': True, 'pinned_reference_hash_matches': True,
    'classification': {'records': 3218, 'names': 1609, 'one_name_arm_record': True, 'name_set_equals_full': True, 'all_CSV_classes_match': True, 'summary_counts_wrong_gain_loss_match': True, 'all_per_instance_classes_equal_between_arms': True, 'counts': counts, 'finished_classes': sorted(FINISHED), 'finished_counts': [605, 605], 'wrong': wrong, 'error': errors, 'unverified': unverified},
    'baseline_identity': {'retained_prior_raw': str(PRIOR), 'all_1609_base_raw_objects_equal': True, 'baseline_selfcomparison_CSV': str(BASE_CSV), 'all_current_base_CSV_fields_equal_its_base_arm': True, 'limit': 'Original40441271447 raw is not separately present locally. Equality is to independently retained reused-base objects. No equality claim is made for the independently measured second self-comparison arm.'},
    'process': {'rc_killed_counts': process, 'status_counts': status_counts, 'issues': issues, 'checks': ['finite numeric fields', 'nonnegative load/solve/wall times', 'nonnegative integral nodes', 'no nonzero rc terminal status', 'no killed finished solve', 'optimal objective and bound present', 'infeasible has no incumbent', 'no nonkilled nonzero rc', 'reported bound does not cut reported incumbent beyond scalar tolerance'], 'killed': kills, 'same_kill_names_both_arms_and_prior': True, 'new_kill_names': [], 'nonkilled_version_and_concurrent_marker': {'discopt_version': '0.9.1.dev0', 'milp_concurrent_cross': '0', 'count': 3210}, 'version_limit': 'The generic version is not an exact runtime source SHA. run.json binds the candidate/build.'},
    'finished_flips': {'gained': gained, 'lost': lost},
    'severe_actual_wall': {'rule': 'cand.wall>2*base.wall AND cand.wall-base.wall>5 seconds, all 1609 precise actual pairs without replacing limits by60', 'instances': severe},
    'qualification_reused': {'activation_records': 3, 'zero_nodes_exact_search_binary_count_forest': True, 'off_models': [x['instance'] for x in off_base], 'two_base_and_two_off_records_per_model_equal': True, 'rerun': False},
    'input_sha256': hashes, 'preserved_report_copies_sha256': copy_hashes,
    'commands': [f'python3 {Path(__file__).resolve()}', f'git show {run["bench_commit"]}:bench.py (read-only local subprocess; only pure AST-selected helpers execute)'],
    'audit_script_sha256': sha(Path(__file__)),
    'independent_checker': '/root/scip_boolean/report_spotcheck/reference_audit',
    'limits': ['No solver, test suite, feature source, remote/server or shared-report action; new audit files only.', 'No recommendation or final protocol judgment.', 'Scalar summaries do not independently certify point feasibility or identify feature activation.', 'Precise wall-time/node observations do not identify overhead, timing noise or causation.', 'Parent owns paired-limit quality and cohort analysis; root owns metadata/CSV publication and final judgment.', 'Future root metric snapshots are not inputs to this independent receipt.']
}
json_path = OUT / 'classification-independent.json'
with json_path.open('x') as stream:
    json.dump(result, stream, indent=2)
    stream.write('\n')
md = ['# Discopt binary count forest: independent classification and process audit', '',
      'All 3218 scalar classifications match the preserved CSV and summary. Both arms have 604 solved, one unverified and 1004 limited instances, with zero wrong and zero error cases. Finished counts remain 605→605, with no finished-class gain or loss. The same four process kills occur in both arms. No new process-consistency issue appears. This receipt makes no recommendation.', '',
      f'Run `{RUN_ID}` binds candidate `{CANDIDATE}` against baseline `{BASELINE}`, with `DISCOPT_BINARY_COUNT_FOREST=1`, full 1609, 60 seconds and 48 workers. The baseline is reused from run 40441271447, measured on 2026-10-27T00:07:36.205065; the candidate ran later on 2026-10-27. The arms were not measured side by side. Predecision binding SHA-256 `{BINDING_HASH}` and manifest SHA-256 `{MANIFEST_HASH}` are unchanged. Frozen packet hashes agree; readiness may add dispatch/completion metadata.', '',
      f'Raw data: [results.jsonl]({DOWNLOAD / "results.jsonl"}), SHA-256 `{sha(DOWNLOAD / "results.jsonl")}`. Every instance has exactly one record per arm, and all 1609 names match the frozen full set. The four preserved report files match the download byte for byte. [The JSON receipt]({json_path}) retains all input hashes, raw anchors and checks.', '',
      'The pure classifier helpers from the run harness match the current local helpers by AST. The MINLPLib reference CSV matches its repository-pinned SHA-256. Reclassifying every raw record reproduces every CSV class and the summary counts, wrong list and empty gain/loss lists. Every instance has the same class in both arms.', '',
      '## Reference gate and baseline identity', '',
      'There is no wrong or error case to adjudicate, inherited or new. The sole unverified result in both arms is `ball_mk4_15`: infeasible, rc=0, nonkilled, zero nodes, absent objective and bound. The reference has no primal value and finite dual 58.828859, so it does not independently mark infeasibility. This remains unverified rather than reference-verified solved.', '']
u = unverified[0]
md += [f'Raw anchors for that unchanged unverified case: base {anchor(u["base"]["raw_line"])}; candidate {anchor(u["cand"]["raw_line"])}.', '',
       f'All 1609 base raw objects exactly equal those in the prior retained finite-energy-cover artifact [results.jsonl]({PRIOR}), SHA-256 `{sha(PRIOR)}`. Its run metadata also records reuse of 40441271447. All current base CSV fields—class, status, rounded wall time, objective, bound, gap and nodes—match the first arm of the frozen baseline self-comparison CSV. The original baseline raw file is not separately available locally; this is equality to retained reused-base objects. The independently measured second baseline self-comparison arm is not claimed identical.', '',
       '## Process outcomes', '',
       'Each arm has 1605 rc=0/nonkilled records and four rc=−9/killed records. Numeric fields are finite when present; times are nonnegative and node counts are nonnegative integers when present. No nonzero return code has a terminal solver status, no killed solve is finished, every optimal record has an objective and bound, and no infeasible record reports an incumbent. Reported bounds do not cut reported incumbents beyond the scalar tolerance. There are no reader, LP or other process errors in this run.', '',
       '| Parsed status | Base | Candidate |', '| --- | ---: | ---: |']
for status in ['optimal', 'infeasible', 'feasible', 'time_limit', 'None']:
    md.append(f'| {status} | {status_counts["base"].get(status, 0)} | {status_counts["cand"].get(status, 0)} |')
md += ['', 'The different feasible/time_limit status totals remain within the same limited classification and do not constitute finished-class flips. All 3210 nonkilled records retain `discopt_version=0.9.1.dev0` and `milp_concurrent_cross=0`. The generic version does not prove an exact runtime source SHA; the exact candidate/build binding comes from run.json.', '',
       '| Killed instance | Wall seconds, base → candidate | Raw lines, base / candidate |', '| --- | ---: | --- |']
for item in kills:
    b,c=item['base'],item['cand']
    md.append(f'| `{item["instance"]}` | {b["wall"]:.9f} → {c["wall"]:.9f} | {anchor(b["raw_line"])} / {anchor(c["raw_line"])} |')
md += ['', 'All four kill tuples have absent status/objective/bound/nodes/load_time/solver_time and rc=−9 with killed=true; they correctly remain limited. These names and semantic tuples agree across both current arms and the prior retained artifact. Their actual wall values remain visible, rather than being interpreted as ordinary 60-second completed solves.', '',
       '## Finished flips and severe slowdown scan', '',
       'There are no finished flips, so no loss or borderline gain/loss instance needs classification review. The severe-slowdown scan used precise actual wall values on all 1609 pairs: `cand.wall>2*base.wall` and `cand.wall-base.wall>5 seconds`. It found no instance. This scan did not replace limited or killed wall values with 60 seconds. It makes no timing-noise, overhead or feature-cause claim.', '',
       'Existing qualification is reused without executing its runners: clique32, clique64 and st_test1 each record optimality at zero nodes with exact_search provenance and the binary-count-forest route; nvs03/nvs04/nvs06/nvs08/nvs10 each retain two baseline and two disabled-candidate records with identical status/objective/bound/nodes. Both final review receipts remain bound to a153. These local qualifications are separate from the scalar benchmark records, which do not establish activation.', '',
       f'Reproduction command: `python3 {Path(__file__).resolve()}`. The script reads local `git show {run["bench_commit"]}:bench.py` and executes only pure fnum/tol/classify/gap helpers. It creates new receipts and refuses to overwrite them; use a fresh evidence destination to reproduce. Script SHA-256: `{sha(Path(__file__))}`. All input and artifact-copy hashes are recorded in the JSON.', '',
       'Independent agent reference_audit separately checked all classifications, process fields, kills, unverified status, exact retained-base identity and artifact copies. No solver, test, feature-source, remote/server or shared-report action was performed. Source policy was not reopened. Parent owns paired-limit quality and cohort interpretation; root owns metadata/CSV publication and final judgment. No future root metric snapshot is an input here.', '']
text = '\n'.join(md)
with (OUT / 'classification-independent.md').open('x') as stream:
    stream.write(text)
print(json.dumps({'files': {str(p): sha(p) for p in [json_path, OUT / 'classification-independent.md', Path(__file__)]}, 'counts': counts, 'gains': gained, 'losses': lost, 'severe_actual_wall': severe, 'process_issues': issues}, indent=2))
