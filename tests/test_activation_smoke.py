import csv
import json
import subprocess
import sys
from types import SimpleNamespace

import pytest

from tools.check_scip_activation import ROOT, activity, cases
from tools import check_scip_activation as smoke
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
        evidence = []
        for run in decisions[name]['runs'].split():
            for path in (ROOT / 'report/data').glob(f'{solver}-{name}/{run}/instances.csv'):
                metadata = json.loads(path.with_name('run.json').read_text())
                if metadata.get('feature') != marker:
                    continue
                with path.open() as stream:
                    evidence.extend(r for r in csv.DictReader(stream) if r['instance'] == instance)
        assert evidence, f'{name}: {instance} is absent from its recorded feature runs'
        if solver == 'scip' and (name, instance, marker) == ('integer-energy', 'ball_mk4_10', 'integerenergy'):
            # This older run records applicability and infeasibility, but no
            # acted value. The smoke check requires its native proof message.
            assert any(r['cand_feat_applicable'] == '1' and r['cand_status'] == 'infeasible'
                       for r in evidence)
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
                           nl_dir=tmp_path / 'nl', time_limit=10)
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
                           nl_dir=tmp_path, time_limit=10)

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
    monkeypatch.setattr(sys, 'argv', ['check_scip_activation.py', str(python), '--solver', 'discopt',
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
