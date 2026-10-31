#!/usr/bin/env python3
"""Copy immutable data and ordinary calculators; never run a solver."""
import hashlib
import json
import os
import subprocess
from pathlib import Path

P = Path(__file__).resolve().parents[1]
B = P.parents[1]
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
REPORT = 'b88359fc660a6f595e92334c5240b6a87ca0bff8'
HARNESS = '255831890a6a446257916e8f9e2df039976a9456'

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + '\n')

def main():
    commands = []
    inputs = []
    def pin(repo, commit, source, destination):
        argv = ['git', '-C', str(repo), 'show', commit + ':' + source]
        result = subprocess.run(argv, capture_output=True, check=False)
        commands.append({'argv': argv, 'returncode': result.returncode,
                         'stdout_sha256': sha(result.stdout), 'stderr': result.stderr.decode()})
        if result.returncode:
            raise RuntimeError(commands[-1])
        target = P / 'intake' / destination
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(result.stdout)
        inputs.append({'repository': str(repo), 'commit': commit, 'source': source,
                       'copy': str(target.relative_to(P)), 'bytes': len(result.stdout),
                       'sha256': sha(result.stdout)})
    for source, dest in [('bench.py', 'pinned-tools/bench.py'),
                         ('PROTOCOL.md', 'protocol/PROTOCOL.md'),
                         ('sets/full.txt', 'reference/full.txt'),
                         ('.github/workflows/bench.yml', 'protocol/bench.yml'),
                         ('data/minlplib.sha256', 'reference/minlplib.sha256')]:
        pin(H, HARNESS, source, dest)
    for source, dest in [('report/tools/analyze_run.py', 'pinned-tools/analyze_run.py'),
                         ('report/baselines/execution-and-controls.tex', 'protocol/execution-and-controls.tex'),
                         ('report/baselines/current-scip-self.tex', 'protocol/current-scip-self.tex'),
                         ('report/baselines/frozen-references.tex', 'protocol/frozen-references.tex'),
                         ('report/chapters/baseline-correctness.tex', 'protocol/baseline-correctness.tex')]:
        pin(R, REPORT, source, dest)
    prefix = 'report/data/scip-shared-scalar-graphs/41048856763/evidence/intake/'
    pin(R, REPORT, prefix + 'reference/instancedata.csv', 'reference/instancedata.csv')
    for name in ['run.json', 'results.jsonl', 'instances.csv', 'summary.json', 'report.md']:
        pin(R, REPORT, prefix + 'origin40779254550/' + name, 'origin40779254550/' + name)
    for name in ['run.json', 'instances.csv', 'summary.json', 'report.md']:
        pin(R, REPORT, 'report/data/scip-baseline-corrected-ab5d7f0d/40779254550/' + name,
            'published-self40779254550/' + name)
    # Bind all immutable local source/review/dispatch inputs, without importing them.
    external = {}
    for relative in ['native-pilots/scip-ot02-source-r2',
                     'native-pilots/scip-ot02-source-r2-root-preflight',
                     'native-pilots/scip-ot02-source-r2-root-dispatch']:
        for source in sorted((B / relative).rglob('*')):
            if source.is_file():
                data = source.read_bytes()
                external[str(source)] = {'sha256': sha(data), 'bytes': len(data)}
    write_json(P / 'intake/pinned-inputs.json', {'git_inputs': inputs, 'local_inputs': external})
    write_json(P / 'intake/pin-commands.json', commands)
    ref = P / 'intake/reference/instancedata.csv'
    home = P / 'preparation/replay-home/minlplib'
    home.mkdir(parents=True, exist_ok=True)
    (home / 'instancedata.csv').write_bytes(ref.read_bytes())
    replay = P / 'intake/harness-replay'
    replay.mkdir(parents=True, exist_ok=True)
    for name in ['run.json', 'results.jsonl']:
        (replay / name).write_bytes((P / 'canonical' / name).read_bytes())
    (P / 'intake/prospective-affected.txt').write_bytes(
        (B / 'native-pilots/scip-ot02-source-r2-root-dispatch/prospective-affected.txt').read_bytes())
    env = dict(os.environ, BENCH_HOME=str(home.parent), PYTHONDONTWRITEBYTECODE='1')
    specs = [
        ('harness-report', ['python3', str(P / 'intake/pinned-tools/bench.py'), 'report', str(replay)], env),
        ('normal-calculator', ['python3', str(P / 'intake/pinned-tools/analyze_run.py'), str(P / 'canonical'),
                              '--affected', str(P / 'intake/prospective-affected.txt'),
                              '--self-comparison', str(P / 'intake/published-self40779254550'),
                              '--label', 'scip-ot02-41097288193', '--out', str(P / 'intake/calculator')], env)]
    replays = []
    for label, argv, environment in specs:
        result = subprocess.run(argv, capture_output=True, env=environment, check=False)
        (P / 'intake' / (label + '.stdout')).write_bytes(result.stdout)
        (P / 'intake' / (label + '.stderr')).write_bytes(result.stderr)
        replays.append({'label': label, 'argv': argv, 'returncode': result.returncode,
                        'environment_overrides': {k: environment[k] for k in ['BENCH_HOME', 'PYTHONDONTWRITEBYTECODE']},
                        'stdout_sha256': sha(result.stdout), 'stderr_sha256': sha(result.stderr)})
        write_json(P / 'intake/replay-commands.json', replays)
        if result.returncode:
            raise RuntimeError(replays[-1])
    exact = {name: (replay / name).read_bytes() == (P / 'canonical' / name).read_bytes()
             for name in ['instances.csv', 'summary.json', 'report.md']}
    write_json(P / 'intake/harness-replay-exact.json', exact)
    assert all(exact.values()), exact
    print(json.dumps({'pinned_git_inputs': len(inputs), 'local_immutable_inputs': len(external),
                      'ordinary_report_replay_exact': exact, 'normal_calculator': 'completed'}))

if __name__ == '__main__':
    main()
