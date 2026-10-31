from pathlib import Path
import datetime
import gzip
import hashlib
import io
import json
import shutil

base = Path('/home/sgusev/work/minlp-theory-speed-20261030')
root = Path('/home/sgusev/worktrees/minlp-campaign-report')
packet = base / 'theory/native-cheap-quadratic-strengthening'
out = root / 'report/data/cheap-quadratic-followup'

def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()

def sha(path):
    return sha_bytes(path.read_bytes())

completion = json.loads((packet / 'completion.json').read_text())
target = json.loads((packet / 'review-target.json').read_text())
assert sha(packet / 'review-target.json') == completion['review_target_sha256']
for name, ref in target['files'].items():
    assert sha(packet / name) == ref['sha256'], name
for name, ref in completion['review_files'].items():
    assert sha(packet / name) == ref['sha256'], name
assert len({x['reviewer'] for x in completion['reviews']}) == 2
for ref in completion['reviews']:
    assert ref['verdict'] == 'PASS' and ref['target_sha256'] == completion['review_target_sha256']
    assert sha(packet / ref['receipt']) == ref['receipt_sha256']
    assert sha(packet / ref['report']) == ref['report_sha256']

# Reuse exact existing publication bytes, including reversible gzip payloads.
index = {}
for name in ('report/data/path-seven-evidence/copy-omission-manifest.json',
             'report/data/next-results-evidence/copy-omission-manifest.json'):
    obj = json.loads((root / name).read_text())
    for item in obj['files']:
        dest = item.get('destination')
        if dest and item.get('action') != 'omit':
            index.setdefault(item['source_sha256'], []).append((dest, item.get('encoding', 'identity')))
application = json.loads((base / 'root-integration-next/initial-application.json').read_text())
for name in application['publication_paths']:
    p = root / name
    if p.is_file():
        index.setdefault(sha(p), []).append((name, 'identity'))

files = []
destinations = []
for src in sorted(packet.rglob('*')):
    if not src.is_file():
        continue
    rel = src.relative_to(packet).as_posix()
    data = src.read_bytes()
    h = sha_bytes(data)
    item = {'source': str(src), 'source_bytes': len(data), 'source_sha256': h,
            'original_relative_path': rel}
    if src.suffix in ('.pyc', '.pyo', '.so', '.o', '.a', '.zip') or '__pycache__' in src.parts:
        item.update(action='omit', reason='Compiled/cache/duplicate archive; source, exact original path/hash and recorded build/acquisition provenance retained. No relocatable runtime promise.')
        files.append(item)
        continue
    reference = None
    for name, encoding in index.get(h, []):
        p = root / name
        if not p.is_file():
            continue
        stored = p.read_bytes()
        try:
            decoded = gzip.decompress(stored) if encoding == 'gzip' else stored
        except (OSError, EOFError):
            continue
        if decoded == data:
            reference = (name, encoding, stored)
            break
    if reference:
        name, encoding, stored = reference
        item.update(action='reference', destination=name, encoding=encoding,
                    destination_bytes=len(stored), destination_sha256=sha_bytes(stored))
    else:
        dest = out / rel
        encoded = src.suffix in ('.json', '.jsonl', '.csv', '.log', '.md', '.txt') and len(data) > 524288
        if encoded:
            dest = Path(str(dest) + '.gz')
            stream = io.BytesIO()
            with gzip.GzipFile(filename='', mode='wb', fileobj=stream, mtime=0) as writer:
                writer.write(data)
            stored = stream.getvalue()
        else:
            stored = data
        dest.parent.mkdir(parents=True, exist_ok=True)
        if dest.exists():
            assert dest.read_bytes() == stored
        else:
            dest.write_bytes(stored)
        name = dest.relative_to(root).as_posix()
        item.update(action='gzip' if encoded else 'copy', destination=name,
                    encoding='gzip' if encoded else 'identity', destination_bytes=len(stored),
                    destination_sha256=sha_bytes(stored))
        destinations.append(name)
        index.setdefault(h, []).append((name, item['encoding']))
    files.append(item)

manifest = out / 'copy-omission-manifest.json'
manifest.parent.mkdir(parents=True, exist_ok=True)
manifest.write_text(json.dumps({'schema': 1, 'source_root': str(packet),
    'scope': 'All actual final packet files. References decode to exact original bytes; source, failed attempts, final reviews and checking dependencies retained. Original absolute runtime/source paths may remain necessary.',
    'files': files}, indent=2) + '\n')
destinations.append(manifest.relative_to(root).as_posix())
leaf = root / 'report/chapters/evidence/native-cheap-quadratic.tex'
assert not leaf.exists()
shutil.copyfile(packet / 'report-theory.tex', leaf)
assert sha(leaf) == sha(packet / 'report-theory.tex')
wrapper = root / 'report/chapters/native-cheap-quadratic.tex'
assert not wrapper.exists()
wrapper.write_text(r'''\chapter{Cheap native quadratic strengthening: unmeasured follow-up}
\label{ch:native-cheap-quadratic}
This is an unmeasured engineering continuation within quadratic strengthening.
It adds no family to the 45-family inventory, measured implementation,
ON/OFF advice or ledger event. The exact reviewed author component follows;
its pre-integration release wording describes its sealed checkpoint. The
two independent whole-packet PASS reviews support conditional consideration
of a bounded Discopt root-only pilot and defer a duplicate SCIP port. The
existing source costs, refusal/deadline and native publication gates remain.
No production code or solver comparison follows from this chapter alone.

\begingroup
\let\originaltexttt\texttt
\renewcommand{\texttt}[1]{\originaltexttt{\seqsplit{#1}}}
\input{chapters/evidence/native-cheap-quadratic}
\endgroup

\section{Publication evidence and next gate}
The exact final proof, original-source maps, checking programs and results,
all nonexports, adverse R1 evidence, failed attempts and both final reviews
are preserved by \path{data/cheap-quadratic-followup/copy-omission-manifest.json}.
It records exact copies, reversible gzip, identical references and explicit
compiled/cache omissions. Original absolute paths and recorded facilities
can remain necessary; this is not a relocatable solver package.
The separate root actual-integration receipt records report validation.
ROOT must then separately release and qualify any default-OFF implementation;
the old Discopt path R1 OFF judgment remains unchanged.
''')
main = root / 'report/main.tex'
text = main.read_text()
assert text.count('\\appendix') == 1 and 'chapters/native-cheap-quadratic' not in text
main.write_text(text.replace('\\appendix', '\\include{chapters/native-cheap-quadratic}\n\n\\appendix'))
destinations += [leaf.relative_to(root).as_posix(), wrapper.relative_to(root).as_posix(), 'report/main.tex']
record = {'schema': 1, 'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'completion_sha256': sha(packet / 'completion.json'),
    'target_sha256': completion['review_target_sha256'],
    'author_and_evidence_files_verified': len(target['files']),
    'review_files_verified': len(completion['review_files']),
    'two_final_whole_reviews': 'PASS identical target',
    'byte_identical_report_leaf': {'path': leaf.relative_to(root).as_posix(), 'sha256': sha(leaf)},
    'copy_manifest': {'path': manifest.relative_to(root).as_posix(), 'sha256': sha(manifest)},
    'source_files_inventoried': len(files), 'publication_paths': sorted(set(destinations)),
    'inventory_count_change': 0, 'measurement_or_decision_change': 0,
    'ready_for_code': False, 'root_actual_review': 'PENDING final entire integration and PDF'}
(base / 'root-integration-next/cheap-application.json').write_text(json.dumps(record, indent=2) + '\n')
print(json.dumps({'verified_target': len(target['files']), 'files_inventoried': len(files),
                  'new_publication_paths': len(set(destinations)),
                  'actions': {k: sum(f['action'] == k for f in files) for k in ('copy', 'gzip', 'reference', 'omit')}}, indent=2))
