"""Transport immutable Git blobs into a private plain-file validation fixture."""
from pathlib import Path
import contextlib
import hashlib
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
import traceback

HERE = Path(__file__).resolve().parent
REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
ORIGIN = '9b332a9fed93a04c11213296581c923cbefb78e5'
FIXTURE = HERE / 'fixture'
FIXTURE.mkdir(exist_ok=True)
os.environ['GIT_DIR'] = subprocess.check_output(['git', '-C', str(REPO), 'rev-parse', '--absolute-git-dir'], text=True).strip()
os.environ['TMPDIR'] = str(HERE / 'temporary')
Path(os.environ['TMPDIR']).mkdir(exist_ok=True)
sys.dont_write_bytecode = True
all_names = subprocess.check_output(['git', '-C', str(REPO), 'ls-tree', '-r', '--name-only', ORIGIN], text=True).splitlines()
names = set(all_names)
materialized = []

def git(name): return subprocess.check_output(['git', '-C', str(REPO), 'show', ORIGIN + ':' + name])
def materialize(name):
    target = FIXTURE / name
    if target.exists(): return
    target.parent.mkdir(parents=True, exist_ok=True)
    b = git(name)
    target.write_bytes(b)
    materialized.append({'path': name, 'sha256': hashlib.sha256(b).hexdigest()})

# All source graphs/tools are immutable 9b files; no mutable report read occurs.
for name in all_names:
    if name.startswith('report/') and (name.endswith('.tex') or name.startswith('report/tools/')):
        materialize(name)
# The production checkpoint protects these exact live bytes as well as snapshots.
protected = ('report/data/measured-topic-extension/book-r1/', 'report/data/next-results-integration/',
             'report/data/next-results-evidence/book-star-cuts/',
             'report/data/theory-development/jc03-solver-qualification/',
             'report/data/discopt-book-star-cuts/40995788260/', 'report/features/generated/book-star-r1/')
for name in all_names:
    if name.startswith(protected): materialize(name)
for p in sorted((HERE / 'proposed').rglob('*')):
    if p.is_file():
        target = FIXTURE / p.relative_to(HERE / 'proposed')
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(p.read_bytes())
main = FIXTURE / 'report/main.tex'
raw_main = git('report/main.tex')
line = b'\\include{chapters/pending-book-r2}\n'
assert raw_main.count(line) == 1
main.write_bytes(raw_main.replace(line, b'', 1))

sys.path.insert(0, str(FIXTURE / 'report/tools'))
import check_topic_report as checker
import measured_extension as ext
import source_history as hist
failures = []
# Missing immutable fixture blobs are loaded by exact pathname. No checker rule,
# production constant or source-history transport is mocked or weakened.
for attempt in range(200):
    try:
        result = checker.check(FIXTURE / 'report')
        break
    except FileNotFoundError as e:
        failures.append({'phase': 'immutable-fixture-completion', 'attempt': attempt + 1,
                         'error': str(e), 'traceback': traceback.format_exc()})
        name = Path(e.filename).relative_to(FIXTURE).as_posix()
        if name not in names: raise
        materialize(name)
else: raise RuntimeError('Fixture completion exhausted')

campaign = ext.load_campaign(FIXTURE / 'report')
fid = 'discopt-book-star-cuts'
assert campaign['current_sources'][fid]['candidate'] == 'c16c3f4377dcb0c88a1e0a2d314ade7066c65437'
assert campaign['current_decisions'][fid]['run'] == '41010901828'
assert campaign['source']['features'][-3]['candidate'] == 'e6e0e0e8fdcc70e2b488762a231bdf19a2555f7c'
assert result['current']['documents']['main'] == {'topics': 22, 'solver_features': 43, 'current_recommendations': 43, 'on': 13, 'off': 30}
assert result['current']['extension_measurements'] == 4 and result['current']['successor_events'] == 1

# Important actual-proposal failure boundaries; only private copies are changed,
# and every mutation is restored before the next check.
adversarial = []
def rejects(name, replacement, message):
    p = FIXTURE / name
    b = p.read_bytes()
    try:
        p.write_bytes(replacement)
        try: ext.load_campaign(FIXTURE / 'report')
        except (ValueError, FileNotFoundError) as e:
            assert message in str(e), (message, str(e))
            adversarial.append({'case': name, 'expected_rejection': message, 'actual': str(e)})
        else: raise AssertionError('invalid proposal was accepted')
    finally: p.write_bytes(b)

prefix = 'report/data/source-history/book-r2/'
rejects(prefix + 'data-review-a.json', b'{}', 'bound input hash')
rejects('report/data/measured-topic-extension/book-r1/acceptance.json', b'{}', 'immutable R1 evidence')
rejects('report/data/discopt-book-star-cuts/41010901828/results.jsonl', b'{}', 'bound input hash')
descriptor = FIXTURE / 'report/data/source-history/revisions.json'
rejects('report/data/source-history/revisions.json', descriptor.read_bytes() + b' ', 'unapproved successor descriptor')
pin = hist.HISTORY_SHA256
try:
    hist.HISTORY_SHA256 = None
    try: ext.load_campaign(FIXTURE / 'report')
    except ValueError as e:
        assert 'unapproved successor descriptor' in str(e)
        adversarial.append({'case': 'unpinned-descriptor', 'actual': str(e)})
    else: raise AssertionError('missing pin accepted')
finally: hist.HISTORY_SHA256 = pin

(HERE / 'validation').mkdir(exist_ok=True)
for name, data in [('actual-proposal-check.json', result), ('actual-proposal-adversarial.json', adversarial),
                   ('fixture-Git-inputs.json', materialized), ('fixture-completion-attempts.json', failures)]:
    (HERE / 'validation' / name).write_text(json.dumps(data, indent=2) + '\n')
(HERE / 'validation/final-projection.json').write_text(json.dumps({
    'current_source': campaign['current_sources'][fid], 'current_decision': campaign['current_decisions'][fid],
    'first_source': next(s for s in campaign['source']['features'] if s['solver']+'-'+s['feature'] == fid),
    'current_counts': result['current'], 'metadata_prefixes': 'Original immutable 9b bytes/objects retained; one matrix and ledger suffix only',
    'private_fixture_only': True, 'independent_review': False}, indent=2) + '\n')
print(json.dumps({'PASS': True, 'current': result['current'], 'adversarial_checks': len(adversarial),
                  'immutable_fixture_blobs': len(materialized), 'fixture_completion_attempts': len(failures)}, indent=2))
