import sys,json,pathlib,re
out=pathlib.Path.cwd(); log=out/'reader-019'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"var.c":[[20065,20164],[12747,12881],[13020,13153]],"lp.c":[[5420,5520]],"scip_probing.c":[[913,941]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 lines=(out/'sources'/f).read_text().splitlines(); print('\nSOURCE '+f)
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
