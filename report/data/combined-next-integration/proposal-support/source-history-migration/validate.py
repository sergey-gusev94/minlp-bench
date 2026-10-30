"""Read-only shared inputs; all fixtures and receipts stay in this packet."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile

PACKET = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT = 'a0234554e6d7906b4a3f6e89085dc95883e3253a'

def run(args, name, cwd, env):
    result = subprocess.run(args, cwd=cwd, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    (PACKET / 'receipts' / name).write_bytes(result.stdout)
    print(name, result.returncode, flush=True)
    if result.returncode: raise SystemExit(result.returncode)

def main():
    fixture = PACKET / 'fixture'
    fixture.mkdir(exist_ok=True)
    if not (fixture / 'report/main.tex').exists():
        with subprocess.Popen(['git', '-C', str(REPO), 'archive', COMMIT, 'report'], stdout=subprocess.PIPE) as proc:
            with tarfile.open(fileobj=proc.stdout, mode='r|') as archive: archive.extractall(fixture, filter='data')
            if proc.wait(): raise RuntimeError('archive failed')
    for p in (PACKET / 'proposed').rglob('*'):
        if p.is_file() and '__pycache__' not in p.parts:
            target = fixture / p.relative_to(PACKET / 'proposed');target.parent.mkdir(parents=True, exist_ok=True);shutil.copyfile(p, target)
    # The five canonical R1 artifacts are intentionally untracked in the live
    # worktree. Capture only exact receipt-bound bytes, never arbitrary dirt.
    acceptance = json.loads((fixture / 'report/data/measured-topic-extension/book-r1/acceptance.json').read_bytes())
    for ref in acceptance['evidence'].values():
        target = fixture / ref['path']
        if not target.exists():
            data = (REPO / ref['path']).read_bytes()
            assert hashlib.sha256(data).hexdigest() == ref['sha256'], ref['path']
            target.parent.mkdir(parents=True, exist_ok=True);target.write_bytes(data)
    gitdir = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--absolute-git-dir'], text=True).strip()
    temp = PACKET / 'temporary';temp.mkdir(exist_ok=True)
    env = dict(os.environ, GIT_DIR=gitdir, PYTHONDONTWRITEBYTECODE='1', TMPDIR=str(temp))
    run(['python3', '-m', 'unittest', 'discover', '-s', 'report/tools', '-p', 'test_measured_extension.py', '-v'], 'v1-tests.log', fixture, env)
    run(['python3', '-m', 'unittest', 'discover', '-s', 'report/tools', '-p', 'test_source_history.py', '-v'], 'successor-tests.log', fixture, env)
    run(['python3', '-m', 'unittest', 'discover', '-s', 'report/tools', '-p', 'test_decision_impact_table.py', '-v'], 'impact-tests.log', fixture, env)
    run(['python3', 'report/tools/check_topic_report.py', '--out', str(PACKET / 'receipts/live-check.json')], 'live-check.log', fixture, env)
    run(['python3', 'report/tools/decision_impact_table.py', 'report/data/campaign-decisions/measured-decisions.json', '--topic-map', 'report/data/campaign-execution/topic-map.json', '--document', 'main', '--out', str(PACKET / 'receipts/impact.tex')], 'live-impact.log', fixture, env)
    generated = fixture / 'report/features/generated/decision-impact.tex'
    assert generated.read_bytes() == (PACKET / 'receipts/impact.tex').read_bytes(), 'live impact changed'
    current = json.loads((PACKET / 'receipts/live-check.json').read_bytes())['current']['documents']['main']
    assert current == {'topics': 21, 'solver_features': 41, 'current_recommendations': 41, 'on': 13, 'off': 28}, current
    run(['python3', str(PACKET / 'check_checkpoint.py')], 'checkpoint-tamper.log', fixture, env)
    print('a023455 unchanged counts and impact: PASS')

if __name__ == '__main__': main()
