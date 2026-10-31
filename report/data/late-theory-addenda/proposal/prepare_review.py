"""Freeze the authored addendum after the final standalone build."""
from pathlib import Path
import hashlib
import json
import shutil

OUT = Path(__file__).resolve().parent
PROP = OUT / 'proposed'
DATA = PROP / 'report/data/late-theory-addenda/proposal'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    DATA.mkdir(parents=True, exist_ok=True)
    for name in ('assemble.py', 'verify.py', 'prepare_review.py', 'native-diagnostics.tex',
                 'standalone.tex', 'standalone.pdf', 'standalone.log', 'readback.txt',
                 'README.md', 'main-insertion.tex'):
        shutil.copyfile(OUT / name, DATA / name)
    files = []
    for file in sorted(PROP.rglob('*')):
        if not file.is_file():
            continue
        name = str(file.relative_to(PROP))
        files.append({'source': str(file), 'destination': name, 'bytes': file.stat().st_size,
                      'sha256': sha(file), 'required_input_sha256': None, 'action': 'add'})
    application = {'schema': 1, 'proposal_only': True,
                   'scope': 'Disjoint additions only; parent owns main include insertion and any metadata update.',
                   'required_parent_application_manifest': str(OUT.parent / 'report-path-seven/application-manifest.json'),
                   'required_parent_application_manifest_sha256': sha(OUT.parent / 'report-path-seven/application-manifest.json'),
                   'main_insertion': 'main-insertion.tex', 'files': files,
                   'actual_shared_report_integration_reviewed': False,
                   'measured_membership_or_ledger_change': False, 'production_release': False}
    (OUT / 'application-manifest.json').write_text(json.dumps(application, indent=2) + '\n')

if __name__ == '__main__':
    main()
