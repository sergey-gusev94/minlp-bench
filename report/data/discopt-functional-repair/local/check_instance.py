import json
import logging
import sys
from discopt.modeling import from_nl

class Activations(logging.Handler):
    def __init__(self):
        super().__init__()
        self.count = 0
    def emit(self, record):
        if record.getMessage().startswith('functional repair: verified'):
            self.count += 1

handler = Activations()
logger = logging.getLogger('discopt._relax.functional_repair')
logger.setLevel(logging.DEBUG)
logger.addHandler(handler)
path, out = sys.argv[1:3]
harness = len(sys.argv) > 3 and sys.argv[3] == 'harness'
max_nodes = int(sys.argv[3]) if len(sys.argv) > 3 and not harness else 20
model = from_nl(path)
r = (model.solve(time_limit=60, threads=1) if harness else
     model.solve(time_limit=600, max_nodes=max_nodes, threads=1, deterministic=True))
rec = dict(instance=path.rsplit('/',1)[-1], status=str(r.status), objective=r.objective,
           bound=r.bound, nodes=r.node_count, activations=handler.count)
with open(out,'w') as f:
    json.dump(rec,f,indent=2)
print(json.dumps(rec))
