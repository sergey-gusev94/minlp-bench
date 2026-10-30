# Static checks only

No project module was imported, and no tests were collected or executed.
The commands below use only Python standard-library artifact operations.
They check AST syntax, source structure, metadata, and SHA256 identities.
They provide no behavior, timing, native parity, or independent review receipt.

Source investigation used `pwd`, scoped `rg --files` and `rg -n`, named
`cat`/`sed` reads, `ls`, `test`, and `git status --short` for workspace context.
Some discovery paths did not exist; the later named Source and Model reads
are identified in HANDOFF.md. New files were authored using apply_patch;
the two new directories were created with mkdir. A standard-library Python
script recorded input-hashes.json after source reads, before final comparison.
No project validator or generator was run.

The first static check was the following command, which completed successfully.
It reported three AST parses, 15 authored test methods, no kernel assertions,
only the three listed standard-library imports, and 11 unchanged input hashes.

```bash
python - <<'PY'
import ast
import hashlib
import json
from pathlib import Path
root = Path('/home/sgusev/repo/minlp-notes')
feature = root / 'solver_improvements/consolidated/features/onoff_star'
work = root / 'solver_improvements/consolidated/work/oct25-consolidation/onoff-star-port'
for path in sorted(feature.glob('*.py')):
    tree = ast.parse(path.read_text(), filename=str(path))
    tests = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    print(path.name, 'AST OK;', len(tests), 'authored tests')
    if path.name == 'kernel.py':
        guards = [n for n in ast.walk(tree) if isinstance(n, ast.Assert)]
        imports = [ast.unparse(n) for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))]
        if guards:
            raise SystemExit('Unexpected assertion in kernel')
        print('kernel imports:', imports)
inputs = json.loads((work / 'input-hashes.json').read_text())['inputs']
for item in inputs:
    raw = Path(item['path']).read_bytes()
    if len(raw) != item['bytes'] or hashlib.sha256(raw).hexdigest() != item['sha256']:
        raise SystemExit('Input identity changed: ' + item['path'])
print('All', len(inputs), 'recorded input identities unchanged at comparison.')
PY
```

The final artifact command below also writes static-checks.json and
subject-hashes.json. The latter pins all other files in the two new trees,
including static-checks.json, and excludes itself to avoid recursive hashing.
Its actual result is in static-checks.json. Input equality refers to the
recorded endpoints only; no lock or transient-edit claim is made.

```bash
python - <<'PY'
import ast
import hashlib
import json
from pathlib import Path
root = Path('/home/sgusev/repo/minlp-notes')
feature = root / 'solver_improvements/consolidated/features/onoff_star'
work = root / 'solver_improvements/consolidated/work/oct25-consolidation/onoff-star-port'
def identity(path):
    raw = path.read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}
parses = []
for path in sorted(feature.glob('*.py')):
    tree = ast.parse(path.read_text(), filename=str(path))
    methods = [n.name for n in ast.walk(tree) if isinstance(n, ast.FunctionDef) and n.name.startswith('test_')]
    if path.name == 'kernel.py':
        if any(isinstance(n, ast.Assert) for n in ast.walk(tree)):
            raise SystemExit('Kernel assertion found')
        modules = [n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)]
        if modules != ['fractions', 'math', 'time'] or any(isinstance(n, ast.Import) for n in ast.walk(tree)):
            raise SystemExit('Unexpected kernel dependency')
    parses.append(dict(identity(path), ast_parse='ok', authored_test_methods=methods))
inputs = json.loads((work / 'input-hashes.json').read_text())['inputs']
unchanged = []
for item in inputs:
    actual = identity(Path(item['path']))
    if actual != item:
        raise SystemExit('Input identity changed: ' + item['path'])
    unchanged.append(actual)
result = {'scope': 'static AST/hash/JSON artifacts only; no project imports or tests',
          'ast': parses, 'inputs_unchanged_at_recorded_endpoints': unchanged,
          'tests': 'UNRUN, including collection', 'ci': 'not inspected',
          'independent_math_and_code_review': 'pending'}
(work / 'static-checks.json').write_text(json.dumps(result, indent=2) + '\n')
paths = sorted(p for directory in (feature, work) for p in directory.iterdir()
               if p.is_file() and p.name != 'subject-hashes.json')
manifest = {'scope': 'Unreviewed source candidate; full paths and byte identities. Manifest excludes itself.',
            'files': [identity(p) for p in paths]}
(work / 'subject-hashes.json').write_text(json.dumps(manifest, indent=2) + '\n')
for item in manifest['files']:
    if identity(Path(item['path'])) != item:
        raise SystemExit('Candidate artifact changed: ' + item['path'])
print('AST files:', len(parses), '; authored tests:', sum(len(p['authored_test_methods']) for p in parses))
print('Unchanged named inputs:', len(unchanged), '; pinned candidate artifacts:', len(paths))
print('Subject manifest SHA256:', identity(work / 'subject-hashes.json')['sha256'])
PY
```

The separate unittest commands in HANDOFF.md are proposed for guarded root
execution after review. They were not run here. No CI status or logs were
inspected.
