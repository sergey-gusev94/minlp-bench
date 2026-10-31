"""Build only the two standalone LaTeX document previews."""
import json
import pathlib
import re
import subprocess

P = pathlib.Path(__file__).resolve().parent
OUT = P / 'apply/report/data/discopt-absolute-deadlines-followup'
builds = [
    ('component', OUT, OUT / 'component.tex'),
    ('clock-status', P / 'build/clock-status', P / 'components/clock-status.tex'),
]
results = []
for name, cwd, tex in builds:
    build = P / 'build' / name
    build.mkdir(parents=True, exist_ok=True)
    commands = []
    for num in [1, 2]:
        argv = ['pdflatex', '-no-shell-escape', '-interaction=nonstopmode', '-halt-on-error', '-output-directory=' + str(build), str(tex)]
        run = subprocess.run(argv, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        (build / f'pass-{num}.stdout').write_bytes(run.stdout)
        commands.append({'argv': argv, 'cwd': str(cwd), 'returncode': run.returncode})
        assert run.returncode == 0, (name, num)
    pdf = build / (tex.stem + '.pdf')
    for argv in [
        ['pdftotext', '-layout', str(pdf), str(build / 'readback.txt')],
        ['pdftoppm', '-png', '-scale-to', '1500', str(pdf), str(build / 'page')],
    ]:
        run = subprocess.run(argv, cwd=build, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        commands.append({'argv': argv, 'cwd': str(build), 'returncode': run.returncode})
        assert run.returncode == 0
    log = (build / (tex.stem + '.log')).read_text()
    counts = {key: len(re.findall(pattern, log, re.I)) for key, pattern in {
        'overfull': r'Overfull',
        'undefined': r'undefined',
        'duplicate_labels': r'multiply defined|destination with the same identifier|duplicate.*(?:label|destination)',
        'underfull': r'Underfull',
    }.items()}
    assert not any(counts[k] for k in ['overfull', 'undefined', 'duplicate_labels']), counts
    (build / 'commands.json').write_text(json.dumps(commands, indent=2) + '\n')
    results.append({'name': name, 'pdf': str(pdf.relative_to(P)), 'pages': len(list(build.glob('page-*.png'))), 'log_counts': counts, 'commands': str((build / 'commands.json').relative_to(P)), 'text_readback': str((build / 'readback.txt').relative_to(P)), 'scope': 'Standalone LaTeX document compilation only; no solver or original report checker.'})
    if name == 'component':
        (OUT / 'component.pdf').write_bytes(pdf.read_bytes())
        (OUT / 'component-readback.txt').write_bytes((build / 'readback.txt').read_bytes())
(P / 'support/component-build-results.json').write_text(json.dumps({'status': 'PASS', 'builds': results}, indent=2) + '\n')
print(json.dumps(results))
