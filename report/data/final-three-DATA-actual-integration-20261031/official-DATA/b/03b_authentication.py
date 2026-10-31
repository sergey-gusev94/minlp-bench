from pathlib import Path
import json, hashlib, zipfile, io, tarfile, gzip, re, collections, difflib
O=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=R/'report/data/scip-allocation-correction-41167673425';T=P/'intake';I=T/'inputs';D=P/'41167673425'
def h(data):return hashlib.sha256(data).hexdigest()
def load(p):return json.loads(p.read_text())
def save(n,d):
    with (O/n).open('x') as f:json.dump(d,f,indent=2);f.write('\n')
def manifest(root,m):
    files=m['files'];items=files.items() if isinstance(files,dict) else ((x['path'],x) for x in files)
    count=0
    for f,x in items:
        b=(root/f).read_bytes();assert h(b)==x['sha256'] and len(b)==x['bytes'],str(root/f);count+=1
    return count
seal=load(T/'SEAL.json');assert h((T/'output-manifest.json').read_bytes())==seal['manifest_sha256']
intake_count=manifest(T,load(T/'output-manifest.json'));assert intake_count==256
original=B/'scip-allocation-correction-DATA-intake-41167673425'
assert {str(p.relative_to(original)) for p in original.rglob('*') if p.is_file()}=={str(p.relative_to(T)) for p in T.rglob('*') if p.is_file()}
assert all(p.read_bytes()==(T/p.relative_to(original)).read_bytes() for p in original.rglob('*') if p.is_file())
J=I/'J';sj=load(J/'CAPTURE-SEAL.json')
assert h((J/'CAPTURE-SEAL.json').read_bytes())=='bf2413c322bbe0edd3905427200bd4e06eafb2ed3e4e6ec6c1a68b955612b4aa'
assert h((J/'CAPTURE-MANIFEST.json').read_bytes())==sj['manifest_sha256']
jcount=manifest(J,load(J/'CAPTURE-MANIFEST.json'));assert jcount==18
capture=B/'benchmarks/scip-allocation-correction-41167673425'
assert all(p.read_bytes()==(J/p.relative_to(capture)).read_bytes() for p in capture.rglob('*') if p.is_file())
used=load(T/'authentication/used-inputs.json');context=load(T/'authentication/context-inputs.json')
for x in used+context:
    p=T/x['copy'];assert len(p.read_bytes())==x['bytes'] and h(p.read_bytes())==x['sha256'],x['copy']
hc=[x for x in used if '/harness/' in x['copy']]
assert len(hc)==13 and all(x['git_commit']=='255831890a6a446257916e8f9e2df039976a9456' for x in hc)
dispatch=I/'scip-allocation-correction-dispatch-20261031'
dc=manifest(dispatch,load(dispatch/'ROOT-dispatch-manifest.json'))
ziprows=[]
for zp,sub in [(J/'raw/13030118495-bench-41167673425.zip','13030118495-bench-41167673425'),(J/'raw/workflow-logs.zip','workflow-logs')]:
    with zipfile.ZipFile(zp) as z:
        assert z.testzip() is None
        for name in z.namelist():
            data=z.read(name);assert data==(T/'zip-members'/sub/name).read_bytes()
            if sub!='workflow-logs':assert data==(D/name).read_bytes()==(J/'extracted/bench-41167673425'/name).read_bytes()
            ziprows.append({'ZIP':zp.name,'member':name,'bytes':len(data),'sha256':h(data)})
api=load(J/'completion-intake-lookup-20261031.json');assert api['id']==41167673425 and api['run_attempt']==1 and api['status']=='completed' and api['conclusion']=='success'
assert api['head_sha']=='255831890a6a446257916e8f9e2df039976a9456'
art=load(J/'artifacts.json')['artifacts'];assert len(art)==1;art=art[0]
zb=(J/'raw/13030118495-bench-41167673425.zip').read_bytes();assert art['id']==13030118495 and art['workflow_run']['id']==api['id'] and art['workflow_run']['head_sha']==api['head_sha']
assert art['size_in_bytes']==len(zb) and art['digest']=='sha256:'+h(zb)
jobs=load(J/'jobs.json')['jobs'];assert len(jobs)==1 and jobs[0]['id']==124438664930
assert jobs[0]['conclusion']=='success' and all(s['conclusion']=='success' for s in jobs[0]['steps'])
run=load(D/'run.json');req=load(dispatch/'dispatch-inputs.json')['inputs']
for k,v in {'solver':'scip','set':'full','time_limit':60.0,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.0,'host':'dantzig.ecn.purdue.edu','bench_commit':api['head_sha'],'results_recipe':'ec76801e5129'}.items():assert run[k]==v
assert req['base']==run['arms']['base']['ref']==run['arms']['base']['sha']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
assert req['candidate']==run['arms']['cand']['ref']==run['arms']['cand']['sha']=='b4a481d944097755c652877421d4d40ba043f3fa'
assert req['fresh_base'] is False and req['cpus']==req['base_opts']==req['cand_opts']==''
assert run['arms']['base']['opts']==run['arms']['cand']['opts']=={} and run['arms']['base']['build'] is None
assert run['arms']['cand']['build'].endswith(run['arms']['cand']['sha']+'-ec76801e5129')
oldrun=load(I/'AB5-self/run.json');assert oldrun['base_reused_from'] is None
for k in ['solver','set','time_limit','memory_mb','workers','cpus','shift','host','bench_commit','results_recipe','platform']:assert run[k]==oldrun[k]
assert run['base_reused_from']=={'run':oldrun['dir'],'measured':oldrun['finished']}
names=(I/'harness/sets/full.txt').read_text().splitlines()
key={'solver':'scip','sha':run['arms']['base']['sha'],'recipe':run['results_recipe'],'opts':{},'instances':sorted(names),'time_limit':60.0,'workers':24,'memory_mb':16000,'cpus':None,'host':run['host'],'parse':2}
cache=h(json.dumps(key,sort_keys=True).encode())[:16];assert cache=='65f85fdfa75de5ed'
records={(r['name'],r['arm']):r for r in map(json.loads,(D/'results.jsonl').read_text().splitlines())}
base=[records[n,'base'] for n in sorted(names)];canonical=h(json.dumps(base,sort_keys=True,separators=(',',':'),allow_nan=False).encode());assert canonical=='f51ef606925befd493873b4742ca800cb79d04eeb3c8a4d5f11c473b550b2e50'
log=(T/'zip-members/workflow-logs/bench/3_Run benchmark.txt').read_text()
progress=re.findall(r'\[(\d+)/1609\] (\S+) (base|cand): (.*?) ([0-9.]+)s',log)
assert len(progress)==1609 and {int(x[0]) for x in progress}==set(range(1,1610))
assert {x[1] for x in progress}==set(names) and all(x[2]=='cand' for x in progress)
for _,n,a,st,t in progress:
    r=records[n,a];assert st==str(r['status']) and t==format(r['wall'],'.1f')
assert run['arms']['cand']['build'] in log
idx=load(P/'source-archive/index.json'); compressed=b''.join((P/x['path']).read_bytes() for x in idx['parts'])
assert h(compressed)==idx['gzip_sha256'];tarbytes=gzip.decompress(compressed)
assert len(tarbytes)==idx['bytes'] and h(tarbytes)==idx['sha256']
identity=load(I/'source-authority/source-identity.json');assert identity['archive_sha256']==idx['sha256'] and identity['head']==run['arms']['cand']['sha'] and identity['base']==run['arms']['base']['sha']
assert h((I/'source-authority/from-ab5.patch').read_bytes())==identity['patch_sha256']
im={x['path']:x for x in idx['members']};sourcecount=0
with tarfile.open(fileobj=io.BytesIO(tarbytes),mode='r:') as tf:
    ms=tf.getmembers();assert len(ms)==len(im)
    for m in ms:
        x=im[m.name];assert m.size==x['bytes'] and m.mode==x['mode'] and m.mtime==x['mtime_seconds'] and m.linkname==x['link_target']
        if m.isfile():
            data=tf.extractfile(m).read();assert h(data)==x['sha256'];sourcecount+=1
    for name,sh in identity['sources'].items():assert h(tf.extractfile(name).read())==sh
qual=load(I/'source-authority/qualification.json');assert qual['production_objects']==435 and qual['head']==identity['head']
assert len(qual['required_run_results'])==17
ready=load(I/'source-authority/ready.json')
for item in ready['reviews']:
    assert item['new_executable_replays']==21
    assert h((I/'source-authority'/item['receipt']).read_bytes())==item['receipt_sha256']
assert h((I/'source-authority/final-manifest.json').read_bytes())==load(I/'source-authority/SEAL.json')['manifest_sha256']
manifest_source=load(I/'source-authority/final-manifest.json');assert len(manifest_source['files'])==17084
# PDF text is the complete same 94-page cell stream as the sealed presentation approval.
A=R/'report/data/four-family-correction-actual-integration-20261031/actual-reviews/scip'
assert (O/'chapter-raw.txt').read_bytes()==(A/'chapter-current-raw.txt').read_bytes()
assert (O/'chapter-raw.txt').read_text().count('\f')==94
warning_differences=[]
for n in names:
    b=records[n,'base'];c=records[n,'cand']
    if 'output_tail' in b or 'output_tail' in c:
        bt=b.get('output_tail');ct=c.get('output_tail')
        warning_differences.append({'name':n,'BASE_available':bt is not None,'CAND_available':ct is not None,'byte_equal':bt==ct,'diff':list(difflib.unified_diff((bt or '').splitlines(),(ct or '').splitlines(),fromfile='BASE tail',tofile='CAND tail'))})
save('diagnostic-differences.json',warning_differences)
save('authentication.json',{'intake_manifest_members_verified':intake_count,'complete_intake_files_original_and_portable_identical':258,'J_manifest_members':jcount,'J_closure_files':20,'dispatch_manifest_members_verified':dc,'retained_input_hashes_verified':len(used)+len(context),'frozen_harness_files':hc,'ZIP_members':ziprows,'run_identity':{k:api[k] for k in ['id','head_sha','run_attempt','created_at','status','conclusion']},'job':{k:jobs[0][k] for k in ['id','status','conclusion','started_at','completed_at']},'observed_requested_profile_consistent':True,'new_candidate_progress_records':len(progress),'new_BASE_progress_records':0,'base_canonical_objects_sha256':canonical,'cache_key_reconstructed':cache,'physical_server_cache_or_binary_authenticated':False,'source_tar_sha256':idx['sha256'],'source_regular_members_verified':sourcecount,'source_archive_index_members':len(im),'source_qualification_reused_not_reexecuted':True,'source_manifest_declared_members':17084,'source_manifest_sha256':h((I/'source-authority/final-manifest.json').read_bytes()),'complete_chapter_PDF_raw_text_sha256':h((O/'chapter-raw.txt').read_bytes()),'chapter_physical_pages':[1338,1431],'chapter_pages':94,'chapter_text_equals_approved_presentation':True,'new_personal_raster_views':0,'visual_approval_reused':'actual-reviews/scip/receipt.json; 164 affected pages, all 94 chapter pages, final locator pages 466/467','server_lock_binary_runtime_hashes_missing':True})
print(json.dumps({'intake_files':258,'input_hashes':len(used)+len(context),'harness_files':len(hc),'ZIP_members':len(ziprows),'progress':len(progress),'source_tar_files':sourcecount,'source_tar_members':len(im),'chapter_pages':94,'canonical_BASE':canonical,'cache_key':cache}))
