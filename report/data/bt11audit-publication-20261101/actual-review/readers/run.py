import sys,pathlib,os,subprocess,json,datetime
O=pathlib.Path(__file__).resolve().parents[1]
tag=sys.argv[1]; a=O/('attempt-'+tag); a.mkdir()
code=sys.stdin.buffer.read(); (a/'reader.py').write_bytes(code)
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')};env['GIT_OPTIONAL_LOCKS']='0';env['PYTHONDONTWRITEBYTECODE']='1';env['TMPDIR']=str(O)
cmd=[sys.executable,'-B',str(a/'reader.py')]
(a/'command.json').write_text(json.dumps({'argv':cmd,'cwd':str(O),'GIT_environment':'all inherited removed; GIT_OPTIONAL_LOCKS=0','utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2)+'\n')
r=subprocess.run(cmd,cwd=O,env=env,capture_output=True)
(a/'stdout.txt').write_bytes(r.stdout);(a/'stderr.txt').write_bytes(r.stderr);(a/'return.json').write_text(json.dumps({'returncode':r.returncode})+'\n')
sys.stdout.buffer.write(r.stdout);sys.stderr.buffer.write(r.stderr);sys.exit(r.returncode)
