import sys,json,pathlib,re
out=pathlib.Path.cwd(); log=out/'reader-017'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"var.c":[[1059,1134],[1640,1712]],"lp.c":[[8837,8901],[10148,10165]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 lines=(out/'sources'/f).read_text().splitlines(); print('\nSOURCE '+f)
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
for f,terms in {'scip_lp.c':['SCIPaddVarToRow(','SCIPcreateEmptyRowUnspec(','SCIPflushRowExtensions('],'lp.c':['SCIProwAddVar(','SCIProwAddVars('],'scip_prob.c':['SCIPgetVarsData('],'prop_obbt.c':['looseobj','UnchangedObj']}.items():
 print('\nINDEX '+f)
 for i,l in enumerate((out/'sources'/f).read_text().splitlines(),1):
  if any(t in l for t in terms): print(str(i)+': '+l)
