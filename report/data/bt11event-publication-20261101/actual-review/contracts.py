from reader import *
import re,collections,csv,io
from pypdf import PdfReader
app=j(P/'application-map-final.json');mapped={x['target'] for x in app['create_only_payloads']}
paths=[];labels=collections.defaultdict(list)
def walk(p,stack):
 assert p not in stack and not p.is_symlink()
 s=re.sub(r'(?<!\\)%[^\n]*','',read(p).decode());paths.append(str(p.relative_to(R)))
 for lab in re.findall(r'\\label\{([^{}]+)\}',s):labels[lab].append(str(p))
 for n in re.findall(r'\\(?:input|include)\{([^{}]+)\}',s):
  q=R/'report'/n
  if not q.suffix:q=q.with_suffix('.tex')
  assert q.is_relative_to(R/'report') and '..' not in q.parts
  walk(q,[*stack,p])
walk(R/'report/main.tex',[])
chapter=read(R/'report/chapters/bt11-objective-event-contract-20261101.tex').decode();inputs=[]
for n in re.findall(r'\\(?:input|VerbatimInput)(?:\[[^\]]*\])?\{([^{}]+)\}',chapter):
 q=R/'report'/n
 if not q.suffix:q=q.with_suffix('.tex')
 inputs.append({'path':str(q),'in_map':str(q) in mapped,'bound':bound(q,{})})
duplicates={k:v for k,v in labels.items() if len(v)>1}
before=j(Q/'bt11event-report-edit-01/graph-before.json')
main=read(R/'report/main.tex').decode()
packages=[]
for group in re.findall(r'\\usepackage(?:\[[^\]]*\])?\{([^{}]+)\}',main):packages.extend(group.split(','))
source_objects=[];sources={}
for x in j(P/'custody.json')['immutable_sources']:
 data=read(x['recovery']);sources[x['source_path']]=data
 source_objects.append({'pin':x,'bytes':len(data),'sha256_match':hashlib.sha256(data).hexdigest()==x['sha256'],'Git_blob_match':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==x['blob']})
ranges=[]
for x in j(P/'range-custody-verification.json'):
 d=x['declared'];raw=b''.join(sources[d['source']].splitlines(keepends=True)[d['start']-1:d['end']])
 ranges.append({'declared':d,'raw_sha256':hashlib.sha256(raw).hexdigest(),'raw_matches':len(raw)==d['bytes'] and hashlib.sha256(raw).hexdigest()==d['sha256'],'numbered_recovery':bound(x['numbered_recovery']['path'],x['numbered_recovery'])})
loaderbefore=read(Q/'commands/bt11event-loader-before/stdout');loaderafter=read(Q/'commands/bt11event-loader-after/stdout');loaded=json.loads(loaderafter)
counts=[len(loaded['matrix']),len(loaded['ledger']),len(loaded['current_sources']),loaded['baseline_events']]
decisions=loaded['current_decisions']
dump('current-canonical-data.json',{'true_loader_returns_exactly_equal':loaderbefore==loaderafter,'complete_original_return_bytes':len(loaderafter),'counts':counts,'source':bound(R/'report/tools/source_history.py',{'sha256':'e1e8c51332e648e3529c31ecdadeee9bf095fcc22e52e73904895ce4e76020c5'}),'caller':bound(R/'report/tools/test_legacy_admission.py',{'sha256':'0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'}),'current_decisions':decisions,'fresh_loader_run':False})
cmds={}
for d in sorted((Q/'commands').iterdir()):
 if d.is_dir() and (d.name.startswith('final-main-08-') or d.name.startswith('bt11event-') or d.name=='event-report-intake-01'):
  cmds[d.name]=[]
  for f in sorted(d.iterdir()):
   if f.is_file():cmds[d.name].append(bound(f,{}))
  if (d/'result.json').exists():cmds[d.name].append({'result':j(d/'result.json')})
reuse=[]
for name in ['review-bt11-01','review-dc07-01','review-bt11audit-01']:
 d=Q/name;m=j(d/'MANIFEST.json');seal=j(d/'SEAL.json');files=m.get('files',m.get('payloads',[]))
 if isinstance(files,dict):files=[{'path':k,**v} for k,v in files.items()]
 rows=[bound(d/x['path'],x) for x in files]
 reuse.append({'root':str(d),'manifest':bound(d/'MANIFEST.json',{}),'seal':bound(d/'SEAL.json',{}),'manifest_data':{k:v for k,v in m.items() if k not in ['files','payloads']},'seal_data':seal,'verified_payloads':rows,'receipt':j(d/'receipt.json'),'full_review':bound(d/'review.md',{}),'scope':'Reuse only the completed original body/source/page/limits coverage; this review supplies fresh event integration and current affected navigation/geometry.'})
dump('exact-prior-review-reuse-map.json',reuse)
for n in ['HANDOFF.md','ready.json','editorial-status.md','final-build-custody.json','inspection-final.json','faithful-body-map-final.json','payload-map-final.json','payload-location-map.json','recovery-map.json','custody.json','ROOT-custody-supplement.json','dependency-graph.json','document-dependencies.json','document-dependencies-final.json','old-science-guards.json','status-semantic-guards.json','failures-and-limits.json','cost-retention-recovery.json']:
 read(P/n)
dump('contract-checks.json',{'active_paths':paths,'new14_labels':{l:labels[l] for l in app['guards']['new_labels']},'duplicates':duplicates,'duplicates_equal_prior':{k:[str(R/x) for x in v] for k,v in before['duplicates'].items()}==duplicates,'new_dependencies':inputs,'required_packages_present':{p:p in packages for p in app['guards']['packages']},'local_group_balanced':chapter.count('\\begingroup')==chapter.count('\\endgroup')==1,'new_source_objects_custody':source_objects,'29_ranges':ranges,'parent_command_evidence':cmds,'application_history':'Prepared None preimages, absent HEAD tree paths and retained source asserts prove the parent guard procedure, including is_symlink on absent targets/ancestors. This is not reconstruction of past filesystem state or a strict administrative-retention vote.'})
print('graph',len(set(paths)),'labels14 unique',all(len(labels[l])==1 for l in app['guards']['new_labels']),'duplicates',len(duplicates),'dependencies',len(inputs),'packages',all(p in packages for p in app['guards']['packages']),'objects',len(source_objects),'ranges',len(ranges),'reuse',[(r['root'],len(r['verified_payloads'])) for r in reuse],'counts',counts)
