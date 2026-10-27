"""Target activation through the existing native producer; no speed claim."""
import json
from pathlib import Path
import numpy as np
from discopt.modeling import from_nl
from discopt._relax.spatial_producer import solve_with_native_kernel
from discopt.solver import _native_lp_backend
HERE = Path(__file__).resolve().parent
for name, optimum in [('nvs23', -1125.2), ('nvs24', -1033.2)]:
    model = from_nl(f'/home/sgusev/minlp-bench-data/minlplib/nl/{name}.nl')
    result = solve_with_native_kernel(model, max_nodes=10,
        native_lp=_native_lp_backend(), time_limit_s=300, run_propagation=False)
    assert result is not None
    assert result['n_highs_lp_solves'] > 0
    assert result['meta_obj_sense_sign'] == 1.0
    assert result['bound'] + result['meta_obj_offset'] <= optimum
    record = {key: value.tolist() if isinstance(value, np.ndarray) else value
              for key, value in result.items()}
    (HERE/'solves'/f'{name}.native-on.json').write_text(json.dumps(record,indent=2))
    print(name, record['status'], record['bound'], record['n_highs_lp_solves'])
