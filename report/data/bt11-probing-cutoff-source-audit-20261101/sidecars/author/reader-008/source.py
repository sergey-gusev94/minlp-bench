import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-008'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"tree.c":[[303,423],[7330,7484],[7510,7680],[7678,7960]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,hi+1): print(str(i)+': '+lines[i-1])
