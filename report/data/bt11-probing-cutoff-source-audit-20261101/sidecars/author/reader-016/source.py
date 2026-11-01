import sys,json,pathlib,hashlib,re
out=pathlib.Path.cwd(); log=out/'reader-016'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version})); sel={"lp.c":[[822,889],[8756,8838],[10026,10153],[2970,2986]],"prob.h":[[489,531],[583,599],[715,725]],"tree.h":[[750,766],[786,810],[829,851]],"scip_sol.h":[[815,858]],"scip_solvingstats.h":[[1335,1380]],"scip_probing.h":[[135,161],[230,256]],"var.c":[[9584,9609]]}
(log/'input.json').write_text(json.dumps(sel))
for f,rs in sel.items():
 data=(out/'sources'/f).read_bytes(); lines=data.decode().splitlines(); print('\nSOURCE '+f+' '+hashlib.sha256(data).hexdigest())
 for lo,hi in rs:
  for i in range(lo,min(hi,len(lines))+1): print(str(i)+': '+lines[i-1])
print('\nINDEX var.c domain undo')
for i,l in enumerate((out/'sources'/'var.c').read_text().splitlines(),1):
 if re.search(r'^SCIP_RETCODE SCIPdomchgUndo|^SCIP_RETCODE SCIPboundchgUndo',l): print(str(i)+': '+l)
