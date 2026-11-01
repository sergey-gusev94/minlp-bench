import sys,json,pathlib
out=pathlib.Path.cwd(); log=out/'reader-020'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"scip_prob.c":[[1567,1590]],"prob.c":[[580,645],[1665,1697]],"var.c":[[4610,4638]],"lp.c":[[8608,8665]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 lines=(out/'sources'/f).read_text().splitlines(); print('\nSOURCE '+f)
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
