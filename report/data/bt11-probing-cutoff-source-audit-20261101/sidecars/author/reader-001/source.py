import os,sys,json,hashlib,pathlib,subprocess,platform,datetime
out=pathlib.Path.cwd()
source='''Fresh bootstrap reader: reads task authority, accepted adoption, named source bindings and preservation manifest; lists only owned output entries. No retained programs executed.'''
r=out/'reader-001'; r.mkdir()
(r/'source.txt').write_text(source)
(r/'version.json').write_text(json.dumps({'python':sys.version,'platform':platform.platform(),'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()},indent=2))
paths=[out.parent/'ROOT-BT11-contract-adoption.json',out.parent/'ROOT-named-source-bindings.json',pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')]
(r/'input.json').write_text(json.dumps([str(p) for p in paths],indent=2))
lines=[]
try:
 for p in paths:
  b=p.read_bytes(); lines.append(json.dumps({'path':str(p),'size':len(b),'sha256':hashlib.sha256(b).hexdigest()})); lines.append(b.decode())
 lines.append(json.dumps({'owned_entries':[p.name for p in out.iterdir()]}))
 s='\n'.join(lines); (r/'stdout.txt').write_text(s); (r/'stderr.txt').write_text(''); (r/'status.json').write_text('{"exit_code":0}')
 print(s)
except BaseException as e:
 (r/'stdout.txt').write_text('\n'.join(lines)); (r/'stderr.txt').write_text(repr(e)); (r/'status.json').write_text('{"exit_code":1}'); raise
