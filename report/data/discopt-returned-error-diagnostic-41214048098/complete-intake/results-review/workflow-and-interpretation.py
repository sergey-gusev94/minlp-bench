from pathlib import Path
import hashlib
import json
import re
import zipfile

I = Path('/home/sgusev/work/minlp-theory-speed-20261030/discopt-telemetry-intake-20261031')
O = I / 'results-review'
records = [json.loads(line) for line in (I / 'artifact/results.jsonl').read_text().splitlines()]
by_pair = {(row['name'], row['arm']): row for row in records}
checks = []


def ck(name, condition):
    checks.append({'check': name, 'pass': bool(condition)})
    assert condition, name


streams = []
administrative = []
with zipfile.ZipFile(I / 'workflow-logs.zip') as archive:
    for entry in archive.infolist():
        if entry.is_dir():
            continue
        text = archive.read(entry).decode(errors='replace')
        events = re.findall(r'\[(\d+)/(\d+)\]\s+(\S+)\s+(base|cand):\s+(\S+)\s+([0-9.]+)s', text)
        if events:
            ck('complete sixteen-event stream ' + entry.filename, len(events) == 16)
            ck('ordered counters ' + entry.filename, [int(row[0]) for row in events] == list(range(1, 17)))
            ck('sixteen totals ' + entry.filename, all(row[1] == '16' for row in events))
            ck('exact arm identities ' + entry.filename, {(row[2], row[3]) for row in events} == set(by_pair))
            for number, total, name, arm, status, wall in events:
                record = by_pair[name, arm]
                ck('raw status ' + entry.filename + '/' + name + '/' + arm, status == record['status'])
                ck('raw wall ' + entry.filename + '/' + name + '/' + arm, wall == f"{record['wall']:.1f}")
            streams.append({'member': entry.filename, 'events': events})
        if '/4_' in entry.filename or '/9_' in entry.filename:
            administrative.extend({'member': entry.filename, 'line': line} for line in text.splitlines()
                                  if 'warning' in line.lower())
ck('two copied complete workflow streams, not32independentcalls', len(streams) == 2)
ck('both workflow streams same values', streams[0]['events'] == streams[1]['events'])
candidate = [row for row in records if row['arm'] == 'cand']
for row in candidate:
    if row['status'] == 'feasible':
        ck('model stamp64hex ' + row['name'], re.fullmatch('[0-9a-f]{64}', row['solver_stats']['source_sha256']) is not None)
        ck('model stamp is not literal source Git ID ' + row['name'], row['solver_stats']['source_sha256'] != 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c')
    else:
        ck('error route/callsite absent ' + row['name'], row['algorithm_route'] is None and row['termination'] is None)
ck('Budget spans short and nearcap observations without naming budget dimension',
   {row['name'] for row in candidate if row['returned_error'] == 'exact-affine:Budget'} ==
   {'acopf_case1354pegase_qcqp', 'color_lab3_3x0', 'crossdock_15x7'})
ck('Export identifies enum only, notcallsite',
   {row['name'] for row in candidate if row['returned_error'] == 'exact-affine:Export'} == {'alan', 'cardqp_iqp'})
output = {'status': 'PASS', 'checks': checks, 'check_count': len(checks), 'workflow_streams': streams,
    'administrative_warnings': administrative,
    'interpretation': {
        'solver_reported_tags_only': True, 'no_independent_cause_or_primal_or_certificate_validation': True,
        'budget_dimension_unknown': True, 'export_callsite_unknown': True,
        'no_census_or_reannotation_of_full1550errors': True,
        'two_feasible_outputs_are_limit_under_unchanged_classifier': True,
        'source_model_stamp_not_portable_semantic_digest_or_Git_commit': 'Existing captured-source contract; context source content contains process-owner identity.',
        'no_rescore_speed_claim_or_baseline_feature_release': True}}
(O / 'workflow-interpretation-result.json').write_text(json.dumps(output, indent=2) + '\n')
print(json.dumps({'status': 'PASS', 'checks': len(checks), 'streams': len(streams), 'events_each': 16}))
