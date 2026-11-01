import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-013'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"prop_obbt.c":[[242,360],[1831,1940],[2072,2194],[2194,2268]],"var.c":[[9347,9380],[18558,18600],[18741,18804],[23933,23977],[23738,23782]],"lp.c":[[13624,13681],[14354,14440]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
