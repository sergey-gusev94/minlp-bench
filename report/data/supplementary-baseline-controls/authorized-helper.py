"""Submit one of four signed baseline controls while ordinary submissions are held."""
from __future__ import annotations

import datetime as dt
import fcntl
import hashlib
import json
from pathlib import Path
import re
import sys

import coordinator as c


MILESTONES = {
    1: ('discopt-integer-aggregate-row', 'scip-integer-aggregate-row'),
    2: ('discopt-constrained-counts', 'scip-constrained-counts'),
}
ORIGINS = {'scip': 40616061160, 'discopt': 40616068911}
INTERVENING = ('discopt-cardinality-core', 'scip-cardinality-core',
               'discopt-concave-cardinality', 'scip-concave-cardinality',
               'discopt-constrained-counts', 'scip-constrained-counts')
KIND = 'supplementary-baseline-control'
COORDINATOR_SHA256 = '690321f8e18afe6a4d543c61335f92f58e897161e83876785c861c57b58ca31e'
BEFORE = {
    1: ('discopt-cardinality-core', 'scip-cardinality-core'),
    2: ('discopt-finite-log-images', 'scip-finite-log-images'),
}
CONTRACT_KEYS = ('kind', 'solver', 'feature', 'window', 'branch', 'baseline', 'commit',
                 'cand_opts', 'pr', 'expected_harness_commit', 'execution_profile',
                 'workflow_payload', 'historical_noise_reference', 'expected_comparison_origin_run')


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def contract_digest(plan):
    contract = {key: plan[key] for key in CONTRACT_KEYS}
    return hashlib.sha256(json.dumps(contract, sort_keys=True).encode()).hexdigest()


def completed_feature(name, records):
    ready = json.loads((c.ROOT / 'ready' / f'{name}.json').read_text())
    record = next(r for r in records if r['run_id'] == ready['run_id'])
    assert record['commit'] == ready['commit']
    assert record['status'] == 'completed' and record['conclusion'] == 'success'
    assert record.get('artifacts') and record.get('artifact_validation_errors') == []
    metadata = json.loads((Path(record['artifacts']) / 'run.json').read_text())
    return {'feature': name, 'run_id': record['run_id'], 'commit': record['commit'],
            'started': metadata['started'], 'finished': metadata['finished']}


def submit(solver, window):
    assert solver in c.BASELINES and window in MILESTONES
    assert digest(Path(c.__file__)) == COORDINATOR_SHA256
    assert (c.ROOT / 'coordinator-dispatch-hold.json').is_file()
    assert (c.ROOT / 'coordinator-stop').is_file()
    lock = (c.ROOT / 'coordinator.lock').open('a')
    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    path = c.ROOT / 'supplementary-baseline-controls/plans' / f'{solver}-{window}.json'
    plan = json.loads(path.read_text())
    assert plan['ready'] is True and plan['status'] == 'prepared' and not plan.get('run_id')
    sha = c.BASELINES[solver]
    assert plan['solver'] == solver and plan['window'] == window
    assert plan['kind'] == KIND and plan['feature'] == f'baseline-control-{window}'
    assert plan['branch'] == 'baseline' and plan['commit'] == plan['baseline'] == sha
    assert plan['cand_opts'] == '' and 'pr' in plan and plan['pr'] is None
    assert plan['expected_comparison_origin_run'] == ORIGINS[solver]
    assert plan['root_authorization']['author'] == '/root'
    assert plan['root_authorization']['exact_sha'] == sha
    assert plan['root_authorization']['state'] == 'approved'
    approval_path = c.ROOT / 'supplementary-baseline-controls/root-authorization.json'
    assert plan['root_authorization']['receipt'] == str(approval_path)
    approval = json.loads(approval_path.read_text())
    assert approval['author'] == '/root' and approval['approved'] is True
    assert approval['helper_sha256'] == digest(Path(__file__))
    assert approval['coordinator_sha256'] == COORDINATOR_SHA256
    assert approval['contracts'][f'{solver}-{window}'] == contract_digest(plan)
    expected = {'solver': solver, 'candidate': 'baseline', 'base': 'baseline',
                'set': 'full', 'time_limit': '60', 'workers': '24', 'cpus': '', 'cand_opts': ''}
    assert plan['workflow_payload'] == expected
    assert plan['execution_profile'] == {
        'workers': 24, 'cpus': None, 'harness_commit': plan['expected_harness_commit'],
        'memory_mb': 16000,
    }
    head = c.command('gh', 'api', f'repos/{c.REPO}/commits/main', '--jq', '.sha')
    assert head == plan['expected_harness_commit']
    worktree = json.loads((c.ROOT / 'ready' / f'{solver}-grid-counts.json').read_text())['worktree']
    assert c.command('git', 'rev-parse', 'baseline^{commit}', cwd=worktree) == sha
    remote = c.command('git', 'ls-remote', 'origin', 'refs/tags/baseline^{}', cwd=worktree)
    assert remote.split()[0] == sha

    records = c.registry()['runs']
    assert not any(r.get('kind') == KIND and r['solver'] == solver
                   and r.get('control_window') == window for r in records)
    for name in BEFORE[window]:
        later = json.loads((c.ROOT / 'ready' / f'{name}.json').read_text())
        assert not later.get('run_id') and not later.get('dispatch_status'), 'Missed intended BEFORE boundary'
        assert not any(f"{r['solver']}-{r['feature']}" == name for r in records)
    milestones = [completed_feature(name, records) for name in MILESTONES[window]]
    prior = []
    if window == 2:
        prior = [r for r in records if r.get('kind') == KIND and r.get('control_window') == 1]
        assert {r['solver'] for r in prior} == set(c.BASELINES) and len(prior) == 2
        assert all(r['status'] == 'completed' and r.get('conclusion') == 'success'
                   and r.get('artifacts') and r.get('artifact_validation_errors') == [] for r in prior)
        release = json.loads((c.ROOT / 'supplementary-baseline-controls/window-1-release.json').read_text())
        assert release['author'] == '/root' and release['approved'] is True and release['window'] == 1
        assert release['controls'] == {r['solver']: r['run_id'] for r in prior}
        for check in ('timing_boundary', 'profile_24_auto_16000', 'baseline_source_identity',
                      'base_csv_identity', 'raw_data_audit'):
            assert release['checks'][check] is True
        assert release['input_hashes']
        assert all(digest(Path(name)) == expected for name, expected in release['input_hashes'].items())
    intervening = [completed_feature(name, records) for name in INTERVENING] if window == 2 else []
    if window == 2:
        finished = max(dt.datetime.fromisoformat(json.loads(
            (Path(r['artifacts']) / 'run.json').read_text())['finished']) for r in prior)
        assert all(dt.datetime.fromisoformat(r['started']) >= finished for r in intervening), \
            'Intervening development ran before the first control window finished'

    origin = next(r for r in records if r['run_id'] == ORIGINS[solver])
    assert origin['status'] == 'completed' and origin['conclusion'] == 'success'
    assert origin.get('artifact_validation_errors') == []
    origin_path = Path(origin['artifacts']) / 'run.json'
    m = json.loads(origin_path.read_text())
    assert m['solver'] == solver and m['set'] == 'full' and m['time_limit'] == 60
    assert m['workers'] == 24 and 'cpus' in m and m['cpus'] is None and m['memory_mb'] == 16000
    assert m['bench_commit'] == head and m['arms']['base']['sha'] == sha
    assert m['arms']['base']['opts'] == {} and m['base_reused_from'] is None
    source = {'run': m['dir'], 'measured': m['finished']}

    remote_runs = c.json_command('gh', 'run', 'list', '-R', c.REPO, '--workflow', 'bench.yml',
                                 '--limit', '100', '--json', 'databaseId,status')
    active = [r for r in remote_runs if r['status'] != 'completed']
    allowed = {r['run_id'] for r in records if r.get('kind') == KIND
               and r.get('control_window') == window}
    assert all(r['databaseId'] in allowed for r in active), 'Feature queue must be drained'
    assert len(active) < 2 and sum(r['status'] == 'in_progress' for r in active) <= 1
    unresolved = list((c.ROOT / 'supplementary-baseline-controls/plans').glob('*.json'))
    assert not any(json.loads(p.read_text()).get('status') == 'dispatching' for p in unresolved)

    declaration = c.REPORT / f'{solver}-baseline-control-{window}' / 'declaration'
    declaration.mkdir(parents=True, exist_ok=True)
    plan.update(expected_comparison_base_source=source,
                source_origin_artifact={'path': str(origin_path), 'sha256': digest(origin_path)},
                temporal_context={'milestones': milestones, 'intervening_features': intervening,
                                  'prior_window_control_runs': [r['run_id'] for r in prior]})
    c.atomic(declaration / 'planned-control.json', plan)
    plan.update(status='dispatching', dispatch_started_at=dt.datetime.now(dt.timezone.utc).isoformat())
    c.atomic(path, plan)
    args = ['gh', 'workflow', 'run', 'bench.yml', '-R', c.REPO, '--ref', 'main']
    for key, value in expected.items():
        args.extend(['-f', f'{key}={value}'])
    out = c.command(*args)
    match = re.search(r'/actions/runs/(\d+)', out)
    assert match, f'No run ID returned; reconcile remotely before retry: {out}'
    run_id = int(match.group(1))
    now = dt.datetime.now(dt.timezone.utc).isoformat()
    record = {key: plan[key] for key in ('kind', 'solver', 'feature', 'branch', 'baseline',
                                        'commit', 'cand_opts', 'pr', 'execution_profile')}
    record.update(run_id=run_id, url=f'https://github.com/{c.REPO}/actions/runs/{run_id}',
                  submitted_at=now, status='submitted', declaration=str(declaration),
                  control_window=window, settings={**expected, 'memory_mb': '16000 (default)',
                                                  'other_inputs': 'defaults; no base_opts or fresh_base'},
                  expected_comparison_base_source=source, temporal_context=plan['temporal_context'],
                  control_role='Fresh baseline CAND measurement; cached BASE is not an independent replicate',
                  historical_noise_reference=plan['historical_noise_reference'], review_receipts=[],
                  root_authorization=plan['root_authorization'])
    c.save_run(record)
    plan.update(status='submitted', run_id=run_id, submitted_at=now, url=record['url'])
    c.atomic(path, plan)
    workflow = c.json_command('gh', 'run', 'view', str(run_id), '-R', c.REPO,
                              '--json', 'databaseId,headSha,headBranch,status,url')
    record['workflow_metadata'] = workflow
    c.save_run(record)
    assert workflow['headSha'] == head and workflow['headBranch'] == 'main'
    plan['workflow_metadata'] = workflow
    c.atomic(path, plan)
    print(json.dumps({'submitted': record, 'workflow_metadata': workflow}))


if __name__ == '__main__':
    submit(sys.argv[1], int(sys.argv[2]))
