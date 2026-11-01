import sys,json,pathlib,re
out=pathlib.Path.cwd(); log=out/'reader-018'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"scip_lp.c":[[1458,1481],[1604,1623],[1646,1677]],"scip_prob.c":[[2115,2190]],"var.c":[[1134,1178]],"prop_obbt.c":[[360,363],[586,645]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 lines=(out/'sources'/f).read_text().splitlines(); print('\nSOURCE '+f)
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
for f,pat in {'var.c':r'^SCIP_RETCODE SCIPvar(AddToRow|ChgLbLocal|ChgUbLocal)|^SCIP_RETCODE varAddToRow','lp.c':r'^SCIP_RETCODE SCIProwCreate|^SCIP_RETCODE SCIProwForceSort|^SCIP_RETCODE SCIProwFlushExtensions'}.items():
 print('\nINDEX '+f)
 for i,l in enumerate((out/'sources'/f).read_text().splitlines(),1):
  if re.search(pat,l): print(str(i)+': '+l)
