import sys,json,pathlib,re
out=pathlib.Path.cwd(); log=out/'reader-021'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"lp.c":[[8663,8738]],"scip_lp.c":[[174,183],[477,501],[576,600],[240,295]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 lines=(out/'sources'/f).read_text().splitlines(); print('\nSOURCE '+f)
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
lines=(out/'sources'/'lp.c').read_text().splitlines(); print('\nINDEX objective limit calls in LP solve owner')
for i in range(11986,12623):
 if 'lpSetObjlim(' in lines[i-1] or 'looseobj' in lines[i-1] or 'getFiniteLooseObjval' in lines[i-1]:
  for j in range(i-2,i+3): print(str(j)+': '+lines[j-1])
