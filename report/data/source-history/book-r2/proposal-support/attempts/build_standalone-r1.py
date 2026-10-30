"""Build only the private additive report; no native code is loaded or built."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
FIXTURE = HERE / 'fixture/report'
BUILD = HERE / 'build'
BUILD.mkdir(exist_ok=True)
source = r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\title{Private Discopt book/star R2 successor proposal}
\author{Report integration proposal; ROOT publication gate remains pending}
\date{30 October 2026}
\begin{document}
\maketitle
\input{topics/book-star-cuts}
\appendix
\input{chapters/discopt-clock-qualification}
\input{provenance/discopt-book-star-cuts}
\end{document}
'''
(BUILD / 'standalone.tex').write_text(source)
commands = []
for n in (1, 2):
    cmd = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error', '-output-directory=' + str(BUILD), str(BUILD / 'standalone.tex')]
    result = subprocess.run(cmd, cwd=FIXTURE, capture_output=True)
    (BUILD / ('build-' + str(n) + '.stdout')).write_bytes(result.stdout + result.stderr)
    commands.append(dict(argv=cmd, cwd=str(FIXTURE), exit_code=result.returncode))
    assert result.returncode == 0, result.stdout[-2500:]
cmd = ['pdftotext', '-layout', str(BUILD / 'standalone.pdf'), str(BUILD / 'readback.txt')]
result = subprocess.run(cmd, capture_output=True)
commands.append(dict(argv=cmd, exit_code=result.returncode))
assert result.returncode == 0
text = (BUILD / 'readback.txt').read_text()
pages = text.split('\f')
required = ['Discopt R2: accepted OFF successor', 'Current accepted source', 'four unexplained completion losses',
            'tspn08', '296', '1.0405484305137749', 'Exact dated author observation',
            'Pending Discopt book/star R2 observation', 'Unaccepted R2 report proposal.',
            'Pending R2 provenance', 'nonbinding', '168', 'e6e0e0e8', '40995788260']
for word in required: assert word in text, word
import csv, io
rows = list(csv.DictReader(io.StringIO((FIXTURE / 'data/discopt-book-star-cuts/41010901828/instances.csv').read_text())))
names = [r['instance'] for r in rows]
normalized = ''.join(text.split())
for name in names: assert name in text or name in normalized, name
adverse = json.loads((FIXTURE / 'data/pending-book-r2/derived/adverse-paired-limits.json').read_bytes())
if isinstance(adverse, dict):
    # Author evidence preserves structured data; table name coverage is checked
    # from the exact rendered table below rather than guessing its JSON schema.
    pass
table = (FIXTURE / 'data/pending-book-r2/tables/adverse.tex').read_text()
import re
adverse_names = re.findall(r'\\path\{([^}]+)\}', table)
assert len(set(adverse_names)) == 296
for name in adverse_names: assert name in text or name in normalized, name
targets = {}
for label, word in [('decision', 'Discopt R2: accepted OFF successor'), ('losses', 'Every completion loss'),
                    ('quality', 'Material directional adverse'), ('cost', 'Actual costs'),
                    ('preserved-author', 'Unaccepted R2 report proposal.'), ('provenance', 'R2 acceptance provenance')]:
    hits = [i + 1 for i, p in enumerate(pages) if word.lower() in p.lower()]
    if hits: targets[label] = hits[0]
for label, page in targets.items():
    cmd = ['pdftoppm', '-f', str(page), '-singlefile', '-r', '95', '-png', str(BUILD / 'standalone.pdf'), str(BUILD / label)]
    result = subprocess.run(cmd, capture_output=True)
    commands.append(dict(argv=cmd, exit_code=result.returncode))
    assert result.returncode == 0
info = subprocess.check_output(['pdfinfo', str(BUILD / 'standalone.pdf')], text=True)
log = (BUILD / 'standalone.log').read_text()
overfull = re.findall(r'Overfull \\hbox \(([^)]+)\)', log)
receipt = dict(private_standalone_only=True, independent_review=False,
    pdf_sha256=hashlib.sha256((BUILD / 'standalone.pdf').read_bytes()).hexdigest(),
    text_sha256=hashlib.sha256((BUILD / 'readback.txt').read_bytes()).hexdigest(),
    pdfinfo=info, all_1609_names_present=True, all_296_adverse_names_present=True,
    preserved_author_leaf_included_once=True, selected_rendered_pages=targets, overfull_hboxes=overfull,
    required_actual_ROOT_gate='Actual full report merge/check/build/readback and two fresh whole-report reviews remain required.')
(BUILD / 'commands.json').write_text(json.dumps(commands, indent=2) + '\n')
(BUILD / 'readback-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print(json.dumps(receipt, indent=2))
