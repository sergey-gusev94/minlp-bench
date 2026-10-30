"""Create disjoint publication copies only; never executes source programs."""
from pathlib import Path
import collections
import gzip
import hashlib
import json
import shutil
import subprocess

OUT = Path(__file__).resolve().parent
CAMPAIGN = OUT.parent
ROOT = Path('/home/sgusev/worktrees/minlp-campaign-report')
BASE = CAMPAIGN / 'report-path-seven/proposed'
PROP = OUT / 'proposed'
DATA = 'report/data/late-theory-addenda'
PACKETS = {
    'im07': ('theory/product-category-endpoints', 'final-seal.json', 'final-hashes.json', 'packet_manifest_sha256'),
    'jc09': ('theory/middle-band-pooling-cuts', 'FINAL-SEAL.json', 'MANIFEST.json', 'manifest_sha256'),
    'ot02-native': ('diagnostics/ot02-root-cap', 'seal.json', 'manifest.json', 'manifest_sha256'),
    'jc04-native': ('diagnostics/jc04-native-checkpoint', 'seal.json', 'content-manifest.json', 'content_manifest_sha256'),
    'path-cost': ('quadratic-path-cuts/discopt/improvement-investigation', 'completion.json', 'review-target.json', 'review_target_sha256'),
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def put(name, data):
    path = PROP / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path

def dump(name, data):
    return put(name, (json.dumps(data, indent=2) + '\n').encode())

def entries(manifest):
    files = manifest['files']
    if isinstance(files, dict):
        return [(n, h if isinstance(h, str) else h['sha256']) for n, h in files.items()]
    return [(r['path'], r['sha256']) for r in files]

def main():
    PROP.mkdir(exist_ok=True)
    original = {}
    seals = []
    for key, (rel, sealname, manifestname, pin) in PACKETS.items():
        folder = CAMPAIGN / rel
        seal = json.loads((folder / sealname).read_text())
        raw = (folder / manifestname).read_bytes()
        assert sha(raw) == seal[pin], key
        manifest = json.loads(raw)
        count = 0
        for name, expected in entries(manifest):
            assert sha((folder / name).read_bytes()) == expected, (key, name)
            count += 1
        review_rows = seal.get('reviewers', seal.get('reviews', seal.get('two_fresh_independent_whole_diagnostic_reviews', seal.get('independent_entire_diagnostic_reviews'))))
        if isinstance(review_rows, dict):
            for name, expected in review_rows.items():
                assert sha((folder / name).read_bytes()) == expected, (key, name)
            normalized = []
            for name in ('reviews/reviewer-a.json', 'reviews/reviewer-b.json'):
                review = json.loads((folder / name).read_text())
                assert review['verdict'] == 'PASS' and review['manifest_sha256'] == sha(raw)
                normalized.append({'path': name, 'sha256': sha((folder / name).read_bytes()),
                                   'reviewer': review.get('reviewer', review.get('reviewer_identity')),
                                   'model': review['model']})
            review_rows = normalized
        assert len(review_rows) == 2, key
        identities = []
        for row in review_rows:
            name = row.get('path', row.get('receipt'))
            expected = row.get('sha256', row.get('receipt_sha256'))
            assert sha((folder / name).read_bytes()) == expected, (key, name)
            identities.append(row.get('reviewer', row.get('identity', str(row.get('identity', {})))))
        if all(isinstance(x, str) for x in identities):
            assert identities[0] != identities[1], key
        seals.append({'packet': key, 'source': str(folder), 'seal': sealname,
                      'seal_sha256': sha((folder / sealname).read_bytes()),
                      'manifest': manifestname, 'manifest_sha256': sha(raw),
                      'payload_files_verified': count, 'review_rows': review_rows})
        original[key] = {str(f.relative_to(folder)): sha(f.read_bytes())
                         for f in sorted(folder.rglob('*')) if f.is_file()}

    # Reference only immutable published evidence roots, never unstaged protected
    # files or current mutable registries/tools. Proposed files must be in the
    # parent's exact application list or already tracked.
    applications = json.loads((CAMPAIGN / 'report-path-seven/application-manifest.json').read_text())
    known = {row['destination'] for row in applications['files']}
    known.update(n.decode() for n in subprocess.check_output(
        ['git', '-C', str(ROOT), 'ls-files', '-z', 'report']).split(b'\0') if n)
    prefixes = ('report/data/theory-development/', 'report/data/next-results-evidence/', 'report/data/path-seven-evidence/')
    references = {}
    for name in sorted(known):
        if not name.startswith(prefixes):
            continue
        file = BASE / name
        if not file.is_file():
            file = ROOT / name
        if not file.is_file():
            continue
        raw = file.read_bytes()
        # A compressed evidence reference is valid for its exact decoded bytes.
        if name.endswith('.gz'):
            try:
                plain = gzip.decompress(raw)
            except (gzip.BadGzipFile, EOFError):
                plain = raw
                encoding = 'identity'
            else:
                encoding = 'gzip'
        else:
            plain, encoding = raw, 'identity'
        references.setdefault(sha(plain), {'destination': name, 'payload_sha256': sha(raw),
                                          'payload_bytes': len(raw), 'encoding': encoding,
                                          'reference_source': str(file)})

    inventory = []
    omitted_suffixes = {'.pyc', '.o', '.a', '.so', '.dylib', '.dll'}
    for key, (rel, *_unused) in PACKETS.items():
        folder = CAMPAIGN / rel
        for name, expected in original[key].items():
            source = folder / name
            raw = source.read_bytes()
            assert sha(raw) == expected
            row = {'packet': key, 'source': str(source), 'source_relative': name,
                   'source_bytes': len(raw), 'source_sha256': expected}
            runtime = '__pycache__' in source.parts or source.suffix in omitted_suffixes or raw[:4] == b'\x7fELF'
            if runtime:
                row.update(action='omit', reason='Compiled binary/object or interpreter cache; exact original identity retained. Reproduction requires original authenticated source/build/runtime; no standalone relocation promise.')
            elif expected in references:
                row.update(action='reference', **references[expected])
            else:
                destination = DATA + '/packets/' + key + '/' + name
                if len(raw) > 200_000 and source.suffix not in ('.gz', '.zip', '.pdf', '.png'):
                    payload = gzip.compress(raw, compresslevel=9, mtime=0)
                    destination += '.gz'
                    action, encoding = 'gzip', 'gzip'
                else:
                    payload, action, encoding = raw, 'copy', 'identity'
                put(destination, payload)
                row.update(action=action, destination=destination, payload_sha256=sha(payload),
                           payload_bytes=len(payload), encoding=encoding)
                references[expected] = {k: row[k] for k in ('destination', 'payload_sha256', 'payload_bytes', 'encoding')}
            inventory.append(row)

    leaves = {
        'report/chapters/evidence/late-im07-reviewed.tex': CAMPAIGN / 'theory/product-category-endpoints/report.tex',
        'report/chapters/evidence/late-jc09-reviewed.tex': CAMPAIGN / 'theory/middle-band-pooling-cuts/report.tex',
    }
    for name, src in leaves.items():
        put(name, src.read_bytes())
    for slug, title, label, leaf in (
            ('late-im07-product-endpoints', 'Product/category endpoints: reviewed source deferral', 'ch:late-im07', 'late-im07-reviewed'),
            ('late-jc09-middle-band', 'Middle-band pooling cuts: reviewed source deferral', 'ch:late-jc09', 'late-jc09-reviewed')):
        text = ('\\chapter{' + title + '}\n\\label{' + label + '}\n\n'
                'This UNMEASURED chapter preserves the complete author report leaf byte for byte.\n'
                'The original sealed packet and its status statements remain their dated checkpoint;\n'
                'both solver variants retain separate source/cost and ROOT report/release gates.\n'
                'No implementation, accepted performance recommendation or ledger event is added.\n'
                'Original checking/source/review bytes and omissions are inventoried at\n'
                '\\path{data/late-theory-addenda/copy-omission-manifest.json}.\n\n'
                '\\begingroup\\let\\latetexttt\\texttt\\renewcommand{\\texttt}[1]{\\latetexttt{\\seqsplit{#1}}}\n'
                + ('\\raggedright\n' if slug == 'late-jc09-middle-band' else '') +
                '\\input{chapters/evidence/' + leaf + '}\n\\endgroup\n')
        put('report/chapters/' + slug + '.tex', text.encode())
    put('report/chapters/late-native-diagnostics.tex', (OUT / 'native-diagnostics.tex').read_bytes())
    dump(DATA + '/copy-omission-manifest.json', {
        'schema': 1, 'scope': 'Complete selected five-packet file enumeration at capture time. No original changed; decoded bytes retain source SHA256. References target immutable published/proposed evidence copies only.',
        'packets': seals, 'files': inventory,
        'actions': dict(collections.Counter(row['action'] for row in inventory)),
        'relocation_limit': 'Original programs can retain absolute paths and external Git/build/runtime dependencies. No captured program was executed or retargeted; original manifests and failed attempts are preserved.'})
    (OUT / 'original-packet-files.json').write_text(json.dumps(original, indent=2) + '\n')
    include = ['chapters/late-im07-product-endpoints', 'chapters/late-jc09-middle-band', 'chapters/late-native-diagnostics']
    (OUT / 'main-insertion.tex').write_text(''.join('\\include{' + name + '}\n' for name in include))
    (OUT / 'standalone.tex').write_text(r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\title{Later theory and native diagnostics: proposed report additions}
\author{ROOT integration proposal}
\date{30 October 2026}
\begin{document}
\pagenumbering{alph}
\maketitle
\pagenumbering{roman}
\tableofcontents
\cleardoublepage
\pagenumbering{arabic}
''' + ''.join('\\input{proposed/report/' + name + '}\n' for name in include) + '\\end{document}\n')
    print(json.dumps({'packets': len(PACKETS), 'source_files': len(inventory), 'actions': dict(collections.Counter(row['action'] for row in inventory))}, indent=2))

if __name__ == '__main__':
    main()
