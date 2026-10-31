#!/usr/bin/env python3
"""Read retained artifacts and create this audit's new evidence files only."""
import ast
import collections
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess

ROOT = Path('/home/sgusev/repo/minlp-bench')
PACKET = Path('/home/sgusev/work/minlp-campaign/integer-energy/scip')
OUT = PACKET / 'decision-investigation'
RUN_ID = '40581615311'
DOWNLOAD = Path('/home/sgusev/work/minlp-campaign/downloads') / RUN_ID / ('bench-' + RUN_ID)
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-integer-energy') / RUN_ID
PRIOR = Path('/home/sgusev/work/minlp-campaign/downloads/40540761157/bench-40540761157/results.jsonl')
BASECSV = Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-baseline/40077599340/instances.csv')
REFPATH = Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')
READY = Path('/home/sgusev/work/minlp-campaign/ready/scip-integer-energy.json')
EXPECTED_MANIFEST = '021a931a235a22bf0e4fb5e554a8a5254bd5d8212b16fd96dc33ca38208d4467'
PREPARED_READY_HASH = '3d6fd4a0ccb93656da4502617f56597cd98d9f7d56c735a794361f9bdaf555d4'
CANDIDATE = '9c08daddb3882bd4403ae370ff2480171a8a1e6b'
BASELINE = 'a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
OPTION = {'presolving/integerenergy/enabled': 'TRUE'}
FINISHED = {'solved', 'unverified'}
SEMANTIC = ['status', 'objective', 'bound', 'nodes', 'rc', 'killed']


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_csv(path, delimiter=','):
    with path.open() as stream:
        return {r['name' if delimiter == ';' else 'instance']: r for r in csv.DictReader(stream, delimiter=delimiter)}


def load_raw(path):
    result = {}
    for line, text in enumerate(path.read_text().splitlines(), 1):
        rec = json.loads(text)
        key = (rec['name'], rec['arm'])
        assert key not in result, ('duplicate', path, key)
        result[key] = {'line': line, 'record': rec}
    return result


def slim(item):
    rec = item['record']
    return {'raw_line': item['line'], 'class': item['class'], **{k: rec.get(k) for k in ['status', 'wall', 'solver_time', 'objective', 'bound', 'nodes', 'rc', 'killed']}}


def anchor(line):
    return f'[line {line}]({DOWNLOAD / "results.jsonl"}:{line})'


assert not (OUT / 'classification-independent.json').exists()
assert not (OUT / 'classification-independent.md').exists()
assert digest(PACKET / 'manifest.json') == EXPECTED_MANIFEST
manifest = json.loads((PACKET / 'manifest.json').read_text())
ready = json.loads(READY.read_text())
run = json.loads((DOWNLOAD / 'run.json').read_text())
summary = json.loads((DOWNLOAD / 'summary.json').read_text())
assert manifest['commit'] == ready['commit'] == run['arms']['cand']['sha'] == CANDIDATE
assert manifest['baseline'] == ready['baseline'] == run['arms']['base']['sha'] == BASELINE
assert run['arms']['cand']['opts'] == OPTION and run['arms']['base']['opts'] == {}
assert manifest['cand_opts'] == ready['cand_opts'] == 'presolving/integerenergy/enabled=TRUE'
assert ready['run_id'] == int(RUN_ID)
assert run['solver'] == 'scip' and run['set'] == 'full' and run['time_limit'] == 60 and run['workers'] == 48
assert run['base_reused_from']['run'].endswith('/40077599340-scip-full')
refs = read_csv(REFPATH, ';')
pins = dict(line.split()[::-1] for line in (ROOT / 'data/minlplib.sha256').read_text().splitlines())
assert digest(REFPATH) == pins['instancedata.csv']

# Extract and execute pure classification helpers; no benchmark entrypoint runs.
code = subprocess.check_output(['git', 'show', run['bench_commit'] + ':bench.py'], cwd=ROOT, text=True)
helper_names = {'fnum', 'tol', 'classify', 'gap'}
extract = lambda src: [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name in helper_names]
helpers = extract(code)
assert [ast.dump(n, include_attributes=False) for n in helpers] == [ast.dump(n, include_attributes=False) for n in extract((ROOT / 'bench.py').read_text())]
ns = {'math': math, 'ATOL': 1e-6, 'RTOL': 1e-4}
exec(compile(ast.Module(body=helpers, type_ignores=[]), 'pinned-pure-checker', 'exec'), ns)
classify, tol, gap = ns['classify'], ns['tol'], ns['gap']
raw = load_raw(DOWNLOAD / 'results.jsonl')
prior = load_raw(PRIOR)
csvrows = read_csv(DOWNLOAD / 'instances.csv')
baseline_csv = read_csv(BASECSV)
full_names = {line.strip() for line in (ROOT / 'sets/full.txt').read_text().splitlines() if line.strip() and not line.startswith('#')}
assert len(raw) == 3218 and len(csvrows) == 1609
assert set(csvrows) == full_names
assert set(raw) == {(name, arm) for name in full_names for arm in ['base', 'cand']}
for (name, arm), item in raw.items():
    item['class'] = classify(item['record'], refs[name])
    assert item['class'] == csvrows[name][arm + '_class']
for key, item in prior.items():
    item['class'] = classify(item['record'], refs[key[0]])
assert all(item['record'] == prior[key]['record'] for key, item in raw.items() if key[1] == 'base')
counts = {arm: dict(collections.Counter(item['class'] for (name, a), item in raw.items() if a == arm)) for arm in ['base', 'cand']}
for cls in ['solved', 'unverified', 'limit', 'wrong', 'error']:
    assert summary['classes'][cls] == [counts[arm].get(cls, 0) for arm in ['base', 'cand']]
wrong = sorted({name for (name, arm), item in raw.items() if item['class'] == 'wrong'})
errors = sorted({name for (name, arm), item in raw.items() if item['class'] == 'error'})
assert wrong == summary['wrong']
expected_wrong = sorted(['emfl050_5_5', 'ex7_3_5', 'hybriddynamic_fixedcc', 'hybriddynamic_varcc', 'sepasequ_convent'])
expected_errors = sorted(['ann_compressor_tanh', 'ann_cumene_tanh', 'ann_fermentation_tanh', 'ann_peaks_tanh', 'fuzzy', 'batchs201210m', 'wastewater12m2'])
assert wrong == expected_wrong and errors == expected_errors

# Check process fields independently of reference classification.
process_issues = []
for (name, arm), item in raw.items():
    rec = item['record']
    for field in ['wall', 'solver_time', 'objective', 'bound', 'nodes']:
        value = rec.get(field)
        if value is not None and (not isinstance(value, (float, int)) or not math.isfinite(value)):
            process_issues.append([name, arm, 'nonfinite/nonnumeric', field])
    if rec['wall'] < 0 or (rec.get('solver_time') is not None and rec['solver_time'] < 0):
        process_issues.append([name, arm, 'negative time'])
    if rec.get('nodes') is not None and (rec['nodes'] < 0 or not float(rec['nodes']).is_integer()):
        process_issues.append([name, arm, 'invalid nodes'])
    if rec['rc'] != 0 and rec.get('status') is not None:
        process_issues.append([name, arm, 'nonzero rc with terminal status'])
    if rec['killed'] and (rec['rc'] != -9 or item['class'] in FINISHED):
        process_issues.append([name, arm, 'kill/return code/finished mismatch'])
    if rec.get('status') == 'optimal' and (rec.get('objective') is None or rec.get('bound') is None):
        process_issues.append([name, arm, 'optimal missing value'])
    if rec.get('status') == 'infeasible' and rec.get('objective') is not None:
        process_issues.append([name, arm, 'infeasible with incumbent'])
    if not rec['killed'] and rec['rc'] != 0 and item['class'] != 'error':
        process_issues.append([name, arm, 'nonzero rc nonerror'])
assert not process_issues
process_counts = {arm: [{'rc': rc, 'killed': killed, 'count': count} for (rc, killed), count in sorted(collections.Counter((v['record']['rc'], v['record']['killed']) for (n, a), v in raw.items() if a == arm).items())] for arm in ['base', 'cand']}

# Preserve all inherited gate cases and the exact reason for each error.
gates = []
for name in sorted(wrong + errors):
    items = [raw[(name, a)] for a in ['base', 'cand']] + [prior[(name, a)] for a in ['base', 'cand']]
    tuples = [{k: item['record'].get(k) for k in SEMANTIC} for item in items]
    assert all(value == tuples[0] for value in tuples)
    for arm in ['base', 'cand']:
        for field in ['class', 'status', 'objective', 'bound', 'nodes']:
            assert baseline_csv[name][arm + '_' + field] == csvrows[name]['base_' + field]
    ref = refs[name]
    item = {'instance': name, 'class': raw[(name, 'cand')]['class'], 'reference': {k: ref[k] for k in ['objsense', 'primalbound', 'dualbound']}, 'semantic_fields': tuples[0], 'unchanged_current_and_prior_both_arms': True, 'baseline_self_comparison_both_arms_same_retained_fields': True, 'raw_lines': {a: raw[(name, a)]['line'] for a in ['base', 'cand']}, 'prior_raw_lines': {a: prior[(name, a)]['line'] for a in ['base', 'cand']}}
    if item['class'] == 'wrong':
        obj, bnd = tuples[0]['objective'], tuples[0]['bound']
        pb, db = float(ref['primalbound']), float(ref['dualbound'])
        sgn = -1 if ref['objsense'] == 'max' else 1
        item['numeric_gate'] = {'signed_bound_minus_primal': sgn * (bnd - pb), 'primal_tolerance': tol(pb), 'signed_dual_minus_objective': sgn * (db - obj), 'dual_tolerance': tol(db), 'trigger': 'bound cuts known primal / claimed optimum worse' if sgn * bnd > sgn * pb + tol(pb) else 'objective better than reference dual'}
    else:
        if 'tanh' in name:
            signature = 'unsupported: tanh'
        elif name == 'fuzzy':
            signature = 'unsupported: vararg expression'
        else:
            signature = 'SCIP Error (-6): error in LP solver'
            node, lp = (688, 2021) if name == 'batchs201210m' else (1616, 8016)
            item['failure_location'] = {'node': node, 'LP': lp}
            assert all(f'(node {node})' in x['record'].get('output_tail', '') and f'LP {lp}' in x['record'].get('output_tail', '') for x in items)
        assert all(signature in x['record'].get('output_tail', '') for x in items)
        item['same_error_signature_all_four_records'] = signature
    gates.append(item)

# Kills are limits even when all terminal parsed fields are absent.
killed_names = {arm: sorted(name for (name, a), item in raw.items() if a == arm and item['record']['killed']) for arm in ['base', 'cand']}
assert killed_names['base'] == killed_names['cand']
assert len(killed_names['base']) == 6 and summary['killed'] == [6, 6]
kills = []
for name in killed_names['base']:
    tuples = [{k: store[(name, arm)]['record'].get(k) for k in SEMANTIC} for store in [raw, prior] for arm in ['base', 'cand']]
    assert all(value == tuples[0] for value in tuples)
    kills.append({'instance': name, 'semantic_fields': tuples[0], 'base': slim(raw[(name, 'base')]), 'cand': slim(raw[(name, 'cand')]), 'same_semantic_fields_current_and_prior_both_arms': True})

# Use precise actual wall values, without charging limits at 60 s, for slowdown scanning.
names = sorted(full_names)
gained = [name for name in names if raw[(name, 'cand')]['class'] in FINISHED and raw[(name, 'base')]['class'] not in FINISHED]
lost = [name for name in names if raw[(name, 'base')]['class'] in FINISHED and raw[(name, 'cand')]['class'] not in FINISHED]
assert gained == summary['gained'] and lost == summary['lost']
flips = []
for name in gained + lost:
    base, cand = raw[(name, 'base')], raw[(name, 'cand')]
    b, c = base['record'], cand['record']
    ref = refs[name]
    pb, db = ns['fnum'](ref['primalbound']), ns['fnum'](ref['dualbound'])
    sgn = -1 if ref['objsense'] == 'max' else 1
    flips.append({'instance': name, 'direction': 'gain' if name in gained else 'loss', 'reference': {k: ref[k] for k in ['objsense', 'primalbound', 'dualbound']}, 'base': slim(base), 'cand': slim(cand), 'borderline': any(x['class'] in FINISHED and x['record']['wall'] > 55 for x in [base, cand]), 'same_incumbent': b['objective'] == c['objective'], 'actual_wall_delta': c['wall'] - b['wall'], 'actual_wall_ratio': c['wall'] / b['wall'], 'node_delta': c['nodes'] - b['nodes'] if b['nodes'] is not None and c['nodes'] is not None else None, 'candidate_relative_final_gap': gap(c['objective'], c['bound']) if c['objective'] is not None and c['bound'] is not None else None, 'candidate_reference_checks': {'signed_bound_minus_known_primal': sgn * (c['bound'] - pb) if c['bound'] is not None and pb is not None else None, 'primal_tolerance': tol(pb) if pb is not None else None, 'signed_dual_minus_incumbent': sgn * (db - c['objective']) if db is not None and c['objective'] is not None else None, 'dual_tolerance': tol(db) if db is not None else None}})
severe = []
for name in names:
    b, c = raw[(name, 'base')], raw[(name, 'cand')]
    bw, cw = b['record']['wall'], c['record']['wall']
    if cw > 2 * bw and cw - bw > 5:
        severe.append({'instance': name, 'base': slim(b), 'cand': slim(c), 'actual_wall_ratio': cw / bw, 'actual_wall_delta': cw - bw})
assert severe == []
affected = (PACKET / 'affected.txt').read_text().split()
assert affected == manifest['affected_subset']['instances'] and len(affected) == 6
cohort = [{'instance': name, 'reference': {k: refs[name][k] for k in ['objsense', 'primalbound', 'dualbound']}, 'base': slim(raw[(name, 'base')]), 'cand': slim(raw[(name, 'cand')])} for name in affected]

# Qualification is existing evidence, inspected and reused rather than rerun.
qualification = json.loads((PACKET / 'local-evidence.json').read_text())
assert qualification['cand_opts'] == manifest['cand_opts']
assert set(qualification['targets']) == set(affected)
assert all(v['activated'] and v['result']['nodes'] == 0 and v['result']['status'] == 'problem is solved [infeasible]' for v in qualification['targets'].values())
assert len(qualification['off_check']) == 5
assert all(len(values) == 4 and all(v['result'] == values[0]['result'] and not v['activated'] for v in values) for values in qualification['off_check'].values())
qualification_summary = {'source': str(PACKET / 'local-evidence.json'), 'target_count': 6, 'target_activation_and_infeasible_zero_nodes_all': True, 'offcheck_models': list(qualification['off_check']), 'four_result_records_per_model_equal_including_all_recorded_LP_iteration_categories': True, 'rerun': False}

# Hash every input used and verify that preserved report copies are byte-identical.
input_paths = [PACKET / x for x in ['manifest.json', 'affected.txt', 'local-evidence.json', 'review-independent.md', 'review-gpt-6.1-sol.md']]
input_paths += [READY, REFPATH, ROOT / 'data/minlplib.sha256', ROOT / 'sets/full.txt', BASECSV, PRIOR]
input_paths += [DOWNLOAD / x for x in ['run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl']]
inputs = {str(p): digest(p) for p in input_paths}
copies = {}
for name in ['run.json', 'summary.json', 'instances.csv', 'report.md']:
    assert (REPORT / name).read_bytes() == (DOWNLOAD / name).read_bytes()
    copies[str(REPORT / name)] = digest(REPORT / name)
result = {
    'audit': 'Independent native SCIP integer-energy classification/process audit',
    'run_id': RUN_ID,
    'reviewer': '/root/scip_boolean/report_spotcheck',
    'independent_gate_checker': '/root/scip_boolean/report_spotcheck/reference_audit',
    'binding': {'candidate': CANDIDATE, 'baseline': BASELINE, 'cand_opts': OPTION, 'manifest_sha256_matches_predecision_binding': EXPECTED_MANIFEST, 'prepared_ready_sha256': PREPARED_READY_HASH, 'current_ready_sha256': digest(READY), 'note': 'Readiness metadata may advance from queued to completed; fixed manifest, source SHA and option bindings remain unchanged.', 'runtime_source_provenance': 'run.json binds the exact candidate and build; retained error output headers report NoGitInfo, so no extra runtime Git-hash assertion is made.'},
    'checker': {'harness_commit': run['bench_commit'], 'pure_helpers': sorted(helper_names), 'AST_matches_current_local_helpers': True, 'reference_sha256_matches_pin': True, 'reference_tolerance': '1e-6 + 1e-4*max(1,abs(reference))', 'maximization_negated_before_check': True},
    'all_records': {'raw_count': 3218, 'distinct_names': 1609, 'one_record_per_name_arm': True, 'name_set_equals_frozen_full_set': True, 'all_csv_classes_match': True, 'summary_class_counts_and_wrong_gain_loss_lists_match': True, 'all_1609_base_raw_objects_equal_previously_preserved_reused_base': True, 'counts': counts},
    'process': {'per_arm': process_counts, 'issues': process_issues, 'checks': ['finite numeric fields', 'nonnegative wall/solver times', 'nonnegative integral node counts when present', 'no nonzero rc with terminal status', 'no killed finished class', 'optimal has objective and bound', 'infeasible has no incumbent', 'nonkilled nonzero rc classified error'], 'killed': kills},
    'inherited_wrong_error': gates,
    'new_wrong': [], 'new_error': [], 'new_killed_instances': [],
    'gain_loss': {'finished_classes': sorted(FINISHED), 'gains': gained, 'losses': lost, 'records': flips, 'clear_gains': [x['instance'] for x in flips if x['direction'] == 'gain' and not x['borderline']], 'clear_losses': [x['instance'] for x in flips if x['direction'] == 'loss' and not x['borderline']], 'borderline': [x['instance'] for x in flips if x['borderline']], 'severe_slowdown_test': 'actual cand.wall > 2*base.wall AND actual cand.wall-base.wall > 5 seconds; all 1609, no limit-time substitution', 'severe_slowdowns': severe},
    'affected_cohort_raw_records': cohort,
    'sole_unverified': {'instance': 'ball_mk4_15', 'reason': 'candidate infeasible without known feasible reference or infinite infeasibility reference; pinned dual58.828859 is finite. Do not relabel as reference-verified solved.'},
    'existing_qualification_reused': qualification_summary,
    'input_sha256': inputs,
    'preserved_report_copy_sha256': copies,
    'commands': [f'python3 {Path(__file__).resolve()}', f'git show {run["bench_commit"]}:bench.py (read-only subprocess inside audit; only pure AST-selected classification helpers execute)'],
    'audit_script_sha256': digest(Path(__file__)),
    'limits': ['No solver, suite, feature-source, server or remote action was performed; no existing file was changed.', 'No recommendation or final protocol judgment is made.', 'Reference classifications are reproduced from scalar outputs; no point vectors are available to independently certify primal feasibility.', 'Inherited baseline reference/tolerance adjudication is not re-proved by this audit.', 'Actual wall and node differences are observations, without timing-noise, overhead, activation or feature-cause attribution.', 'Full source authority and paired-limit quality are separate parent reviews.']
}
json_path = OUT / 'classification-independent.json'
with json_path.open('x') as stream:
    json.dump(result, stream, indent=2)
    stream.write('\n')
md = ['# SCIP integer energy: independent classification and process audit', '',
      'All 3218 raw classifications match the preserved CSV and summary. The candidate retains the same five inherited wrong cases, seven errors and six killed instances. No new wrong, error, killed-instance or process-consistency case was found. This receipt makes no recommendation.', '',
      f'Run `{RUN_ID}` binds candidate `{CANDIDATE}` against `{BASELINE}` with `presolving/integerenergy/enabled=TRUE`, the full 1609-instance set, 60 seconds and 48 workers. The fixed manifest SHA-256 remains `{EXPECTED_MANIFEST}`. Base raw records exactly equal all 1609 previously preserved reused-base objects from run 40077599340, measured on 2026-10-24. The candidate was measured on 2026-10-27. The arms were not measured side by side.', '',
      f'The raw artifact is [results.jsonl]({DOWNLOAD / "results.jsonl"}), SHA-256 `{digest(DOWNLOAD / "results.jsonl")}`. All four preserved report files match the download byte for byte. [The JSON receipt]({json_path}) contains all input hashes, raw anchors, arithmetic checks and the frozen packet binding.', '',
      '| Class | Base | Candidate |', '| --- | ---: | ---: |']
for cls in ['solved', 'unverified', 'limit', 'wrong', 'error']:
    md.append(f'| {cls} | {counts["base"].get(cls,0)} | {counts["cand"].get(cls,0)} |')
md += ['', 'The harness counts both solved and unverified as finished: finished 796→797. There are three finished gains and two losses. The two ball gains are clear completions before 55 seconds; p_ball and both crude-oil losses are borderline. Among the two ball gains, only `ball_mk4_10` is reference-verified; `ball_mk4_15` remains unverified under the pinned reference. P_ball is also classified solved and is a borderline completion.', '',
       '| Flip | Classes, base → candidate | Wall seconds, base → candidate | Nodes, base → candidate | Raw lines |', '| --- | --- | ---: | ---: | --- |']
for x in flips:
    b,c=x['base'],x['cand']
    md.append(f'| `{x["instance"]}` | {b["class"]} → {c["class"]}' + ('; borderline' if x['borderline'] else '') + f' | {b["wall"]:.9f} → {c["wall"]:.9f} | {b["nodes"]:g} → {c["nodes"]:g} | {anchor(b["raw_line"])} / {anchor(c["raw_line"])} |')
md += ['', '`ball_mk4_15` reports infeasible with rc=0, zero nodes and no objective/bound. Its pinned reference has no primal value and a finite dual bound 58.828859, so the checker correctly returns unverified. `ball_mk4_10` has reference dual +infinity and no primal, so its infeasible status is solved. All six declared ball models report infeasible at zero nodes in this run; scalar benchmark records do not establish feature activation. Existing exact-option local qualification separately documents all six activations and is reused here without rerunning it.', '',
       'Both crude-oil incumbents remain identical to baseline: 101.174566259022 and 85.4489133394566. Their candidate bounds 102.800238963156 and 85.903516335253 are upper bounds for maximization; final relative gaps are 0.0158139000505 and 0.00529201847829. Node counts fall 204→119 (−41.67%) and 413→253 (−38.74%). These substantial search-work differences remain observations without a causal explanation in this audit. P_ball keeps incumbent 8.218287544216 and closes its bound at the same value; baseline bound 0 remains open.', '',
       'The fixed checker tolerance is `1e-6+1e-4*max(1,abs(reference))`, after converting maximization to minimization orientation. Crudeoil3\'s incumbent exceeds its maximization reference dual 85.44891312 by 2.19456595119e-7, below tolerance 0.008545891312. P_ball\'s incumbent is below its minimization reference dual 8.218290367 by 2.82278399943e-6, below tolerance 0.0008228290367. None of these three flips is a new wrong result.', '',
       'The severe-slowdown scan used precise actual wall values on every one of 1609 pairs: `cand.wall>2*base.wall` and `cand.wall-base.wall>5`. It found no case. Unfinished solves were not replaced with 60 seconds for this scan.', '',
       'Process counts are identical in both arms: 1601 rc=0/nonkilled records, two rc=255/nonkilled LP errors, and six rc=−9/killed records. Numeric fields are finite when present; times and node counts have valid signs; no nonzero-return-code record has a terminal status; no killed solve is counted finished. Reference violations remain a separate check.', '',
       '| Inherited wrong case | Same objective = bound | Trigger excess / tolerance | Raw lines, base / candidate |', '| --- | ---: | ---: | --- |']
for x in gates:
    if x['class'] != 'wrong':
        continue
    gate=x['numeric_gate']; use_primal=gate['trigger'].startswith('bound')
    excess=gate['signed_bound_minus_primal'] if use_primal else gate['signed_dual_minus_objective']
    tolerance=gate['primal_tolerance'] if use_primal else gate['dual_tolerance']
    md.append(f'| `{x["instance"]}` | {x["semantic_fields"]["objective"]:.15g} | {excess:.12g} / {tolerance:.12g} | {anchor(x["raw_lines"]["base"])} / {anchor(x["raw_lines"]["cand"])} |')
md += ['', 'All five remain minimization/optimal/rc=0/nonkilled with identical objective, bound and nodes in both current arms and both prior 40540761157 arms. Emfl violates the known-primal bound/optimality gate; the other four violate the reference-dual incumbent gate. These reproduce the inherited flags; existing baseline reference/tolerance adjudication is retained without re-proving it.', '',
       '| Inherited error | Same failure | rc | Raw lines, base / candidate |', '| --- | --- | ---: | --- |']
for x in gates:
    if x['class'] != 'error':
        continue
    signature=x['same_error_signature_all_four_records']
    if 'failure_location' in x:
        signature += f'; node{x["failure_location"]["node"]}, LP{x["failure_location"]["LP"]}'
    md.append(f'| `{x["instance"]}` | {signature} | {x["semantic_fields"]["rc"]} | {anchor(x["raw_lines"]["base"])} / {anchor(x["raw_lines"]["cand"])} |')
md += ['', 'The four tanh cases and fuzzy retain absent status/objective/bound/nodes; the two LP errors retain the same partial objective and bound. All twelve inherited wrong/error tuples `(status,objective,bound,nodes,rc,killed)` match across both current arms and both prior arms; error signatures and LP failure locations also match. Both baseline self-comparison CSV arms agree on all retained class/status/value/node fields. Wall times, CPU assignments and some printed times vary and are not claimed identical.', '',
       '| Killed case | Wall seconds, base → candidate | Raw lines, base / candidate |', '| --- | ---: | --- |']
for x in kills:
    b,c=x['base'],x['cand']
    md.append(f'| `{x["instance"]}` | {b["wall"]:.9f} → {c["wall"]:.9f} | {anchor(b["raw_line"])} / {anchor(c["raw_line"])} |')
md += ['', 'All six kill cases have rc=−9, killed=true, and absent status/objective/bound/nodes/solver_time in both arms and prior artifacts. They correctly remain limit despite their actual wall values near 120 seconds. No new kill is present.', '',
       'Existing qualification is reused from `local-evidence.json` (SHA-256 `a887f109b350a1541d56bfd0d28fd11e14418a416802fb2ad28c3a287f91ee4d`): six exact-option target activations, plus five models with two base and two default-off candidate records identical in status/objective/bound/nodes and every recorded LP-iteration category. The two final whole-feature review receipts remain bound to 9c08. No tests or solves were repeated.', '',
       f'Reproduction command: `python3 {Path(__file__).resolve()}`. The script reads the pinned harness using local `git show {run["bench_commit"]}:bench.py` and executes only pure fnum/tol/classify/gap helpers, whose ASTs match the current local helpers. The reference CSV SHA-256 matches the repository pin. The script creates new receipts and refuses to overwrite them; reproduce into a fresh evidence destination if needed.', '',
       f'Audit script SHA-256: `{digest(Path(__file__))}`. Full command/input/copy hashes appear in the JSON receipt. Independent agent `reference_audit` separately checked all classifications, inherited gates, error signatures, kills and process-return/status consistency.', '',
       'No solver, suite, feature-source, server or remote action was performed, and no existing file was changed. This audit does not independently certify primal feasibility without point vectors or infer activation, overhead, timing noise, or feature causality from scalar outputs. Source-eligibility and paired-limit quality reviews belong to the parent; metadata/CSV publication and final judgment belong to root.', '']
with (OUT / 'classification-independent.md').open('x') as stream:
    stream.write('\n'.join(md))
print(json.dumps({'files': {str(p): digest(p) for p in [json_path, OUT / 'classification-independent.md', Path(__file__)]}, 'classes': counts, 'gained': gained, 'lost': lost, 'severe_actual_wall': severe, 'process_issues': process_issues}, indent=2))
