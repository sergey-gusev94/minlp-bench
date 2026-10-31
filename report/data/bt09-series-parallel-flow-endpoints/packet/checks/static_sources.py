"""New static byte/AST ledger only; never imports captured solver/model code."""
from pathlib import Path
import ast,hashlib,json,re
p=Path(__file__).resolve().parents[1]
origins=json.loads((p/'inputs/origins.json').read_text())
verified=[]
for r in origins:
 data=(p/r['copy']).read_bytes();assert len(data)==r['bytes'] and hashlib.sha256(data).hexdigest()==r['sha256']
 if 'git_blob' in r:assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==r['git_blob']
 verified.append(r['copy'])
rel='inputs/source/discopt/python/discopt/benchmarks/problems/gas_network_minlp.py';data=(p/rel).read_text();tree=ast.parse(data)
fn=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='build_gas_network_minlp')
records=[]
for n in ast.walk(fn):
 if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='m':
  if n.func.attr in ['continuous','binary','minimize','subject_to']:
   records.append({'kind':n.func.attr,'line':n.lineno,'end_line':n.end_lineno,'expression':ast.get_source_segment(data,n)})
records.sort(key=lambda x:x['line'])
assert sum(r['kind']=='subject_to' for r in records)==20
assert sum(r['kind']=='minimize' for r in records)==1
assert sum(r['kind'] in ['continuous','binary'] for r in records)==7
# Complete syntactic construction map, not an instantiated evaluated LP.
(p/'checks/gas-model-map.json').write_text(json.dumps({'source':rel,'source_sha256':hashlib.sha256(data.encode()).hexdigest(),'all_builder_model_calls':records,'declared_scalar_columns':['p_node[0]','p_node[1]','p_node[2]','p_node[3]','p_node[4]','p_d1','p_d2','f_pipe[0]','f_pipe[1]','f_pipe[2]','f_pipe[3]','f_pipe[4]','f_pipe[5]','w_cs[0]','w_cs[1]','beta[0]','beta[1]','y_cs[0]','y_cs[1]'],'disposition':'UNSUPPORTED ordinary-flow source: nonlinear Weymouth/pressure/objective and binary coupling retained. No builder execution; no claim of instantiated LP or TTSP admission.'},indent=2)+'\n')
# Full named captured-file screens, preserving every match and zero hits.
patterns=['series.parallel|TTSP','obbt_probe_sweep|run_obbt|propExecObbt|applyObbt','cutoff|Cutoff','redcost|reduced.cost','SCIPallColsInLP|SCIPisNLPConstructed']
output=[]
for path in sorted((p/'inputs/source').rglob('*')):
 if path.suffix not in ['.py','.rs','.c']:continue
 lines=path.read_text().splitlines()
 for pattern in patterns:
  hits=[{'line':i,'text':line} for i,line in enumerate(lines,1) if re.search(pattern,line,re.I)]
  output.append({'file':str(path.relative_to(p)),'pattern':pattern,'lines_scanned':len(lines),'matches':hits,'zero_hit':not hits})
(p/'checks/source-screens.json').write_text(json.dumps(output,indent=2)+'\n')
# Published report path names only: complete tracked-path screen, no content claim.
lines=(p/'inputs/source/report-tree.txt').read_text().splitlines()
hits=[s for s in lines if re.search('series.parallel.flow.endpoints|BT09',s,re.I)]
(p/'checks/report-path-conflict.json').write_text(json.dumps({'commit':'f3be14920181387a7ec71b1fa7ee6c6d3438bb25','tracked_paths_scanned':len(lines),'pattern':'series.parallel.flow.endpoints|BT09','matches':hits,'limit':'path names only; not an exhaustive completed-family content search; assigned destination was absent'},indent=2)+'\n')
(p/'checks/static-results.json').write_text(json.dumps({'status':'PASS','origins_authenticated':len(verified),'gas_columns':19,'gas_builder_rows':20,'source_screens':len(output),'archive_or_native_code_executed':False},indent=2)+'\n')
print('PASS: authenticated',len(verified),'inputs; complete 19-column/20-row gas source-construction map; retained',len(output),'bounded source screens.')
