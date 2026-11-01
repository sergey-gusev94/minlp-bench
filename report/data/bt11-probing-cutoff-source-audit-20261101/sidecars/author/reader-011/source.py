import sys,json,pathlib,hashlib
out=pathlib.Path.cwd(); log=out/'reader-011'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"prob.c":[[2510,2622],[1415,1465]],"scip_sol.c":[[2090,2145]],"scip_solvingstats.c":[[1655,1845]],"scip_prob.c":[[1390,1420],[1507,1567],[1590,1640],[1641,1745]],"struct_primal.h":[[35,100]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
