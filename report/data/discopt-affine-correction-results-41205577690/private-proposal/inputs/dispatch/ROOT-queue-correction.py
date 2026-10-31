from pathlib import Path
import base64
import datetime
import hashlib
import json
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
D = B / 'discopt-affine-correction-dispatch-20261031'
P = B / 'upstream-fixes/discopt-certified-affine-r2'
H = Path('/home/sgusev/repo/minlp-bench')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
CAND = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
HC = '255831890a6a446257916e8f9e2df039976a9456'
REPORT = 'e6bcfbbc1733d0493b6a1c3e0c6917f325be32de'
SUBJECT = 'b31bf5fefcb9b7e78ffdce4e9a13407f9e7b0a5170b049f616e0040740c0332d'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_new(name, data):
    with (D / name).open('x') as stream:
        json.dump(data, stream, indent=2)
        stream.write('\n')


def api(endpoint):
    return json.loads(subprocess.check_output(['gh', 'api', endpoint]))


def git(root, *args):
    return subprocess.check_output(['git', '-C', str(root), *args])


def verify_review(directory, manifest_name, receipt_name, seal_name, seal_sha):
    assert digest(directory / seal_name) == seal_sha
    seal = json.loads((directory / seal_name).read_text())
    assert digest(directory / manifest_name) == seal['manifest_sha256']
    assert digest(directory / receipt_name) == seal['receipt_sha256']
    manifest = json.loads((directory / manifest_name).read_text())
    for name, entry in manifest['payload_files'].items():
        path = directory / name
        assert path.is_relative_to(directory) and '..' not in Path(name).parts
        assert digest(path) == entry['sha256'], name
        assert path.stat().st_size == entry['bytes'], name
    receipt = json.loads((directory / receipt_name).read_text())
    assert receipt['verdict'] == 'PASS' and receipt['full_scope']
    assert not receipt['required_findings']
    assert digest(directory / 'review.md') == receipt['review_sha256']
    return {'receipt_sha256': digest(directory / receipt_name),
            'manifest_sha256': digest(directory / manifest_name),
            'seal_sha256': seal_sha, 'review_sha256': receipt['review_sha256'],
            'scope': receipt['scope']}


assert not (D / 'dispatch-attempt.json').exists(), 'Do not duplicate a prior request.'
control = json.loads((D / 'ROOT-control-binding.json').read_text())
assert digest(P / 'ready.json') == control['ready_sha256']
assert digest(P / 'MANIFEST.json') == control['manifest_sha256']
assert digest(P / 'SEAL.json') == control['seal_sha256']
ready = json.loads((P / 'ready.json').read_text())
assert ready['source']['base'] == BASE and ready['source']['head'] == CAND
assert ready['source']['manifest_sha256'] == SUBJECT
assert ready['both_independent_complete_source_reviews'] == 'PASS'
for reviewer, bindings in control['two_SOURCE_review_bindings'].items():
    assert digest(P / 'reviews' / reviewer / 'receipt.json') == bindings['receipt_sha256']
    assert digest(P / 'reviews' / reviewer / 'review.md') == bindings['review_sha256']

source_preflight = verify_review(
    D / 'independent-source', 'FINAL-MANIFEST.json', 'FINAL-RECEIPT.json',
    'FINAL-SEAL.json', '73911d6833067627fe41599eec209b1f5e875993df340ed9aaedbb5a02feb5df')
I = D / 'independent-harness'
assert digest(I / 'SEAL.json') == 'a7863c16695e2ef0db2dcfc70c817f14b43233d0794d354331fdae0dc8d4a182'
harness_seal = json.loads((I / 'SEAL.json').read_text())
assert digest(I / 'output-manifest.json') == harness_seal['payload_manifest']['sha256']
harness_manifest = json.loads((I / 'output-manifest.json').read_text())
for item in harness_manifest['files']:
    name = item['path']
    assert '..' not in Path(name).parts and not Path(name).is_absolute()
    assert digest(I / name) == item['sha256'] and (I / name).stat().st_size == item['bytes']
harness_receipt = json.loads((I / 'receipt.json').read_text())
assert harness_receipt['verdict'] == 'PASS_STATIC_DISPATCH_COMPATIBILITY'
assert not harness_receipt['concrete_dispatch_blockers']
assert harness_receipt['candidate'] == CAND and harness_receipt['baseline'] == BASE
assert harness_receipt['harness'] == HC and harness_receipt['source25_manifest_sha256'] == SUBJECT
assert digest(I / 'report.md') == harness_receipt['report_sha256']
harness_preflight = {'receipt_sha256': digest(I / 'receipt.json'),
    'manifest_sha256': digest(I / 'output-manifest.json'),
    'seal_sha256': digest(I / 'SEAL.json'), 'report_sha256': digest(I / 'report.md'),
    'scope': harness_receipt['scope']}

pr = json.loads(subprocess.check_output([
    'gh', 'pr', 'view', '30', '--repo', 'sergey-gusev94/discopt-dev', '--json',
    'url,state,mergedAt,headRefName,headRefOid,baseRefName,baseRefOid,statusCheckRollup,reviews']))
assert pr['state'] == 'OPEN' and pr['mergedAt'] is None
assert pr['headRefOid'] == CAND and pr['baseRefOid'] == BASE
assert pr['baseRefName'] == 'main' and pr['headRefName'] == 'fix/certified-affine-source-r2'
tag = api('repos/sergey-gusev94/discopt-dev/git/ref/tags/baseline')
assert tag['object']['type'] == 'tag'
assert tag['object']['sha'] == '30ecc9f3cddb03ef0dc5927359d625f1d945cf02'
annotated = api('repos/sergey-gusev94/discopt-dev/git/tags/' + tag['object']['sha'])
assert annotated['object']['type'] == 'commit' and annotated['object']['sha'] == BASE
main = api('repos/sergey-gusev94/minlp-bench/git/ref/heads/main')
assert main['object']['sha'] == HC and git(H, 'rev-parse', 'HEAD').decode().strip() == HC
workflow = api('repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml')
assert workflow['state'] == 'active'
source_bindings = {}
for name in ['.github/workflows/bench.yml', 'bench.py', 'sets/full.txt',
             'solvers/build_discopt.sh', 'solvers/discopt_worker.py',
             'solvers/toolchain.env', 'solvers/discopt-constraints.txt']:
    remote = api('repos/sergey-gusev94/minlp-bench/contents/' + name + '?ref=' + HC)
    content = base64.b64decode(remote['content'])
    assert content == git(H, 'show', HC + ':' + name) == (H / name).read_bytes(), name
    source_bindings[name] = {'git_blob': remote['sha'], 'bytes': len(content),
                             'sha256': hashlib.sha256(content).hexdigest()}
names = [line.strip() for line in (H / 'sets/full.txt').read_text().splitlines()
         if line.strip() and not line.lstrip().startswith('#')]
assert len(names) == len(set(names)) == 1609
assert git(R, 'rev-parse', 'HEAD').decode().strip() == REPORT
assert not git(R, 'diff', '--cached', '--name-only', '-z')
protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
assert len(protected) == 476
for name, sha in protected.items():
    assert digest(R / name) == sha, name

payload = {'ref': 'main', 'inputs': {
    'solver': 'discopt', 'candidate': CAND, 'base': BASE, 'set': 'full',
    'time_limit': '60', 'workers': '24', 'cpus': '', 'base_opts': '',
    'cand_opts': '', 'fresh_base': False}}
write_new('dispatch-inputs.json', payload)
write_new('ROOT-live-readiness.json', {
    'PR': pr, 'baseline_tag': tag, 'annotated_baseline': annotated,
    'harness_main': main, 'workflow': workflow, 'source_bindings': source_bindings,
    'report_HEAD': REPORT, 'protected476_exact_UNSTAGED': True})
write_new('ROOT-source-acceptance.json', {
    'ROOT': '/root', 'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'status': 'SOURCE_ACCEPTED_FOR_ONE_RESTRICTIVE_OLD_TO_FIXED_COMPARISON',
    'base': BASE, 'candidate': CAND, 'source_manifest_sha256': SUBJECT,
    'two_existing_complete_SOURCE_reviews': ready['reviews'],
    'independent_source_preflight': source_preflight,
    'independent_harness_preflight': harness_preflight,
    'live_readiness_sha256': digest(D / 'ROOT-live-readiness.json'),
    'scope': 'Exact affine source correction, source-owner contracts, qualified consumers and explicit suspensions. Correctness, availability and cost assessment only.',
    'availability_limits': ready['limits'],
    'integer_or_nonlinear_objective_route': 'Checked feasible points only; no global bound, gap, optimum, infeasibility or exhaustion proof.',
    'frozen_worker_telemetry_limit': 'Ordinary refusal reasons, result.error, proof/primal scope and points are not exported; feasible-only status maps to limit. Reader exceptions keep traceback. No per-reason census can be inferred.',
    'interpretation': 'Read completions, correctness, quality and statuses with time. Errors and limits receive the full cap in primary SGM; short refusal or survivor timing is not faster successful solving.',
    'heavy_archive_limit': 'Indexed supplied full readback authenticated; ROOT/preflight did not physically recertify the 14.26 GB archive. Heavy originals stay local; no complete remote recovery claim.',
    'protocol': 'Published PROTOCOL section 2 step 3; user already authorized queuing ready experiments.',
    'dispatch_input_sha256': digest(D / 'dispatch-inputs.json'),
    'profile': {'workers': 24, 'cpus': 'automatic placement requested', 'memory_mb_default': 16000,
                'memory_limit_not_enforced_for_Discopt_RSS': True,
                'shift_default': 1, 'actual_runtime_build_and_cache_provenance': 'Pending artifacts'},
    'BASE_cache': 'Matching old BASE may be reused; ordinary BASE execution permitted on miss; no forced refresh.',
    'both_feature_holds_remain': True, 'baseline_or_default_transition': False,
    'SCIP_exact_transition_authorization_received': False,
    'DATA_speed_admission_or_global_correctness_vote': False,
    'merge_tag_default_or_ref_action': False})

# One bounded pre-read and post-read identify the newly queued workflow, not a watcher.
before = api('repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/runs?event=workflow_dispatch&per_page=20')
write_new('ROOT-runs-before.json', before)
write_new('dispatch-attempt.json', {
    'status': 'SUBMITTING_ONCE', 'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'inputs_sha256': digest(D / 'dispatch-inputs.json')})
submitted = subprocess.run([
    'gh', 'api', '--method', 'POST',
    'repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/dispatches',
    '--input', str(D / 'dispatch-inputs.json')], capture_output=True, text=True)
(D / 'dispatch.stdout').write_text(submitted.stdout)
(D / 'dispatch.stderr').write_text(submitted.stderr)
write_new('dispatch-command-result.json', {'exit_code': submitted.returncode,
    'stdout_sha256': digest(D / 'dispatch.stdout'), 'stderr_sha256': digest(D / 'dispatch.stderr')})
assert submitted.returncode == 0, 'Request failed or uncertain. Inspect once; never blindly redispatch.'
write_new('dispatch-accepted.json', {'status': 'DISPATCH_REQUEST_ACCEPTED',
    'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'source_acceptance_sha256': digest(D / 'ROOT-source-acceptance.json'),
    'inputs_sha256': digest(D / 'dispatch-inputs.json')})
after = api('repos/sergey-gusev94/minlp-bench/actions/workflows/bench.yml/runs?event=workflow_dispatch&per_page=20')
write_new('ROOT-runs-after.json', after)
old_ids = {item['id'] for item in before['workflow_runs']}
new = [item for item in after['workflow_runs'] if item['id'] not in old_ids
       and item['head_sha'] == HC and item['event'] == 'workflow_dispatch'
       and item['head_branch'] == 'main' and item['workflow_id'] == workflow['id']]
receipt = {'status': 'DISPATCH_ACCEPTED', 'base': BASE, 'candidate': CAND,
    'inputs': payload, 'new_matching_runs': [
        {key: item[key] for key in ['id', 'html_url', 'status', 'head_sha', 'created_at']}
        for item in new],
    'correlation': 'Unique newly created same-workflow/main/harness commit' if len(new) == 1
                   else 'Request accepted; unique correlation pending. Do not redispatch.',
    'source_acceptance_sha256': digest(D / 'ROOT-source-acceptance.json'),
    'both_feature_holds_remain': True, 'DATA_speed_judgment': 'PENDING',
    'baseline_tag_default_merge_or_harness_changes': False, 'watch_or_poll_loop': False}
if len(new) == 1:
    receipt['run'] = new[0]['id']
    receipt['url'] = new[0]['html_url']
write_new('dispatch-receipt.json', receipt)
print(json.dumps(receipt, indent=2))
