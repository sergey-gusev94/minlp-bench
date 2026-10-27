"""Build source-level binary-resource targets and exact original-mask oracles."""
from pathlib import Path
import json
import discopt.modeling as dm

HERE = Path(__file__).resolve().parent
CASES = {
    'local-contraction': {'weights': [1 << i for i in range(10)], 'capacity': 512,
                          'center': 200, 'fees': [0] * 9 + [10**9], 'constant': 0},
    'native-linear': {'weights': [1 << i for i in range(9)], 'capacity': 400,
                      'center': 137, 'fees': [0] * 8 + [10**8], 'constant': -19},
    'grouped-ties': {'weights': [1, 1, 3, 3, 9, 9, 27, 27, 81, 81],
                     'capacity': 300, 'center': 120, 'fees': [0] * 10, 'constant': 13},
}

for name, data in CASES.items():
    weights, fees = data['weights'], data['fees']
    n = len(weights)
    model = dm.Model('resource-' + name)
    x = model.binary('bit', shape=n)
    model.subject_to(sum(weights[i] * x[i] for i in range(n)) <= data['capacity'])
    # Expand explicitly so the native source recognizer sees only monomials.
    objective = data['constant']
    for i, weight in enumerate(weights):
        objective += (weight * weight - 2 * data['center'] * weight + fees[i]) * x[i]
        for j in range(i):
            objective += 2 * weight * weights[j] * x[i] * x[j]
    model.minimize(objective)
    model.to_nl(str(HERE / (name + '.nl')))
    best, bestmask = None, None
    for mask in range(1 << n):
        resource = sum(weights[i] for i in range(n) if mask >> i & 1)
        if resource > data['capacity']:
            continue
        value = (resource * resource - 2 * data['center'] * resource + data['constant']
                 + sum(fees[i] for i in range(n) if mask >> i & 1))
        if best is None or (value, mask) < (best, bestmask):
            best, bestmask = value, mask
    data.update(expected_exact=best, expected_mask=bestmask)
    print(name, best, bestmask)
(HERE / 'local-models.json').write_text(json.dumps(CASES, indent=2) + '\n')
