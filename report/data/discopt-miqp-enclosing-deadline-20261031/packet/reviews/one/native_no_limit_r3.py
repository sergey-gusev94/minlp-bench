from pathlib import Path
import hashlib
import json
import numpy as np
import discopt
import discopt._rust as native
import discopt.solver as solver
from discopt.solvers import lp_simplex as LS, lp_pounce as L, qp_pounce as Q, lp_milp_highs as H

results = {}
for label, fn, kwargs in [('simplex', LS.solve_lp, {}), ('highs', H.solve_lp, {}), ('callback-lp', L.solve_lp, {}), ('callback-qp', Q.solve_qp, {'Q': np.eye(1)})]:
    for limit in [None, float('inf')]:
        value = fn(c=np.array([-1.0]), bounds=[(0, 1)], time_limit=limit, **kwargs)
        assert value.status.value == 'optimal', (label, limit, value)
        results[label + '-' + str(limit)] = {'status': value.status.value, 'objective': value.objective}
assert 'native_args = (' in Path(LS.__file__).read_text()
results['runtime'] = {'discopt': discopt.__file__, 'solver': solver.__file__, 'native': native.__file__, 'native_sha256': hashlib.sha256(Path(native.__file__).read_bytes()).hexdigest()}
print(json.dumps(results, indent=2))
