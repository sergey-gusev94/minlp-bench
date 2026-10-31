"""Fresh stdlib-only data/hash preflight. No saved code is loaded or executed."""
import datetime
import hashlib
import json
import pathlib
import subprocess
import tarfile

B = pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
P = B / 'upstream-fixes/discopt-certified-affine-r2'
O = B / 'discopt-affine-correction-dispatch-20261031/independent-source'
G = '/home/sgusev/repo/discopt-dev'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
HEAD = 'ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
checks = []
hashes = {}

def sha(path):
    path = pathlib.Path(path)
    h = hashlib.sha256()
    with path.open('rb') as f:
        for data in iter(lambda: f.read(1024 * 1024), b''):
            h.update(data)
    v = h.hexdigest()
    hashes[str(path)] = v
    return v

def read(name):
    path = pathlib.Path(name) if str(name).startswith('/') else P / name
    sha(path)
    return json.loads(path.read_bytes())

def require(label, condition, detail=None):
    checks.append({'check': label, 'pass': bool(condition), 'detail': detail})

def git(*args):
    return subprocess.check_output(['git', '--no-optional-locks', '-C', G, *args])

manifest = read('MANIFEST.json')
seal = read('SEAL.json')
ready = read('ready.json')
require('packet manifest/ready seal', seal['manifest_sha256'] == sha(P/'MANIFEST.json') and seal['ready_sha256'] == sha(P/'ready.json'))
source = read('source-review-25/files.json')
subject = read('source-review-25/subject.json')
require('exact source manifest and count', len(source) == 102 and sha(P/'source-review-25/files.json') == 'b31bf5fefcb9b7e78ffdce4e9a13407f9e7b0a5170b049f616e0040740c0332d')
require('exact parent', git('rev-parse', HEAD+'^').decode().strip() == BASE)
changed = set(git('diff', '--name-only', BASE, HEAD).decode().splitlines())
require('commit changed file set exactly102', changed == set(source))
commit_rows = []
for name, row in source.items():
    frozen = P/'source-review-25/source'/name
    actual = sha(frozen)
    blob = git('cat-file', 'blob', HEAD+':'+name)
    bh = hashlib.sha256(blob).hexdigest()
    require('source and immutable Git blob '+name, actual == row['sha256'] == bh and len(blob) == row['bytes'] == frozen.stat().st_size)
    commit_rows.append({'path': name, 'sha256': bh, 'bytes': len(blob)})
for label, key in [('tracked.patch','tracked_patch_sha256'), ('new-files.patch','new_files_patch_sha256')]:
    require('frozen '+label, sha(P/'source-review-25'/label) == subject[key])
build = read('builds/corrected-25/source-manifest.json')
core = read('builds/core-21/source-manifest.json')
relevant = set(source)-{'CHANGELOG.md'}
require('all101 tested source inputs', len(relevant) == 101 and all(build[n]['sha256'] == source[n]['sha256'] == sha(P/'builds/corrected-25/source'/n) for n in sorted(relevant)))
native = [n for n in build if n.startswith('crates/discopt-core/') or n in ['.cargo/config.toml','Cargo.toml','Cargo.lock']]
require('111 complete native core/root inputs identical21/25', len(native) == 111 and all(core[n]['sha256'] == build[n]['sha256'] == sha(P/'builds/core-21/source'/n) == sha(P/'builds/corrected-25/source'/n) for n in native))

gates = read('qualification/final-review-gates.json')
require('publication gates equal final reviewed gates', read('publication/final-gates.json') == gates)
for which in ['source25-a','source25-b']:
    rr = read('reviews/'+which+'/receipt.json')
    rh = sha(P/'reviews'/which/'review.md')
    files = rr['files']
    table = files if isinstance(files, dict) else {r['path']: r for r in files}
    require(which+' PASS/all102/binding', rr['verdict'] == 'PASS' and not rr.get('findings',rr.get('required_findings',[])) and set(table) == set(source) and all(table[n]['sha256'] == source[n]['sha256'] for n in source) and rr['review_sha256'] == rh == gates['reviews'][which]['review_sha256'] and sha(P/'reviews'/which/'receipt.json') == gates['reviews'][which]['receipt_sha256'])
    eh = rr.get('evidence_sha256',{})
    if isinstance(eh,dict):
        records = []
        for path,h in eh.items():
            current = sha(path)
            historic = P/'history'/(pathlib.Path(path).name+'.as-reviewed-source25')
            records.append(current == h or (historic.is_file() and sha(historic) == h and manifest['payload_files'].get(str(historic.relative_to(P))) == h))
        require(which+' complete evidence table (exact preserved review snapshots for five closure updates)', all(records))
    elif isinstance(eh,list):
        require(which+' complete supplied evidence hash table', all(sha(r['path']) == r['sha256'] for r in eh))

    if which == 'source25-b':
        records = []
        for row in rr['evidence_read_or_authenticated']:
            path = pathlib.Path(row['path']); current = sha(path)
            historic = P/'history'/(path.name+'.as-reviewed-source25')
            records.append(current == row['sha256'] or (historic.is_file() and sha(historic) == row['sha256'] and manifest['payload_files'].get(str(historic.relative_to(P))) == row['sha256']))
        require('source25-b complete102 evidence table including preserved snapshots', all(records))

docs = ['READ-ME-FIRST.txt','qualification-report.md','integration-contract.md','review-fix-dispositions.md','failures.json',
        'qualification/current-source25.json','qualification/source25-build-equivalence.json','qualification/final-ordinary-results.json',
        'publication/commit.json','publication/pr-verification.json','publication/restoration.json','publication/actions-permissions.json',
        'entry-state.json','builds/corrected-25/before.json','builds/corrected-25/after.json','builds/core-21/before.json','builds/core-21/after.json']
for name in docs:
    require('selected control manifest binding '+name, manifest['payload_files'].get(name) == sha(P/name))
qualification = read('qualification/current-source25.json')
require('supplied distinct test counts', qualification['native']['passed'] == 812 and qualification['native']['failed'] == 0 and qualification['API']['passed'] == 75 and qualification['kernels']['passed'] == 12 and qualification['ordinary']['final_processes'] and len(qualification['ordinary']['final_processes']) == 9)
final_runs = ['core-full-21','api-25','api-capture-unit-25','kernels-25'] + qualification['ordinary']['final_processes']
for case in final_runs:
    for name in ['before.json','after.json','output.log']:
        rel = 'runs/'+case+'/'+name
        require('final execution record binding '+rel, sha(P/rel) == manifest['payload_files'][rel])
    require(case+' supplied exit0', read('runs/'+case+'/after.json')['exit_code'] == 0)
for name in ['qualification/maps-api-25.json','qualification/maps-kernels-25.json']:
    maps = read(name)
    require(name+' no unknown or mismatched observed bytes', all(r['all_observed_bytes_presealed'] and not r['mismatches'] and not r['unknown'] for r in maps.values()))
    for case in maps:
        for name2 in ['before.json','mapped-native-files.json','loaded-modules.json']:
            rel = 'runs/'+case+'/'+name2
            require('per-process final map/control binding '+rel, manifest['payload_files'].get(rel) == sha(P/rel))
build_after = read('builds/corrected-25/after.json')
native_artifacts = {n:r for n,r in build_after['artifacts'].items() if n.endswith('.so') and ('_rust' in n)}
for name,row in native_artifacts.items():
    require('fresh binding artifact bytes '+name, sha(P/'builds/corrected-25/target'/name) == row['sha256'])

# Reconcile observed final maps against each process's own declared presealed inputs.
im = read('build-inputs/interpreter-build-manifest.json')
deps = read('qualification/runtime-dependency-manifest.json')
for case in ['api-25','api-capture-unit-25','kernels-25'] + qualification['ordinary']['final_processes']:
    before = read('runs/'+case+'/before.json')
    maps = read('runs/'+case+'/mapped-native-files.json')
    dynamic = read('runs/'+case+'/dynamic-libraries.json')
    build_name = read('runs/'+case+'/reservation.json')['build']
    roots = [(pathlib.Path('/home/sgusev/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu'),im), (P/'runtime-deps',deps), (P/'runtime'/build_name,before['runtime']['owned_runtime'])]
    failures = []
    for path,row in maps.items():
        expected = dynamic.get(path)
        if expected is None:
            for root, table in roots:
                if pathlib.Path(path).is_relative_to(root):
                    expected = table.get(str(pathlib.Path(path).relative_to(root))); break
        if expected is None or expected['sha256'] != row['sha256']:
            failures.append(path)
    require(case+' independent observed/preseal map reconciliation', not failures, failures)
    native_path = P/'runtime'/build_name/'discopt/_rust.abi3.so'
    if native_path.is_file():
        require(case+' runtime binding physical hash', sha(native_path) == before['environment']['R2_BINARY_SHA256'])

# Complete metadata/index closure; deliberately do not re-stream the14.26GB historical tar.
idx = read('custody/payload-index.json')
lateidx = read('custody/late-index.json')
pre = read('custody/prepublication-manifest.json')
rb = read('custody/readback.json')
lrb = read('custody/late-readback.json')
for name,h in manifest['custody_files'].items():
    if name.endswith('.tar.gz') and (P/name).stat().st_size > 100_000_000:
        continue
    require('custody metadata/small archive binding '+name, sha(P/name) == h)
require('all prepublication declared file hashes agree with complete index', all(idx['entries'].get(n,{}).get('sha256') == h for n,h in pre['payload_files'].items()))
combined = {n:r for n,r in idx['entries'].items() if r['type'] == 'file'}
combined.update({n:r for n,r in lateidx['entries'].items() if r['type'] == 'file'})
require('complete final payload file declarations agree with both indexes', all(combined.get(n,{}).get('sha256') == h for n,h in manifest['payload_files'].items()))
require('prepublication index hash', pre['payload_index_sha256'] == sha(P/'custody/payload-index.json'))
require('prepublication archive receipt binding', pre['payload_archive_sha256'] == rb.get('archive_sha256'))
require('prepublication readback hash', pre['readback_sha256'] == sha(P/'custody/readback.json'))
for index_name,index in [('payload',idx),('late',lateidx)]:
    require(index_name+' all indexed paths confined', all(not pathlib.PurePosixPath(n).is_absolute() and '..' not in pathlib.PurePosixPath(n).parts for n in index['entries']))
with tarfile.open(P/'custody/late.tar.gz','r:gz') as tf:
    late_file_checks = []
    for member in tf:
        if member.isfile():
            data = tf.extractfile(member).read()
            name = member.name.removeprefix('./').removeprefix('payload/')
            late_file_checks.append(hashlib.sha256(data).hexdigest() == lateidx['entries'][name]['sha256'])
    require('all small late archive member bytes', bool(late_file_checks) and all(late_file_checks), len(late_file_checks))

restoration = read('publication/restoration.json')
commit = read('publication/commit.json')
require('publication candidate immutable identity', commit['head'] == HEAD and commit.get('parent',commit.get('exact_parent')) == BASE and commit['all_committed_files_match_subject'])
entry = read('entry-state.json')
refs = git('show-ref').decode()
require('181 entry refs remain exact', all(line in refs.splitlines() for line in entry['refs'].splitlines()) and len(entry['refs'].splitlines()) == 181)
require('checkout HEAD object preserved', git('rev-parse','HEAD').decode().strip() == '90d0dd45e64262ca1977cc7a8eaf3004b34b5200')
preserved = read(B/'preserved-worktree.json')
root = pathlib.Path(preserved['root'])
require('476 protected file bytes', len(preserved['files']) == 476 and all(sha(root/name) == h for name,h in preserved['files'].items()))
staged = subprocess.check_output(['git','--no-optional-locks','-C',str(root),'diff','--cached','--name-only','-z']).decode().split('\0')
require('476 protected paths UNSTAGED', not(set(staged)&set(preserved['files'])))
require('supplied restoration mandatory gates', restoration['all_entry_refs_exact'] and restoration['clean'] and restoration['installed_extension_exact'] and restoration['symlink_exact'] and restoration['previous_failed_packet_unchanged'] and restoration['protected476_exact_unstaged'])

result = {
 'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'verdict':'PASS' if all(r['pass'] for r in checks) else 'FAIL',
 'scope':'Bounded independent evidence/dispatch preflight; not a third production SOURCE vote',
 'base':BASE,'head':HEAD,'checks':checks,'input_hashes':hashes,'committed_source':commit_rows,
 'native_artifacts_physically_hashed':native_artifacts,
 'custody':{'manifest_payload_files':len(manifest['payload_files']),'full_index_entries':len(idx['entries']),
   'late_index_entries':len(lateidx['entries']),'heavy_archive_bytes':(P/'custody/payload.tar.gz').stat().st_size,
   'heavy_archive_physically_rehashed':False,'complete_historical_physical_tree_rehashed':False,
   'supplied_full_archive_readback':rb,'supplied_late_readback':lrb},
 'new_tests_builds_solves_native_imports_saved_program_executions_remote_queries_children':0,
 'incidents':['The first fresh audit stopped on the documented late archive payload/ prefix, before writing a result; its program and log remain unchanged. A separately named reader corrects the metadata path normalization. The second audit reported five stale live-control hashes from SOURCE25-A. Exact original as-reviewed snapshots are retained and indexed; their current differences only close review-status metadata and append preserved failure disclosure, with no source change. These were reconciled in separately retained reader3. Some exploratory display outputs exceeded the presentation token budget; affected full final review prose was reread in bounded chunks. No file or source evidence was lost or overwritten.'],
}
with (O/'audit-result-r3.json').open('x') as f:
    json.dump(result,f,indent=2,sort_keys=True); f.write('\n')
print(json.dumps({'verdict':result['verdict'],'checks':len(checks),'failed':[r for r in checks if not r['pass']],'hashed_inputs':len(hashes),'physical_binding_artifacts':len(native_artifacts),'index_entries':len(idx['entries'])}))
