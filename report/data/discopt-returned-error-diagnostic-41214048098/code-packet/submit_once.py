"""One authorized POST after sealed gates; bounded correlation reads, no retries."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess
from urllib.parse import urlencode

PACKET = Path(__file__).resolve().parent


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat()


def write_new(name, value):
    with (PACKET / name).open('x') as f:
        json.dump(value, f, indent=2)
        f.write('\n')


def command(label, argv):
    try:
        result = subprocess.run(argv, capture_output=True, timeout=60)
        out, err, code = result.stdout, result.stderr, result.returncode
        timed_out = False
    except subprocess.TimeoutExpired as exc:
        out, err, code = exc.stdout or b'', exc.stderr or b'', None
        timed_out = True
    (PACKET / (label + '.stdout')).write_bytes(out)
    (PACKET / (label + '.stderr')).write_bytes(err)
    write_new(label + '-command.json', {'argv': argv, 'returncode': code, 'timed_out': timed_out, 'UTC': now()})
    return code, out, timed_out


def main():
    assert not (PACKET / 'SUBMITTING_ONCE.json').exists(), 'one-shot journal already exists: never resubmit'
    ready = json.loads((PACKET / 'readiness.json').read_text())
    seal = json.loads((PACKET / 'PRE-DISPATCH-SEAL.json').read_text())
    assert ready['all_gates_pass'] and seal['readiness_sha256'] == sha(PACKET / 'readiness.json')
    assert seal['manifest_sha256'] == sha(PACKET / 'PRE-DISPATCH-MANIFEST.json')
    manifest = json.loads((PACKET / 'PRE-DISPATCH-MANIFEST.json').read_text())
    for name, digest in manifest['files'].items():
        assert sha(PACKET / name) == digest, name
    query = 'repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/runs?' + urlencode({
        'event': 'workflow_dispatch', 'branch': 't3/worker-record-diagnostics', 'per_page': 20})
    code, out, timeout = command('runs-before', ['gh', 'api', query])
    if code != 0:
        write_new('dispatch-receipt.json', {'state': 'SAFE_DEFERRED_BEFORE_POST', 'reason': 'single bounded pre-list failed', 'POST_attempts': 0, 'UTC': now()})
        return
    try:
        before = json.loads(out)['workflow_runs']
    except (ValueError, KeyError, TypeError):
        write_new('dispatch-receipt.json', {'state': 'SAFE_DEFERRED_BEFORE_POST', 'reason': 'pre-list response not interpretable', 'POST_attempts': 0, 'UTC': now()})
        return
    write_new('SUBMITTING_ONCE.json', {'state': 'SUBMITTING_ONCE', 'UTC': now(),
        'method': 'POST', 'endpoint': 'repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/dispatches',
        'inputs_sha256': sha(PACKET / 'dispatch-inputs.json'),
        'reviewed_head': ready['head'], 'readiness_sha256': sha(PACKET / 'readiness.json'),
        'pre_dispatch_seal_sha256': sha(PACKET / 'PRE-DISPATCH-SEAL.json'),
        'before_run_ids': [r['id'] for r in before], 'maximum_POST_attempts': 1,
        'uncertain_outcome_policy': 'retain outcome and stop; no retry, monitoring or resubmission'})
    code, out, timeout = command('dispatch', ['gh', 'api', '--method', 'POST', '--include',
        'repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/dispatches',
        '--input', str(PACKET / 'dispatch-inputs.json')])
    accepted = code == 0 and (b' 204 ' in out or b' 201 ' in out or b' 200 ' in out)
    receipt = {'state': 'ACCEPTED_IDENTITY_PENDING' if accepted else 'POST_OUTCOME_UNCERTAIN_OR_REJECTED_STOPPED',
               'UTC': now(), 'POST_attempts': 1, 'accepted_HTTP_response': accepted,
               'returncode': code, 'timed_out': timeout, 'run': None,
               'retried': False, 'monitored': False, 'results_or_actual_cache_origin_observed': False}
    if accepted:
        code, out, timeout = command('runs-after', ['gh', 'api', query])
        if code == 0:
            try:
                after = json.loads(out)['workflow_runs']
                prior = {r['id'] for r in before}
                matches = [r for r in after if r['id'] not in prior and r['head_sha'] == ready['head']
                           and r['head_branch'] == 't3/worker-record-diagnostics' and r['event'] == 'workflow_dispatch']
                if len(matches) == 1:
                    run = matches[0]
                    receipt['run'] = {k: run[k] for k in ('id', 'html_url', 'head_sha', 'head_branch', 'event', 'created_at')}
                    receipt['state'] = 'ACCEPTED_SINGLE_POST_RUN_CORRELATED'
                else:
                    receipt['correlation'] = {'matching_new_runs': len(matches), 'identity': 'pending; no further lookup'}
            except (ValueError, KeyError, TypeError) as exc:
                receipt['correlation'] = {'parse_failure': str(exc), 'identity': 'pending; no further lookup'}
        else:
            receipt['correlation'] = {'read_failed_or_timed_out': True, 'identity': 'pending; no further lookup'}
    write_new('dispatch-receipt.json', receipt)
    print(json.dumps(receipt, indent=2))


if __name__ == '__main__':
    main()
