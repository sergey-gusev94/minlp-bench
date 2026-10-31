from pathlib import Path,PurePosixPath
import concurrent.futures,datetime,hashlib,json,stat,subprocess,zipfile
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/benchmarks/scip-allocation-correction-41167673425');REPO='repos/sergey-gusev94/minlp-bench';RUN=41167673425
def h(p):
    z=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(4*1024*1024),b''):z.update(b)
    return z.hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
def api(endpoint,output):
    with output.open('wb') as f:r=subprocess.run(['gh','api',endpoint],stdout=f,stderr=subprocess.PIPE)
    output.with_suffix(output.suffix+'.stderr').write_bytes(r.stderr);assert r.returncode==0,(endpoint,r.stderr.decode()[:500])
    return output
meta=json.loads((P/'completion-intake-lookup-20261031.json').read_text());assert meta['status']=='completed' and meta['conclusion']=='success' and meta['head_sha']=='255831890a6a446257916e8f9e2df039976a9456'
v=json.loads(api(REPO+f'/actions/runs/{RUN}/artifacts?per_page=100',P/'artifacts.json').read_text());assert v['total_count']==len(v['artifacts']) and v['artifacts']
raw=P/'raw';raw.mkdir();extracted=P/'extracted';extracted.mkdir()
def download(a):
    assert not a['expired'];n=a['name'];assert n and all(c.isalnum() or c in '-_.' for c in n),n
    f=raw/f"{a['id']}-{n}.zip";api(REPO+f"/actions/artifacts/{a['id']}/zip",f);out=extracted/n;out.mkdir();files=[]
    with zipfile.ZipFile(f) as z:
        for m in z.infolist():
            path=PurePosixPath(m.filename);assert not path.is_absolute() and '..' not in path.parts and not stat.S_ISLNK(m.external_attr>>16)
            target=out/str(path)
            if m.is_dir():target.mkdir(parents=True,exist_ok=True);continue
            target.parent.mkdir(parents=True,exist_ok=True);assert not target.exists();target.write_bytes(z.read(m));files.append({'path':str(target.relative_to(P)),'bytes':target.stat().st_size,'sha256':h(target),'zip_member':m.filename})
    return {'artifact_id':a['id'],'artifact_name':n,'zip':str(f.relative_to(P)),'zip_bytes':f.stat().st_size,'zip_sha256':h(f),'files':files}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:records=list(pool.map(download,v['artifacts']))
api(REPO+f'/actions/runs/{RUN}/logs',raw/'workflow-logs.zip')
api(REPO+f'/actions/runs/{RUN}/jobs?per_page=100',P/'jobs.json')
dump(P/'capture-receipt.json',{'status':'COMPLETE_RAW_ARTIFACT_AND_LOG_CAPTURE','recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'run':RUN,'harness_head':meta['head_sha'],'workflow_conclusion':'success','artifacts':records,'workflow_logs':{'path':'raw/workflow-logs.zip','bytes':(raw/'workflow-logs.zip').stat().st_size,'sha256':h(raw/'workflow-logs.zip')},'new_DATA_or_speed_or_baseline_judgment':False,'native_or_saved_scientific_program_execution':False})
files={str(f.relative_to(P)):{'bytes':f.stat().st_size,'sha256':h(f)} for f in sorted(P.rglob('*')) if f.is_file() and f.name not in ['CAPTURE-MANIFEST.json','CAPTURE-SEAL.json','capture.log']}
dump(P/'CAPTURE-MANIFEST.json',{'scope':'Original completion/API/artifact ZIP/log captures and extracted data, before analysis; capture.log is an administrative live log excluded','files':files})
dump(P/'CAPTURE-SEAL.json',{'manifest_sha256':h(P/'CAPTURE-MANIFEST.json'),'capture_receipt_sha256':h(P/'capture-receipt.json'),'status':'SEALED_RAW_DATA_UNACCEPTED','run':RUN,'DATA_speed_baseline_decision':False})
print(json.dumps({'captured_artifacts':len(records),'file_names':[x['path'] for a in records for x in a['files']],'workflow_logs_bytes':(raw/'workflow-logs.zip').stat().st_size,'raw_seal_sha256':h(P/'CAPTURE-SEAL.json')}))
