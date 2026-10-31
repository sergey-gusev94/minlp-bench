"""External bounded launcher, streaming both pipes and preserving partial files."""
from pathlib import Path
import subprocess,os,time,json,hashlib,selectors,signal,sys
R=Path(__file__).resolve().parent
cmd=['/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/bin/python','-I','-B','-X','pycache_prefix='+str(R/'unused-cache'),'-u',str(R/'observe.py')]
plan=dict(observations=1,repeat_authorized=False,source='chakra.nl',native_default=True,solve=dict(time_limit=60,threads=1),deterministic='unset',external_timeout_seconds=95,termination_grace_seconds=3,no_feature_settings=True,observer_sha256=hashlib.sha256((R/'observe.py').read_bytes()).hexdigest(),command=cmd,predeclared_at=time.time())
with (R/'predeclared-plan.json').open('x') as f:json.dump(plan,f,indent=2)
start=time.perf_counter();cpu=time.process_time();p=subprocess.Popen(cmd,cwd=R,stdout=subprocess.PIPE,stderr=subprocess.PIPE,start_new_session=True)
sel=selectors.DefaultSelector();logs=[]
for stream,name in [(p.stdout,'stdout'),(p.stderr,'stderr')]:
    out=(R/(name+'.log')).open('xb');logs.append(out);sel.register(stream,selectors.EVENT_READ,(out,name))
timed_out=False;killed=False
while sel.get_map():
    elapsed=time.perf_counter()-start
    if elapsed>=95 and not timed_out:os.killpg(p.pid,signal.SIGTERM);timed_out=True
    if elapsed>=98 and not killed and p.poll() is None:os.killpg(p.pid,signal.SIGKILL);killed=True
    for key,_ in sel.select(.2):
        b=os.read(key.fileobj.fileno(),65536)
        if not b:sel.unregister(key.fileobj);continue
        out,name=key.data;out.write(b);out.flush();getattr(sys,name).buffer.write(b);getattr(sys,name).flush()
code=p.wait()
for f in logs:f.close()
with (R/'external-process.json').open('x') as f:json.dump(dict(command=cmd,pid=p.pid,returncode=code,timeout=timed_out,killed=killed,elapsed_seconds=time.perf_counter()-start,launcher_cpu=time.process_time()-cpu,partial_files_preserved=True),f,indent=2)
sys.exit(code if code>=0 else 128-code)
