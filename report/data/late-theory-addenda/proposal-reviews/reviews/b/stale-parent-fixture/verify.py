"""Read-only verification of this proposed addendum; no source program replay."""
from pathlib import Path
import collections
import gzip
import hashlib
import json
import re
import sys

OUT = Path(__file__).resolve().parent
PROP = OUT / 'proposed'
BASE = OUT.parent / 'report-path-seven/proposed'
ROOT = Path('/home/sgusev/worktrees/minlp-campaign-report')
DATA = 'report/data/late-theory-addenda'
ACTUAL = '--actual-root' in sys.argv

def digest(data):
    return hashlib.sha256(data).hexdigest()

def sha(path):
    return digest(path.read_bytes())

def resolve(name):
    for base in ((ROOT,) if ACTUAL else (PROP, BASE, ROOT)):
        if (base / name).is_file():
            return base / name
    raise ValueError('missing publication input: ' + name)

def run():
    app = json.loads((OUT / 'application-manifest.json').read_text())
    if sha(Path(app['required_parent_application_manifest'])) != app['required_parent_application_manifest_sha256']:
        raise ValueError('parent application manifest changed')
    inventory = json.loads((PROP / DATA / 'copy-omission-manifest.json').read_text())
    source_files = 0
    for row in inventory['files']:
        raw = Path(row['source']).read_bytes()
        if digest(raw) != row['source_sha256'] or len(raw) != row['source_bytes']:
            raise ValueError('source changed: ' + row['source'])
        source_files += 1
        if row['action'] == 'omit':
            if not row['reason']:
                raise ValueError('unexplained omission')
            continue
        payload = resolve(row['destination']).read_bytes()
        if digest(payload) != row['payload_sha256'] or len(payload) != row['payload_bytes']:
            raise ValueError('publication payload changed: ' + row['destination'])
        plain = gzip.decompress(payload) if row['encoding'] == 'gzip' else payload
        if plain != raw:
            raise ValueError('publication is not exact original: ' + row['destination'])
    leaves = {
        'report/chapters/evidence/late-im07-reviewed.tex': 'theory/product-category-endpoints/report.tex',
        'report/chapters/evidence/late-jc09-reviewed.tex': 'theory/middle-band-pooling-cuts/report.tex',
    }
    for name, src in leaves.items():
        if (PROP / name).read_bytes() != (OUT.parent / src).read_bytes():
            raise ValueError('sealed report leaf changed: ' + name)
    original = json.loads((OUT / 'original-packet-files.json').read_text())
    folders = {r['packet']: Path(r['source']) for r in inventory['packets']}
    for key, files in original.items():
        for name, expected in files.items():
            if sha(folders[key] / name) != expected:
                raise ValueError('original packet changed: ' + key + '/' + name)

    # Only additions are proposed. The parent owns insertion into main and
    # current metadata; this task must never manufacture membership or advice.
    protected = set(json.loads((OUT.parent / 'preserved-worktree.json').read_text())['files'])
    names = set()
    for row in app['files']:
        name = row['destination']
        path = Path(name)
        if path.is_absolute() or '..' in path.parts or name in names or name in protected:
            raise ValueError('unsafe/duplicate/protected application path: ' + name)
        if not name.startswith(('report/chapters/late-', 'report/chapters/evidence/late-', DATA + '/')):
            raise ValueError('unexpected ownership: ' + name)
        if row['action'] != 'add' or row['required_input_sha256'] is not None:
            raise ValueError('application changes an existing file: ' + name)
        if sha(Path(row['source'])) != row['sha256']:
            raise ValueError('application payload changed: ' + name)
        if ACTUAL and sha(ROOT / name) != row['sha256']:
            raise ValueError('actual applied payload changed: ' + name)
        names.add(name)
    proposal_members = {str(p.relative_to(PROP)) for p in PROP.rglob('*') if p.is_file()}
    if names != proposal_members:
        raise ValueError('application inventory is not exhaustive')

    def uncomment(text):
        return '\n'.join(re.split(r'(?<!\\)%', line, maxsplit=1)[0] for line in text.splitlines())
    includes = re.findall(r'\\include\{([^}]+)\}', (OUT / 'main-insertion.tex').read_text())
    parent_main = ((ROOT if ACTUAL else BASE) / 'report/main.tex').read_text()
    combined_main = parent_main if ACTUAL else parent_main.replace(
        '\\appendix', (OUT / 'main-insertion.tex').read_text() + '\n\\appendix', 1)
    seen, labels, refs = [], collections.Counter(), set()
    def visit(name, stack=()):
        if name in stack:
            raise ValueError('include cycle: ' + name)
        text = uncomment(combined_main if name == 'report/main.tex' else resolve(name).read_text())
        seen.append(name)
        labels.update(re.findall(r'\\label\{([^}]+)\}', text))
        refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\{([^}]+)\}', text))
        refs.update(re.findall(r'\\hyperref\[([^]]+)\]', text))
        for target in re.findall(r'\\(?:input|include)\{([^}]+)\}', text):
            visit('report/' + (target if Path(target).suffix else target + '.tex'), (*stack, name))
    visit('report/main.tex')
    if len(seen) != len(set(seen)) or any(n != 1 for n in labels.values()) or refs - labels.keys():
        raise ValueError('duplicate inclusion/label or unresolved reference')
    for name in includes:
        if seen.count('report/' + name + '.tex') != 1:
            raise ValueError('late addition not uniquely included')
    log = (OUT / 'standalone.log').read_text()
    if any(word in log for word in ('Overfull', 'undefined', 'duplicate ignored', 'multiply-defined')):
        raise ValueError('standalone layout/reference warning')
    return {'status': 'PASS', 'source_files_verified': source_files,
            'actions': dict(collections.Counter(r['action'] for r in inventory['files'])),
            'application_files': len(names), 'protected_overlap': 0,
            'combined_proposed_main_inputs': len(seen), 'combined_unique_labels': len(labels),
            'both_original_report_leaves_byte_identical': True,
            'actual_root_read_only_verification': ACTUAL,
            'shared_report_modified_by_verifier': False, 'production_released': False,
            'math_source_checks_executed': 'No frozen checker/capture or solver program was executed; manifests, byte copies, graph and layout only.'}

if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
