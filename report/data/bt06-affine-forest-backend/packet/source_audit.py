from pathlib import Path
import json,re,hashlib
P=Path(__file__).resolve().parent
terms={
'discopt':['solve_lp_cols_warm','warm = sol.basis','extract_linear_coeffs','aggregate_variables','eliminate_variables','tighten_bounds','_ns_safe_lp_lower_bound','forest','affine.forest'],
'scip':['SCIPsolveProbingLP','SCIPstartProbing','SCIPchgVarObjProbing','SCIProwGetDualsol','SCIPaggregateVars','SCIPmultiaggregateVar','singletonstuffing','SCIPgetLPBasisInd','forest','affine.forest']}
res=[]
for solver,patterns in terms.items():
    files=[p for p in (P/'inputs'/solver).rglob('*') if p.is_file() and p.suffix in ['.rs','.py','.c','.h']]
    for pat in patterns:
        hits=[]
        for p in files:
            for i,s in enumerate(p.read_text().splitlines(),1):
                if re.search(pat,s,re.I):hits.append(dict(path=str(p.relative_to(P)),line=i,text=s))
        res.append(dict(solver=solver,pattern=pat,file_count=len(files),match_count=len(hits),matches=hits[:16],match_output_limit=16,scope='all bytes of frozen selected source files; not whole repository, not source recognition proof'))
(P/'source-audit.json').write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps([dict(solver=x['solver'],pattern=x['pattern'],matches=x['match_count']) for x in res],indent=2))
