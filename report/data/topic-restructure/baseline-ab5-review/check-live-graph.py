from pathlib import Path
from collections import Counter
import importlib.util,subprocess,json,hashlib,io,re
W=Path('/home/sgusev/worktrees/minlp-campaign-report');R=W/'report';spec=importlib.util.spec_from_file_location('topiccheck',R/'tools/check_topic_report.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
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
old={k:oldgraph(k+'.tex') for k in new};assert old['main']['labels'].keys()<=new['main']['labels'].keys();assert old['heuristics']['labels']==new['heuristics']['labels']
topics=json.loads((R/'data/campaign-execution/topic-map.json').read_text())['topics'];counts={}
for doc,g in new.items():
 ts=[x for x in topics if x['document']==doc];fs=[f for t in ts for f in t['features']];assert len(ts)=={'main':23,'heuristics':1}[doc] and len(fs)=={'main':42,'heuristics':1}[doc]
 for t in ts:assert g['counts'][(W/t['chapter']).resolve()]==1
 for f in fs:assert g['counts'][(W/f['implementation']).resolve()]==1
 counts[doc]={'topics':len(ts),'implementations':len(fs),'reachable_tex':len(g['visited']),'unique_labels':len(g['labels']),'reference_targets':len(g['references']),'old_labels_preserved':len(old[doc]['labels'])}
assert not any(p.name=='discopt-functional-repair.tex' for p in new['main']['visited'])
src=json.loads((R/'data/campaign-execution/current-source-chapters.json').read_text());methods=sorted({x[k] for x in src['features'] if x.get('document')=='main' for k in ['implementation','theory']});assert len(methods)==65
for p in methods:assert (W/p).read_bytes()==subprocess.check_output(['git','show','HEAD:'+p],cwd=W),p
out={'result':'PASS','scope':'Current include/label/document placement and published-parent method conservation after new baseline chapter integration. No kernel/source/proof/raw or frozen91 scope re-audit.','parent_commit':subprocess.check_output(['git','rev-parse','HEAD'],cwd=W).decode().strip(),'documents':counts,'all65_feature_method_files_byte_identical_to_parent':True,'all_old_main_labels_preserved':True,'archive_graph_labels_unchanged':True,'historical_scope_tool_limitation':'The full91e132 source-body validator still rejects two later explicitly reviewed performance-prose deltas and assumes four baseline events. Those historical assumptions are not used to authorize any new method/data change here; current a79 conservation and actual moved-event review are separate.','main_files_sha256':{str(p.relative_to(W)):hashlib.sha256(p.read_bytes()).hexdigest() for p in new['main']['visited']}}
p=R/'data/topic-restructure/baseline-ab5-review/owner-live-graph-review.json';p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(counts));print('GRAPHRECEIPT',hashlib.sha256(p.read_bytes()).hexdigest())
