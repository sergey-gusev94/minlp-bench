# Complete serialized certificate data

Editorial formatting only: the following JSON fields and values are copied from `certificates-v1.json`. Object/list whitespace is compacted. Each case is placed on its own page. No numerical value is recomputed. The byte-exact original remains the certificate authority.

## scope

```
{
  "scope": "exact lexical-rational, linear mode, only sixteen distinct assigned cases"
}
```

## state order

```
{
  "state_order": [
    "x00",
    "x10",
    "x01",
    "x11"
  ]
}
```

## scenario order

```
{
  "scenario_order": [
    "LL",
    "HL",
    "LH",
    "HH"
  ]
}
```

## identities

```
{
  "identities": {
    "facility": "facility_j for j=0..15, bounds [0,1], binary; explicit vector in each case",
    "transport": "customer(i,j,s), i=0..49, j=0..15, s=0..3; every unlisted primal coordinate exactly zero; bounds [0,+infinity), continuous",
    "demand": "demand_i_s for i=0..49,s=0..3; demand_nonzeros defaults exactly zero",
    "capacity": "capacity_j_s for j=0..15,s=0..3; sum on positive-cost coordinates minus K_j*facility_j <=0",
    "alpha": "demand multipliers i=0..49; unlisted alpha exactly zero; all >=0",
    "beta": "capacity_prices[j], j=0..15; all >=0; coefficient -K_j*x_j in dual objective",
    "dual": "for positive arcs alpha_i-beta_j<=c_ij; for disconnected zero coordinate 0<=0; normalized costs from cap-token-map-v1.json",
    "probabilities": "all four original probe scenarios have probability 1/4; dual multipliers scale by 1/4 for source objective coefficients",
    "benders": "subproblem facility_j copies are assigned identical x_j, [0,1] continuous with zero objective; master facility_j remains binary"
  }
}
```

## full original completions

```
{
  "full_original_completions": [
    {
      "state": "x00",
      "setup": "15000",
      "expected_recourse": "1709525/8",
      "full_original_objective": "1829525/8",
      "physical_variable_count": 3216,
      "original_row_count": 265,
      "all_scenarios_share_one_facility_state": true
    },
    {
      "state": "x10",
      "setup": "22500",
      "expected_recourse": "1069575/8",
      "full_original_objective": "1249575/8",
      "physical_variable_count": 3216,
      "original_row_count": 265,
      "all_scenarios_share_one_facility_state": true
    },
    {
      "state": "x01",
      "setup": "22500",
      "expected_recourse": "1014775/8",
      "full_original_objective": "1194775/8",
      "physical_variable_count": 3216,
      "original_row_count": 265,
      "all_scenarios_share_one_facility_state": true
    },
    {
      "state": "x11",
      "setup": "30000",
      "expected_recourse": "117000",
      "full_original_objective": "147000",
      "physical_variable_count": 3216,
      "original_row_count": 265,
      "all_scenarios_share_one_facility_state": true
    }
  ]
}
```

## checks

```
{
  "checks": {
    "primal_transport_bounds": 12800,
    "facility_bounds_integrality": 256,
    "demand_rows": 800,
    "capacity_rows": 256,
    "master_rows": 16,
    "dual_transport_inequalities": 12800,
    "dual_multiplier_signs": 1056
  }
}
```

## distinct fixed Q cases

```
{
  "distinct_fixed_Q_cases": 16
}
```

\clearpage

## Certificate 1: x00 / LL

```
{
  "state": "x00",
  "scenario": 0,
  "demand_column": "LL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 0, "name": "customer(0,0,0)", "value": "2000"}, {"i": 1, "j": 0, "name": "customer(1,0,0)", "value": "2000"}],
  "alpha_nonzeros": {"0": "3693/80", "1": "2947/80"},
  "capacity_prices": ["0", "0", "0", "833/80", "53/8", "27/40", "81/5", "317/16", "17/8", "46/5", "167/16", "1401/80", "0", "467/40", "0", "377/80"],
  "primal_value": "166000",
  "dual_value": "166000",
  "weighted_recourse": "41500",
  "capacity_slacks": ["1000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "10000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,0)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 2: x00 / HL

```
{
  "state": "x00",
  "scenario": 1,
  "demand_column": "HL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 0, "name": "customer(0,0,1)", "value": "3000"}, {"i": 1, "j": 0, "name": "customer(1,0,1)", "value": "2000"}],
  "alpha_nonzeros": {"0": "3693/80", "1": "2947/80"},
  "capacity_prices": ["0", "0", "0", "833/80", "53/8", "27/40", "81/5", "317/16", "17/8", "46/5", "167/16", "1401/80", "0", "467/40", "0", "377/80"],
  "primal_value": "424325/2",
  "dual_value": "424325/2",
  "weighted_recourse": "424325/8",
  "capacity_slacks": ["0", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "10000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,1)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 3: x00 / LH

```
{
  "state": "x00",
  "scenario": 2,
  "demand_column": "LH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 0, "name": "customer(0,0,2)", "value": "2000"}, {"i": 1, "j": 0, "name": "customer(1,0,2)", "value": "3000"}],
  "alpha_nonzeros": {"0": "3693/80", "1": "2947/80"},
  "capacity_prices": ["0", "0", "0", "833/80", "53/8", "27/40", "81/5", "317/16", "17/8", "46/5", "167/16", "1401/80", "0", "467/40", "0", "377/80"],
  "primal_value": "405675/2",
  "dual_value": "405675/2",
  "weighted_recourse": "405675/8",
  "capacity_slacks": ["0", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "10000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,2)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 4: x00 / HH

```
{
  "state": "x00",
  "scenario": 3,
  "demand_column": "HH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 0, "name": "customer(0,0,3)", "value": "2000"}, {"i": 0, "j": 1, "name": "customer(0,1,3)", "value": "1000"}, {"i": 1, "j": 0, "name": "customer(1,0,3)", "value": "3000"}],
  "alpha_nonzeros": {"0": "2837/40", "1": "308/5"},
  "capacity_prices": ["1981/80", "0", "741/40", "1407/40", "2511/80", "407/16", "3277/80", "1783/40", "2151/80", "2717/80", "176/5", "1691/40", "203/10", "583/16", "3/80", "1179/40"],
  "primal_value": "547525/2",
  "dual_value": "547525/2",
  "weighted_recourse": "547525/8",
  "capacity_slacks": ["0", "4000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "10000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,3)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 5: x10 / LL

```
{
  "state": "x10",
  "scenario": 0,
  "demand_column": "LL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,0)", "value": "2000"}, {"i": 1, "j": 7, "name": "customer(1,7,0)", "value": "2000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "521/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "393/80", "0", "0", "0", "0", "28/5", "0", "71/80", "0", "0"],
  "primal_value": "104800",
  "dual_value": "104800",
  "weighted_recourse": "26200",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "1000", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,0)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 6: x10 / HL

```
{
  "state": "x10",
  "scenario": 1,
  "demand_column": "HL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,1)", "value": "3000"}, {"i": 1, "j": 7, "name": "customer(1,7,1)", "value": "2000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "521/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "393/80", "0", "0", "0", "0", "28/5", "0", "71/80", "0", "0"],
  "primal_value": "131150",
  "dual_value": "131150",
  "weighted_recourse": "65575/2",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,1)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 7: x10 / LH

```
{
  "state": "x10",
  "scenario": 2,
  "demand_column": "LH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,2)", "value": "2000"}, {"i": 1, "j": 7, "name": "customer(1,7,2)", "value": "3000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "521/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "393/80", "0", "0", "0", "0", "28/5", "0", "71/80", "0", "0"],
  "primal_value": "130850",
  "dual_value": "130850",
  "weighted_recourse": "65425/2",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,2)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 8: x10 / HH

```
{
  "state": "x10",
  "scenario": 3,
  "demand_column": "HH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,3)", "value": "3000"}, {"i": 1, "j": 0, "name": "customer(1,0,3)", "value": "1000"}, {"i": 1, "j": 7, "name": "customer(1,7,3)", "value": "2000"}],
  "alpha_nonzeros": {"0": "2971/80", "1": "2947/80"},
  "capacity_prices": ["0", "0", "0", "743/80", "53/8", "0", "157/10", "863/80", "1", "143/20", "167/16", "1311/80", "0", "467/40", "0", "337/80"],
  "primal_value": "335975/2",
  "dual_value": "335975/2",
  "weighted_recourse": "335975/8",
  "capacity_slacks": ["4000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,3)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 9: x01 / LL

```
{
  "state": "x01",
  "scenario": 0,
  "demand_column": "LL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 11, "name": "customer(0,11,0)", "value": "2000"}, {"i": 1, "j": 11, "name": "customer(1,11,0)", "value": "2000"}],
  "alpha_nonzeros": {"0": "573/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "23/10", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "98200",
  "dual_value": "98200",
  "weighted_recourse": "24550",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1000", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,0)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 10: x01 / HL

```
{
  "state": "x01",
  "scenario": 1,
  "demand_column": "HL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 11, "name": "customer(0,11,1)", "value": "3000"}, {"i": 1, "j": 11, "name": "customer(1,11,1)", "value": "2000"}],
  "alpha_nonzeros": {"0": "573/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "23/10", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "126850",
  "dual_value": "126850",
  "weighted_recourse": "63425/2",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,1)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 11: x01 / LH

```
{
  "state": "x01",
  "scenario": 2,
  "demand_column": "LH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 11, "name": "customer(0,11,2)", "value": "2000"}, {"i": 1, "j": 11, "name": "customer(1,11,2)", "value": "3000"}],
  "alpha_nonzeros": {"0": "573/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "23/10", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "118650",
  "dual_value": "118650",
  "weighted_recourse": "59325/2",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,2)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 12: x01 / HH

```
{
  "state": "x01",
  "scenario": 3,
  "demand_column": "HH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "0", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 11, "name": "customer(0,11,3)", "value": "3000"}, {"i": 1, "j": 0, "name": "customer(1,0,3)", "value": "1000"}, {"i": 1, "j": 11, "name": "customer(1,11,3)", "value": "2000"}],
  "alpha_nonzeros": {"0": "3603/80", "1": "2947/80"},
  "capacity_prices": ["0", "0", "0", "743/80", "53/8", "0", "157/10", "299/16", "1", "323/40", "167/16", "1311/80", "0", "467/40", "0", "337/80"],
  "primal_value": "327375/2",
  "dual_value": "327375/2",
  "weighted_recourse": "327375/8",
  "capacity_slacks": ["4000", "5000", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "15000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,3)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 13: x11 / LL

```
{
  "state": "x11",
  "scenario": 0,
  "demand_column": "LL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,0)", "value": "2000"}, {"i": 1, "j": 11, "name": "customer(1,11,0)", "value": "2000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "93600",
  "dual_value": "93600",
  "weighted_recourse": "23400",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "3000", "0", "0", "0", "3000", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "20000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,0)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 14: x11 / HL

```
{
  "state": "x11",
  "scenario": 1,
  "demand_column": "HL",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "2000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,1)", "value": "3000"}, {"i": 1, "j": 11, "name": "customer(1,11,1)", "value": "2000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "119950",
  "dual_value": "119950",
  "weighted_recourse": "59975/2",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "2000", "0", "0", "0", "3000", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "20000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,1)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 15: x11 / LH

```
{
  "state": "x11",
  "scenario": 2,
  "demand_column": "LH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "2000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,2)", "value": "2000"}, {"i": 1, "j": 11, "name": "customer(1,11,2)", "value": "3000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "114050",
  "dual_value": "114050",
  "weighted_recourse": "57025/2",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "3000", "0", "0", "0", "2000", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "20000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,2)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

## Certificate 16: x11 / HH

```
{
  "state": "x11",
  "scenario": 3,
  "demand_column": "HH",
  "facility_values": ["1", "1", "0", "0", "0", "0", "0", "1", "0", "0", "0", "1", "0", "0", "0", "0"],
  "demand_nonzeros": {"0": "3000", "1": "3000"},
  "primal_nonzeros": [{"i": 0, "j": 7, "name": "customer(0,7,3)", "value": "3000"}, {"i": 1, "j": 11, "name": "customer(1,11,3)", "value": "3000"}],
  "alpha_nonzeros": {"0": "527/20", "1": "409/20"},
  "capacity_prices": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "primal_value": "140400",
  "dual_value": "140400",
  "weighted_recourse": "35100",
  "capacity_slacks": ["5000", "5000", "0", "0", "0", "0", "0", "2000", "0", "0", "0", "2000", "0", "0", "0", "0"],
  "demand_slacks": ["0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0", "0"],
  "min_positive_arc_reduced_cost": "0",
  "sufficient_capacity_lhs": "20000",
  "sufficient_capacity_rhs": "6000",
  "disconnected_zero_values": [{"i": 22, "j": 10, "name": "customer(22,10,3)", "value": "0"}],
  "all_checks_pass": true
}
```

\clearpage

