"""Exercise current recipe/cache code using fake solves and a temporary cache."""
import argparse
from contextlib import redirect_stdout
import importlib.util
from io import StringIO
import json
from pathlib import Path
import subprocess
import tempfile
from unittest import mock

ROOT = Path('/home/sgusev/.t3/worktrees/minlp-bench/t3-5e66d9c3')
spec = importlib.util.spec_from_file_location('bench', ROOT / 'bench.py')
bench = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bench)

with tempfile.TemporaryDirectory() as directory:
    home = Path(directory)
    recipe_root = home / 'recipe'
    for name in bench.RECIPES['discopt'] + ['solvers/discopt_worker.py']:
        p = recipe_root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes((ROOT / name).read_bytes())
    lock = home / 'deps.lock'
    lock.write_text('# fake lock for serialization qualification only\n@EXPLICIT\nfixture-package\n')
    current_worker = (ROOT / 'solvers/discopt_worker.py').read_bytes()
    old_worker = subprocess.check_output(['git', '-C', str(ROOT), 'show',
                  '255831890a6a446257916e8f9e2df039976a9456:solvers/discopt_worker.py'])
    full = bench.load_set('full')
    cohort = bench.load_set('diag-discopt-affine-telemetry-20261031')
    data = home / 'data'
    (data / 'nl').mkdir(parents=True)
    for name in full:
        (data / 'nl' / (name + '.nl')).touch()
    selected = full
    calls = []
    def fake_solve(task, cpu, run):
        calls.append(dict(task))
        return {**task, 'cpu': cpu, 'wall': 0.0, 'status': 'error', 'returned_error': 'fixture'}
    with mock.patch.multiple(bench, ROOT=recipe_root, HOME=home, DATA=data, DISCOPT_DEPS_LOCK=lock), \
            mock.patch.object(bench, 'load_set', side_effect=lambda name: selected), \
            mock.patch.object(bench, 'resolve', side_effect=lambda solver, ref: ref), \
            mock.patch.object(bench, 'build', return_value=Path('/fake-build')), \
            mock.patch.object(bench, 'git', return_value='fixture-harness'), \
            mock.patch.object(bench, 'report'), mock.patch.object(bench, 'solve', side_effect=fake_solve):
        def run(label):
            args = argparse.Namespace(solver='discopt', set=label,
                base='8740242d1688072bd9b444cc106a5b2370ccad86',
                cand='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c', time_limit=60,
                memory_mb=16000, workers=24, cpus=None, base_opt=[], cand_opt=[],
                fresh_base=False, out=str(home / label))
            calls.clear()
            with redirect_stdout(StringIO()):
                bench.run_bench(args)
            return json.loads((home / label / 'run.json').read_text()), list(calls)
        (recipe_root / 'solvers/discopt_worker.py').write_bytes(old_worker)
        old_build_recipe = bench.recipe('discopt')
        old_recipe = bench.recipe('discopt', ['solvers/discopt_worker.py'])
        old, old_calls = run('canonical-full-fixture')
        baseline_snapshot = {p: p.read_bytes() for p in (home / 'baselines').rglob('*') if p.is_file()}
        (recipe_root / 'solvers/discopt_worker.py').write_bytes(current_worker)
        assert bench.recipe('discopt') == old_build_recipe
        new_recipe = bench.recipe('discopt', ['solvers/discopt_worker.py'])
        assert new_recipe != old_recipe
        selected = cohort
        new, new_calls = run('diagnostic-fixture')
        assert new['base_reused_from'] is None
        assert len(new_calls) == 16 and sum(t['arm'] == 'base' for t in new_calls) == 8
        assert {t['name'] for t in new_calls} == set(cohort)
        assert all(p.read_bytes() == b for p, b in baseline_snapshot.items())
        repeated, repeated_calls = run('repeat-diagnostic-fixture')
        assert repeated['base_reused_from']['run'] == new['dir']
        assert len(repeated_calls) == 8 and all(t['arm'] == 'cand' for t in repeated_calls)
        assert len(list((home / 'baselines/discopt').iterdir())) == 2
        print(json.dumps({'PASS': True, 'fake_solves_only': True, 'build_recipe_unchanged': True,
              'fixture_old_results_recipe': old_recipe, 'fixture_new_results_recipe': new_recipe,
              'canonical_full_cache_untouched': True, 'diagnostic_base_solves': 8,
              'diagnostic_cand_solves': 8, 'repeat_observed_base_origin': 'diagnostic-fixture',
              'actual_runner_lock_recipe_and_cache_origin': 'not observed until run artifact'}, indent=2))
