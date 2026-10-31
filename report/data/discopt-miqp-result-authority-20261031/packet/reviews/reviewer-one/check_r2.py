import hashlib
import json
from pathlib import Path
import numpy as np
import discopt._rust as R
import discopt.solver as S

out = Path(__file__).parent
workspace = Path('/home/sgusev/worktrees/minlp-variable-layout-epoch')
assert 'discopt-miqp-result-authority-20261031/venv/' in R.__file__
assert 'primal_values' in R.PyTreeManager.import_results.__doc__
assert Path(S.__file__).read_bytes() == (workspace/'python/discopt/solver.py').read_bytes()
identity = {m.__name__: {'path': m.__file__, 'sha256': hashlib.sha256(Path(m.__file__).read_bytes()).hexdigest()} for m in (R,S)}
(out/'runtime-r2.json').write_text(json.dumps(identity, indent=2)+'\n')
checks = 3
for exclusion in (False, True):
    t = R.PyTreeManager(2, [0.,0.], [3.,12.], [0], [2], 'best_first')
    t.initialize()
    ids = t.export_batch(1)[2]
    t.import_results(ids, np.array([1e30]), np.array([[1.,4.]]), np.array([False]),
                     sentinel_is_exclusion=np.array([exclusion]), primal_values=np.array([-6.]))
    t.process_evaluated()
    stats = t.stats()
    print(json.dumps({'sentinel_is_exclusion':exclusion, 'stats':stats}),flush=True)
    assert stats['incumbent_value'] == np.inf, 'withdrawn sentinel point became incumbent'
    checks += 1
print('executed checks:',checks,flush=True)
# These are post-veto states. No accepted incumbent is allowed.
assert stats['incumbent_value'] == np.inf, 'R1 remains: vetoed sentinel still imports a checked-primal field'
