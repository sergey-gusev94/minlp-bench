from pathlib import Path
import hashlib
import json
import re
import zipfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
I = B / 'discopt-affine-correction-run-identity-20261031'
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
checks = []


def check(name, value):
    checks.append({'check': name, 'pass': bool(value)})


records = {(r['name'], r['arm']): r for r in map(json.loads, (I / 'artifact/results.jsonl').read_text().splitlines())}
supplied = json.loads((P / 'workflow-progress.json').read_text())
pattern = re.compile(r'^(\S+) \[(\d+)/1609\] (\S+) (base|cand): (\S+) ([\d.]+)s$')
by_log = {}
with zipfile.ZipFile(I / 'workflow-logs.zip') as archive:
    for name in ['0_bench.txt', 'bench/3_Run benchmark.txt']:
        text = archive.read(name).decode('utf-8-sig')
        parsed = [list(m.groups()) for line in text.splitlines() if (m := pattern.match(line))]
        check('1609 direct workflow events ' + name, len(parsed) == 1609 and sorted(int(row[1]) for row in parsed) == list(range(1, 1610)))
        check('direct event identities/order ' + name, [r[1:] for r in parsed] == [r[1:] for r in supplied])
        for row in parsed:
            rec = records[row[2], row[3]]
            check('direct event raw status/wall ' + name + '/' + row[2], row[4] == rec.get('status') and float(row[5]) == round(rec['wall'], 1))
        by_log[name] = {'progress_events': len(parsed), 'decoded_sha256': hashlib.sha256(text.encode()).hexdigest()}
        check('actual empty options/noFresh env ' + name, all(token in text for token in [
            'SOLVER: discopt', 'BASE: 8740242d1688072bd9b444cc106a5b2370ccad86',
            'CAND: ef4ab0d18d430cbd432eee2e9b21202f4dbea30c', 'SET: full', 'TIME_LIMIT: 60', 'WORKERS: 24',
            'FRESH_BASE: false']))
candidate = [r for (n, a), r in records.items() if a == 'cand']
warnings = [r for r in candidate if 'warning' in r.get('output_tail', '').lower()]
check('177 actual threads1 forwarding warnings', len(warnings) == 177 and all("'threads': 1" in r['output_tail'] and 'passed to HiGHS' in r['output_tail'] for r in warnings))
check('all1550 returned errors lack cause and traceback', sum(r.get('status') == 'error' for r in candidate) == 1550
      and all(not r.get('error') and not r.get('traceback') for r in candidate if r['status'] == 'error'))
check('available error tails obey3000char cap', all(len(r.get('output_tail', '')) <= 3000 for r in candidate))
result = {'checks': checks, 'total_checks': len(checks), 'failed_checks': [x for x in checks if not x['pass']],
    'direct_original_workflow_logs_parsed': by_log, 'no_archived_program_executed': True}
(O / 'workflow-crosscheck.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'failed': result['failed_checks']}))
