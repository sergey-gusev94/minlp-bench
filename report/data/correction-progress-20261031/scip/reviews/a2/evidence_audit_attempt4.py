from pathlib import Path
import hashlib, json, re, subprocess, tarfile

O = Path(__file__).resolve().parent
B = O.parent.parent
A = B.parent/'scip-row-allocation-atomicity'
S = Path('/home/sgusev/repo/scip-dev')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')

def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for x in iter(lambda:f.read(1024*1024), b''):
            h.update(x)
    return h.hexdigest()

def git(*args):
    return subprocess.check_output(['git', '-C', str(S), *args])

def checkmap(d):
    for p, h in d.items():
        assert sha(p) == h, p

head = 'b4a481d944097755c652877421d4d40ba043f3fa'
base = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
ident = json.loads((B/'source-identity.json').read_text())
assert git('rev-parse','HEAD').decode().strip() == head
assert git('diff',base,head) == (B/'from-ab5.patch').read_bytes()
checkmap({str(S/p):h for p,h in ident['sources'].items()})
tree = {}
for line in git('ls-tree','-rz',head).split(b'\0'):
    if line:
        meta,path = line.split(b'\t',1)
        mode,kind,blob = meta.split()
        if kind == b'blob': tree[path.decode()] = blob.decode()
with tarfile.open(B/'source-final.tar') as t:
    members = [m for m in t if m.isfile() or m.issym()]
    for m in members:
        data = m.linkname.encode() if m.issym() else t.extractfile(m).read()
        assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest() == tree[m.name],m.name
    assert set(m.name for m in members) == set(tree)

ante = json.loads((B/'antecedent-preservation.json').read_text())
for x in ante['members']:
    assert sha(A/x['path']) == x['sha256'],x['path']
assert len(ante['members']) == 460
assert sha(A/'SEAL.json') == ante['seal_sha256']
release = json.loads((B/'governing-inputs/ROOT-release.json').read_text())
assert sha(B/'governing-inputs/TASK.md') == release['task_sha256']
assert sha(release['antecedent_ready']['path']) == release['antecedent_ready']['sha256']
for e in release['independent_scope_findings']:
    assert sha(e['path']) == e['sha256']
    name = Path(e['path']).parent.name
    assert sha(B/'governing-inputs'/name/'receipt.json') == e['sha256']
    assert sha(B/'governing-inputs'/name/'output-manifest.json') == e['manifest_sha256']
oldsubject = json.loads((A/'history/rejected-round1/subject-manifest.json').read_text())
assert len(oldsubject['files']) == 202
rejected = B/'history/rejected-round1'
reject = json.loads((rejected/'subject-manifest.json').read_text())
expected = {x['path']:x for x in reject['files']}
with tarfile.open(rejected/'subject.tar') as t:
    members = [m for m in t if m.isfile()]
    assert len(members) == len(expected) == 6408
    for m in members:
        data = t.extractfile(m).read()
        assert len(data) == expected[m.name]['bytes']
        assert hashlib.sha256(data).hexdigest() == expected[m.name]['sha256'],m.name

impact = json.loads((B/'impact.json').read_text())
old = json.loads((A/'impact.json').read_text())
assert len(impact['instances']) == 1609 and len(impact['ports']) == 23 and len(impact['late_historical_events']) == 17
assert [(x['instance'],x['nl_sha256']) for x in impact['instances']] == [(x['instance'],x['nl_sha256']) for x in old['instances']]
assert impact['late_historical_events'] == old['late_historical_events']
assert sha(R/'sets/full.txt') == impact['full_set_sha256']
for f, x in impact['route_sources'].items():
    assert x['candidate_head'] == head
    assert git('rev-parse',head+':'+f).decode().strip() == x['candidate_blob']
    assert git('rev-parse',base+':'+f).decode().strip() == x['base_blob']
    assert hashlib.sha256(git('show',head+':'+f)).hexdigest() == x['candidate_sha256']
for p, oldp in zip(impact['ports'],old['ports']):
    for key in ['recorded_candidate','measured_base','old_ledger_events','old_measurement_and_advice','shared_lp_source']:
        assert p[key] == oldp[key], (p['feature'],key)
    for f, x in p['shared_owner_sources'].items():
        assert git('rev-parse',p['recorded_candidate']+':'+f).decode().strip() == x['blob']
        assert hashlib.sha256(git('show',p['recorded_candidate']+':'+f)).hexdigest() == x['sha256']
    assert 'HOLD' in p['action']
assert not impact['safe_exemption'] and not impact['experiment_dispatch_released']

def fields(text):
    status = re.findall(r'^SCIP Status\s*:\s*(.*)$',text,re.M)[-1]
    text = text[text.index('SCIP Status'):]
    def get(key):
        return re.search(r'^\s*'+key+r'\s*:\s*(.*)$',text,re.M).group(1).strip()
    # Independently isolate the actual LP statistics table; exclude clock/rate fields.
    block = text[text.index('\nLP '):]
    lp = []
    for line in block.splitlines()[2:]:
        if line and not line[0].isspace(): break
        if ':' not in line: continue
        label,values = line.split(':',1)
        words = values.split()
        if len(words) >= 3:
            data = words[1:3]
            if label.strip() in ['primal LP','dual LP','barrier LP'] and len(words) >= 7: data += [words[6]]
            if label.strip() == 'strong branching' and len(words) >= 8: data += [words[-1]]
            lp.append([label.strip(),data])
    return {'status':status,'primal':get('Primal Bound'),'dual':get('Dual Bound'),'nodes':get('Solving Nodes'),'LP':lp}

auth = json.loads((A/'baseline-authentication.json').read_text())
for x in auth: assert sha(x['snapshot']) == x['sha256']
baseobs = json.loads((B/'controls-round2-final/baseline-reuse-authentication.json').read_text())['observations']
candobs = json.loads((B/'controls-round2-final/observations.json').read_text())
control_checks = []
for c,b in zip(candobs,baseobs):
    for x in [c,b]:
        assert sha(x['command'][0]) == x['binary_sha256']
        assert sha(x['model']) == x['model_sha256']
        assert sha(x['command'][2]) == x['settings_sha256']
        assert sha(x['log']) == x['log_sha256']
        assert x['returncode'] == 0 and x['wall_seconds'] < x['watchdog_seconds'] == 3600
        assert set(x['thread_caps'].values()) == {'1'}
        assert Path(x['command'][2]).read_text() == 'lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1e20\n'
    fc,fb = fields(Path(c['log']).read_text()), fields(Path(b['log']).read_text())
    assert fc == fb and 'time limit reached' not in fc['status']
    assert c['binary_sha256'] == sha(B/'build-attempt8/scip')
    control_checks.append({'model':c['model'],'repeat':c['repeat'],'independently_parsed':fc,'equal':True})
assert len(control_checks) == 6

before = json.loads((O/'binding-check.json').read_text())
assert git('show-ref').decode() == before['refs']
assert sha(S/'.git/index') == before['scip_index_sha256']
assert not git('status','--porcelain')
protected = json.loads((B/'protected-originals.json').read_text())
checkmap({str(R/p):h for p,h in protected.items()})
staged = subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only']).decode().splitlines()
assert not set(staged).intersection(protected)
manifest = json.loads((B/'subject-manifest.json').read_text())
for x in manifest['files']: assert sha(B/x['path']) == x['sha256'],x['path']
result = {'head':head,'base':base,'subject_sha256':sha(B/'subject-manifest.json'),
          'subject_members_exact':len(manifest['files']), 'archive_members_exact':len(tree),
          'antecedent_members_exact':460,'old_rejected_subject_members':202,
          'combined_rejected_archive_members_exact':6408,'all20_current_routes_match':True,
          'all23_historical_port_bindings_match':True,'all1609_identities_preserved':True,
          'all17_historical_events_exact':True,'baseline_authenticated_snapshots':len(auth),
          'control_checks':control_checks,'protected_exact_unstaged':len(protected),
          'scip_head_refs_index_unchanged':True,'all_checks_passed':True}
(O/'evidence-check.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS independent archive/source/antecedent/history/control/impact/preservation checks')
