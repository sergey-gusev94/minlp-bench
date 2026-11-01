import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-012'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"primal.c":[[268,588],[590,714],[787,798]],"prob.c":[[2833,2853]],"primal.h":[[95,177]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
