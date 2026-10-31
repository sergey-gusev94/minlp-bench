import json, hashlib
from pathlib import Path
import numpy as np
from discopt import _rust
assert 'primal_values' in _rust.PyTreeManager.import_results.__doc__
print('module', _rust.__file__, hashlib.sha256(Path(_rust.__file__).read_bytes()).hexdigest())
for exclusion in [False, True]:
    tree = _rust.PyTreeManager(1, [0.], [1.], [0], [1], 'best_first')
    tree.initialize()
    _, _, ids, _ = tree.export_batch(1)
    tree.import_results(ids, np.array([1e30]), np.array([[1.]]), np.array([False]),
                        sentinel_is_exclusion=np.array([exclusion]), primal_values=np.array([-1.]))
    tree.process_evaluated()
    stats = tree.stats()
    print(json.dumps({'exclusion':exclusion, 'stats':stats}, sort_keys=True))
    assert stats['incumbent_value'] == np.inf, 'stale primal evidence escaped sentinel downgrade'
print('executed assertions: 3')
