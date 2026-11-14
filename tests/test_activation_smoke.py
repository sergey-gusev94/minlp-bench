import csv
import json

import pytest

from tools.check_scip_activation import ROOT, activity, cases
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


def test_current_on_witnesses_have_recorded_activation():
    ledger = (ROOT / 'report/decisions.csv').read_text()
    decisions = {r['name']: r for r in latest_decisions(ledger, ('on',)) if r['solver'] == 'scip'}
    selected = cases(ledger)
    assert {name for name, _, _ in selected} == decisions.keys()
    for name, instance, marker in selected:
        evidence = []
        for run in decisions[name]['runs'].split():
            for path in (ROOT / 'report/data').glob(f'*/{run}/instances.csv'):
                metadata = json.loads(path.with_name('run.json').read_text())
                if metadata.get('feature') != marker:
                    continue
                with path.open() as stream:
                    evidence.extend(r for r in csv.DictReader(stream) if r['instance'] == instance)
        assert evidence, f'{name}: {instance} is absent from its recorded feature runs'
        if (name, instance, marker) == ('integer-energy', 'ball_mk4_10', 'integerenergy'):
            # This older run records applicability and infeasibility, but no
            # acted value. The smoke check requires its native proof message.
            assert any(r['cand_feat_applicable'] == '1' and r['cand_status'] == 'infeasible'
                       for r in evidence)
        else:
            assert any(float(r['cand_feat_acted'] or 0) == 1 for r in evidence), (name, instance)
