"""Read-only regression calls into the new saved-source audit, never its main."""
from pathlib import Path
import importlib.util,json,copy,sys
P=Path(__file__).resolve().parents[2];D=P.parents[1]/'diagnostics/ot02-dyadic-dual-price'
spec=importlib.util.spec_from_file_location('ot02_saved_audit',P/'audit_source.py');a=importlib.util.module_from_spec(spec);spec.loader.exec_module(a)
raw=json.loads((D/'raw/original.json').read_text());m=json.loads((D/'role-proposal.json').read_text());base=a.audit(raw,m);count=0
for index in base['witness_rows']:
 r=copy.deepcopy(raw);del r['rows'][int(index)]
 try:a.audit(r,m)
 except (AssertionError,KeyError,ValueError):count+=1
 else:raise AssertionError(('missing witness accepted',index))
assert count==293
# A full variable reversal plus row reversal without filename or name identity.
r=copy.deepcopy(raw);q=copy.deepcopy(m);n=len(r['vars']);perm=lambda j:n-1-j
r['vars'].reverse();r['rows'].reverse()
def fix_expr(e):
 if e['type']=='var':e['index']=perm(e['index'])
 for c in e['children']:fix_expr(c)
for row in r['rows']:
 if 'linear' in row:row['linear']=[[perm(j),c] for j,c in row['linear']]
 else:fix_expr(row['expr'])
for group in ['k','phi','lambda']:q[group]={i:perm(j) for i,j in q[group].items()}
q['objective']=perm(q['objective']);q['type_role']={ty:'fresh' if j=='fresh' else perm(j) for ty,j in q['type_role'].items()};q['type_selectors']={ty:{str(perm(int(y))):v for y,v in ys.items()} for ty,ys in q['type_selectors'].items()}
for i,v in enumerate(r['vars']):v['name']='independent_'+str(i)
out=a.audit(r,q);assert out['exact_D']==base['exact_D'] and out['smallest_outward']==base['smallest_outward']
# Wrong finite equality side is still syntax/finite-valid, but must refuse source proof.
r=copy.deepcopy(raw);j=next(int(i) for i,v in base['witness_rows'].items() if v=='eigen');r['rows'][j]['lb']=r['rows'][j]['ub']='0x1p+0'
try:a.audit(r,m)
except AssertionError:pass
else:raise AssertionError('wrong finite side accepted')
print(json.dumps({'status':'PASS','independent_required_row_deletions_refused':count,'variable_and_row_reversal_renaming_accepts':True,'finite_wrong_eigen_side_refused':True,'scope':'saved-source audit only; no production/native mutation qualification'},indent=2))
