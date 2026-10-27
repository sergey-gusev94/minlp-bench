"""Construct mixed-model NL targets and compute independent exact DP optima."""
from pathlib import Path
import json
import discopt.modeling as dm

out = Path(__file__).resolve().parent / "targets"
out.mkdir(exist_ok=True)
cases = {}
for name, n, integer in [("weighted-binary12", 12, False),
                         ("weighted-binary30", 30, False),
                         ("weighted-integer6", 6, True)]:
    model = dm.Model(name)
    x = (model.integer("x", shape=n, lb=-2, ub=3) if integer
         else model.binary("x", shape=n))
    z = model.continuous("z", lb=-20, ub=20)
    weights = [((i * 7) % 11 + 1) * (-1 if i % 4 == 0 else 1) for i in range(n)]
    aggregate = sum(weights[i] * x[i] for i in range(n))
    model.subject_to((aggregate - 6) ** 2 <= 10)
    model.subject_to(z >= (x[0] - 1) ** 2)
    model.subject_to(sum(x[i] for i in range(n)) >= (1 if integer else n // 3))
    model.minimize(z + sum((1 + (i * 3) % 7) * x[i] for i in range(n)))
    model.to_nl(str(out / (name + ".nl")))
    # Enumerate aggregate/count/first-coordinate states independently of the
    # quadratic recognizer. Minimum additive cost is sufficient per state.
    states = {(0, 0, None): 0}
    domain = range(-2, 4) if integer else range(2)
    for i, weight in enumerate(weights):
        next_states = {}
        for (total, count, first), cost in states.items():
            for value in domain:
                key = (total + weight * value, count + value, value if i == 0 else first)
                candidate = cost + (1 + (i * 3) % 7) * value
                if key not in next_states or candidate < next_states[key]:
                    next_states[key] = candidate
        states = next_states
    candidates = [cost + (first - 1) ** 2
                  for (total, count, first), cost in states.items()
                  if (total - 6) ** 2 <= 10 and count >= (1 if integer else n // 3)]
    cases[name] = {"expected_objective": min(candidates), "weights": weights,
                   "aggregate_interval": [3, 9], "integer": integer, "n": n}
    print(name, cases[name]["expected_objective"])
(out / "references.json").write_text(json.dumps(cases, indent=2) + "\n")
