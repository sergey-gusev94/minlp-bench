import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-007'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"scip_probing.c":[[108,153],[249,283],[461,545],[711,840]],"scip_probing.h":[[60,110],[177,215],[290,330],[450,510]]}
(log/'input.json').write_text(json.dumps(sel))
for f,ranges in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in ranges:
  for i in range(lo,hi+1): print(str(i)+': '+lines[i-1])
