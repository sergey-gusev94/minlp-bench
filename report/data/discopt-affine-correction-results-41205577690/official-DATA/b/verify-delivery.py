from pathlib import Path
import hashlib
import io
import json
import re
import tarfile

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'discopt-affine-correction-results-41205577690'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = B / 'official-data-reviews/discopt-affine-correction-41205577690-b'
checks = []
inputs = {}


def read(path):
    raw = path.read_bytes()
    inputs[str(path)] = {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
    return raw


def check(name, value):
    checks.append({'check': name, 'pass': bool(value)})


second = json.loads(read(O / 'supplement-result.json'))
check('precisely two remaining locator assumptions', [v['check'] for v in second['failed_checks']] == [
    'all1609 names occur in rendered results text', 'explicit report limit Both feature holds'])
text = read(O / 'complete-results-text.txt').decode()
flat = text.replace('_', '').replace('\n', '').replace(' ', '')
names = [json.loads(line)['instance'] for line in read(P / 'paired-normalized.jsonl').decode().splitlines()]
missing = [name for name in names if name.replace('_', '') not in flat]
check('only five expected wrapped names', missing == ['kall_circlesrectangles_c1r11', 'kall_circlesrectangles_c1r12',
    'kall_circlesrectangles_c1r13', 'kall_circlesrectangles_c6r29', 'kall_circlesrectangles_c6r39'])
for name in missing:
    prefix = name[:-1]
    digit = name[-1]
    check('wrapped full identifier ' + name, re.search(re.escape(prefix) + r'\s+B:[SL]/[OF][^\n]*\n' + digit + r'L?\s*\n', text) is not None)
chapter = read(R / 'report/chapters/discopt-affine-correction-results-41205577690.tex').decode()
check('both holds explicitly retained under actual wording', 'retain both holds' in chapter and 'changes neither prospective production feature-comparison hold' in chapter)
members = json.loads(read(P / 'proposal/postimages/report/data/discopt-affine-correction-results-41205577690/EVIDENCE-MEMBERS.json'))
archive_path = P / 'proposal/postimages/report/data/discopt-affine-correction-results-41205577690/evidence.tar.gz'
raw = read(archive_path)
check('selected409member archive digest', hashlib.sha256(raw).hexdigest() == members['archive']['sha256'])
seen = {}
with tarfile.open(fileobj=io.BytesIO(raw), mode='r:gz') as archive:
    for member in archive:
        if not member.isfile():
            continue
        content = archive.extractfile(member).read()
        check('unique inert archive member ' + member.name, member.name not in seen and '..' not in Path(member.name).parts and not Path(member.name).is_absolute())
        seen[member.name] = {'bytes': len(content), 'sha256': hashlib.sha256(content).hexdigest()}
check('all409 selected archive members exactly read back', len(seen) == 409 and seen == members['all_members'])
result = {'checks': checks, 'total_checks': len(checks), 'failed_checks': [c for c in checks if not c['pass']],
          'resolved_second_reader_checks': [v['check'] for v in second['failed_checks']],
          'wrapped_identifier_cases': missing, 'selected_portable_members_read': len(seen),
          'heavy14GB_archive_read_or_attested': False, 'archive_members_executed': False,
          'input_bindings': inputs}
(O / 'delivery-result.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps({'checks': len(checks), 'failed': result['failed_checks'], 'archive_members': len(seen)}))
