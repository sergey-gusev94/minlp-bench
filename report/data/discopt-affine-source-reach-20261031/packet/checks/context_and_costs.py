from pathlib import Path
from fractions import Fraction as F
import json,hashlib,math
P=Path(__file__).resolve().parents[1];T=Path('/home/sgusev/work/minlp-theory-speed-20261030')
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
proof=T/'discopt-telemetry-report-publication-20261031/remote-proof.json'; tree=json.loads(proof.read_text())['selected_data_subtree']['tree'];expected=next(x['sha'] for x in tree if x['path']=='code-packet/inputs/paired-normalized.jsonl')
p=T/'discopt-affine-correction-results-41205577690/paired-normalized.jsonl';b=p.read_bytes();assert blob(b)==expected
rawp=T/'discopt-affine-correction-run-identity-20261031/artifact/results.jsonl';raw=rawp.read_bytes();assert sha(raw)=='bd5b16a346418e4d39cd92912cd4b077d8bc72a3f81a3557e784e2fb75985c57'
lines=raw.splitlines(keepends=True);names={x['name'] for x in json.loads((P/'source-selection.json').read_text())['sources']};context=[];costs=[]
for i,line in enumerate(b.splitlines(keepends=True),1):
 r=json.loads(line)
 if r['instance'] not in names:continue
 base=lines[r['base_line']-1];assert sha(base)==r['base_line_sha256'];br=json.loads(base);assert br['arm']=='base' and br['name']==r['instance']
 context.append({'name':r['instance'],'normalized_line':i,'normalized_line_sha256':sha(line),'base':{k:v for k,v in r.items() if k.startswith('base_')},'raw_base_record':br,'raw_base_line_text':base.decode(),'raw_base_line_sha256':sha(base)})
assert len(context)==12
(P/'base-context.json').write_text(json.dumps({'role':'Accepted old BASE development-priority context only. No fresh speed estimate, cause inference or new cohort. Original base source8740242;comparison41205577690; raw filename is old run, not diagnostic41214048098.','normalized_source':str(p),'sha256':sha(b),'published_git_blob':expected,'published_tree_entry':'code-packet/inputs/paired-normalized.jsonl','authorized_remote_proof':str(proof),'raw_source':str(rawp),'raw_sha256':sha(raw),'sources':context},indent=2)+'\n')
for s in json.loads((P/'source-selection.json').read_text())['sources']:
 d=json.loads((P/'decoded'/(s['name']+'.json')).read_text()); nnz=sum(sum(v['columns']!=[] and v['q']!='0' for v in row['polynomial']) for row in d['rows']);coefs=[F(v['q']) for row in d['rows'] for v in row['polynomial'] if v['columns']];rhs=[F(v['structural_rhs']) for v in d['logical_layouts']['inequalities_only']];polys=[v for row in d['rows'] for v in row['polynomial']]+(d['objective']['polynomial'] or [])
 vals=[F(v['q']) for v in polys];leaves=[]
 def walk(t):
  if t['op']=='number':leaves.append(F(t['q']))
  for ch in t.get('children',[]):walk(ch)
 walk(d['objective']['tree'])
 for row in d['rows']:walk(row['tree'])
 integers=[]
 for j in d['integer_indices']:
  v=d['variables'][j];integers.append(None if v['lower'] is None or v['upper'] is None else max(0,math.floor(F(v['upper']))-math.ceil(F(v['lower']))+1))
 costs.append({'name':s['name'],'source_bytes':s['bytes'],'n':d['n'],'source_rows':d['m'],'token_expression_nodes':d['token_expression_nodes'],'materialized_tree_nodes_without_CSE':d['materialized_tree_nodes'],'affine_row_nonzeros':nnz,'original_columns_identity':True,'strict_row_coefficients_and_reduced_rhs_export':all(F.from_float(float(q))==q for q in coefs+rhs),'tiny_nonzero_row_coefficients':[str(q) for q in coefs if 0<abs(q)<=F.from_float(1e-12)],'minimum_nonzero_row_coefficient':str(min(map(abs,coefs))) if coefs else None,'finite_structural_bound_guard':all(v['finite_bound_guard'] for v in d['variables']),'open_structural_sides':sum(v[k] is None for v in d['variables'] for k in ['lower','upper']),'max_leaf_numerator_bits':max((abs(q.numerator).bit_length() for q in leaves),default=0),'max_leaf_denominator_bits':max((q.denominator.bit_length() for q in leaves),default=0),'all_leaf_native_range':all(abs(q.numerator)<2**126 and q.denominator<2**126 for q in leaves),'max_final_polynomial_numerator_bits':max((abs(q.numerator).bit_length() for q in vals),default=0),'max_final_polynomial_denominator_bits':max((q.denominator.bit_length() for q in vals),default=0),'strict_expanded_objective_coefficients_export':None if d['objective']['polynomial'] is None else all(v['strict_binary64_export'] for v in d['objective']['polynomial']),'raw_original_objective_affine_offset_export':'unavailable: original objective is not affine','integer_widths_from_original_box':integers,'cartesian_integer_assignments_before_rows':math.prod(integers) if all(x is not None for x in integers) else None,'native_cumulative_work_payload_deadline_outcome':'UNKNOWN; not executed; final-coefficient range and dimensions do not attest intermediates, captures, recaptures or native budgets'})
(P/'source-costs.json').write_text(json.dumps(costs,indent=2)+'\n')
print('names base context',[(r['name'],r['base']['base_class'],r['base']['base_time'],r['base']['base_nodes']) for r in context]);print('costs',[(r['name'],r['affine_row_nonzeros'],r['open_structural_sides'],r['cartesian_integer_assignments_before_rows']) for r in costs])
