"""Reviewer A narrow affected-helper test. Extract only fresh DC02 function ASTs.
No archived code or module body is executed; all outputs stay in reviews/A.
"""
import ast,json,hashlib
from fractions import Fraction as Q
from pathlib import Path
out=Path(__file__).resolve().parent;root=out.parents[1];p=root/'checker/check.py';src=p.read_bytes();tree=ast.parse(src)
wanted={'dot','psd','rows_for','value','kkt'};body=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in wanted]
assert {n.name for n in body}==wanted
ns={'Q':Q};exec(compile(ast.Module(body=body,type_ignores=[]),str(p),'exec'),ns);check=ns['kkt']
m={'H':[[Q(0)]],'g':[Q(-1)],'c':Q(0),'arcs':[]};bounds=[(Q(0),Q(1))];g=[Q(-1)]
valid={'x':(Q(1),),'mu':(Q(0),Q(1)),'value':Q(-1)};assert check(m,bounds,g,Q(0),valid)
invalid=[dict(valid,x=()),dict(valid,x=(Q(1),Q(0))),dict(valid,mu=()),dict(valid,value=Q(0)),dict(valid,mu=(Q(0),Q(-1))),dict(valid,x=(Q(2),))]
for cert in invalid:assert not check(m,bounds,g,Q(0),cert)
assert not check(m,bounds,[],Q(0),valid)
assert not check(dict(m,H=[]),bounds,g,Q(0),valid)
assert not check(dict(m,H=[[]]),bounds,g,Q(0),valid)
assert not check(m,bounds,g,Q(0),{'x':(),'mu':(Q(0),Q(0)),'value':Q(0)})
res={'status':'PASS','helper_source_sha256':hashlib.sha256(src).hexdigest(),'valid_witnesses':1,'refused_malformed_or_false_witnesses':10,'scope':'Actual new helper ASTs only; no archived or native code executed.'}
(out/'kkt-repair-results.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
