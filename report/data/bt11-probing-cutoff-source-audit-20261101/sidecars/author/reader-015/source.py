import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-015'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"lp.c":[[891,945],[1081,1104],[2850,2970],[3921,3958],[10594,10660],[12823,12980],[13556,13618]],"var.c":[[9635,9699],[24345,24380]],"tree.c":[[1660,1742]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
