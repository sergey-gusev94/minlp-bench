#!/usr/bin/env python3
"""Audit preserved scalar records using only measured-harness pure helpers."""

import ast
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess


ROOT = Path('/home/sgusev/repo/minlp-bench')
PACKET = Path('/home/sgusev/work/minlp-campaign/resource-band/discopt')
OUT = PACKET / 'decision-investigation'
RUN_ID = '40608927549'
DOWNLOAD = Path('/home/sgusev/work/minlp-campaign/downloads') / RUN_ID / ('bench-' + RUN_ID)
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-resource-band') / RUN_ID
PRIOR = Path('/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl')
BASE_CSV = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline/40441271447/instances.csv')
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
READY = Path('/home/sgusev/work/minlp-campaign/ready/discopt-resource-band.json')
HARNESS = 'e8843128c3c362e74ff9658ec190a2cfb4e2a9da'
CANDIDATE = '828db79b1e0b181e4330ec4697c3dd2e53ff7137'
BASELINE = '8740242d1688072bd9b444cc106a5b2370ccad86'
BINDING_HASH = '210d1b3a923f1fa93d3d750a4865cb14a37a7866b4e90d8f045f8b2edd33e080'
MANIFEST_HASH = 'f7e7202b9266517bbb2b6b9064f8e62c95f28cb716f48f2fc1b6fdbff5dffba1'
RAW_HASH = '6e200c4da602af9bd365fc95fc845afa7a78edd9747802d60adffc23e4cb50a2'
FINISHED = {'solved', 'unverified'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git_read(path):
    return subprocess.check_output(['git', 'show', HARNESS + ':' + path], cwd=ROOT)


def csv_rows(path, name='instance', delimiter=','):
    with path.open(newline='') as stream:
        rows = list(csv.DictReader(stream, delimiter=delimiter))
    assert len({r[name] for r in rows}) == len(rows)
    return {r[name]: r for r in rows}


def raw_rows(path):
    rows = {}
    for line, text in enumerate(path.read_text().splitlines(), 1):
        record = json.loads(text)
        key = record['name'], record['arm']
        assert key not in rows
        rows[key] = {'line': line, 'record': record}
    return rows


def compact(item):
    return {'raw_line': item['line'], 'class': item['class'], 'record': item['record']}


def anchor(line):
    return f'[line {line}]({DOWNLOAD / "results.jsonl"}:{line})'


def csv_value(value):
    return '' if value is None else str(value)


for name in ['classification-independent.json', 'classification-independent.md']:
    assert not (OUT / name).exists(), 'Refuse to replace frozen receipt: ' + name
binding_path = OUT / 'predecision-binding.json'
assert sha(binding_path) == BINDING_HASH
binding = json.loads(binding_path.read_text())
assert sha(PACKET / 'manifest.json') == MANIFEST_HASH
manifest = json.loads((PACKET / 'manifest.json').read_text())
decl_ready = Path(ready_declaration := json.loads(READY.read_text())['declaration']) / 'ready.json'
old_decl_ready = subprocess.check_output(
    ['git', 'show', '0dad40abd5b07dc0d8706b65ec9188f829a4fb65:report/data/discopt-resource-band/declaration/ready.json'],
    cwd=Path('/home/sgusev/worktrees/minlp-campaign-report'))
assert hashlib.sha256(old_decl_ready).hexdigest() == binding['input_hashes'][str(decl_ready)]
old_ready, prepared_ready = json.loads(old_decl_ready), json.loads(decl_ready.read_text())
assert all(prepared_ready.get(k) == v for k, v in old_ready.items())
ready_additions = {k: v for k, v in prepared_ready.items() if k not in old_ready}
assert ready_additions == {'publication_status': 'prepared', 'declaration': ready_declaration,
                           'existing_pr_requires_head_and_body_update': False}
for path, digest in binding['input_hashes'].items():
    if Path(path) not in {READY, decl_ready}:
        assert sha(Path(path)) == digest, path
ready = json.loads(READY.read_text())
run = json.loads((DOWNLOAD / 'run.json').read_text())
summary = json.loads((DOWNLOAD / 'summary.json').read_text())
assert run['bench_commit'] == HARNESS
assert binding['candidate'] == manifest['commit'] == ready['commit'] == run['arms']['cand']['sha'] == CANDIDATE
assert binding['baseline'] == manifest['baseline'] == ready['baseline'] == run['arms']['base']['sha'] == BASELINE
assert binding['cand_opts'] == manifest['cand_opts'] == 'DISCOPT_RESOURCE_BAND=1'
assert run['arms']['cand']['opts'] == {'DISCOPT_RESOURCE_BAND': '1'}
assert run['arms']['base']['opts'] == {}
assert (run['solver'], run['set'], run['time_limit'], run['workers'], run['memory_mb']) == ('discopt', 'full', 60, 48, 16000)
assert run['cpus'] == list(range(48))
assert run['base_reused_from']['run'].endswith('/40441271447-discopt-full')
assert binding['cohort']['instances'] == manifest['census']['accepted'] == []
assert not (PACKET / 'affected.txt').read_text().strip()

# Read constants and helpers from the measured Git object. Do not import the
# benchmark, execute its main/report/worker, or rely on the newer local object.
code_bytes = git_read('bench.py')
tree = ast.parse(code_bytes)
helper_names = {'fnum', 'tol', 'classify', 'gap'}
helpers = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in helper_names]
assert {n.name for n in helpers} == helper_names
constants = {}
for node in tree.body:
    if isinstance(node, ast.Assign) and len(node.targets) == 1:
        target = node.targets[0]
        if isinstance(target, ast.Tuple) and [getattr(n, 'id', None) for n in target.elts] == ['ATOL', 'RTOL']:
            constants['ATOL'], constants['RTOL'] = ast.literal_eval(node.value)
assert constants == {'ATOL': 1e-6, 'RTOL': 1e-4}
namespace = {'math': math, **constants}
exec(compile(ast.Module(body=helpers, type_ignores=[]), HARNESS + ':pure-classifier', 'exec'), namespace)
classify, tol, fnum, gap = [namespace[n] for n in ['classify', 'tol', 'fnum', 'gap']]
pin_bytes, full_bytes = git_read('data/minlplib.sha256'), git_read('sets/full.txt')
pins = dict(line.split()[::-1] for line in pin_bytes.decode().splitlines() if line.strip())
assert sha(REF) == pins['instancedata.csv']
refs = csv_rows(REF, name='name', delimiter=';')
names = {n.strip() for n in full_bytes.decode().splitlines() if n.strip() and not n.lstrip().startswith('#')}
assert len(names) == 1609
assert sha(DOWNLOAD / 'results.jsonl') == RAW_HASH
raw, prior = raw_rows(DOWNLOAD / 'results.jsonl'), raw_rows(PRIOR)
rows, baseline_rows = csv_rows(DOWNLOAD / 'instances.csv'), csv_rows(BASE_CSV)
assert len(raw) == 3218 and set(raw) == {(n, a) for n in names for a in ['base', 'cand']}
assert set(rows) == names
for (name, arm), item in raw.items():
    record = item['record']
    item['class'] = classify(record, refs[name])
    assert rows[name][arm + '_class'] == item['class']
    values = {'status': record.get('status'), 'time': round(record['wall'], 2),
              'objective': record.get('objective'), 'bound': record.get('bound'),
              'nodes': record.get('nodes'),
              'gap': round(gap(fnum(record.get('objective')), fnum(record.get('bound'))), 6)
              if item['class'] == 'limit' else None}
    assert all(rows[name][arm + '_' + k] == csv_value(v) for k, v in values.items()), (name, arm)
    assert rows[name]['ref_primal'] == refs[name]['primalbound']
    assert rows[name]['ref_dual'] == refs[name]['dualbound']
assert all(item['record'] == prior[key]['record'] for key, item in raw.items() if key[1] == 'base')
for name in names:
    assert all(rows[name][k] == baseline_rows[name][k] for k in rows[name] if k.startswith('base_'))
counts = {a: dict(collections.Counter(item['class'] for (n, arm), item in raw.items() if arm == a)) for a in ['base', 'cand']}
assert summary['names'] == len(names)
assert all(summary['classes'][c] == [counts[a].get(c, 0) for a in ['base', 'cand']]
           for c in ['solved', 'unverified', 'wrong', 'error', 'limit'])
wrong = {a: [n for n in sorted(names) if raw[n, a]['class'] == 'wrong'] for a in ['base', 'cand']}
errors = {a: [n for n in sorted(names) if raw[n, a]['class'] == 'error'] for a in ['base', 'cand']}
gained = [n for n in sorted(names) if raw[n, 'cand']['class'] in FINISHED and raw[n, 'base']['class'] not in FINISHED]
lost = [n for n in sorted(names) if raw[n, 'base']['class'] in FINISHED and raw[n, 'cand']['class'] not in FINISHED]
assert summary['wrong'] == sorted(set(wrong['base']) | set(wrong['cand']))
assert summary['gained'] == gained and summary['lost'] == lost

issues = []
for (name, arm), item in raw.items():
    r = item['record']
    for field in ['wall', 'load_time', 'solver_time', 'objective', 'bound', 'nodes']:
        value = r.get(field)
        if value is not None and (not isinstance(value, (float, int)) or not math.isfinite(value)):
            issues.append([name, arm, 'nonfinite/nonnumeric', field])
    for field in ['wall', 'load_time', 'solver_time']:
        if r.get(field) is not None and r[field] < 0:
            issues.append([name, arm, 'negative time', field])
    if r.get('nodes') is not None and (r['nodes'] < 0 or not float(r['nodes']).is_integer()):
        issues.append([name, arm, 'invalid nodes'])
    if r['rc'] != 0 and r.get('status') is not None:
        issues.append([name, arm, 'nonzero rc with status'])
    if r['killed'] and (r['rc'] != -9 or item['class'] in FINISHED):
        issues.append([name, arm, 'kill/rc/finished mismatch'])
    if not r['killed'] and r['rc'] != 0:
        issues.append([name, arm, 'nonkilled nonzero rc'])
    if r.get('status') == 'optimal' and (r.get('objective') is None or r.get('bound') is None):
        issues.append([name, arm, 'optimal missing objective/bound'])
    if r.get('status') == 'infeasible' and r.get('objective') is not None:
        issues.append([name, arm, 'infeasible with incumbent'])
    if r.get('objective') is not None and r.get('bound') is not None:
        sign = -1 if refs[name]['objsense'] == 'max' else 1
        if sign * (r['bound'] - r['objective']) > tol(r['objective']):
            issues.append([name, arm, 'bound cuts incumbent beyond scalar tolerance'])
process = {a: [{'rc': rc, 'killed': killed, 'count': count}
              for (rc, killed), count in sorted(collections.Counter((item['record']['rc'], item['record']['killed'])
              for (n, arm), item in raw.items() if arm == a).items())] for a in ['base', 'cand']}
status = {a: dict(collections.Counter(str(item['record'].get('status')) for (n, arm), item in raw.items() if arm == a)) for a in ['base', 'cand']}
kill_names = {a: [n for n in sorted(names) if raw[n, a]['record']['killed']] for a in ['base', 'cand']}
assert summary['killed'] == [len(kill_names[a]) for a in ['base', 'cand']]
kills = []
semantic_fields = ['status', 'objective', 'bound', 'nodes', 'load_time', 'solver_time', 'rc', 'killed']
for name in sorted(set(kill_names['base']) | set(kill_names['cand'])):
    tuples = [{k: data[name, a]['record'].get(k) for k in semantic_fields}
              for data in [raw, prior] for a in ['base', 'cand']]
    kills.append({'instance': name, 'base': compact(raw[name, 'base']), 'cand': compact(raw[name, 'cand']),
                  'same_semantic_tuple_as_prior_both_arms': all(t == tuples[0] for t in tuples)})
unverified = [{'instance': n, 'reference': {k: refs[n][k] for k in ['objsense', 'primalbound', 'dualbound']},
               'base': compact(raw[n, 'base']), 'cand': compact(raw[n, 'cand'])}
              for n in sorted(names) if any(raw[n, a]['class'] == 'unverified' for a in ['base', 'cand'])]
flips = [{'instance': n, 'base': compact(raw[n, 'base']), 'cand': compact(raw[n, 'cand']),
          'borderline': any(raw[n, a]['class'] in FINISHED and raw[n, a]['record']['wall'] > 55 for a in ['base', 'cand'])}
         for n in gained + lost]
severe = []
for name in sorted(names):
    b, c = raw[name, 'base'], raw[name, 'cand']
    bw, cw = b['record']['wall'], c['record']['wall']
    if cw > 2 * bw and cw - bw > 5:
        severe.append({'instance': name, 'base': compact(b), 'cand': compact(c), 'ratio': cw / bw, 'delta': cw - bw})
versions = collections.Counter((r['record'].get('discopt_version'), r['record'].get('milp_concurrent_cross'))
                              for r in raw.values() if not r['record']['killed'])
expected = {'base': {'limit': 1004, 'solved': 604, 'unverified': 1}, 'cand': {'limit': 1004, 'solved': 604, 'unverified': 1}}
assert counts == expected and not wrong['base'] and not wrong['cand'] and not errors['base'] and not errors['cand']
assert not issues and not gained and not lost and not severe
assert kill_names['base'] == kill_names['cand'] and len(kill_names['base']) == 4
assert all(item['same_semantic_tuple_as_prior_both_arms'] for item in kills)
assert versions == {('0.9.1.dev0', '0'): 3210}
assert [r['instance'] for r in unverified] == ['ball_mk4_15']
assert all(raw[n, 'base']['class'] == raw[n, 'cand']['class'] for n in names)

paths = [binding_path, PACKET / 'manifest.json', PACKET / 'affected.txt', READY, REF, BASE_CSV, PRIOR, PRIOR.with_name('run.json')]
paths += [DOWNLOAD / name for name in ['run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl']]
copies = {}
for name in ['run.json', 'summary.json', 'instances.csv', 'report.md']:
    assert (DOWNLOAD / name).read_bytes() == (REPORT / name).read_bytes()
    copies[str(REPORT / name)] = sha(REPORT / name)
result = {
    'scope': 'Independent measured-harness scalar classification/process audit; no paired-limit judgment, source review or recommendation.',
    'reviewer': '/root/heuristic_scope_audit/resource_raw_classification',
    'run': RUN_ID, 'candidate': CANDIDATE, 'baseline': BASELINE, 'cand_opts': 'DISCOPT_RESOURCE_BAND=1',
    'frozen_predecision_binding_sha256': BINDING_HASH, 'manifest_sha256': MANIFEST_HASH,
    'harness': {'commit': HARNESS, 'bench_py_sha256': hashlib.sha256(code_bytes).hexdigest(),
                'executed_helpers_only': sorted(helper_names), 'constants': constants,
                'measured_reference_pin': pins['instancedata.csv'],
                'measured_pin_file_sha256': hashlib.sha256(pin_bytes).hexdigest(),
                'measured_full_set_sha256': hashlib.sha256(full_bytes).hexdigest(),
                'new_scheduling_object_not_used': True},
    'checks': {'all_3218_raw_classes_match_CSV': True, 'all_CSV_scalar_fields_match_raw': True,
               'all_summary_counts_wrong_gain_loss_match': True, 'one_record_per_name_arm': True,
               'all_1609_names_equal_measured_full_set': True, 'all_classes_equal_between_arms': True,
               'frozen_inputs_match_except_explicit_readiness_metadata': True,
               'empty_official_cohort_preserved': True},
    'declaration_ready_metadata_delta': {
        'frozen_git_source': '0dad40abd5b07dc0d8706b65ec9188f829a4fb65:report/data/discopt-resource-band/declaration/ready.json',
        'frozen_bytes_sha256': hashlib.sha256(old_decl_ready).hexdigest(),
        'current_file_sha256': sha(decl_ready), 'all_existing_fields_unchanged': True,
        'exact_added_fields': ready_additions,
        'limit': 'This declaration readiness file acquired only publication metadata. The original exact bytes remain in Git; no source, approval, option or cohort changed.'},
    'classification': {'counts': counts, 'wrong': wrong, 'errors': errors, 'unverified': unverified},
    'baseline_identity': {'prior_retained_raw': str(PRIOR), 'all_1609_base_raw_objects_identical': True,
                          'all_base_CSV_fields_identical_to_selfcomparison_base_arm': True,
                          'limit': 'Original frozen self-run raw is not separately present locally. This is equality to retained reused-base records, not to the independently measured self-run candidate arm.'},
    'process': {'issues': issues, 'rc_killed_counts': process, 'status_counts': status,
                'kills': kills, 'new_kill_names': sorted(set(kill_names['cand']) - set(kill_names['base'])),
                'nonkilled_version_concurrent_markers': [{'discopt_version': v, 'milp_concurrent_cross': m, 'count': n} for (v, m), n in versions.items()],
                'version_limit': 'The generic package version is not an exact source identity; run.json binds the build and candidate.'},
    'finished_flips': {'gained': gained, 'lost': lost, 'details': flips},
    'severe_actual_wall': {'rule': 'cand.wall>2*base.wall AND cand.wall-base.wall>5 seconds across all1609 exact wall pairs, no limit-time replacement', 'instances': severe},
    'input_sha256': {str(p): sha(p) for p in paths}, 'report_copy_sha256': copies,
    'script_sha256': sha(Path(__file__)),
    'command': f'python3 {Path(__file__).resolve()}',
    'limits': ['No solver, test, feature-source, remote/server or shared-report action.',
               'Scalar record checks do not independently validate returned point vectors or identify server feature activation.',
               'No timing-noise, overhead, unique-cause or default recommendation follows from this audit.',
               'Parent owns paired-limit quality/cohort interpretation; root owns CSV/meta and final judgment.',
               'New immutable root metric snapshot is not an input to this independent receipt.']}
json_path = OUT / 'classification-independent.json'
with json_path.open('x') as stream:
    json.dump(result, stream, indent=2)
    stream.write('\n')

md = ['# Discopt resource-band: independent classification and process audit', '',
      'All 3218 raw classifications and every CSV scalar field agree. Both arms retain 604 reference-verified solved cases, one unverified infeasibility result and 1004 limits. There are no wrong/error cases, finished gains/losses, new process anomalies or actual-wall slowdowns exceeding both twice the baseline and five additional seconds. This audit makes no recommendation.', '',
      f'Run `{RUN_ID}` measures `{CANDIDATE}` against `{BASELINE}` with `DISCOPT_RESOURCE_BAND=1`. The preserved metadata names `full`, 60 seconds, 48 workers pinned to CPUs 0–47, empty base options and the reused baseline run40441271447. The exact frozen binding `{BINDING_HASH}` and manifest `{MANIFEST_HASH}` remain intact. External readiness may add dispatch/completion metadata. The declared official cohort remains empty; constructed activation inputs are separate local qualification.', '',
      'The declaration readiness file acquired exactly three publication-only fields: publication_status=prepared, its declaration path, and existing_pr_requires_head_and_body_update=false. All earlier fields are unchanged. Its original frozen bytes, hash90c47e47…, remain in Git commit0dad40abd5b07dc0d8706b65ec9188f829a4fb65; the current hash is baef4974…. This explicit delta changes no source, approval, option, cohort or measurement. The JSON receipt records both hashes and exact fields.', '',
      f'Only pure scalar checker functions from measured Git object `{HARNESS}:bench.py` were executed. The newer scheduling object was not used. The pinned reference CSV and full instance set are read from that measured object. All 1609 names have exactly one record per arm. The four preserved report files equal their downloaded copies byte for byte.', '',
      f'Raw records: [results.jsonl]({DOWNLOAD / "results.jsonl"}), SHA-256 `{RAW_HASH}`. [The JSON receipt]({json_path}) retains exact input hashes, raw anchors and all checks.', '',
      '## Reference gate and baseline identity', '',
      'There is no wrong or error case in either arm. The one unchanged unverified result is ball_mk4_15: infeasible, zero nodes, return code zero, not killed, and no objective or bound. The pinned reference has no primal value and finite dual58.828859, so it does not independently establish infeasibility. The unverified class must remain distinct from a reference-verified solve.', '']
for item in unverified:
    md += [f'Unverified raw anchors: base {anchor(item["base"]["raw_line"])}; candidate {anchor(item["cand"]["raw_line"])}.', '']
md += [f'All1609 reused base raw objects exactly equal the retained prior [count-forest raw records]({PRIOR}). Every base CSV field equals the first arm of the original frozen self-comparison. The original frozen self-run raw is not separately present locally; no equality claim is made about its independently measured second arm.', '',
       '## Process outcomes', '',
       'Each arm has1605 return-code-zero, non-killed records and the same four hard kills with return code−9. Numeric fields are finite when present; times are nonnegative and node counts are nonnegative integers. Optimal status has an objective and bound; infeasible status has no incumbent. No killed record is finished, and no reported bound cuts its incumbent beyond the measured scalar tolerance.', '',
       '| Parsed status | Base | Candidate |', '| --- | ---: | ---: |']
for s in ['optimal', 'infeasible', 'feasible', 'time_limit', 'None']:
    md.append(f'| {s} | {status["base"].get(s, 0)} | {status["cand"].get(s, 0)} |')
md += ['', '| Killed instance | Actual wall, base → candidate | Raw anchors |', '| --- | ---: | --- |']
for item in kills:
    b, c = item['base'], item['cand']
    md.append(f'| {item["instance"]} | {b["record"]["wall"]:.9f} → {c["record"]["wall"]:.9f} | {anchor(b["raw_line"])} / {anchor(c["raw_line"])} |')
md += ['', 'All four kill semantic tuples match both arms of the prior retained run: absent status, objective, bound, nodes, load time and solver time; return code−9; killed=true. Their actual elapsed times remain visible. All3210 non-killed records report discopt_version0.9.1.dev0 and milp_concurrent_cross0. Those markers do not establish an exact runtime source SHA.', '',
       '## Finished flips and actual-wall scan', '',
       'Every instance retains its classification. No finished flip or borderline flip exists. The severe-slowdown scan uses all1609 precise raw wall pairs, including killed and limited records, without replacing their times by60. No pair satisfies both candidate_wall>2*base_wall and candidate_wall−base_wall>5. Other elapsed-time increases and paired-limit quality remain the parent audit’s responsibility; this absence is not a zero-overhead, random-noise or causal claim.', '',
       'The report artifacts do not contain point vectors, feature route, refusal trace or hook timing. Classification agreement is not an independent feasibility certificate for every point, nor an activation trace for this feature. No local activation or OFF-check runner was executed by this audit.', '',
       f'Reproduction: `python3 {Path(__file__).resolve()}`. The script refuses to overwrite its frozen JSON and Markdown receipts; use a fresh output destination to reproduce. Script SHA-256 `{sha(Path(__file__))}`. No solver, test, feature-source, remote/server or shared-report action was performed.', '']
with (OUT / 'classification-independent.md').open('x') as stream:
    stream.write('\n'.join(md))
print(json.dumps({'counts': counts, 'wrong': wrong, 'errors': errors, 'gained': gained, 'lost': lost,
                  'severe_actual_wall': severe, 'process_issues': issues,
                  'files': {str(p): sha(p) for p in [json_path, OUT / 'classification-independent.md', Path(__file__)]}}, indent=2))
