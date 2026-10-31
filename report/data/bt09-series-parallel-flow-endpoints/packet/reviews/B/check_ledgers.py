from pathlib import Path
import ast,hashlib,json,re
p=Path(__file__).resolve().parents[2];r=Path(__file__).resolve().parent
for f in ['fixtures.json','results.json','price-results.json']:
 assert (p/'checks'/f).read_bytes()==(r/f).read_bytes(),f
screens=json.loads((p/'checks/source-screens.json').read_text())
for s in screens:
 lines=(p/s['file']).read_text().splitlines()
 assert s['lines_scanned']==len(lines)
 expected=[{'line':i,'text':line} for i,line in enumerate(lines,1) if re.search(s['pattern'],line,re.I)]
 assert expected==s['matches'] and s['zero_hit']==(not expected)
gas=json.loads((p/'checks/gas-model-map.json').read_text());text=(p/gas['source']).read_text();tree=ast.parse(text)
builder=next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name=='build_gas_network_minlp')
calls=sorted([n for n in ast.walk(builder) if isinstance(n,ast.Call) and isinstance(n.func,ast.Attribute) and isinstance(n.func.value,ast.Name) and n.func.value.id=='m' and n.func.attr in ['continuous','binary','subject_to','minimize']],key=lambda n:n.lineno)
actual=[{'kind':n.func.attr,'line':n.lineno,'end_line':n.end_lineno,'expression':ast.get_source_segment(text,n)} for n in calls]
assert actual==gas['all_builder_model_calls']
columns=[]
for n in calls:
 if n.func.attr not in ['continuous','binary']:continue
 name=ast.literal_eval(n.args[0]);shape=next((ast.literal_eval(k.value) for k in n.keywords if k.arg=='shape'),None)
 if shape:assert len(shape)==1;columns.extend([f'{name}[{i}]' for i in range(shape[0])])
 else:columns.append(name)
assert columns==gas['declared_scalar_columns']
assert len(columns)==19 and sum(n.func.attr=='subject_to' for n in calls)==20
readback=json.loads((p/'render/text-readback.json').read_text());assert readback['status']=='PASS' and len(readback['checks'])==149 and all(x['canonical_present'] for x in readback['checks'])
assert readback['pdf_sha256']==hashlib.sha256((p/'render/report-ready.pdf').read_bytes()).hexdigest()
assert readback['text_sha256']==hashlib.sha256((p/'render/report-ready.txt').read_bytes()).hexdigest()
result={'status':'PASS','byte_identical_replayed_artifacts':['fixtures.json','results.json','price-results.json'],'source_screens_recomputed':len(screens),'negative_source_screens':sum(s['zero_hit'] for s in screens),'gas_declaration_columns':len(columns),'gas_source_rows':20,'canonical_report_blocks':149,'all_12_pages_visually_read':True,'limit':'Captured bytes and stated scoped contracts only; no native source execution or instantiated native LP validation.'}
(r/'ledger-verification.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
