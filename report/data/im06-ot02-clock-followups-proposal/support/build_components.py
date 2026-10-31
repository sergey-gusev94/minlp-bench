"""Build only the new proposal documents; never run a solver or scientific checker."""
from pathlib import Path
import hashlib
import json
import shutil
import subprocess

OUT = Path(__file__).resolve().parents[1]
REPORT = OUT / 'apply/report'
PREAMBLE = r'''\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
'''

def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)

components = []
for key, owner in [('im06', 'nonsteady-growth-chains'), ('ot02', 'scip-ot02-native-deferral'),
                   ('clock-status', 'discopt-clock-qualification')]:
    source = OUT / 'components' / (key + '.tex')
    put(source, PREAMBLE + '\\begin{document}\n\\sloppy\n' +
        r'\input{../../appends/report/chapters/' + owner + '}\n\\end{document}\n')
    components.append((key, source, REPORT))

engineering = REPORT / 'data/discopt-seed-deadline-implementation'
source = engineering / 'component.tex'
put(source, PREAMBLE + r'''
\title{Discopt native seed deadline repair}
\author{Engineering implementation component}
\date{30 October 2026}
\begin{document}
\maketitle
\sloppy
\noindent This separate implementation component preserves the complete
author fragment below. Its original sealed checkpoint and local reviews
remain implementation evidence. ROOT's actual report integration and two
fresh whole-actual reviews are pending. This component adds no mathematical
family, registered performance event, measurement or advice.
\input{implementation.tex}
\end{document}
''')
components.append(('clock-implementation', source, engineering))

results = []
for key, source, cwd in components:
    build = OUT / 'build' / key
    build.mkdir(parents=True, exist_ok=True)
    records = []
    for passno in [1, 2]:
        cmd = ['pdflatex', '-interaction=nonstopmode', '-halt-on-error',
               '-output-directory=' + str(build), str(source)]
        run = subprocess.run(cmd, cwd=cwd, capture_output=True)
        log = build / f'pass-{passno}.stdout'
        log.write_bytes(run.stdout + run.stderr)
        records.append({'argv': cmd, 'cwd': str(cwd), 'returncode': run.returncode,
                        'stdout': str(log.relative_to(OUT))})
        if run.returncode:
            (build / 'commands.json').write_text(json.dumps(records, indent=2) + '\n')
            raise RuntimeError((key, passno, run.returncode))
    stem = source.stem
    pdf = build / (stem + '.pdf')
    logtext = (build / (stem + '.log')).read_text()
    forbidden = ['Overfull', 'undefined', 'multiply defined', 'duplicate destination',
                 'destination with the same identifier', 'Rerun to get cross-references right']
    issues = [token for token in forbidden if token in logtext]
    text_cmd = ['pdftotext', '-layout', str(pdf), str(build / 'readback.txt')]
    readback = subprocess.run(text_cmd, capture_output=True)
    records.append({'argv': text_cmd, 'returncode': readback.returncode,
                    'stdout': readback.stdout.decode(), 'stderr': readback.stderr.decode()})
    assert readback.returncode == 0
    render_cmd = ['pdftoppm', '-scale-to', '1600', '-png', str(pdf), str(build / 'page')]
    render = subprocess.run(render_cmd, capture_output=True)
    records.append({'argv': render_cmd, 'returncode': render.returncode,
                    'stdout': render.stdout.decode(), 'stderr': render.stderr.decode()})
    assert render.returncode == 0
    if key == 'clock-implementation':
        shutil.copyfile(pdf, engineering / 'component.pdf')
        shutil.copyfile(build / 'readback.txt', engineering / 'component-readback.txt')
    (build / 'commands.json').write_text(json.dumps(records, indent=2) + '\n')
    results.append({'component': key, 'source': str(source.relative_to(OUT)),
                    'pdf': str(pdf.relative_to(OUT)),
                    'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(),
                    'pages_rendered': len(list(build.glob('page-*.png'))),
                    'forbidden_log_findings': issues,
                    'build_passes': 2, 'text_readback': str((build / 'readback.txt').relative_to(OUT)),
                    'visual_inspection': 'pending author inspection of every rendered page',
                    'remaining_underfull_messages': logtext.count('Underfull')})
(OUT / 'support/component-build-results.json').write_text(json.dumps(results, indent=2) + '\n')
print(json.dumps(results, indent=2))
