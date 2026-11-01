import sys,json,pathlib,re
out=pathlib.Path.cwd(); log=out/'reader-014'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version}))
q={'var.c':r'SCIPprobAddObjoffset|SCIPvarGetBestBoundLocal\(|SCIPvarGetUnchangedObj|^SCIP_.* SCIPvarFix','lp.c':r'^void recomputeLooseObjectiveValue|^SCIP_.* getFiniteLooseObjval|^SCIP_.* lpCutoffDisabled|^SCIP_.* lpSetObjlim|^SCIP_.* lpAdjustObjlimForExactSolve|lp->looseobjval =','prob.c':r'objoffset =|objsense =|objscale ='}
(log/'input.json').write_text(json.dumps(q))
for f,p in q.items():
 print('\nINDEX '+f)
 for i,l in enumerate((out/'sources'/f).read_text().splitlines(),1):
  if re.search(p,l): print(str(i)+': '+l)
