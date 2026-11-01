import sys,json,pathlib,re,hashlib
out=pathlib.Path.cwd(); log=out/'reader-006'; log.mkdir(); (log/'source.py').write_text(SOURCE); (log/'version.json').write_text(json.dumps({'python':sys.version}))
patterns={
'scip_probing.c':r'^(SCIP_RETCODE|SCIP_Bool|static|void)|SCIP(startProbing|chgVarObjProbing|solveProbingLP|endProbing)|SCIPlp|SCIPtree',
'tree.c':r'^SCIP_RETCODE SCIPtree(StartProbing|EndProbing|BacktrackProbing|LoadProbingLP|StoreProbingLP|RestoreProbingObj|ChgProbingObj)|^(static )?(SCIP_RETCODE|void) [a-zA-Z]*(Probing|probin)|^void SCIPtree.*Probing',
'lp.c':r'^(SCIP_RETCODE|void|SCIP_Real|SCIP_Bool|static.*) (SCIPlp.*(Prob|State|Obj|Flush|Solv|Loos)|lp.*(Prob|State|Obj|Flush|Solv|Loos)|restoreLP)',
'prob.c':r'SCIPprob(AllColsInLP|InternObjval|ExternObjval|GetObj|GetNObj|GetNVars)|looseobj|objoffset|objscale|ncolvars',
'scip_sol.c':r'SCIP(transformObj|retransformObj|transformObjExact|retransformObjExact)',
'primal.c':r'^(static )?(SCIP_RETCODE|SCIP_Real|void|SCIP_Bool)|cutoffbound|upperbound',
'scip_solvingstats.c':r'^SCIP_.* SCIPget(Cutoffbound|Upperbound|Primalbound)',
'scip_prob.c':r'^SCIP_.* SCIP(getObjsense|getOrigObjoffset|getTransObjoffset|getTransObjscale|getObjlimit|setObjlimit)',
'var.c':r'^(SCIP_RETCODE|SCIP_Real|SCIP_Bool|void) SCIPvar(ChgObj|GetObj|GetLPSol|GetStatus|GetOrigvar|GetProbvar|GetAggr|GetMultaggr|GetNegat)',
}
(log/'input.json').write_text(json.dumps(patterns,indent=2))
for f,p in patterns.items():
 b=(out/'sources'/f).read_bytes(); print('\nINDEX '+f+' sha256 '+hashlib.sha256(b).hexdigest())
 for i,l in enumerate(b.decode().splitlines(),1):
  if re.search(p,l): print(str(i)+': '+l)
