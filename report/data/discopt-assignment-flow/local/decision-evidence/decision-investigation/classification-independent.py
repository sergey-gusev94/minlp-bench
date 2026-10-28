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
PACKET = Path('/home/sgusev/work/minlp-campaign/assignment-flow/discopt')
OUT = PACKET / 'decision-investigation'
RUN_ID = '40604050344'
DOWNLOAD = Path('/home/sgusev/work/minlp-campaign/downloads') / RUN_ID / ('bench-' + RUN_ID)
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-assignment-flow') / RUN_ID
PRIOR = Path('/home/sgusev/work/minlp-campaign/downloads/40593625949/bench-40593625949/results.jsonl')
BASE_CSV = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/discopt-baseline/40441271447/instances.csv')
REF = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
READY = Path('/home/sgusev/work/minlp-campaign/ready/discopt-assignment-flow.json')
CANDIDATE = '799ba42248d473407090c14c63677e9044035be9'
BASELINE = '8740242d1688072bd9b444cc106a5b2370ccad86'
BINDING_HASH = '90f20c0c6e459801402fc9995c2cb4dcaefa741c22aaf90b9a38b8e6350f76d5'
MANIFEST_HASH = '520b6b047b0d249d881f2e32d113d2f563fd03a1dc07274a67763e7bcea1362c'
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
metadata_changes = []
for path, expected in binding['sha256'].items():
    actual = sha(Path(path))
    if actual != expected:
        if Path(path) == READY:
            kind = 'live readiness advanced with dispatch/completion metadata'
        elif Path(path).name == 'ready.json':
            assert actual == binding['sha256'][str(READY)]
            kind = 'declaration ready snapshot now equals the approved live-ready hash already bound before measurement'
        else:
            raise AssertionError(('unexpected frozen metadata change', path, expected, actual))
        metadata_changes.append({'path':path,'predecision_sha256':expected,'current_sha256':actual,'classification':kind})
ready = json.loads(READY.read_text())
run = json.loads((DOWNLOAD / 'run.json').read_text())
summary = json.loads((DOWNLOAD / 'summary.json').read_text())
assert binding['candidate'] == manifest['commit'] == ready['commit'] == run['arms']['cand']['sha'] == CANDIDATE
assert binding['baseline'] == manifest['baseline'] == ready['baseline'] == run['arms']['base']['sha'] == BASELINE
assert run['arms']['cand']['opts'] == {'DISCOPT_ASSIGNMENT_FLOW': '1'} and run['arms']['base']['opts'] == {}
assert binding['cand_opts'] == manifest['cand_opts'] == 'DISCOPT_ASSIGNMENT_FLOW=1'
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
assert len(kill_names['base']) == 4 and len(kill_names['cand']) == 3 and summary['killed'] == [4, 3]
new_kills = sorted(set(kill_names['cand']) - set(kill_names['base']))
removed_kills = sorted(set(kill_names['base']) - set(kill_names['cand']))
assert new_kills == [] and removed_kills == ['watercontamination0202']
kills = []
for name in sorted(set(kill_names['base']) | set(kill_names['cand'])):
    fields = ['status', 'objective', 'bound', 'nodes', 'load_time', 'solver_time', 'rc', 'killed']
    assert {k: raw[(name,'base')]['record'].get(k) for k in fields} == {k: prior[(name,'base')]['record'].get(k) for k in fields}
    if name not in removed_kills:
        assert {k: raw[(name,'base')]['record'].get(k) for k in fields} == {k: raw[(name,'cand')]['record'].get(k) for k in fields}
    else:
        candidate = raw[(name,'cand')]
        assert candidate['class'] == 'limit' and candidate['record']['status'] == 'time_limit' and candidate['record']['rc'] == 0 and not candidate['record']['killed']
        assert candidate['record']['objective'] is None and candidate['record']['bound'] is None and candidate['record']['nodes'] == 0
    kills.append({'instance': name, 'base': small(raw[(name,'base')]), 'cand': small(raw[(name,'cand')]), 'kill_status_changed': name in removed_kills})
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
assert nonkilled_versions == {('0.9.1.dev0', '0'): 3211}
assert all(raw[(name, 'base')]['class'] == raw[(name, 'cand')]['class'] for name in names)


# Only frozen packet metadata is read; source proof and local qualification stay closed.
assert manifest['affected_instances'] == binding['affected_instances'] == []
assert (PACKET/'affected.txt').read_bytes() == b''
paths = [binding_path, PACKET/'manifest.json', PACKET/'affected.txt', PACKET/'affected.json', READY, REF, BASE_CSV, PRIOR, PRIOR.with_name('run.json'), ROOT/'data/minlplib.sha256', ROOT/'sets/full.txt']
paths += [Path(x) for x in binding['sha256']]
paths += [DOWNLOAD/name for name in ['run.json','summary.json','instances.csv','report.md','results.jsonl']]
hashes = {str(p): sha(p) for p in paths}
copy_hashes = {}
for name in ['run.json','summary.json','instances.csv','report.md']:
    assert (DOWNLOAD/name).read_bytes() == (REPORT/name).read_bytes()
    copy_hashes[str(REPORT/name)] = sha(REPORT/name)
result = {
    'scope': 'Independent scalar classification/process audit; no source/proof/local qualification reopening, paired-limit judgment or recommendation.',
    'run': RUN_ID, 'candidate': CANDIDATE, 'baseline': BASELINE, 'cand_opts': 'DISCOPT_ASSIGNMENT_FLOW=1',
    'predecision_binding_sha256': BINDING_HASH, 'manifest_sha256': MANIFEST_HASH, 'predecision_binding_unchanged': True,
    'frozen_source_manifest_cohort_hashes_match': True, 'metadata_hash_changes': metadata_changes,
    'declared_official_cohort': [], 'constructed_activation_is_separate_and_not_rerun': True,
    'harness_commit': run['bench_commit'], 'pure_helpers_AST_match_current_local': True, 'pinned_reference_hash_matches': True,
    'classification': {'records':3218, 'names':1609, 'one_name_arm_record':True, 'name_set_equals_full':True, 'all_CSV_classes_match':True, 'summary_counts_wrong_gain_loss_match':True, 'all_per_instance_classes_equal_between_arms':True, 'counts':counts, 'finished_classes':sorted(FINISHED), 'finished_counts':[605,605], 'wrong':wrong, 'error':errors, 'unverified':unverified},
    'baseline_identity': {'retained_prior_raw':str(PRIOR), 'all_1609_base_raw_objects_equal':True, 'baseline_selfcomparison_CSV':str(BASE_CSV), 'all_current_base_CSV_fields_equal_its_base_arm':True, 'limit':'Original40441271447 raw is not separately present locally. Equality is to previously retained reused-base objects. No equality claim is made for the second self-comparison arm.'},
    'process': {'rc_killed_counts':process, 'status_counts':status_counts, 'issues':issues, 'checks':['finite numeric fields','nonnegative load/solver/wall times','nonnegative integral nodes','no nonzero rc terminal status','no killed finished solve','optimal objective/bound present','infeasible no incumbent','no nonkilled nonzero rc','reported bound does not cut reported incumbent beyond scalar tolerance'], 'kill_pairs':kills, 'kill_names':kill_names, 'new_kill_names':new_kills, 'removed_kill_names':removed_kills, 'nonkilled_version_and_concurrent_marker':{'discopt_version':'0.9.1.dev0','milp_concurrent_cross':'0','count':3211}, 'version_limit':'Generic version is not an exact source SHA; run.json binds candidate/build.'},
    'finished_flips':{'gained':gained,'lost':lost},
    'severe_actual_wall':{'rule':'cand.wall>2*base.wall AND cand.wall-base.wall>5 seconds on all 1609 precise actual pairs, without replacing limits/kills by60', 'instances':severe},
    'input_sha256':hashes, 'preserved_report_copies_sha256':copy_hashes,
    'commands':[f'python3 {Path(__file__).resolve()}',f'git show {run["bench_commit"]}:bench.py (read-only local subprocess; execute only pure AST-selected helpers)'],
    'audit_script_sha256':sha(Path(__file__)), 'independent_checker':'/root/scip_boolean/report_spotcheck/reference_audit',
    'limits':['No solver, test suite, feature-source/proof, remote/server or shared-report action; new audit files only.','No recommendation or final protocol judgment.','Scalar summaries do not independently certify point feasibility or identify feature activation.','Wall/node observations do not identify overhead, timing noise or causation.','Parent owns paired-limit quality and cohort/source-opportunity metadata; root owns publication and final judgment.','Future root metric snapshots are not inputs.']
}
json_path = OUT/'classification-independent.json'
with json_path.open('x') as stream:
    json.dump(result,stream,indent=2);stream.write('\n')
md = ['# Discopt assignment flow: independent classification and process audit','',
      'All 3218 classifications match the preserved CSV and summary. Both arms retain 604 solved, one unverified and 1004 limited instances, with zero wrong and zero error cases. Finished counts remain 605→605, with no per-instance class change or finished gain/loss. Process kills fall from four to three; the changed instance remains limited. No new process anomaly appears. This receipt makes no recommendation.','',
      f'Run `{RUN_ID}` binds candidate `{CANDIDATE}` against baseline `{BASELINE}`, with `DISCOPT_ASSIGNMENT_FLOW=1`, the full 1609-instance set, a 60-second limit and 48 workers. Baseline data are reused from 40441271447, measured on 2026-10-27T00:07:36.205065; the candidate ran 20:28–20:51 later that day. These are not simultaneous paired measurements. Predecision binding SHA-256 `{BINDING_HASH}` and manifest SHA-256 `{MANIFEST_HASH}` remain unchanged. Manifest, cohort and measured source/options match the frozen binding. Readiness metadata changes are recorded separately below.','',
      'The declaration ready snapshot changed from prebound SHA c4e897809a63fae7f8500c4ce5b84f762d7187d5e116e9b580106dbd63c4c7a8 to SHA 37f4a369c4be85fbf3e5578693f0dd61c5231487b4522ec0c64852059b86d87a. The latter is exactly the approved live-ready file hash already bound before measurement. The live-ready file now also records dispatch/completion metadata. Candidate, baseline, options and cohort are unchanged. This audit records the refresh without rewriting either snapshot or the predecision binding.', '',
      'The original official cohort is empty and remains empty. Constructed activation evidence stays separate from the official set, and no source proof or local qualification was reopened for this audit.','',
      f'Raw artifact: [results.jsonl]({DOWNLOAD/"results.jsonl"}), SHA-256 `{sha(DOWNLOAD/"results.jsonl")}`. There is exactly one record per name/arm for all 1609 frozen full-set names. All four preserved report files match the download byte for byte. [The JSON receipt]({json_path}) records input hashes and raw anchors.','',
      'The pure classifier helpers from the run harness match the current local helpers by AST. Pinned MINLPLib reference data match the repository hash. Reclassification reproduces every CSV class, summary count, empty wrong list and empty gain/loss list. There is no inherited or new wrong/error case to adjudicate.','',
      'The sole unverified instance is ball_mk4_15 in both arms: infeasible with rc=0, nonkilled, zero nodes and absent objective/bound. Its reference has no primal value and finite dual 58.828859, so external infeasibility is not marked. The unchanged class remains unverified rather than reference-verified solved.','']
u=unverified[0]
md += [f'Unverified raw anchors: base {anchor(u["base"]["raw_line"])}; candidate {anchor(u["cand"]["raw_line"])}.','',
       f'All 1609 baseline raw objects exactly equal the reused-base objects retained in the prior binary-count-forest artifact [results.jsonl]({PRIOR}), SHA-256 `{sha(PRIOR)}`. All current base CSV fields—class, status, rounded time, objective, bound, gap and nodes—also match the first frozen 40441271447 self-comparison arm. Original baseline raw is not separately available locally; the raw identity claim is to retained reused-base objects. No equality is claimed for the independently measured second self-comparison arm.','',
       '## Process outcomes','',
       'The baseline has 1605 rc=0/nonkilled records and four rc=−9/killed records. The candidate has 1606 rc=0/nonkilled records and three rc=−9/killed records. Numeric fields are finite when present; load/solver/wall times are nonnegative and node counts are nonnegative integers. No nonzero return code has a terminal status, no killed solve is finished, optimal records have objective and bound, and infeasible records have no incumbent. No reported bound cuts its reported incumbent beyond the scalar tolerance.','',
       '| Parsed status | Base | Candidate |','| --- | ---: | ---: |']
for status in ['optimal','infeasible','feasible','time_limit','None']:
    md.append(f'| {status} | {status_counts["base"].get(status,0)} | {status_counts["cand"].get(status,0)} |')
md += ['','Feasible and time_limit statuses remain within the limited class. All 3211 nonkilled records report discopt_version=0.9.1.dev0 and milp_concurrent_cross=0. Those generic markers do not prove an exact source SHA; the validated run/build metadata supplies the source binding.','',
       '| Instance killed in at least one arm | Status / class, base → candidate | Wall seconds, base → candidate | Raw anchors |','| --- | --- | ---: | --- |']
for item in kills:
    b,c=item['base'],item['cand']
    md.append(f'| `{item["instance"]}` | {b["status"]}/{b["class"]} → {c["status"]}/{c["class"]} | {b["wall"]:.9f} → {c["wall"]:.9f} | {anchor(b["raw_line"])} / {anchor(c["raw_line"])} |')
md += ['','Watercontamination0202 changes from a hard kill to a normal rc=0 time_limit return: candidate objective/bound remain absent, nodes 0, load 5.582817878 seconds, solver 61.140293906 seconds and wall 68.421329126 seconds. Both arms are limited, so this is not a finished gain. The three shared kills have absent terminal status/objective/bound/nodes/load/solver time and rc=−9/killed=true; their semantic fields agree. There is no new killed instance. Actual wall values remain visible without treating them as completed 60-second solves.','',
       '## Finished flips and severe slowdown check','',
       'There are no finished flips, including borderline flips. The scan used precise actual wall values on every one of 1609 pairs, including limits and kills: candidate_wall>2*base_wall AND candidate_wall-base_wall>5 seconds. It found no instance. No limited or killed wall value was replaced with 60 seconds for this check. This is not an assertion that all elapsed times are unchanged, and it attributes no timing noise, overhead, activation or cause.','',
       f'Reproduction command: `python3 {Path(__file__).resolve()}`. The script reads local `git show {run["bench_commit"]}:bench.py` and executes only pure fnum/tol/classify/gap helpers. It refuses to overwrite receipts; reproduce into a fresh evidence destination. Script SHA-256: `{sha(Path(__file__))}`. All inputs and preserved-copy hashes are in the JSON.','',
       'Independent reference_audit separately checked classifications, process outcomes, the changed kill, retained-baseline identity and artifact copies. No solver, test, feature-source/proof, remote/server or shared-report action was performed. Source policy was not reopened. Parent owns paired-limit quality and source-opportunity metadata; root owns metadata publication and final judgment. No future root metric snapshot is an input here.','']
text='\n'.join(md)
with (OUT/'classification-independent.md').open('x') as stream:
    stream.write(text)
print(json.dumps({'files':{str(p):sha(p) for p in [json_path,OUT/'classification-independent.md',Path(__file__)]},'counts':counts,'kill_counts':[len(kill_names[a]) for a in ['base','cand']],'gained':gained,'lost':lost,'severe_actual_wall':severe,'process_issues':issues},indent=2))
