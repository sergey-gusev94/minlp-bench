import atexit
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

OUT = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/repo/discopt-dev')
BASE_SITE = Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages')
run = sys.argv[1]
args = sys.argv[2:]
run_dir = OUT / 'checks' / run
run_dir.mkdir(parents=True, exist_ok=False)
os.environ.update(PYTHONDONTWRITEBYTECODE='1', PYTHONPYCACHEPREFIX=str(run_dir/'pycache'),
                  XDG_CACHE_HOME=str(run_dir/'cache'), TMPDIR=str(run_dir/'tmp'),
                  JAX_PLATFORMS='cpu', OMP_NUM_THREADS='1', OPENBLAS_NUM_THREADS='1',
                  MKL_NUM_THREADS='1', DISCOPT_MILP_CONCURRENT_CROSS='0')
(run_dir/'tmp').mkdir()
sys.dont_write_bytecode = True
sys.pycache_prefix = str(run_dir/'pycache')
sys.path[:0] = [str(REPO/'python'), str(BASE_SITE)]
os.chdir(REPO)
identity = {'argv': args, 'python': sys.executable, 'version':sys.version,
            'source_root':str(REPO), 'dependency_site_read_only':str(BASE_SITE),
            'build':'Reused frozen baseline native extension. No wheel/build/install performed.',
            'git_head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),
            'legacy_seed_override': '--legacy-seed' in args, 'legacy_root_stage_override': '--legacy-root-stage' in args,
            'runner_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            'input_files':{a:hashlib.sha256((REPO/a).read_bytes()).hexdigest() for a in args if (REPO/a).is_file()},
            'test_results': []}
def record():
    files = {}
    for name, module in list(sys.modules.items()):
        p = getattr(module, '__file__', None)
        if name == 'discopt' or name.startswith('discopt.'):
            if p and Path(p).is_file():
                path=Path(p)
                files[name]={'path':str(path),'resolved':str(path.resolve()),
                             'sha256':hashlib.sha256(path.read_bytes()).hexdigest()}
                if path.suffix == '.py':
                    assert path.is_relative_to(REPO/'python'), (name,path)
                    relative=str(path.relative_to(REPO))
                    staged=subprocess.check_output(['git','show',f'HEAD:{relative}'])
                    # Changed production files may still be uncommitted in initial checks.
                    files[name]['head_sha256']=hashlib.sha256(staged).hexdigest()
    identity['imports']=files
    identity['pycache_exists']=(run_dir/'pycache').exists()
    (run_dir/'identity.json').write_text(json.dumps(identity,indent=2)+'\n')
atexit.register(record)
if '--legacy-seed' in args:
    args.remove('--legacy-seed')
    from discopt import solver as S
    old=subprocess.check_output(['git','show','8740242d1688072bd9b444cc106a5b2370ccad86:python/discopt/solver.py'],text=True)
    node=next(n for n in ast.parse(old).body if isinstance(n,ast.FunctionDef) and n.name=='_native_kernel_seed')
    excerpt=ast.get_source_segment(old,node)
    identity['legacy_seed_sha256']=hashlib.sha256(excerpt.encode()).hexdigest()
    exec(compile(excerpt,'<frozen-874-native-seed>','exec'),S.__dict__)
import pytest
class Outcomes:
    def pytest_runtest_logreport(self, report):
        if report.when == 'call' or report.failed:
            identity['test_results'].append({'nodeid':report.nodeid,'when':report.when,'outcome':report.outcome})
plugins = [Outcomes()]
if '--legacy-root-stage' in args:
    args.remove('--legacy-root-stage')
    class LegacyRootStage:
        def pytest_collection_modifyitems(self, items):
            old = subprocess.check_output(['git','show','fd23b5645440da93167f5a6f8bbbabe432548ac6:python/discopt/solver.py'],text=True)
            identity['legacy_root_stage_source_sha256'] = hashlib.sha256(old.encode()).hexdigest()
            for item in items:
                if item.module.__name__.endswith('test_continuous_multistart_deadline'):
                    item.module._SOLVER_SOURCE = old
    plugins.append(LegacyRootStage())
raise SystemExit(pytest.main(args, plugins=plugins))
