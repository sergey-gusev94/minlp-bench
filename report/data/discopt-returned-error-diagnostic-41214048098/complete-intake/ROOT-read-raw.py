from pathlib import Path
import collections
import hashlib
import json
import zipfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
I = B / 'discopt-telemetry-intake-20261031'
P = B / 'discopt-affine-telemetry-diagnostic-20261031'
assert not (I / 'RAW-SEAL.json').exists()


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


run = json.loads((I / 'artifact/run.json').read_text())
request = json.loads((P / 'dispatch-inputs.json').read_text())
rows = [json.loads(line) for line in (I / 'artifact/results.jsonl').read_text().splitlines()]
names = [line.strip() for line in (P / 'source-final/sets/diag-discopt-affine-telemetry-20261031.txt').read_text().splitlines()
         if line.strip() and not line.lstrip().startswith('#')]
assert run['bench_commit'] == '7c02bbc8db330f7eef27be26d1af2ac166aee2c2'
assert run['arms']['base']['sha'] == request['inputs']['base']
assert run['arms']['cand']['sha'] == request['inputs']['candidate']
assert run['set'] == request['inputs']['set'] and run['time_limit'] == 60 and run['workers'] == 24
assert run['cpus'] is None and run['base_reused_from'] is None
assert run['arms']['base']['opts'] == run['arms']['cand']['opts'] == {}
assert len(rows) == 16 and len(names) == len(set(names)) == 8
assert {(row['name'], row['arm']) for row in rows} == {(name, arm) for name in names for arm in ['base', 'cand']}
cases = [{key: row.get(key) for key in ['name', 'status', 'objective', 'bound', 'returned_error',
    'algorithm_route', 'termination', 'bound_source', 'gap_certified', 'bound_valid', 'solver_stats']}
    for row in sorted(rows, key=lambda row: row['name']) if row['arm'] == 'cand']
counts = dict(collections.Counter(row['returned_error'] if row['status'] == 'error'
                                 else 'reported feasible-only' for row in cases))
logs = []
with zipfile.ZipFile(I / 'workflow-logs.zip') as archive:
    for item in archive.infolist():
        if not item.is_dir():
            raw = archive.read(item)
            logs.append({'path': item.filename, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()})
(I / 'workflow-members.json').write_text(json.dumps(logs, indent=2) + '\n')
observations = {'status': 'ROOT_RAW_DIAGNOSTIC_READBACK_INDEPENDENT_DATA_REVIEW_PENDING',
    'run': 41214048098, 'harness': run['bench_commit'], 'candidate': run['arms']['cand']['sha'],
    'base': run['arms']['base']['sha'], 'cohort': names, 'normal_BASE_and_CAND_records_each': 8,
    'results_recipe': run['results_recipe'], 'actual_base_reused_from': None,
    'reported_message_census': counts, 'candidate_records': cases,
    'semantics': 'Solver-reported messages/scopes in a new development-exposed eight-case run; not independent causal/callsite proof, a full1550-error census, original-data reannotation or a new performance decision. Budget does not distinguish work/payload/deadline; Export does not identify its callsite. Points are absent.',
    'both_feature_holds_remain': True, 'new_dispatch_or_resubmission': False,
    'physical_build_cache_runtime_or_global_correctness_attested': False}
(I / 'ROOT-observations.json').write_text(json.dumps(observations, indent=2) + '\n')
(I / 'ROOT-reader-incidents.json').write_text(json.dumps({
    'first_inline_reader': 'Stopped before writing observations when plain split included the cohort comment header. Fresh corrected reader ignores blank/comment lines, as the set contract requires.',
    'late_theory_update': 'A steer-only input message could not be delivered because that thread had no running turn. No new task, restart, retry or polling was performed. The raw diagnostic remains a separate input for ROOT integration.',
    'scientific_original_or_solver_result_loss': False}, indent=2) + '\n')
files = {str(path.relative_to(I)): {'bytes': path.stat().st_size, 'sha256': sha(path)}
    for path in sorted(I.rglob('*')) if path.is_file()
    and not str(path.relative_to(I)).startswith(('packet-review/', 'results-review/'))}
(I / 'RAW-MANIFEST.json').write_text(json.dumps({'scope': 'Raw completed diagnostic input snapshot and ROOT readback; independent reviews excluded.', 'files': files}, indent=2) + '\n')
seal = {'manifest_sha256': sha(I / 'RAW-MANIFEST.json'), 'observations_sha256': sha(I / 'ROOT-observations.json'), 'acyclic': True}
(I / 'RAW-SEAL.json').write_text(json.dumps(seal, indent=2) + '\n')
print(json.dumps({'cases': len(cases), 'reported_messages': counts,
    'raw_manifest_sha256': seal['manifest_sha256'], 'raw_seal_sha256': sha(I / 'RAW-SEAL.json')}))
