import sys,json,pathlib,re
out=pathlib.Path.cwd(); log=out/'reader-010'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version}))
queries={'lp.c':[(12823,13622,r'lpFlushAndSolve|SCIP_CALL|lpsolstat =|solved =|lperror|lpobjval|looseobj|Timelimit|timelimit|SCIPsolveIsStopped|SCIP_LPSOLSTAT|SCIPlpExact'),(1,18700,r'^(SCIP_RETCODE|void|SCIP_Bool) (insertColChgcols|SCIPlpSetCutoffbound|lpCutoffDisabled|SCIPlpShrinkCols|SCIPlpShrinkRows|SCIPlpUpdateVarObj)|SCIP_RATIONAL.*|^SCIP_RETCODE.*')],'var.c':[(1,9970,r'^SCIP_RETCODE varEventObjChanged|^void.*')],'tree.c':[(1,7330,r'^SCIP_RETCODE nodeDeactivate|^SCIP_RETCODE treeApplyPendingBdchgs')]}
queries['lp.c'][1]=(1,18700,r'^(SCIP_RETCODE|void|SCIP_Bool) (insertColChgcols|SCIPlpSetCutoffbound|lpCutoffDisabled|SCIPlpShrinkCols|SCIPlpShrinkRows|SCIPlpUpdateVarObj)')
(log/'input.json').write_text(json.dumps(queries))
for f,qs in queries.items():
 ls=(out/'sources'/f).read_text().splitlines(); print('\nINDEX '+f)
 for lo,hi,p in qs:
  for i in range(lo,min(hi,len(ls))+1):
   if re.search(p,ls[i-1]): print(str(i)+': '+ls[i-1])
for f,terms in {'prob.h':['AllColsInLP','InternObjval','ExternObjval','objscale','objoffset'],'tree.h':['StartProbing','EndProbing','LoadProbingLPState','BacktrackProbing'],'primal.h':['GetCutoffbound','GetUpperbound'],'scip_sol.h':['SCIPtransformObj','SCIPretransformObj'],'scip_solvingstats.h':['SCIPgetCutoffbound','SCIPgetUpperbound','SCIPgetPrimalbound']}.items():
 ls=(out/'sources'/f).read_text().splitlines(); print('\nHEADER '+f)
 for i,l in enumerate(ls,1):
  if any(t in l for t in terms): print(str(i)+': '+l)
