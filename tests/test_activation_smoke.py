import csv
import json
import subprocess
import sys
from types import SimpleNamespace

import pytest

from tools.check_activation import ROOT, activity, cases
from tools import check_activation as smoke
from tools.metrics import latest_decisions


def test_only_latest_on_decisions_are_required():
    ledger = ('solver,kind,name,outcome\n'
              'scip,feature,reflection-rescue,on\n'
              'scip,feature,integer-energy,on\n'
              'scip,feature,integer-energy,off\n'
              'discopt,feature,not-a-scip-feature,on\n')
    assert cases(ledger) == [('reflection-rescue', 'autocorr_bern25-19', 'reflectionrescue')]
    with pytest.raises(ValueError, match='new-feature'):
        cases(ledger + 'scip,feature,new-feature,on\n')


def test_correctness_failure_removes_a_previous_activation_requirement():
    ledger = ('solver,kind,name,outcome\n'
              'scip,feature,onehot-transport-floor,on\n')
    assert cases(ledger) == [('onehot-transport-floor', 'qspp_0_10_0_1_10_1', 'onehotfloor')]
    assert cases(ledger + 'scip,feature,onehot-transport-floor,fail-correctness\n') == []


def test_discopt_uses_its_own_latest_on_decisions():
    ledger = ('solver,kind,name,outcome\n'
              'discopt,feature,diagonal-attainment,on\n'
              'discopt,feature,finite-fibers,on\n'
              'discopt,feature,finite-fibers,off\n'
              'scip,feature,unknown-scip-feature,on\n')
    assert cases(ledger, 'discopt') == [('diagonal-attainment', 'nvs09', 'diagonal-attainment')]
    with pytest.raises(ValueError, match='new-feature'):
        cases(ledger + 'discopt,feature,new-feature,on\n', 'discopt')


def test_a_plugin_call_is_not_an_action():
    output = ('Presolvers        : ExecTime SetupTime Calls ChgBounds\n'
              '  reflectionrescue : 0.01 0.00 1 0\n')
    assert activity(output, 'reflectionrescue') == (1, None, 0.01)
    assert activity(output.replace('1 0\n', '1 1\n'), 'reflectionrescue') == (1, 1, 0.01)


def test_integer_energy_requires_its_own_proof_message():
    assert activity('SCIP Status : problem is solved [infeasible]\n', 'integerenergy')[1] is None
    output = 'integerenergy: exact graph-square certificate proves original and live row <r> infeasible\n'
    assert activity(output, 'integerenergy')[:2] == (1, 1)
    assert activity(output, 'reflectionrescue')[1] is None


@pytest.mark.parametrize('solver', ['scip', 'discopt'])
def test_current_on_witnesses_have_recorded_activation(solver):
    ledger = (ROOT / 'report/decisions.csv').read_text()
    decisions = {r['name']: r for r in latest_decisions(ledger, ('on',)) if r['solver'] == solver}
    selected = cases(ledger, solver)
    assert {name for name, _, _ in selected} == decisions.keys()
    for name, instance, marker in selected:
        recorded = {marker}
        if (solver, name) == ('scip', 'location-allocation'):
            # The original run requested plugin stats. The current smoke
            # check requires the explicit marker for the INITPRE action.
            recorded.add('locationallocation')
        if (solver, name) == ('scip', 'shared-service-conditional'):
            # The affected-set confirmation names the emitted subvariant.
            recorded.add('shared-service-conditional')
        evidence = []
        for run in decisions[name]['runs'].split():
            for path in (ROOT / 'report/data').glob(f'{solver}-*/{run}/instances.csv'):
                metadata = json.loads(path.with_name('run.json').read_text())
                if metadata.get('feature') not in recorded:
                    continue
                with path.open() as stream:
                    evidence.extend(r for r in csv.DictReader(stream) if r['instance'] == instance)
        assert evidence, f'{name}: {instance} is absent from its recorded feature runs'
        if solver == 'scip' and (name, instance, marker) == ('integer-energy', 'ball_mk4_10', 'integerenergy'):
            # This older run records applicability and infeasibility, but no
            # acted value. The smoke check requires its native proof message.
            assert any(r['cand_feat_applicable'] == '1' and r['cand_status'] == 'infeasible'
                       for r in evidence)
        elif solver == 'scip' and name == 'location-allocation':
            # Preserve the decision's unknown-activity caveat. This fixes no
            # historical data: only the fresh native smoke can establish action.
            # Runs that record activity (the re-decision after the model-space fix) must show it.
            assert any(float(r['cand_feat_acted'] or 0) == 1
                       or (r['cand_status'] == 'optimal' and float(r['cand_nodes']) == 0
                           and abs(float(r['cand_objective']) - float(r['ref_primal']))
                           <= smoke.tol(float(r['ref_primal']))
                           and r['cand_feat_acted'] == '') for r in evidence)
        else:
            assert any(float(r['cand_feat_acted'] or 0) == 1 for r in evidence), (name, instance)


@pytest.mark.parametrize('output,status,rc,passed', [
    ('[feature] name=f applicable=1 acted=1 seconds=0.01\n', 'time_limit', 0, True),
    ('[feature] name=f applicable=1 acted=0 seconds=0.01\n', 'optimal', 0, False),
    ('[feature] name=other applicable=1 acted=1 seconds=0.01\n', 'optimal', 0, False),
    ('[feature] name=f applicable=1 acted=1 seconds=0.01', 'optimal', 0, False),
    ('[feature] name=f applicable=1 acted=1 seconds=0.01\n', 'error', 0, False),
    ('[feature] name=f applicable=1 acted=1 seconds=0.01\n', 'optimal', 1, False),
])
def test_discopt_requires_marker_and_successful_worker(tmp_path, monkeypatch, output, status, rc, passed):
    args = SimpleNamespace(binary=tmp_path / 'venv/bin/python', out=tmp_path,
                           nl_dir=tmp_path / 'nl', time_limit=10, preemptions={})
    monkeypatch.setenv('DISCOPT_BINARY_ALIASES', '0')
    monkeypatch.setenv('DISCOPT_FEATURE_MARKERS', '0')

    def run(command, **kwargs):
        assert command[0].endswith('/agent-tools/solver.sh')
        assert command[2:4] == [str(args.binary), str(ROOT / 'solvers/discopt_worker.py')]
        assert command[4:6] == [str(args.nl_dir / 'witness.nl'), '10']
        env = kwargs['env']
        assert not any(key.startswith('DISCOPT_') for key in env)
        assert env['OMP_NUM_THREADS'] == env['OPENBLAS_NUM_THREADS'] == '1'
        kwargs['stdout'].write(output)
        (tmp_path / 'feature.json').write_text(json.dumps({'status': status}))
        return subprocess.CompletedProcess(command, rc)

    monkeypatch.setattr(smoke.subprocess, 'run', run)
    row = smoke.solve_discopt(('feature', 'witness', 'f'), args)
    assert row['passed'] is passed
    assert row['status'] == status


def test_discopt_cannot_reuse_stale_worker_result(tmp_path, monkeypatch):
    (tmp_path / 'feature.json').write_text('{"status": "optimal"}')
    args = SimpleNamespace(binary=tmp_path / 'python', out=tmp_path,
                           nl_dir=tmp_path, time_limit=10, preemptions={})

    def run(command, **kwargs):
        kwargs['stdout'].write('[feature] name=f applicable=1 acted=1 seconds=0.01\n')
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(smoke.subprocess, 'run', run)
    row = smoke.solve_discopt(('feature', 'witness', 'f'), args)
    assert not row['passed']
    assert row['acted'] == 1
    assert 'error' in row


def test_discopt_cli_preserves_venv_python_and_reports_failure(tmp_path, monkeypatch):
    python = tmp_path / 'python'
    python.symlink_to(sys.executable)
    (tmp_path / 'witness.nl').touch()
    out = tmp_path / 'out'
    monkeypatch.setattr(sys, 'argv', ['check_activation.py', str(python), '--solver', 'discopt',
                                     '--nl-dir', str(tmp_path), '--out', str(out)])
    monkeypatch.setattr(smoke, 'cases', lambda ledger, solver: [('feature', 'witness', 'f')])

    def solve(case, args):
        assert args.binary == python
        assert args.binary != python.resolve()
        return dict(feature='feature', instance='witness', acted=0, passed=False)

    monkeypatch.setattr(smoke, 'solve_discopt', solve)
    assert smoke.main() == 1
    summary = json.loads((out / 'summary.json').read_text())
    assert summary['solver'] == 'discopt'
    assert summary['defaults'] is True
    assert summary['node_limit'] is None
    assert not summary['results'][0]['passed']


def test_preemption_requires_another_current_on_feature():
    ledger = ('solver,kind,name,outcome,runs\n'
              'discopt,feature,integer-quadratic,on,old\n'
              'discopt,feature,dual-gap-budgets,on,unused\n'
              'discopt,feature,dual-gap-budgets,off,unused\n')
    with pytest.raises(ValueError, match='current on feature: dual-gap-budgets'):
        smoke.discopt_preemptions(ledger, cases(ledger, 'discopt'))


def test_preemption_matches_real_latest_on_decisions():
    ledger = (ROOT / 'report/decisions.csv').read_text()
    on = {r['name'] for r in latest_decisions(ledger, ('on',)) if r['solver'] == 'discopt'}
    for name, exception in smoke.DISCOPT_PREEMPTIONS.items():
        assert name in on, f'{name}: pre-empted feature is no longer on'
        assert exception['by'] in on, f'{name}: pre-empting feature is no longer on'
    exceptions = smoke.discopt_preemptions(ledger, cases(ledger, 'discopt'))
    assert exceptions.keys() == smoke.DISCOPT_PREEMPTIONS.keys()


def test_preemption_objective_comes_from_latest_decision(tmp_path, monkeypatch):
    ledger = ('solver,kind,name,outcome,runs\n'
              'discopt,feature,integer-quadratic,on,old\n'
              'discopt,feature,dual-gap-budgets,on,unused\n'
              'discopt,feature,integer-quadratic,on,new\n')
    for run, objective in [('old', 7), ('new', -481.2)]:
        path = tmp_path / 'report/data/discopt-integer-quadratic' / run
        path.mkdir(parents=True)
        (path / 'run.json').write_text('{"feature": "integer-quadratic"}')
        (path / 'instances.csv').write_text(
            'instance,cand_status,cand_feat_acted,cand_objective\n'
            f'nvs12,optimal,1,{objective}\n')
    monkeypatch.setattr(smoke, 'ROOT', tmp_path)
    exception = smoke.discopt_preemptions(ledger, cases(ledger, 'discopt'))['integer-quadratic']
    assert exception['expected_objective'] == -481.2
    assert exception['marker'] == 'dual-gap-budgets'
    (path / 'instances.csv').write_text('instance,cand_status,cand_feat_acted,cand_objective\n')
    with pytest.raises(ValueError, match='missing or inconsistent recorded objective'):
        smoke.discopt_preemptions(ledger, cases(ledger, 'discopt'))


def test_preemption_objective_falls_back_to_the_preemptor_runs(tmp_path, monkeypatch):
    # The cone route never finished its witness; the exact search that pre-empts it did.
    ledger = ('solver,kind,name,outcome,runs\n'
              'discopt,feature,allocation-projection,on,cone\n'
              'discopt,feature,allocation-exact,on,exact\n')
    for name, run, marker, status in [('allocation-projection', 'cone', 'allocationprojection', 'feasible'),
                                      ('allocation-exact', 'exact', 'allocationexact', 'optimal')]:
        path = tmp_path / f'report/data/discopt-{name}' / run
        path.mkdir(parents=True)
        (path / 'run.json').write_text(json.dumps({'feature': marker}))
        (path / 'instances.csv').write_text('instance,cand_status,cand_feat_acted,cand_objective\n'
                                            f'squfl010-080persp,{status},1,509.7\n')
    monkeypatch.setattr(smoke, 'ROOT', tmp_path)
    exception = smoke.discopt_preemptions(ledger, cases(ledger, 'discopt'))['allocation-projection']
    assert exception['expected_objective'] == 509.7
    assert exception['marker'] == 'allocationexact'


@pytest.mark.parametrize('marker,status,objective,rc,passed', [
    ('dual-gap-budgets', 'optimal', -481.2, 0, True),
    ('dual-gap-budgets', 'optimal', -481.2000001, 0, True),
    ('dual-gap-budgets', 'optimal', -480., 0, False),
    ('dual-gap-budgets', 'optimal', None, 0, False),
    ('dual-gap-budgets', 'optimal', float('nan'), 0, False),
    ('dual-gap-budgets', 'feasible', -481.2, 0, False),
    ('dual-gap-budgets', 'time_limit', -481.2, 0, False),
    ('dual-gap-budgets', 'error', -481.2, 0, False),
    ('dual-gap-budgets', 'optimal', -481.2, 1, False),
    ('other', 'optimal', -481.2, 0, False),
    ('inactive', 'optimal', -481.2, 0, False),
])
def test_preemption_requires_its_marker_and_recorded_finished_objective(
        tmp_path, monkeypatch, marker, status, objective, rc, passed):
    exception = dict(smoke.DISCOPT_PREEMPTIONS['integer-quadratic'],
                     marker='dual-gap-budgets', expected_objective=-481.2)
    args = SimpleNamespace(binary=tmp_path / 'python', out=tmp_path, nl_dir=tmp_path,
                           time_limit=10, preemptions={'integer-quadratic': exception})

    def run(command, **kwargs):
        # Even action by the original feature cannot bypass this exception's
        # requirement that the named pre-emptor still acts.
        if marker in ('inactive', 'other'):
            kwargs['stdout'].write('[feature] name=integer-quadratic applicable=1 acted=1 seconds=0.01\n')
        if marker == 'inactive':
            kwargs['stdout'].write('[feature] name=dual-gap-budgets applicable=1 acted=0 seconds=0.01\n')
        else:
            kwargs['stdout'].write(f'[feature] name={marker} applicable=1 acted=1 seconds=0.01\n')
        (tmp_path / 'integer-quadratic.json').write_text(json.dumps({'status': status, 'objective': objective}))
        return subprocess.CompletedProcess(command, rc)

    monkeypatch.setattr(smoke.subprocess, 'run', run)
    row = smoke.solve_discopt(('integer-quadratic', 'nvs12', 'integer-quadratic'), args)
    assert row['passed'] is passed
    assert row['preemption'] == exception


@pytest.mark.parametrize('applicable,acted', [(1, 0), (0, 0), (1, 1)])
def test_preemption_rejects_a_reached_feature(tmp_path, monkeypatch, applicable, acted):
    exception = dict(smoke.DISCOPT_PREEMPTIONS['integer-quadratic'],
                     marker='dual-gap-budgets', expected_objective=-481.2)
    args = SimpleNamespace(binary=tmp_path / 'python', out=tmp_path, nl_dir=tmp_path,
                           time_limit=10, preemptions={'integer-quadratic': exception})

    def run(command, **kwargs):
        kwargs['stdout'].write(f'[feature] name=integer-quadratic applicable={applicable} acted={acted} seconds=0.01\n')
        kwargs['stdout'].write('[feature] name=dual-gap-budgets applicable=1 acted=1 seconds=0.01\n')
        (tmp_path / 'integer-quadratic.json').write_text('{"status":"optimal","objective":-481.2}')
        return subprocess.CompletedProcess(command, 0)

    monkeypatch.setattr(smoke.subprocess, 'run', run)
    row = smoke.solve_discopt(('integer-quadratic', 'nvs12', 'integer-quadratic'), args)
    assert not row['passed']
    assert row['preemptor_acted'] == 1
    assert row['objective_matches']
    assert 'stale pre-emption exception' in row['error']


def test_budgeted_witness_runs_at_its_minimum_limit(monkeypatch, tmp_path):
    seen = {}

    def fake_run(command, **kwargs):
        seen["command"], seen["timeout"] = command, kwargs.get("timeout")
        raise smoke.subprocess.TimeoutExpired(command, kwargs.get("timeout"))

    monkeypatch.setattr(smoke.subprocess, "run", fake_run)
    args = type("A", (), dict(out=tmp_path, binary=tmp_path / "python", nl_dir=tmp_path,
                              time_limit=10.0, preemptions={}))()
    row = smoke.solve_discopt(("chordal-shor", "powerflow0057p", "chordal-shor"), args)
    assert row["time_limit"] == 60
    assert seen["command"][1] == "120.0"          # solver.sh wall-clock limit
    assert seen["command"][-2] == "60"            # the worker's time limit
    assert seen["timeout"] == 130.0
