"""Apply the patch only to disposable plain-file preimages and check postimages."""
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

BASE = Path(__file__).resolve().parent
files = json.loads((BASE / 'preimages.json').read_bytes())['files']
with tempfile.TemporaryDirectory() as directory:
    root = Path(directory)
    for name, refs in files.items():
        if refs['before_sha256'] is not None:
            data = (BASE / 'original' / name).read_bytes()
            assert hashlib.sha256(data).hexdigest() == refs['before_sha256']
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    for args in (['--check'], []):
        subprocess.run(['git', 'apply', *args, str(BASE / 'application.patch')], cwd=root, check=True)
    for name, refs in files.items():
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == refs['after_sha256'], name
print('PASS: all five patch targets reproduce their exact postimages in disposable files')
