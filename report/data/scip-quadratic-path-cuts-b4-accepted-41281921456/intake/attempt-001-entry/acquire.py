from pathlib import Path
import json,hashlib,subprocess,datetime,concurrent.futures
O=Path(__file__).resolve().parents[1]
API='repos/sergey-gusev94/minlp-bench/'
def acquire(label,endpoint):
 a=O/label;a.mkdir()
 cmd=['gh','api','--method','GET','--include',API+endpoint]
 (a/'command.json').write_text(json.dumps(cmd)+'\n')
 t=datetime.datetime.now(datetime.timezone.utc).isoformat()
 with (a/'response.raw').open('xb') as f,(a/'stderr').open('xb') as e:r=subprocess.run(cmd,stdout=f,stderr=e)
 b=(a/'response.raw').read_bytes();sep=b'\r\n\r\n';i=b.find(sep)
 if i<0:sep=b'\n\n';i=b.find(sep)
 h=b[:i+len(sep)] if i>=0 else b'';body=b[i+len(sep):] if i>=0 else b
 (a/'headers.txt').write_bytes(h);(a/'body').write_bytes(body)
 receipt={'start_UTC':t,'end_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'returncode':r.returncode,'sha256_raw':hashlib.sha256(b).hexdigest(),'sha256_body':hashlib.sha256(body).hexdigest(),'bytes':len(body),'HTTP':h.decode(errors='replace')}
 (a/'receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
 print(label,r.returncode,len(body))
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
  list(pool.map(lambda x:acquire(*x),[('attempt-002-artifact-catalog','actions/runs/41281921456/artifacts?per_page=100'),('attempt-003-jobs','actions/runs/41281921456/jobs?per_page=100'),('attempt-004-workflow-logs','actions/runs/41281921456/logs')]))
