import sys,json,pathlib
out=pathlib.Path.cwd(); log=out/'reader-022'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"lp.c":[[12013,12067]],"prop_obbt.c":[[665,710]],"primal.h":[[66,95]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 lines=(out/'sources'/f).read_text().splitlines(); print('\nSOURCE '+f)
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
