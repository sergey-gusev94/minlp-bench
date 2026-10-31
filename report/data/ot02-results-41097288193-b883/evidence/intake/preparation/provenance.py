#!/usr/bin/env python3
"""Read-only control, recipe and recorded-run checks; write only this intake."""
import hashlib
import json
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
B = P.parents[1]
OUT = P / 'intake'

def digest(data):
    return hashlib.sha256(data).hexdigest()

def save(name, value):
    target = OUT / name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

def main():
    expected = {
        'native-pilots/scip-ot02-source-r2/ready.json': 'e94c41a2c9dadbbd11dd2b72fc7159fdee776b849ee46521585ca9060448b29b',
        'native-pilots/scip-ot02-source-r2-root-dispatch/ROOT-dispatch-seal.json': '4cc2c31c08e7b8548ec26741cf32ad9634ff5098b9dca4d65e49a4a346539056',
        'native-pilots/scip-ot02-source-r2-root-preflight/receipt.json': '1382decf2ec40b6b2bd7acae6fa74f9d6e5128b3c177da248f02a38187eb06c5'}
    controls = {}
    for relative, value in expected.items():
        data = (B / relative).read_bytes()
        assert digest(data) == value
        target = OUT / 'source-controls' / Path(relative).parent.name / Path(relative).name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        controls[relative] = {'sha256': value, 'copy': str(target.relative_to(P))}
    ready = json.loads((B / 'native-pilots/scip-ot02-source-r2/ready.json').read_text())
    root = json.loads((B / 'native-pilots/scip-ot02-source-r2-root-dispatch/ROOT-pre-dispatch.json').read_text())
    run = json.loads((P / 'canonical/run.json').read_text())
    required = {'solver': 'scip', 'set': 'full', 'time_limit': 60, 'memory_mb': 16000,
                'workers': 24, 'cpus': None, 'shift': 1, 'results_recipe': 'ec76801e5129',
                'bench_commit': '255831890a6a446257916e8f9e2df039976a9456', 'host': 'dantzig.ecn.purdue.edu'}
    assert all(run[key] == value for key, value in required.items())
    assert run['arms']['base']['sha'] == ready['base'] == root['base'] == 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
    assert run['arms']['cand']['sha'] == ready['head'] == root['source'] == 'd0faf8be54bb91c75d730d9d933c6daedda9af68'
    assert run['arms']['base']['opts'] == {}
    assert run['arms']['cand']['opts'] == {'presolving/nuclear/enabled': 'TRUE'}
    assert run['arms']['base']['build'] is None
    assert run['arms']['cand']['build'].endswith(ready['head'] + '-ec76801e5129')
    assert root['profile']['prospective_reporting_cohort'] == ['nuclearva']
    assert (OUT / 'prospective-affected.txt').read_text().splitlines() == ['nuclearva']
    metadata = json.loads((OUT / 'workflow-metadata.stdout').read_text())
    assert metadata['id'] == 41097288193 and metadata['status'] == 'completed' and metadata['conclusion'] == 'success'
    assert metadata['head_sha'] == required['bench_commit'] and metadata['head_branch'] == 'main'
    jobs = json.loads((OUT / 'jobs-metadata.stdout').read_text())
    assert jobs['total_count'] == 1 and jobs['jobs'][0]['conclusion'] == 'success'
    assert any(step['name'] == 'Run benchmark' and step['conclusion'] == 'success' for step in jobs['jobs'][0]['steps'])
    artifacts = json.loads((OUT / 'artifact-metadata.stdout').read_text())
    assert artifacts['total_count'] == 1
    artifact = artifacts['artifacts'][0]
    assert artifact['id'] == 12997823402 and artifact['name'] == 'bench-41097288193'
    assert artifact['workflow_run']['id'] == 41097288193 and artifact['workflow_run']['head_sha'] == required['bench_commit']
    assert artifact['size_in_bytes'] == 227690
    log = (OUT / 'workflow-complete-job.log').read_text()
    assert 'FRESH_BASE: false' in log and 'CAND_OPTS: presolving/nuclear/enabled=TRUE' in log
    assert 'building scip d0faf8be54' in log
    assert 'ec76801e5129/build.log' in log
    assert artifact['digest'].removeprefix('sha256:') in log
    save('source-profile-provenance.json', {
        'status': 'PRELIMINARY_UNACCEPTED', 'controls': controls, 'required_actual_profile': required,
        'source': ready['head'], 'baseline': ready['base'], 'PR': ready['PR'], 'default': ready['default'],
        'source_reviews': ready['reviews'], 'source_limitations': ready['limitations'],
        'actual_candidate_options': run['arms']['cand']['opts'], 'prospective_cohort': ['nuclearva'],
        'root_profile_matches': True, 'workflow_success': True, 'job_success': True,
        'candidate_build_logged': True, 'artifact_id': artifact['id'], 'artifact_digest': artifact['digest'],
        'recipe_metadata_and_build_path_match': True, 'source_native_qualification_is_local': True,
        'server_bound_activation_census': None, 'source_review_is_DATA_review': False,
        'queued_snapshot_source_packet_not_updated': True,
        'preflight_omission': 'Primitive preflight manifest omitted two nested historical copied receipts. ROOT additive complete closure binds them; old evidence stays unchanged.',
        'authority': 'Pinned PROTOCOL.md procedural rules plus published b883 corrected AB5 source/cache/noise overlay; original stale A767/48-worker status is historical.',
        'no_admission_or_performance_judgment': True})
    # Recipe arithmetic uses the old packet's frozen LOCAL lock. It does not attest to current server packages.
    recipe_inputs = []
    h = hashlib.sha256(b'v8.1.0 v3.0.2')
    for name in ['solvers/build_scip.sh', 'solvers/build_soplex.sh', 'solvers/build_papilo.sh']:
        argv = ['git', '-C', '/home/sgusev/repo/minlp-bench', 'show', required['bench_commit'] + ':' + name]
        result = subprocess.run(argv, capture_output=True, check=True)
        destination = OUT / 'build-context' / Path(name).name
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(result.stdout)
        h.update(name.encode() + b'\0' + result.stdout)
        recipe_inputs.append({'argv': argv, 'returncode': result.returncode, 'source': name,
                              'copy': str(destination.relative_to(P)), 'sha256': digest(result.stdout)})
    lock = B / 'native-pilots/scip-jc04/benchmark-41048856763/intake/build-context/local-scip-deps.lock'
    lock_data = lock.read_bytes()
    (OUT / 'build-context/local-scip-deps.lock').write_bytes(lock_data)
    h.update(b''.join(line for line in lock_data.splitlines(keepends=True) if not line.startswith((b'#', b'@'))))
    save('build-context/recipe-reconciliation.json', {'inputs': recipe_inputs, 'local_frozen_lock': str(lock),
        'local_frozen_lock_sha256': digest(lock_data), 'recipe_from_local_frozen_inputs': h.hexdigest()[:12],
        'recorded_server_recipe': run['results_recipe'], 'same_recipe': h.hexdigest()[:12] == run['results_recipe'],
        'server_package_reproduction': False, 'server_dependency_lock_download': False,
        'interpretation': 'Metadata and logged build recipe are the run authority. Matching local frozen recipe is corroboration, not server binary/package verification.'})
    # Retain the former helper bytes by an exact inverse of the recorded narrow edit.
    source = (P / 'preparation/intake.py').read_text()
    new = "'raw_net_finished': len(gained) - len(lost),\n                      'clear_gained': [n for n in gained if n not in calc['full']['borderline_flips']],\n                      'clear_lost': [n for n in lost if n not in calc['full']['borderline_flips']],\n                      'clear_net_finished': sum(n not in calc['full']['borderline_flips'] for n in gained) -\n                                            sum(n not in calc['full']['borderline_flips'] for n in lost),\n                      'full_ratio_at_most_1_01'"
    old = "'net_finished': len(gained) - len(lost), 'full_ratio_at_most_1_01'"
    assert source.count(new) == 1
    history = P / 'preparation/history'
    history.mkdir(exist_ok=True)
    (history / 'intake-r1-reconstructed-preimage.py').write_text(source.replace(new, old))
    (P / 'preparation/CORRECTIONS.md').write_text(
        'The first successful intake helper named the raw finish difference `net_finished` and did not separately record the clear net after excluding borderline flips. '
        'The final helper uses `raw_net_finished=-2`, records both borderline identities, and records clear gains/losses and clear net zero. '
        'All native/canonical data, classifications, CSV fields, scalar metrics and register membership are unchanged. '
        'The exact earlier helper source is retained in `history/intake-r1-reconstructed-preimage.py`, reconstructed by reversing only that recorded source edit. '
        'There were no failed producer or calculator executions. The first `gh run view --log` response omitted benchmark stdout; the retained API log ZIP supplied the complete job log.\n')
    diagnostics = []
    for item in json.loads((OUT / 'wrong-error-investigations.json').read_text()):
        if item['instance'] not in ('batchs201210m', 'wastewater12m2'):
            continue
        arm_evidence = {}
        for arm in ['base', 'cand']:
            text = item[arm].get('output_tail', '')
            import re
            matches = re.findall(r'\(node (\d+)\) unresolved numerical troubles in LP (\d+)', text)
            assert len(matches) == 1
            arm_evidence[arm] = {'diagnostic_node': int(matches[0][0]), 'diagnostic_LP_counter': int(matches[0][1]),
                                 'native_error_code': -6, 'process_return': item[arm]['rc']}
        diagnostics.append({'instance': item['instance'], 'arms': arm_evidence,
                            'interpretation': 'LP numbers are native diagnostic counters, not error codes or full-run LP-iteration totals.'})
    save('native-error-counter-evidence.json', diagnostics)
    print(json.dumps({'profile_and_controls': 'matched', 'recipe_from_frozen_local_inputs': h.hexdigest()[:12],
                      'recorded_server_recipe': run['results_recipe'], 'LP_error_cases': len(diagnostics)}))

if __name__ == '__main__':
    main()
