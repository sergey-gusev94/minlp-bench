"""Byte authentication and bounded static syntax maps. No captured code execution."""
from pathlib import Path
import ast,re,json,hashlib
P=Path(__file__).resolve().parents[1]
orig=json.loads((P/'inputs/origins.json').read_text())
for r in orig:
 d=(P/r['copy']).read_bytes();assert len(d)==r['bytes'] and hashlib.sha256(d).hexdigest()==r['sha256']
 if 'git_blob' in r:assert hashlib.sha1(b'blob '+str(len(d)).encode()+b'\0'+d).hexdigest()==r['git_blob']
patterns=['laminar','derivative','solve_lp_cols_warm','SCIPsolveProbingLP','SCIPchgVarObjProbing','SCIPgetCutoffbound','SCIPisNLPConstructed','SCIPallColsInLP','_ns_safe_lp_lower_bound','run_obbt','obbt_probe_sweep','SCIPtightenVar','SCIPaggregateVars']
screens=[]
for r in orig:
 if '/source/' not in r['copy'] or r['copy'].endswith(('/tree.txt','/commit.txt','.md')):continue
 lines=(P/r['copy']).read_text().splitlines()
 for pattern in patterns:
  hits=[dict(line=i,text=s) for i,s in enumerate(lines,1) if pattern.lower() in s.lower()]
  screens.append(dict(file=r['copy'],pattern=pattern,total_hits=len(hits),shown=hits[:12],display_cap=12,negative=not hits))
(P/'checks/source-screens.json').write_text(json.dumps(screens,indent=2)+'\n')
f=P/'inputs/source/discopt/python/discopt/benchmarks/problems/gas_network_minlp.py';s=f.read_text();tree=ast.parse(s)
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='build_gas_network_minlp')
modelcalls=[]
for n in ast.walk(fn):
 if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='m':
  modelcalls.append(dict(kind=n.func.attr,line=n.lineno,expression=ast.get_source_segment(s,n)))
modelcalls.sort(key=lambda x:x['line'])
assert len([x for x in modelcalls if x['kind']=='subject_to'])==20
vars=[]
for n in fn.body:
 if isinstance(n,ast.Assign) and isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Attribute) and n.value.func.attr in ['continuous','binary']:
  call=n.value;shape=next((ast.literal_eval(k.value)[0] for k in call.keywords if k.arg=='shape'),None)
  ids=[n.targets[0].id] if shape is None else [n.targets[0].id+'['+str(i)+']' for i in range(shape)]
  vars.extend(dict(id=k,kind=call.func.attr,source_line=n.lineno,source_expression=ast.get_source_segment(s,n)) for k in ids)
assert len(vars)==19
m=dict(model='Discopt repository gas_network_minlp builder (documented synthetic benchmark, not official MINLPLib admission)',source=str(f.relative_to(P)),columns=vars,all_model_calls=modelcalls,classification='UNSUPPORTED complete original model',reasons=['binary y[0],y[1]','six nonlinear Weymouth equalities','two bilinear compressor-pressure equalities','nonlinear fractional-power objective','additional coupling constraints'],evaluation='No import, parameter evaluation, LP construction, normalization or current-source lifting executed; syntax-only complete builder map')
(P/'checks/discopt-original-model-map.json').write_text(json.dumps(m,indent=2)+'\n')
f=P/'inputs/source/scip/examples/CallableLibrary/src/gastrans.c';s=f.read_text();lines=s.splitlines()
nodeblock=s.split('static const NodeData nodedata[] =')[1].split('};')[0]
arcblock=s.split('static const ArcData arcdata[] =')[1].split('};')[0]
nodes=[x.strip() for x in re.findall(r'\{([^{}]+)\}',nodeblock)];arcs=[x.strip() for x in re.findall(r'\{([^{}]+)\}',arcblock)]
assert len(nodes)==20 and len(arcs)==24
columns=[]
for family,n,bounds,obj in [('flow',24,'[active?0:-SCIPinfinity,SCIPinfinity]','0'),('pressurediff',24,'[-SCIPinfinity,SCIPinfinity]','0'),('supply',20,'nodedata[i].supplylower/upper with infinity sentinel conversion','nodedata[i].cost'),('pressure',20,'squared nodedata[i].pressurelower/upper','0')]:
 for i in range(n):columns.append(dict(id=f'{family}[{i}]',type='continuous',bounds=bounds,objective=obj))
rows=[]
for i in range(20):rows.append(dict(id=f'flowbalance[{i}]',formula=f'sum(flow[j]:arc[j].node1={i})-sum(flow[j]:arc[j].node2={i})-supply[{i}]=0'))
for i in range(24):
 a=[v.strip() for v in arcs[i].split(',')];u,v=int(a[0]),int(a[1]);active=a[4]=='TRUE'
 rows.append(dict(id=f'pressurediffcons[{i}]',formula=f'pressurediff[{i}]-pressure[{u}]+pressure[{v}]=0'))
 rows.append(dict(id=f'pressureloss[{i}]',formula=f'flow[{i}]*abs(flow[{i}])'+('+' if active else '-')+f'coef[{i}]*pressurediff[{i}]'+('<=0' if active else '=0'),coef='96.074830e-15*diameter^5*(2*log10(3.7*diameter/rugosity))^2/compressibility/gastemp/length/density'))
assert len(columns)==88 and len(rows)==68
calls=[dict(line=i,text=l.strip()) for i,l in enumerate(lines,1) if any(p in l for p in ['SCIPcreateVarBasic','SCIPcreateConsBasicLinear','SCIPcreateConsBasicNonlinear','SCIPaddCoefLinear','SCIPcreateExprSignpower','SCIPcreateExprSum','SCIPcreateProbBasic'])]
m=dict(model='SCIP official CallableLibrary gastrans example',source=str(f.relative_to(P)),nodes=nodes,arcs=arcs,columns=columns,all_rows=rows,objective='sum_i nodedata[i].cost*supply[i], minimization as documented by full source; runtime default not invoked',construction_calls=calls,classification='UNSUPPORTED complete original model',reasons=['24 nonlinear signpower pressure-loss rows','unbounded flow/pressure-difference domains','extra pressure-difference coupling rows; not a complete additive bounded row tree'],evaluation='Static symbolic map only. C arithmetic, logarithms, SCIP defaults/transformations, dynamic cuts and native LP not evaluated or instantiated; duplicate names retain index identity.')
(P/'checks/scip-original-model-map.json').write_text(json.dumps(m,indent=2)+'\n')
print(json.dumps(dict(authenticated_inputs=len(orig),bounded_screens=len(screens),discopt_columns=19,discopt_rows=20,scip_columns=88,scip_rows=68,complete_native_lp_map=False,all_pass=True),indent=2))
