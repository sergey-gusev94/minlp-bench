from pathlib import Path
import subprocess,sys,json,os,hashlib
out=Path(__file__).resolve().parent
name=sys.argv[1]
script=out/(name+'.py')
base=out/name
for suffix in ['.stdout','.stderr','.receipt.json']:
    if Path(str(base)+suffix).exists(): raise SystemExit('create-only collision')
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS']='0'
env['PYTHONDONTWRITEBYTECODE']='1'
cmd=[sys.executable,'-B',str(script)]
r=subprocess.run(cmd,cwd=out,env=env,capture_output=True)
for suffix,data in [('.stdout',r.stdout),('.stderr',r.stderr)]:
    with open(str(base)+suffix,'xb') as f:f.write(data)
receipt={'command':cmd,'cwd':str(out),'source_sha256':hashlib.sha256(script.read_bytes()).hexdigest(),'exit_status':r.returncode,'stdout_bytes':len(r.stdout),'stderr_bytes':len(r.stderr),'git_environment':'inherited GIT_* removed; GIT_OPTIONAL_LOCKS=0','inputs':'Exact input paths and scope are recorded in the reader source and stdout.'}
with open(str(base)+'.receipt.json','x') as f: json.dump(receipt,f,indent=2);f.write('\n')
sys.stdout.buffer.write(r.stdout);sys.stderr.buffer.write(r.stderr)
raise SystemExit(r.returncode)
