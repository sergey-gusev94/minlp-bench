"""Read-only source/provenance and saved-observation audit. No solver execution."""
from pathlib import Path
import ast
from collections import defaultdict, deque
import datetime
import hashlib
import json
import re
import subprocess

OUT = Path(__file__).resolve().parent
P = OUT.parent
W = P.parents[1]
S = Path('/home/sgusev/repo/scip-dev')
REPORT = Path('/home/sgusev/worktrees/minlp-campaign-report')
F = Path('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d')
BASE = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
HEAD = '8cb2898625bb82136e9276f7037ace461912f7fb'
PUBLISHED = '9b332a9fed93a04c11213296581c923cbefb78e5'
bindings = {}
commands = []

def sha(data):
    return hashlib.sha256(data).hexdigest()

def read(path):
    path = Path(path)
    data = path.read_bytes()
    bindings[str(path)] = {'bytes': len(data), 'sha256': sha(data)}
    return data

def js(path):
    return json.loads(read(path))

def git(repo, *args):
    cmd = ['git', '-C', str(repo), *args]
    result = subprocess.run(cmd, capture_output=True, check=True)
    commands.append({'argv': cmd, 'returncode': result.returncode,
                     'stdout_sha256': sha(result.stdout), 'stderr': result.stderr.decode()})
    return result.stdout

ready = js(P/'ready.json')
assert ready['head'] == HEAD and ready['base'] == BASE
counts = {}
for name, count, expected in [
    ('content-manifest.json', 174, 'd25abf5d233e559ac12a1e0bf08b4f465bb401fea3121905fcf20b0be19badb8'),
    ('final-manifest.json', 212, '3d311fdbad93853322f6c0b67d77e47dcc3d165f481d846526381258f62e8e8a')]:
    manifest = js(P/name)
    assert bindings[str(P/name)]['sha256'] == expected
    assert manifest['head'] == HEAD and len(manifest['files']) == count
    for file, digest in manifest['files'].items():
        assert sha(read(P/file)) == digest, file
    counts[name] = count

changed = git(S, 'diff', '--name-only', BASE, HEAD).decode().splitlines()
assert len(changed) == 6
for file in changed:
    data = git(S, 'show', HEAD+':'+file)
    assert read(P/'source'/file) == data
(OUT/'immutable-source.diff').write_bytes(git(S, 'diff', BASE, HEAD))
assert git(S, 'merge-base', BASE, HEAD).decode().strip() == BASE

baseline = js(P/'baseline-source-manifest.json')
assert len(baseline) == 2928
tree = {}
for line in git(S,'ls-tree','-rz',BASE).split(b'\0'):
    if line:
        meta,path=line.split(b'\t',1)
        mode,kind,blob=meta.decode().split()
        tree[path.decode()]=blob
assert tree == {e['path']:e['blob'] for e in baseline}
batch = subprocess.run(['git','-C',str(S),'cat-file','--batch'],
    input=''.join(e['blob']+'\n' for e in baseline).encode(), capture_output=True, check=True)
commands.append({'argv':['git','-C',str(S),'cat-file','--batch'],
                 'input':'2928 immutable blob IDs in baseline-source-manifest.json',
                 'returncode':batch.returncode,'stdout_sha256':sha(batch.stdout)})
pos = 0
for e in baseline:
    end = batch.stdout.index(b'\n',pos)
    blob, typ, size = batch.stdout[pos:end].decode().split()
    pos = end+1
    data = batch.stdout[pos:pos+int(size)]
    pos += int(size)+1
    assert blob == e['blob'] and typ == 'blob' and sha(data) == e['sha256']
    path = F/'source'/e['path']
    frozen = path.readlink().as_posix().encode() if path.is_symlink() else read(path)
    assert frozen == data, e['path']

release = js(F/'snapshot-receipt.json')
release_count = 0
for e in release['files']:
    if e.get('mode') == 'release':
        assert sha(read(e['snapshot'])) == e['sha256'], e['snapshot']
        release_count += 1
assert release_count == 439
build = js(P/'build.json')
test_build = js(P/'test-build.json')
assert build['head'] == test_build['head'] == HEAD
assert sha(read(P/'scip')) == build['binary_sha256']
assert sha(read(P/'native-test')) == test_build['binary_sha256']
assert sha(read(F/'release/scip/config.h')) == build['config_sha256']
for path, digest in build['direct_libraries'].items():
    assert sha(read(path)) == digest
for record in [build,test_build]:
    for path,digest in record['source_sha256'].items():
        relative = Path(path).relative_to(S)
        assert sha(git(S,'show',HEAD+':'+str(relative))) == digest
read(F/'release/src/CMakeFiles/scip.dir/flags.make')
read(F/'release/src/CMakeFiles/scip.dir/link.txt')
assert not build['fresh_full_rebuild']
assert build['replaced_AB5_objects'] == ['scipdefplugins.c.o']
assert build['added_objects'] == ['sepa_sharedscalar.o']
assert build['unchanged_objects'] == 434

upstream = js(P/'upstream-before.json')
assert len(upstream) == 316
for path,digest in upstream.items():
    assert sha(read(path)) == digest, path

def metrics(path):
    text = read(path).decode()
    def field(label):
        return re.search(r'^'+re.escape(label)+r'\s*:\s*(.*)',text,re.M)[1].strip()
    block = text.split('LP                 :',1)[1].splitlines()[1:8]
    categories = {}
    for line in block:
        name, values = line.split(':',1)
        values = values.split()
        categories[name.strip()] = [int(values[1]),int(values[2])]
    assert len(categories) == 7
    assert 'time limit reached' not in text.lower()
    return {'status':field('SCIP Status'),'nodes':field('Solving Nodes'),
            'primal':field('Primal Bound'),'dual':field('Dual Bound'),
            'LP_calls_iterations':categories}, float(field('Solving Time (sec)'))

observations = []
controls = js(P/'controls.json')
assert len(controls) == 12
for item in controls:
    fields, seconds = metrics(P/item['log'])
    expected_binary = build['binary_sha256'] if item['label'] == 'off' else js(P/'authentication.json')['baseline_binary_sha256']
    assert item['binary_sha256'] == expected_binary and item['returncode'] == 0
    assert item['wall_seconds'] < 180 and seconds < 180
    assert fields['status'] == 'solving was interrupted [node limit reached]' and fields['nodes'] == '1'
    assert Path(item['command'][0]).name == 'scip'
    observations.append({'model':item['model'],'label':item['label'],'repeat':item['repeat'],
                         'fields':fields,'internal_solving_seconds':seconds,'wall_seconds':item['wall_seconds']})
    if item['label'] == 'baseline':
        assert read(P/item['log']) == read(P/'attempts/pre-off-status-fix'/item['log'])
for model in ['waterno2_06','nuclearva']:
    group = [e for e in observations if e['model'] == model]
    assert len(group) == 6 and all(e['fields'] == group[0]['fields'] for e in group)
for name in ['baseline.set','off.set','on.set']:
    text = read(P/name).decode()
    for token in ['lp/threads = 1','parallel/maxnthreads = 1','limits/nodes = 1','limits/time = 1e20']:
        assert token in text
assert 'enabled = FALSE' in read(P/'off.set').decode()
assert 'enabled = TRUE' in read(P/'on.set').decode()
native = read(P/'activation-controls.log').decode()
row_lines = [line for line in native.splitlines() if line.startswith('READBACK')]
assert len(row_lines) == 2
assert [line.split()[1] for line in row_lines] == ['event=SEPA','event=LP']
for line in row_lines:
    assert 'rhs=0x0p+0 constant=0x0p+0 local=0 n=2' in line
    assert 't_x96:-0x1.999999999999ap-1 t_x942:0x1p+0' in line
assert 'accepted=1 applied=1 source_triples=78 renamed=54 points=1 nonviolated=49 weak=5 rows=1' in native
on_fields,on_seconds = metrics(P/'activation-ordinary.log')
nonmatch,nonmatch_seconds = metrics(P/'nonmatch.log')
assert nonmatch == next(e['fields'] for e in observations if e['model'] == 'nuclearva')
assert js(P/'nonmatch.json')['applied_rows'] == 0
assert float(on_fields['dual']) < float(next(e['fields']['dual'] for e in observations if e['model']=='waterno2_06'))

cohort = js(P/'prospective-cohort.json')
cohort_binding = js(P/'cohort-binding.json')
corpus = js(P/'full1609-identities.json')
assert len(corpus) == 1609
names = [e['name'] for e in corpus]
assert len(set(names)) == 1609
full = read(Path('/home/sgusev/repo/minlp-bench/sets/full.txt')).decode().splitlines()
assert names == [name+'.nl' for name in full]
assert cohort_binding['prospective_policy_sha256'] == sha(read(P/'prospective-cohort.json'))
assert cohort_binding['full1609_sha256'] == sha(read(P/'full1609-identities.json'))
assert cohort['declared_before_candidate_outcomes']
assert read(P/'prospective-cohort.json') == read(P/'attempts/pre-off-status-fix/prospective-cohort.json')
chronology = {name:datetime.datetime.fromtimestamp((P/name).stat().st_mtime,datetime.timezone.utc).isoformat()
              for name in ['prospective-cohort.json','activation-first.log','cohort-binding.json','ready.json']}
assert (P/'prospective-cohort.json').stat().st_mtime < (P/'activation-first.log').stat().st_mtime
for name in cohort_binding['structural_expected_names']+['nuclearva.nl']:
    entry = next(e for e in corpus if e['name']==name)
    data = read(Path('/home/sgusev/minlp-bench-data/minlplib/nl')/name)
    assert sha(data) == entry['sha256'] and len(data) == entry['bytes']

model = js(W/'theory/shared-scalar-graphs/evidence/waterno2_06-source.json')
edges = defaultdict(list)
powers = defaultdict(dict)
unit_count = 0
for row in model['rows']:
    try:
        expression = ast.literal_eval(row['body'])
    except (SyntaxError, ValueError):
        continue
    if row['sense'] != '==' or len(expression)!=3 or expression[0]!='sum' or expression[2]!=0 or len(expression[1])!=2:
        continue
    terms = expression[1]
    if terms[0][0] not in [-1,1] or terms[1][0] != -terms[0][0]:
        continue
    a,b = terms[0][1],terms[1][1]
    if a[0]=='var' and b[0]=='var' and a[1]!=b[1]:
        edges[a[1]].append(b[1]);edges[b[1]].append(a[1]);unit_count += 1
    for power,carrier in [(a,b),(b,a)]:
        if power[0]=='pow' and power[1][0]=='var' and power[2] in [2,3] and carrier[0]=='var':
            powers[power[1][1]][int(power[2])] = carrier[1]
triples = [(x,p[2],p[3]) for x,p in powers.items() if 2 in p and 3 in p]
assert len(triples)==78 and unit_count==177
proof_counts=[]
for cp in [0,1]:
    states={}
    for line in read(W/f'diagnostics/jc04-native-checkpoint/scip-checkpoint-{cp}.txt').decode().splitlines():
        if line.startswith('ORIG ') and re.fullmatch(r'x\d+',line.split()[1]):
            fields=line.split(); states[int(fields[1][1:])] = (int(next(x.split('=',1)[1] for x in fields if x.startswith('status='))),next(x.split('=',1)[1] for x in fields if x.startswith('transformed=')),fields[-1].split(':')[0])
    count=0
    for triple in triples:
        for original in triple:
            todo=deque([original]);seen={original};found=None
            while todo:
                vertex=todo.popleft()
                if states[vertex][0]==2:
                    found=vertex;break
                for neighbor in edges[vertex]:
                    if neighbor not in seen:
                        seen.add(neighbor);todo.append(neighbor)
            assert found is not None and len(seen)<=32
            assert states[found][1] == states[original][2]
            count+=1
    proof_counts.append(count)
assert proof_counts==[234,234]

reviewers=[]
for item in ready['reviews']:
    receipt=js(P/item['receipt'])
    assert receipt['head']==HEAD and receipt['content_manifest_sha256']==ready['content_manifest_sha256']
    assert receipt['outstanding_blocking_findings']==[] and receipt['verdict'].startswith('PASS')
    assert sha(read(P/item['receipt']))==item['receipt_sha256']
    assert sha(read(P/item['review']))==item['review_sha256']
    reviewers.append(receipt['reviewer'])
assert len(set(reviewers))==2

release = js(W/'next-launch-briefs/released-scip-jc04.json')
assert sha(read(W/'next-launch-briefs/released-scip-jc04.json'))==ready['authorization']['release_receipt_sha256']
assert git(REPORT,'rev-parse','HEAD').decode().strip()==PUBLISHED
read(REPORT/'PROTOCOL.md')
gate_paths = [
 ('report/data/combined-next-integration/root-integration.json','1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e'),
 ('report/data/growth-cutoff-r2-integration/root-integration.json','52615f7c0f2b4204ce9185bdd920a1d27992cbc4d9e442833e5c8f68d59df741'),
 ('report/data/growth-cutoff-r2-integration/custody-followup/root-closeout.json','6477c1119bc28ebcbad39bf061e74e681bf946df4b6e1430bdbd7e3c15da8c92')]
for path,digest in gate_paths:
    data=git(REPORT,'show',PUBLISHED+':'+path)
    assert sha(data)==digest and read(REPORT/path)==data
    assert json.loads(data)['status']=='PASS'
for path,digest in release['components_sha256'].items():
    assert sha(git(REPORT,'show',PUBLISHED+':'+path))==digest

remote=js(OUT/'live-pr-corrected.json')
assert remote['state']=='open' and not remote['draft']
assert remote['head']['sha']==HEAD and remote['base']['sha']==BASE
assert remote['base']['ref']=='baseline/corrected-20261028'
assert remote['head']['ref']=='feat/shared-scalar-cubic-cuts'
for token in [BASE,HEAD,'separating/sharedscalar/enabled=TRUE','40779254550',cohort_binding['prospective_policy_sha256'],sha(read(P/'cohort-binding.json'))]:
    assert token in remote['body']
for name in cohort_binding['structural_expected_names']:
    assert Path(name).stem in remote['body']

result = {'status':'PASS','source_base':BASE,'source_head':HEAD,'source_files':changed,
 'manifest_counts':counts,'immutable_baseline_git_blobs':len(baseline),'release_inputs':release_count,
 'upstream_preserved_files':len(upstream),'candidate_binary_sha256':build['binary_sha256'],
 'native_test_binary_sha256':test_build['binary_sha256'],'controls':observations,
 'maximum_control_wall_seconds':max(e['wall_seconds'] for e in observations),
 'native_stored_rows':row_lines,'ordinary_ON_fields':on_fields,'ordinary_ON_solving_seconds':on_seconds,
 'enabled_nonmatch_solving_seconds':nonmatch_seconds,'source_unit_equalities':unit_count,
 'source_triples':len(triples),'original_coordinate_proofs_at_saved_checkpoints':proof_counts,
 'full_set_members':len(corpus),'prospective_family':cohort_binding['structural_expected_names'],
 'retained_local_file_chronology':chronology,
 'prospective_timing':'Policy predates first saved candidate outcome by retained packet chronology and author/reviewer custody; mtime is not independent cryptographic timestamp authority.',
 'reviewers':reviewers,'report_commit':PUBLISHED,'remote_body_corrected':True,
 'no_solver_execution_build_dispatch_watch_merge_or_remote_mutation':True,
 'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(OUT/'audit-results.json').write_text(json.dumps(result,indent=2)+'\n')
(OUT/'input-bindings.json').write_text(json.dumps(bindings,indent=2)+'\n')
(OUT/'commands.json').write_text(json.dumps(commands,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='controls'},indent=2))
