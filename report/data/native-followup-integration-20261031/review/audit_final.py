"""Opaque archive, actual build binding and selected-page integration checks."""
from pathlib import Path
from decimal import Decimal
import hashlib
import json
import re
import tarfile

O = Path(__file__).resolve().parent
B = O.parent
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
P = Path('/home/sgusev/work/minlp-theory-speed-20261030/report-discopt-native-followups-20261031')
inputs = {}
checks = []

def read(path):
    path = Path(path)
    data = path.read_bytes()
    inputs[str(path)] = {'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}
    return data

def doc(path):
    return json.loads(read(path))

def check(ok, name):
    checks.append({'check': name, 'pass': bool(ok)})
    if not ok:
        raise AssertionError(name)

def verify(path, expected):
    data = read(path)
    check(len(data) == expected['bytes'] and hashlib.sha256(data).hexdigest() == expected['sha256'], str(path))
    return data

custody = R / 'report/data/native-followup-integration-20261031/custody'
manifest = doc(custody / 'manifest.json')
archive = custody / manifest['archive']['path']
verify(archive, manifest['archive'])
records = {x['path']: x for x in manifest['records']}
with tarfile.open(archive, 'r:gz') as tar:
    members = tar.getmembers()
    check(len(members) == len(records) == 783, 'exact 783 archive records')
    check({m.name for m in members} == set(records), 'exact opaque archive member closure')
    files = directories = 0
    for member in members:
        record = records[member.name]
        check(not member.name.startswith('/') and '..' not in Path(member.name).parts, 'relative safe archive name')
        check(member.mode == record['mode'] and member.uid == record['uid'] and member.gid == record['gid'],
              'archive mode/uid/gid: ' + member.name)
        ns = int(Decimal(member.pax_headers.get('mtime', str(member.mtime))) * 1000000000)
        check(ns == record['mtime_ns'], 'archive exact nanosecond mtime: ' + member.name)
        check(not record['xattrs'], 'empty recorded xattrs: ' + member.name)
        if record['kind'] == 'directory':
            check(member.isdir(), 'archive directory: ' + member.name)
            directories += 1
        else:
            check(member.isfile(), 'archive ordinary file: ' + member.name)
            data = tar.extractfile(member).read()
            check(len(data) == record['bytes'] and hashlib.sha256(data).hexdigest() == record['sha256'],
                  'archive exact file bytes: ' + member.name)
            if member.name.startswith('private-proposal/'):
                actual = P / member.name.removeprefix('private-proposal/')
            else:
                actual = R / 'report/data/discopt-native-followups-20261031/packets' / member.name.removeprefix('installed-packets/')
            check(data == read(actual), 'archive bytes equal original: ' + member.name)
            files += 1
    check((files, directories) == (588, 195), '380 proposal plus 208 diagnostic files, 195 directories')
roundtrip = doc(custody / 'roundtrip.json')
check(roundtrip['archive_sha256'] == inputs[str(archive)]['sha256'], 'Root roundtrip binds actual archive')
check(roundtrip['manifest_sha256'] == inputs[str(custody / 'manifest.json')]['sha256'], 'Root roundtrip binds actual manifest')

source_inputs = doc(B / 'source-inputs.json')
for rel, expected in source_inputs.items():
    verify(R / rel, expected)
check(len(source_inputs) == 814, 'all 814 actual project TeX inputs match frozen build binding')
build = doc(B / 'build-r1/build-receipt.json')
pdf = B / 'build-r1/main.pdf'
check(hashlib.sha256(read(pdf)).hexdigest() == build['PDF_sha256'] == '39e8ea9abec0670f7543930db517bbbe1c13d689bfe56e5b48b1cdb7b1100ecb', 'actual reviewed PDF identity')
check(build['pages'] == 1660 and build['bad_log_lines'] == [], 'actual 1660-page build record')
log = read(B / 'build-r1/main.log').decode(errors='replace')
bad = [line for line in log.splitlines() if re.search(r'Overfull|undefined|multiply defined|duplicate.*destination', line, re.I)]
check(not bad, 'actual final log has no overflow/undefined/duplicate-reference warnings')
aux = '\n'.join(read(R / 'report/chapters' / name).decode() for name in
                ('baselines.aux', 'native-cheap-quadratic.aux', 'jc01-cardinality-anchors.aux'))
labels = {
 'sec:root-native-followups-current-20261031': ('2.15', '55'),
 'sec:discopt-cheap-quadratic-native-20261031': ('47.3', '805'),
 'sec:jc01-affine-first-inference-20261031': ('62.19', '1135'),
}
for label, (section, page) in labels.items():
    check(aux.count('\\newlabel{' + label + '}') == 1 and
          re.search(r'\\newlabel\{' + re.escape(label) + r'\}\{\{' + re.escape(section) + r'\}\{' + page + r'\}', aux) is not None,
          'actual resolved section and printed page: ' + label)
coverage = doc(O / 'coverage.json')
for page in coverage['selected_pages']:
    text = read(O / page['text']).decode()
    check('??' not in text and '\ufffd' not in text, 'selected page text has no unresolved marker/replacement glyph: ' + str(page['physical_page']))
    read(O / page['render'])
current = doc(R / 'report/data/campaign-execution/current-source-chapters.json')
topic_map = doc(R / 'report/data/campaign-execution/topic-map.json')
check(current['document_counts']['main'] == topic_map['document_counts']['main'] == {'topics': 26, 'solver_features': 47}, 'unchanged effective main count projection 26/47')
integration = doc(B / 'integration-check.json')
check(integration['prior_published_head'] == '8cc2beff1cf20766967180ac3b802777181182c6', 'exact publication antecedent')
check(integration['postimages_verified'] == 226 and integration['frozen_authority_files'] == 38,
      'Root integration count binding')
doc(B / 'directory-metadata-repair.json')
(O / 'final-input-identities.json').write_text(json.dumps(inputs, indent=2, sort_keys=True) + '\n')
(O / 'final-audit-results.json').write_text(json.dumps({'checks_passed': len(checks), 'checks': checks,
    'whole_build_underfull_messages': len(re.findall(r'^Underfull', log, re.M)),
    'archive_extracted_or_executed': False, 'saved_program_execution_or_import': False,
    'prior_source_data_science_review_repeated': False}, indent=2) + '\n')
print(json.dumps({'checks_passed': len(checks), 'archive_files': files, 'archive_directories': directories,
                  'actual_source_inputs': len(source_inputs), 'actual_selected_pages': len(coverage['selected_pages'])}))
