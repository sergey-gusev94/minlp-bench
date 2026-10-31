import sys
sys.dont_write_bytecode=True
from pathlib import Path
from collections import Counter
import importlib.util,subprocess,json,hashlib,io,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';spec=importlib.util.spec_from_file_location('topiccheck',R/'tools/check_topic_report.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip()=='99122728e90de00e10bf9f069c4820e19a1668c0'
new={x:m.include_graph(R,x+'.tex') for x in ['main','heuristics']};items=[]
for line in subprocess.check_output(['git','ls-tree','-r','HEAD','report'],cwd=W).decode().splitlines():
 info,p=line.split('\t',1)
 if p.endswith('.tex'):items.append((p,info.split()[2]))
b=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],input=''.join(h+'\n' for p,h in items).encode(),cwd=W));oldtexts={}
for p,h in items:
 header=b.readline().decode().split();assert header[0]==h;data=b.read(int(header[2]));assert b.read(1)==b'\n';oldtexts[p.removeprefix('report/')]=m.uncomment(data.decode())
def oldgraph(entry):
 seen=[];labels=Counter();refs=set()
 def walk(name,stack=()):
  assert name in oldtexts and name not in stack;seen.append(name);t=oldtexts[name];labels.update(re.findall(r'\\label\s*\{([^}]+)\}',t));refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',t));refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',t))
  for s in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',t):walk(s if Path(s).suffix else s+'.tex',(*stack,name))
 walk(entry);assert all(n==1 for n in labels.values()) and refs<=labels.keys();return {'paths':seen,'labels':labels,'refs':refs}
old={k:oldgraph(k+'.tex') for k in new};assert len(old['main']['paths'])==460 and len(old['main']['labels'])==456;assert old['main']['labels'].keys()<=new['main']['labels'].keys();assert old['heuristics']['labels']==new['heuristics']['labels']
topics=json.loads((R/'data/campaign-execution/topic-map.json').read_text())['topics'];counts={}
for doc,g in new.items():
 ts=[x for x in topics if x['document']==doc];fs=[f for t in ts for f in t['features']];assert len(ts)=={'main':23,'heuristics':1}[doc] and len(fs)=={'main':42,'heuristics':1}[doc]
 for t in ts:assert g['counts'][(W/t['chapter']).resolve()]==1
 for f in fs:assert g['counts'][(W/f['implementation']).resolve()]==1
 counts[doc]={'topics':len(ts),'implementations':len(fs),'reachable_tex':len(g['visited']),'unique_labels':len(g['labels']),'reference_targets':len(g['references']),'old_labels_preserved':len(old[doc]['labels'])}
assert not any(p.name=='discopt-functional-repair.tex' for p in new['main']['visited'])
src=json.loads((R/'data/campaign-execution/current-source-chapters.json').read_text());methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
delta_path=R/'data/topic-restructure/current-ab5-aggregate-cardinality-review/implementation-deltas.json'
deltas=json.loads(delta_path.read_text())['files'];assert len(deltas)==2
by_path={d['path']:d for d in deltas};assert len(by_path)==2 and set(by_path)<=set(methods)
for p in methods:
 if p not in by_path:
  assert (W/p).read_bytes()==subprocess.check_output(['git','show','HEAD:'+p],cwd=W),p
 else:
  d=by_path[p];v=(W/p).read_text();assert hashlib.sha256(v.encode()).hexdigest()==d['after_sha256']
  for item in reversed(d['replacements']):
   assert v.count(item['after'])==1;v=v.replace(item['after'],item['before'])
  assert hashlib.sha256(v.encode()).hexdigest()==d['before_sha256']
  assert v.encode()==subprocess.check_output(['git','show','HEAD:'+p],cwd=W),p
repairs=sorted((R/'baselines/repairs').glob('*.tex'));assert len(repairs)==7
for p in repairs:
 assert p.read_bytes()==subprocess.check_output(['git','show','HEAD:'+str(p.relative_to(W))],cwd=W),p
unchanged_tools=['PROTOCOL.md','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']
for p in unchanged_tools:
 assert (W/p).read_bytes()==subprocess.check_output(['git','show','HEAD:'+p],cwd=W),p

addition_root=R/'data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/decision-evidence/reviewed-method-addition'
addition=addition_root/'method-addition.tex';assert hashlib.sha256(addition.read_bytes()).hexdigest()=='73b0210dbfd5a50b9c892b54ed6a9ba6a7c2b8b53983cf3dfde078d05f177766'
insertion=[x for x in by_path['report/features/scip-integer-aggregate-row.tex']['replacements'] if x.get('role')];assert len(insertion)==1
assert insertion[0]['after']==addition.read_text()+insertion[0]['before']
review_bindings={}
for name,digest,status in [('reviews/report-sol-v2.json','9c347431230cb679eeb61bc494c433b997122617f5653c4193a891927b88f8c9','ACCEPT'),('reviews/report-independent.json','2be48582dd9263cbe9b6d48bea2e7653996c5db81b2866f7233ecef22d62471c','PASS')]:
 path=addition_root/name;assert hashlib.sha256(path.read_bytes()).hexdigest()==digest;assert json.loads(path.read_text())['status']==status;review_bindings[name]=digest
new_rel=[str(p.relative_to(R)) for p in new['main']['visited']]
old_counter=Counter(old['main']['paths']);new_counter=Counter(new_rel);assert not old_counter-new_counter
new_paths=list((new_counter-old_counter).elements())
assert (R/'data/campaign-execution/topic-map.json').read_bytes()==subprocess.check_output(['git','show','HEAD:report/data/campaign-execution/topic-map.json'],cwd=W)

assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
for p in new['heuristics']['visited']:
 assert p.read_bytes()==subprocess.check_output(['git','show','HEAD:'+str(p.relative_to(W))],cwd=W),p
out={'result':'PASS','scope':'Aggregate/cardinality publication/navigation and exact transcription binding only. 63 literal methods plus two exact full reversals preserve all predecessor method bytes; aggregate addition matches the separately twice-reviewed fragment. No mathematical reproof. No proof/source/kernel/raw/numerical/test replay, build, staging, or operations polling.','parent_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip(),'documents':counts,'all65_existing_method_contracts_preserved':True,'byte_identical_method_files':63,'reversible_implementation_delta_files':2,'metadata_only_files':1,'metadata_plus_independently_approved_method_addition_files':1,'reviewed_addition_sha256':hashlib.sha256(addition.read_bytes()).hexdigest(),'reviewed_addition_approval_sha256':review_bindings,'all460_old_input_expansions_retained':True,'new_preferred_and_status_input_paths':new_paths,'implementation_metadata_deltas_sha256':hashlib.sha256(delta_path.read_bytes()).hexdigest(),'seven_baseline_repair_fragments_byte_identical':True,'unchanged_tools_sha256':{p:hashlib.sha256((W/p).read_bytes()).hexdigest() for p in unchanged_tools},'pre_layout_snapshot':True,'all_old_main_labels_preserved':True,'archive_graph_labels_unchanged':True,'archive_graph_paths_and_bytes_unchanged':True,'main_pdf_sha256':hashlib.sha256((R/'main.pdf').read_bytes()).hexdigest(),'topic_map_sha256':hashlib.sha256((R/'data/campaign-execution/topic-map.json').read_bytes()).hexdigest(),'historical_scope_tool_limitation':'The full91e132 source-body validator still rejects two later explicitly reviewed performance-prose deltas and assumes four baseline events. Those historical assumptions are not used to authorize any new method/data change here; current a79 conservation and actual moved-event review are separate.','main_files_sha256':{str(p.relative_to(W)):hashlib.sha256(p.read_bytes()).hexdigest() for p in new['main']['visited']}}
p=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-current-ab5-aggregate-cardinality/owner-graph/review.json');p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(counts));print('GRAPHRECEIPT',hashlib.sha256(p.read_bytes()).hexdigest())
