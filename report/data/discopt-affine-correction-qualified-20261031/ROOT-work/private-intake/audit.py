from pathlib import Path
import datetime
import hashlib
import json
import subprocess
import tarfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'report-discopt-affine-correction-qualified-proposal-20261031'
S = B / 'upstream-fixes/discopt-certified-affine-r2'
D = B / 'discopt-affine-correction-dispatch-20261031'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'discopt-affine-report-integration-20261031/private-intake'
observed = {}
checks = []


def check(value, label):
    checks.append({'check': label, 'pass': bool(value)})
    if not value:
        raise AssertionError(label)


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        while data := stream.read(1024 * 1024):
            digest.update(data)
    value = digest.hexdigest()
    observed[str(path)] = value
    return value


def load(path):
    sha(path)
    return json.loads(path.read_text())


def git(*args):
    return subprocess.check_output(['git', '-C', str(R), *args])


seal = load(P / 'SEAL.json')
check(sha(P / 'MANIFEST.json') == seal['manifest_sha256'], 'proposal manifest seal')
check(sha(P / 'ready.json') == seal['ready_sha256'], 'proposal readiness seal')
manifest = load(P / 'MANIFEST.json')
for name, entry in manifest['payload_files'].items():
    check(not Path(name).is_absolute() and '..' not in Path(name).parts, 'payload path ' + name)
    check(sha(P / name) == entry['sha256'] and (P / name).stat().st_size == entry['bytes'], 'payload bytes ' + name)
for name, digest in manifest['original_inputs'].items():
    check(sha(Path(name)) == digest, 'original control ' + name)

ready = load(P / 'ready.json')
application = load(P / 'APPLICATION.json')
check(sha(P / 'APPLICATION.json') == ready['application_sha256'], 'application bound by readiness')
check(not ready['actual_report_integration_performed'] and not ready['actual_report_integration_reviewed'], 'private gate separation')
check(ready['both_feature_holds_remain'] and not ready['new_SOURCE_or_DATA_vote'], 'holds and votes unchanged')
check(len(application['operations']) == 39, '39 explicit operations')
head = application['expected_report_HEAD']
check(head == 'e6bcfbbc1733d0493b6a1c3e0c6917f325be32de', 'expected report head')
inserts = []
for op in application['operations']:
    target = op['target']
    check(not Path(target).is_absolute() and '..' not in Path(target).parts, 'application target path ' + target)
    post = (P / op['postimage']).read_bytes()
    check(hashlib.sha256(post).hexdigest() == op['postimage_sha256'], 'application postimage ' + target)
    if op['operation'] == 'exact_insert':
        old = git('show', head + ':' + target)
        check(hashlib.sha256(old).hexdigest() == op['preimage_sha256'], 'HEAD preimage ' + target)
        anchor = op['anchor_utf8'].encode()
        addition = op['addition_utf8'].encode()
        check(old.count(anchor) == 1, 'unique insertion anchor ' + target)
        expected = old.replace(anchor, addition + anchor if op['insert_before'] else anchor + addition, 1)
        check(expected == post and op['all_original_bytes_preserved_in_order'], 'insertion-only bytes ' + target)
        inserts.append(target)
    else:
        check(op['operation'] == 'new_file' and op['precondition'] == 'ABSENT', 'create-only application ' + target)
        exists = subprocess.run(['git', '-C', str(R), 'cat-file', '-e', head + ':' + target], capture_output=True)
        check(exists.returncode != 0, 'new target absent at bound HEAD ' + target)
check(len(inserts) == 3, 'exactly three existing files inserted')

selected = load(P / 'selected-originals.json')
members = load(P / 'portable-members.json')
recovery = load(P / 'recovery-readback.json')
parts = load(P / 'portable/PARTS.json')
check(len(selected) == 6688 and len(members) == 6694, 'selected/member counts')
check(set(selected).issubset(members) and len(set(members) - set(selected)) == 6, 'six new proposal controls')
check(recovery['status'] == 'PASS' and recovery['members_recovered'] == len(members), 'saved recovery count')
check(set(recovery['observed']) == set(members), 'complete saved recovery index')
for name, entry in members.items():
    check(not Path(name).is_absolute() and '..' not in Path(name).parts, 'portable member path ' + name)
    original = Path(entry['original'])
    check(sha(original) == entry['sha256'] and original.stat().st_size == entry['bytes'], 'selected original ' + name)
    check(recovery['observed'][name] == entry['sha256'], 'saved recovery digest ' + name)
    recovered = P / 'recovered' / name
    check(sha(recovered) == entry['sha256'] and recovered.stat().st_size == entry['bytes'], 'recovered bytes ' + name)
    if name in selected:
        check(selected[name] == entry, 'selected entry unmodified ' + name)
archive_hash = hashlib.sha256()
archive_bytes = 0
for part in parts['parts']:
    path = P / 'portable' / part['path']
    check(sha(path) == part['sha256'] and path.stat().st_size == part['bytes'], 'portable part ' + part['path'])
    check(part['bytes'] <= 33554432, 'part size limit ' + part['path'])
    with path.open('rb') as stream:
        while data := stream.read(1024 * 1024):
            archive_hash.update(data)
            archive_bytes += len(data)
check(archive_hash.hexdigest() == parts['archive_sha256'] == recovery['archive_sha256'], 'concatenated archive digest')
check(archive_bytes == parts['archive_bytes'] == 160770404, 'concatenated archive size')
archive = P / 'packaging/portable.tar.gz'
check(sha(archive) == parts['archive_sha256'], 'local concatenated derivative matches parts')
streamed = {}
with tarfile.open(archive, 'r|gz') as stream:
    for item in stream:
        name = item.name
        check(item.isfile() and name in members and name not in streamed, 'tar regular unique member ' + name)
        entry = members[name]
        check(item.size == entry['bytes'], 'tar size ' + name)
        source = stream.extractfile(item)
        digest = hashlib.sha256()
        while data := source.read(1024 * 1024):
            digest.update(data)
        streamed[name] = digest.hexdigest()
        check(streamed[name] == entry['sha256'], 'tar digest ' + name)
check(set(streamed) == set(members), 'complete streamed portable archive')
check(sum(item['bytes'] for item in members.values()) == parts['original_file_bytes'] == recovery['bytes_recovered'] == 552748225, 'portable uncompressed byte total')

source_ready = load(S / 'ready.json')
source_manifest = load(S / 'MANIFEST.json')
check(source_ready['source']['head'] == 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c', 'candidate source')
check(source_ready['source']['base'] == '8740242d1688072bd9b444cc106a5b2370ccad86', 'base source')
check(source_ready['source']['manifest_sha256'] == sha(S / 'source-review-25/files.json'), 'source25 subject')
for review, entry in source_ready['reviews'].items():
    check(sha(S / 'reviews' / review / 'review.md') == entry['review_sha256'], 'existing SOURCE review ' + review)
    check(sha(S / 'reviews' / review / 'receipt.json') == entry['receipt_sha256'], 'existing SOURCE receipt ' + review)
    for suffix in ['review.md', 'receipt.json']:
        check('source-packet/reviews/' + review + '/' + suffix in members, 'portable final review ' + review + suffix)
qualification = source_ready['qualification']
check((qualification['native_library_tests'], qualification['API_regressions_passed'], qualification['backend_kernel_tests'], qualification['final_ordinary_processes']) == (812, 75, 12, 9), 'qualification counts')
check(qualification['official_NL_rows_admitted'] == 7 and not qualification['full_smoke_adversarial_integration_server_suites_run'], 'parser versus ordinary scope')
check(qualification['ordinary_total_charged_including_prior6'] == 135, 'ordinary charged ledger')
check(source_ready['limits']['immutable_scalar_source_only'] and source_ready['limits']['nonlinear_rows_and_unqualified_certificate_owners_suspended'], 'restrictive source contract')

authority = load(D / 'ROOT-source-acceptance.json')
receipt = load(D / 'dispatch-receipt.json')
wrapper = load(P / 'ROOT-later-comparison-wrapper.json')
check(authority['status'] == 'SOURCE_ACCEPTED_FOR_ONE_RESTRICTIVE_OLD_TO_FIXED_COMPARISON', 'ROOT comparison-only authority')
check(receipt['status'] == 'DISPATCH_ACCEPTED' and 'run' not in receipt and not receipt['new_matching_runs'], 'accepted request without correlated run')
check(receipt['both_feature_holds_remain'] and not receipt['baseline_tag_default_merge_or_harness_changes'], 'dispatch holds')
check(wrapper['ROOT_source_acceptance_sha256'] == sha(D / 'ROOT-source-acceptance.json'), 'wrapper ROOT acceptance binding')
check(wrapper['do_not_redispatch'], 'no duplicate request')
scope = load(P / 'intake-scope.json')
omitted = load(P / 'omitted-declared-originals.json')
check(scope['declared_payloads'] == len(source_manifest['payload_files']) == 135560, 'declared original scope')
check(not scope['heavy_archive']['physically_rehashed_here'], 'heavy archive recertification unclaimed')
check((S / 'custody/payload.tar.gz').stat().st_size == 14265098991, 'heavy archive size only')
check(sha(P / 'omitted-declared-originals.json') == manifest['omitted_declared_manifest_sha256'], 'complete omitted inventory binding')

protected = load(B / 'preserved-worktree.json')['files']
staged = set(git('diff', '--cached', '--name-only', '-z').decode().split('\0'))
check(len(protected) == 476, '476 protected originals')
for name, digest in protected.items():
    check(sha(R / name) == digest and name not in staged, 'protected exact UNSTAGED ' + name)

result = {'schema': 1, 'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
          'verdict': 'PASS', 'checks': len(checks), 'distinct_inputs_hashed': len(observed),
          'payload_files': len(manifest['payload_files']), 'application_operations': len(application['operations']),
          'streamed_portable_members': len(streamed), 'original_bytes_streamed': 552748225,
          'heavy_archive_physically_rehashed': False, 'source_reviews_reused': ['source25-a', 'source25-b'],
          'protected_exact_UNSTAGED': 476, 'new_SOURCE_DATA_actual_report_vote': False,
          'findings': [], 'input_hashes': observed, 'checks_detail': checks}
with (O / 'audit-result.json').open('x') as output:
    json.dump(result, output, indent=2)
    output.write('\n')
print(json.dumps({key: value for key, value in result.items() if key not in ['input_hashes', 'checks_detail']}))
