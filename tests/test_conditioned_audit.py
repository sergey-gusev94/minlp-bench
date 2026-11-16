import pytest
from bench import parse_features, classify, feature_columns


@pytest.mark.parametrize("diagnostic", [
    "[onehotfloor] below_bound_incumbents=1 original_ok=0 completion_credit=0\n",
    "[onehotfloor] below_bound_incumbents=2 original_ok=1 completion_credit=0\n",
    "[onehotfloor] below_bound_incumbents=1 completion_credit=0 scalar_withdrawn=1\n",
])
def test_below_bound_audit_is_wrong_even_for_a_matching_optimum(diagnostic):
    features = parse_features("[feature] name=onehotfloor applicable=1 acted=1 seconds=0.1\n"+diagnostic)
    rec = {"status": "optimal", "objective": 3, "bound": 3, "features": features}
    assert feature_columns(rec, "onehotfloor")[:2] == (1, 1)
    assert classify(rec, {"objsense": "min", "primalbound": 3, "dualbound": 3}) == "wrong"
    assert classify(rec, {}) == "wrong"


def test_zero_or_truncated_audit_does_not_reject_completion():
    for line in ("[onehotfloor] below_bound_incumbents=0 completion_credit=0\n",
                 "[onehotfloor] below_bound_incumbents=1"):
        rec = {"status": "optimal", "objective": 3, "bound": 3, "features": parse_features(line)}
        assert classify(rec, {"primalbound": 3}) == "solved"
