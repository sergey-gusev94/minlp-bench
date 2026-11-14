import pytest

from tools.check_scip_activation import activity, cases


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
