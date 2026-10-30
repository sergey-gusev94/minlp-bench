"""Read immutable objects and saved evidence only; all writes are local."""
import hashlib
import json
from pathlib import Path
import subprocess

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]
LANE = OUT.parent
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
HEAD = '194824b56f31a1a73c34911c09d44d0a73b7a6cd'
SCIP = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
REPO = Path('/home/sgusev/repo/discopt-dev')

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def write(name, data):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)

def main():
    inputs = {}
    roots = [ROOT/'theory/jc02', LANE/'release-35233f68/final-194824b5',
             LANE/'benchmark-41002436370']
    files = [p for r in roots for p in r.rglob('*') if p.is_file()]
    files += [ROOT/p for p in ['root-authorization.json', 'theory-first-gate.md',
              'protocol-preflight.md', 'handoffs/source-diagnostics-a023455.md']]
    for p in sorted(set(files)):
        data = p.read_bytes()
        inputs[str(p)] = {'sha256': sha(data), 'bytes': len(data)}
    objects = {}
    paths = ['python/discopt/solver.py','python/discopt/_relax/spatial_producer.py',
             'python/discopt/_relax/uniform_relax.py',
             'crates/discopt-core/src/bnb/spatial_tree.rs',
             'crates/discopt-core/src/bnb/spatial_kernel.rs',
             'crates/discopt-core/src/bnb/convex_quad_cuts.rs',
             'crates/discopt-python/src/spatial_bindings.rs']
    for label, rev in [('baseline', BASE), ('candidate', HEAD)]:
        assert git(REPO, 'rev-parse', rev+'^{commit}').decode().strip() == rev
        for path in paths + (['python/discopt/_relax/path_cuts.py',
                               'python/tests/test_path_cuts.py',
                               'docs/dev/quadratic-path-cuts.md'] if label == 'candidate' else []):
            data = git(REPO, 'show', rev+':'+path)
            local = 'immutable/'+label+'/'+path
            write(local, data)
            objects[local] = {'repo': str(REPO), 'commit': rev, 'path': path,
                            'blob': git(REPO, 'rev-parse', rev+':'+path).decode().strip(),
                            'sha256': sha(data)}
    scip_repo = Path('/home/sgusev/repo/scip-dev')
    assert git(scip_repo, 'rev-parse', SCIP+'^{commit}').decode().strip() == SCIP
    scip_data = git(scip_repo, 'show', SCIP+':src/scip/cons_nonlinear.c')
    objects['scip-authentication-only'] = {'repo': str(scip_repo), 'commit': SCIP,
        'path': 'src/scip/cons_nonlinear.c', 'sha256': sha(scip_data),
        'blob': git(scip_repo, 'rev-parse', SCIP+':src/scip/cons_nonlinear.c').decode().strip(),
        'role': 'Frozen facility authenticated; no SCIP path comparison or speed vote.'}
    final = LANE/'release-35233f68/final-194824b5'
    manifest = json.loads((final/'manifest.json').read_text())
    assert all(sha((final/p).read_bytes()) == h for p,h in manifest['files_sha256'].items())
    qual = json.loads((final/'qualification.json').read_text())
    for path, h in qual['files_sha256'].items():
        assert sha(git(REPO,'show',HEAD+':'+path)) == h
    for name in ['nvs13','nvs18']:
        for src, dst in [('source-admission/'+name+'-default.json','native/'+name+'-default.json'),
                         ('checks/activation-'+name+'-0.json','native/activation-'+name+'.json')]:
            write(dst, (final/src).read_bytes())
        cap = json.loads((final/'source-admission'/f'{name}-default.json').read_text())
        nl = Path('/home/sgusev/minlp-bench-data/minlplib/nl')/(name+'.nl')
        assert sha(nl.read_bytes()) == cap['nl_sha256']
        inputs[str(nl)] = {'sha256':sha(nl.read_bytes()), 'bytes':nl.stat().st_size}
    rawdir = LANE/'benchmark-41002436370/download/bench-41002436370'
    canonical = LANE/'benchmark-41002436370/data-review-b/report-replay'
    for name in ['run.json','summary.json','results.jsonl','instances.csv','report.md']:
        assert (rawdir/name).read_bytes() == (canonical/name).read_bytes()
    record = {'schema':1, 'baseline':BASE, 'candidate':HEAD,'scip_baseline':SCIP,
              'run':'41002436370', 'release_manifest_verified':True,
              'raw_canonical_five_files_equal':True, 'inputs':inputs,'objects':objects,
              'no_solver_build_or_run':True, 'no_checkout':True}
    write('input-manifest.json', (json.dumps(record,indent=2)+'\n').encode())
    print(json.dumps({'input_files':len(inputs),'immutable_objects':len(objects),
                      'release_manifest':'PASS','raw_canonical':'PASS'}))

if __name__ == '__main__':
    main()
