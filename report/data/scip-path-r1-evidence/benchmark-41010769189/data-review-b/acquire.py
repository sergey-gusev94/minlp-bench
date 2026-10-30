from pathlib import Path
import hashlib,json,subprocess,zipfile

OUT=Path(__file__).resolve().parent
CAMPAIGN=Path('/home/sgusev/work/minlp-theory-speed-20261030')
REPORT=Path('/home/sgusev/worktrees/minlp-campaign-report')
BENCH=Path('/home/sgusev/repo/minlp-bench')
DATA=Path('/home/sgusev/minlp-bench-data/minlplib')
RUN=OUT.parent/'download/bench-41010769189'
QUAL=CAMPAIGN/'quadratic-path-cuts/scip/native-pilot'
COMMIT='255831890a6a446257916e8f9e2df039976a9456'
REPORT_COMMIT='a0234554e6d7906b4a3f6e89085dc95883e3253a'
HEAD='9db9517c01fca08d866fc548565f6a3dfd37fe5e'
BASE='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
sha=lambda b:hashlib.sha256(b).hexdigest()
inventory=[]

def capture(path,name=None):
    p=Path(path);data=p.read_bytes()
    dest=OUT/'inputs'/(name or str(p).lstrip('/'))
    dest.parent.mkdir(parents=True,exist_ok=True)
    if dest.exists(): assert dest.read_bytes()==data,str(dest)
    else:dest.write_bytes(data)
    inventory.append({'source':str(p),'copy':str(dest.relative_to(OUT)),'sha256':sha(data),'bytes':len(data)})
    return dest

def git_capture(repo,commit,path,name):
    data=subprocess.check_output(['git','-C',str(repo),'show',commit+':'+path])
    dest=OUT/'inputs'/name;dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_bytes(data)
    inventory.append({'git_repo':str(repo),'commit':commit,'path':path,'copy':str(dest.relative_to(OUT)),'sha256':sha(data),'bytes':len(data)})

for name in ('run.json','summary.json','instances.csv','report.md','results.jsonl'):
    p=capture(RUN/name,'current/'+name)
    canonical=REPORT/'report/data/scip-quadratic-path-cuts/41010769189'/name
    assert p.read_bytes()==canonical.read_bytes(),str(canonical)
    inventory.append({'source':str(canonical),'same_as':str(p.relative_to(OUT)),'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size})
for name in ('run.json','summary.json','instances.csv','report.md'):
    capture(REPORT/'report/data/scip-baseline-corrected-ab5d7f0d/40779254550'/name,'self/'+name)
for n in ('bench.py','PROTOCOL.md','README.md','data/minlplib.sha256','sets/full.txt','.github/workflows/bench.yml','solvers/build_scip.sh','solvers/build_soplex.sh','solvers/build_papilo.sh'):
    git_capture(BENCH,COMMIT,n,'harness/'+n)
for n in ('report/tools/analyze_run.py','report/tools/run_data.py','report/tools/README.md','report/baselines/current-scip-self.tex','report/chapters/baselines.tex'):
    try:git_capture(REPORT,REPORT_COMMIT,n,'report-snapshot/'+n)
    except subprocess.CalledProcessError:
        if n!='report/tools/run_data.py':raise
for n in ('ready.json','qualification-manifest.json','release-manifest.json','declaration.json','prospective.txt','publication.json','qualification.json','root-pre-dispatch.json','root-independent-preflight/audit.json'):
    capture(QUAL/n,'qualification/'+n)
ready=json.loads((QUAL/'ready.json').read_text())
manifest=json.loads((QUAL/'qualification-manifest.json').read_text())
assert sha((QUAL/'qualification-manifest.json').read_bytes())==ready['qualification_manifest_sha256']
for n,h in manifest['source_files'].items():
    data=subprocess.check_output(['git','-C','/home/sgusev/repo/scip-dev','show',HEAD+':'+n])
    assert sha(data)==h,n
    git_capture('/home/sgusev/repo/scip-dev',HEAD,n,'candidate-source/'+n)
for r in ready['reviews']:
    p=Path(r['receipt']);assert sha(p.read_bytes())==r['receipt_sha256']
    capture(p,'qualification/'+str(p.relative_to(QUAL)))
    receipt=json.loads(p.read_text())
    for n in ('review.md','review.json'):
        if (p.parent/n).exists():capture(p.parent/n,'qualification/'+str((p.parent/n).relative_to(QUAL)))
for n in ('instancedata.csv','minlplib_nl.zip'):
    pins={line.split()[1]:line.split()[0] for line in (OUT/'inputs/harness/data/minlplib.sha256').read_text().splitlines()}
    assert sha((DATA/n).read_bytes())==pins[n],n
    if n.endswith('.csv'):capture(DATA/n,'reference/'+n)
official=[x.strip() for x in (OUT/'inputs/harness/sets/full.txt').read_text().splitlines() if x.strip() and not x.startswith('#')]
corpus={}
with zipfile.ZipFile(DATA/'minlplib_nl.zip') as z:
    members={Path(n).name:n for n in z.namelist() if n.endswith('.nl')}
    for name in official:
        live=(DATA/'nl'/(name+'.nl')).read_bytes();assert live==z.read(members[name+'.nl']),name
        corpus[name]=sha(live)
assert len(corpus)==1609
(OUT/'corpus-hashes.json').write_text(json.dumps(corpus,indent=2)+'\n')
capture(CAMPAIGN/'preserved-worktree.json','preserved-worktree.json')
for n,h in json.loads((CAMPAIGN/'preserved-worktree.json').read_text())['files'].items():
    assert sha((REPORT/n).read_bytes())==h,n
(OUT/'preservation-check.json').write_text(json.dumps({'files':476,'all_hashes_match':True,'manifest_sha256':sha((CAMPAIGN/'preserved-worktree.json').read_bytes())},indent=2)+'\n')
(OUT/'source-inventory.json').write_text(json.dumps({'input_report_commit':REPORT_COMMIT,'harness_commit':COMMIT,'candidate':HEAD,'baseline':BASE,'inputs':inventory,'NL_corpus_verified_against_pinned_zip':1609},indent=2)+'\n')
print('input/source/reference/corpus authentication PASS',len(inventory))
