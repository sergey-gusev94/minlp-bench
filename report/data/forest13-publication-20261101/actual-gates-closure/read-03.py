from pathlib import Path
import collections, datetime, difflib, hashlib, json, os, re, subprocess

N = Path(__file__).resolve().parent
O = N.parent
F = O.parent.parent.parent
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
V = O / 'review-forest13-01'
inputs = {}
def write(name, obj):
    with (N / 'audit-03' / name).open('x') as f:
        json.dump(obj, f, indent=2); f.write('\n')
def digest(p):
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''): h.update(b)
    return {'sha256': h.hexdigest(), 'bytes': p.stat().st_size}
def read(p):
    p = Path(p); data = p.read_bytes(); inputs[str(p)] = digest(p); return data
def js(p): return json.loads(read(p))
env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS'] = '0'
def git(root, *args):
    p = subprocess.run(['git','-C',str(root),*args], env=env, capture_output=True)
    assert p.returncode == 0, p.stderr.decode()
    return p.stdout.decode()
authority = {}
for p, expected in [
    (O.parent/'TASK.md','dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'),
    (F/'ROOT-next-publication-and-intake-20261101/COMMON.md','6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'),
    (F/'ROOT-four-admissions-adoption-20261101/ROOT-13-scip-binary-count-forest-adoption.json','ba5726a8fe0ff2ee2ca1138b7db51a30b5e2a593a9403d43f2e7f01121e98ab4'),
    (F/'ROOT-four-admissions-adoption-20261101/ROOT-ADOPTIONS.json','e7e0ec87ae2ee1c2e54536391825935235993f443c2d51ee31345e02e4a82e73')]:
    data = read(p); assert inputs[str(p)]['sha256'] == expected
    authority[str(p)] = inputs[str(p)]
adoptions = js(F/'ROOT-four-admissions-adoption-20261101/ROOT-ADOPTIONS.json')
for rec in adoptions['four_adoptions']:
    d = js(rec['path']); assert inputs[rec['path']] == {k:rec[k] for k in ('sha256','bytes')}
    assert d['actual_application'] is False
    authority[rec['path']] = inputs[rec['path']]
    if d['serial_order'] == 13:
        for key in ('exact_application','canonical','review_integrity_and_retention_disposition'):
            x=d[key]; read(x['path']); assert inputs[x['path']] == {k:x[k] for k in ('sha256','bytes')}
write('authority.json', authority)
seal=js(V/'SEAL.json'); manifest=js(V/'MANIFEST.json')
assert digest(V/'MANIFEST.json')['sha256'] == seal['manifest']['sha256']
review_integrity={}
for rel, expected in manifest['files'].items():
    p=V/rel; actual=digest(p); assert actual == expected, rel
    inputs[str(p)]=actual; review_integrity[rel]=actual
assert js(V/'receipt.json')['verdict']=='REQUEST_CHANGES'
write('original-review-integrity.json', {'files':review_integrity,'seal':digest(V/'SEAL.json'),'preserved_verdict':'REQUEST_CHANGES'})
old_inputs=js(V/'INPUT_MANIFEST.json')['files']
mismatches={}
for name, expected in old_inputs.items():
    actual=digest(Path(name)) if Path(name).is_file() else None
    if actual != expected: mismatches[name]={'expected':expected,'actual':actual}
    else: inputs[name]=actual
write('original-external-integrity.json',{'entries':len(old_inputs),'exact':len(old_inputs)-len(mismatches),'mismatches':mismatches})
wrapper='report/chapters/evidence/scip-binary-count-forest-b4-accepted-report-41283635455.tex'
main='report/main.tex'
allowed={str(R/main),str(R/wrapper)}
assert set(mismatches)==allowed, list(mismatches)
j=O/'forest13-gate-correction-01'
for rel in (main,wrapper):
    pre=read(j/'preimages'/rel);post=read(j/'postimages'/rel)
    assert hashlib.sha256(pre).hexdigest()==mismatches[str(R/rel)]['expected']['sha256']
    assert read(R/rel)==post
    write(Path(rel).name+'-routes.json',{'preimage':digest(j/'preimages'/rel),'postimage':digest(j/'postimages'/rel)})
old_advice='report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/current-integration-advice-canonical-13.tex'
new_advice=old_advice.replace('-13.tex','-13-gates.tex')
old_bridge='report/data/forest13-publication-20261101/current-conclusion-status.tex'
new_bridge='report/data/forest13-gates-publication-20261101/current-conclusion-status.tex'
correction=js(j/'correction.json'); sentence=correction['gate_sentence']
old=read(R/old_advice).decode();new=read(R/new_advice).decode()
assert new==old.replace('Actual review and PR receipts record publication.','Actual review and PR receipts record publication. '+sentence)
oldb=read(R/old_bridge).decode();newb=read(R/new_bridge).decode()
assert newb==oldb+'\n\\paragraph{Remaining serial gates at this checkpoint.}\n'+sentence+'\n\n'
for name,a,b in [('advice-successor.diff',old,new),('bridge-successor.diff',oldb,newb)]:
    with (N/'audit-03'/name).open('x') as f:f.write(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True))))
assert read(j/'preimages'/main).replace(old_bridge[7:-4].encode(),new_bridge[7:-4].encode())==read(R/main)
assert read(j/'preimages'/wrapper).replace(old_advice[7:-4].encode(),new_advice[7:-4].encode())==read(R/wrapper)
old_owned=js(V/'source-placement.json')['owned_live'];owned=js(O/'forest13-owned-with-build.json')
assert set(owned)==set(old_owned)|{new_advice,new_bridge}
owned_live={rel:digest(R/rel)['sha256'] for rel in owned}
assert {p for p in old_owned if old_owned[p]!=owned_live[p]}=={main,wrapper}
prepared=js(O/'forest13-application-01/prepared.json');applied=js(O/'forest13-application-01/applied.json')
for rel,h in applied.items():
    assert digest(R/rel)['sha256']==h
    assert read(O/'forest13-application-01/postimages'/rel)==read(R/rel)
    assert prepared[rel]['after']['sha256']==h
for rel in (new_advice,new_bridge):
    assert not git(R,'ls-tree','HEAD','--',rel)
    assert str(R/rel) not in old_inputs
frozen=js(V/'attempt-02/frozen-science.json')
for rel,h in frozen['transitive'].items(): assert digest(R/rel)['sha256']==h
before=js(j/'graph-before.json');after=js(j/'graph-after.json')
paths=[];labels=collections.defaultdict(list)
def uncomment(text):return re.sub(r'(?<!\\)%[^\n]*','',text)
def walk(rel,stack=()):
    assert rel not in stack, ('cycle',rel)
    p=R/rel; assert p.resolve().is_relative_to(R/'report')
    for parent in [p,*p.parents]:
        if parent==R: break
        assert not parent.is_symlink(), parent
    text=uncomment(read(p).decode());paths.append(rel)
    for lab in re.findall(r'\\label\{([^}]+)\}',text):labels[lab].append(rel)
    for inc in re.findall(r'\\(?:input|include)\{([^}]+)\}',text):
        child=inc if inc.endswith('.tex') else inc+'.tex'
        walk('report/'+child,stack+(rel,))
walk(main)
graph={'paths':paths,'labels':dict(labels),'duplicates':{k:v for k,v in labels.items() if len(v)>1}}
write('fresh-graph.json',graph)
assert graph==after
assert [p.replace(new_advice,old_advice).replace(new_bridge,old_bridge) for p in paths]==before['paths']
assert graph['duplicates']==before['duplicates']==js(V/'source-placement.json')['duplicates']
for rel in (new_advice,new_bridge,wrapper,'report/topics/binary-count-forest.tex'):assert paths.count(rel)==1
for rel in (old_advice,old_bridge):assert rel not in paths
for lab in ('sec:bcf-b4-41283635455-advice','sec:bcf-b4-41283635455-limits'):assert len(labels[lab])==1
preamble=read(R/main).split(b'\\begin{document}')[0]
assert hashlib.sha256(preamble).hexdigest()==js(V/'source-placement.json')['preamble_sha256']
assert read(O/'forest13-gates-report-preview-01/wrapper.tex').split(b'\\begin{document}')[0]==preamble
assert read(O/'forest13-report-preview-01/wrapper.tex').split(b'\\begin{document}')[0]==preamble
protected=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files']
assert len(protected)==476
for rel,h in protected.items():assert digest(R/rel)['sha256']==h
staged=git(R,'diff','--cached','--name-only');assert not staged
snapshot={'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'R_head':git(R,'rev-parse','HEAD').strip(),'R_status':git(R,'status','--porcelain=v1','--untracked-files=all'),'R_staged':staged,'H_head':git(H,'rev-parse','HEAD').strip(),'H_status':git(H,'status','--porcelain=v1','--untracked-files=all'),'protected476_exact_unstaged':True,'inherited_GIT_overrides_removed':True,'optional_locks':'0','owned_live':owned_live}
assert snapshot['R_head']==js(V/'receipt.json')['R_HEAD']
assert snapshot['H_head']=='255831890a6a446257916e8f9e2df039976a9456' and not snapshot['H_status']
status=git(R,'status','--porcelain=v1','-z','--untracked-files=all')
assert all(s[3:] in set(protected)|set(owned) for s in status.split('\0') if s)
write('entry-checks.json',snapshot)
write('source-checks.json',{'old_owned_count':len(old_owned),'current_owned_count':len(owned),'only_old_owned_changes':[main,wrapper],'new_successors':[new_advice,new_bridge],'application_postimages_exact':len(applied),'prepared_replacements':sum(v['before'] is not None for v in prepared.values()),'frozen_transitive_exact':len(frozen['transitive']),'paths':len(paths),'inherited_duplicate_groups':len(graph['duplicates']),'inherited_whole_check':'FAIL','preamble_sha256':hashlib.sha256(preamble).hexdigest(),'gate_sentence':sentence,'fresh_loader_executed':False,'reuse_complete_original_loader':[82,95,51,2]})
write('INPUTS-read-01.json',inputs)
print(json.dumps({'original_review_files_exact':len(review_integrity),'external_entries':len(old_inputs),'only_expected_route_changes':len(mismatches),'owned':len(owned),'paths':len(paths),'protected':len(protected),'checks':'PASS'}))
