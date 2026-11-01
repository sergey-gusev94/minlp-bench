import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-009'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"tree.c":[[7960,8045]],"scip_probing.c":[[281,290]],"lp.c":[[434,484],[4000,4056],[9051,9113],[10426,10510],[12623,12745],[16887,16915]],"var.c":[[9417,9490]],"prob.c":[[2815,2832]],"scip_lp.c":[[644,665]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,hi+1): print(str(i)+': '+lines[i-1])
