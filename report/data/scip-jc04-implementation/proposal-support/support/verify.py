"""Read-only proposal/actual-application verifier. Never builds or runs a solver."""
from pathlib import Path
import argparse,collections,gzip,hashlib,json,re,subprocess
O=Path(__file__).resolve().parents[1]
DEFAULT=Path('/home/sgusev/worktrees/minlp-campaign-report')
D='report/data/scip-jc04-implementation'
PUB='9b332a9fed93a04c11213296581c923cbefb78e5'
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04')
def sha(b):return hashlib.sha256(b).hexdigest()
def j(p):return json.loads(p.read_bytes())
def git(repo,*args):return subprocess.check_output(['git','-C',str(repo),*args])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--actual-root',type=Path);args=ap.parse_args();actual=args.actual_root
 A=actual if actual else O/'apply';T=A/D;manifest=j(T/'copy-omission-manifest.json');rows=manifest['files'];raws={};decoded={};trees={};gitrows=collections.defaultdict(list)
 for e in rows:
  if e['action']=='external-frozen-input-identity':continue
  if 'destination' in e:
   path=A/e['destination'];raw=path.read_bytes();assert sha(raw)==e['payload_sha256'],str(path);b=gzip.decompress(raw) if e['encoding']=='gzip' else raw;assert sha(b)==e['source_sha256'];assert len(b)==e['source_bytes'];raws[e['source_sha256']]=b
  else:gitrows[e['repository']].append(e)
 for repo,group in gitrows.items():
  for commit in {e['commit'] for e in group}:
   tree={}
   for line in git(repo,'ls-tree','-rz',commit).split(b'\0'):
    if line:
     meta,path=line.split(b'\t',1);tree[path.decode()]=meta.split()[2].decode()
   trees[(repo,commit)]=tree
  for e in group:assert trees[(repo,e['commit'])].get(e['path'])==e['blob'],e['source']
  proc=subprocess.Popen(['git','-C',repo,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
  byblob={}
  for e in group:byblob.setdefault(e['blob'],[]).append(e)
  for blob,entries in byblob.items():
   proc.stdin.write((blob+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().split();assert len(header)==3 and header[1]==b'blob';n=int(header[2]);raw=proc.stdout.read(n);assert proc.stdout.read(1)==b'\n';assert len(raw)==n
   for e in entries:
    if e.get('payload_sha256'):assert sha(raw)==e['payload_sha256']
    b=gzip.decompress(raw) if e['encoding']=='gzip' else raw;assert sha(b)==e['source_sha256'];assert len(b)==e['source_bytes'];raws[e['source_sha256']]=b
  proc.stdin.close();assert proc.wait()==0
 index={(e['source'],e['source_sha256']):e for e in rows}
 def packet(f):
  ids=j(T/'original-input-identities.json')['packet_files'];return raws[ids[f]]
 ids=j(T/'original-input-identities.json');assert len(ids['packet_files'])==215
 assert len(ids['upstream_files'])==316
 for source,h in ids['upstream_files'].items():assert (source,h) in index
 baseline=json.loads(packet('baseline-source-manifest.json'));assert len(baseline)==2928
 for e in baseline:assert ('/home/sgusev/work/minlp-campaign/baseline-transition-20261028/feature-requalification-ab5/common/core-ab5d7f0d/source/'+e['path'],e['sha256']) in index
 assert sum('authenticated-AB5-release-input' in e['roles'] for e in rows)==439
 for f,h in ids['packet_files'].items():assert (str(P/f),h) in index;assert sha(packet(f))==h
 final=json.loads(packet('final-manifest.json'));content=json.loads(packet('content-manifest.json'));ready=json.loads(packet('ready.json'))
 assert len(final['files'])==212 and len(content['files'])==174
 for f,h in final['files'].items():assert sha(packet(f))==h
 for f,h in content['files'].items():assert sha(packet(f))==h
 assert ready['head']=='8cb2898625bb82136e9276f7037ace461912f7fb' and ready['base']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
 assert ready['options']['registered_default'] is False and ready['options']['exact_candidate_option']=='separating/sharedscalar/enabled=TRUE'
 assert ready['native']['accepted_rows']==ready['native']['applied_rows']==1
 assert ready['native']['original_triples']==78 and ready['native']['renamed_original_square_carriers']==54
 assert len(ready['reviews'])==2
 for e in ready['reviews']:
  receipt=json.loads(packet(e['receipt']));assert sha(packet(e['receipt']))==e['receipt_sha256'];assert sha(packet(e['review']))==e['review_sha256'];assert receipt['head']==ready['head'];assert receipt['content_manifest_sha256']==ready['content_manifest_sha256'];assert not receipt['outstanding_blocking_findings'];assert receipt['verdict'].startswith('PASS')
 controls=json.loads(packet('controls.json'));assert len(controls)==12
 for model in ['waterno2_06','nuclearva']:
  subset=[x for x in controls if x['model']==model];assert len(subset)==6;assert collections.Counter(x['label'] for x in subset)=={'baseline':3,'off':3}
  assert all(x['fields']==subset[0]['fields'] for x in subset)
  assert all(x['returncode']==0 and x['wall_seconds']<180 for x in subset)
  assert subset[0]['fields']['status']=='solving was interrupted [node limit reached]'
  assert subset[0]['fields']['nodes']=='1'
 corpus=json.loads(packet('full1609-identities.json'));assert len(corpus)==1609
 for e in corpus:
  key=('/home/sgusev/minlp-bench-data/minlplib/nl/'+e['name'],e['sha256']);assert key in index;assert index[key]['source_bytes']==e['bytes']
 assert sum(e['action']=='external-frozen-input-identity' for e in rows)==1599
 assert manifest['corpus_policy']['no_new_full_corpus_copy'] is True
 roots=j(T/'ROOT-checkpoint-identities.json');assert len(roots['separate_ROOT_files'])==20
 for f,h in roots['separate_ROOT_files'].items():assert (str(P/f),h) in index
 rootreceipt=raws[roots['preflight_receipt_sha256']];assert sha(rootreceipt)=='d5a151a679dcc42b2dccbfe2a8ab89763825f42638a547633afb9b225464eccf'
 bindh=roots['separate_ROOT_files']['root-independent-preflight/input-bindings.json'];bindings=json.loads(raws[bindh]);assert len(bindings)==3902
 for source,e in bindings.items():assert (source,e['sha256']) in index
 assert len(manifest['omissions'])==2 and {e['source_sha256'] for e in manifest['omissions']}=={'cb16efbb733aa529267cdf4f5da25d64830ea272ae0668be4b2beb13ec9299b5'}
 wrapper='report/chapters/shared-scalar-graphs.tex';leaf='report/chapters/evidence/scip-jc04-implementation.tex';pre=(O/'preimage'/wrapper).read_bytes();append=(O/'wrapper-append.tex').read_bytes();assert (A/wrapper).read_bytes()==pre+append
 assert (A/leaf).read_bytes()==packet('implementation.tex');assert sha((A/leaf).read_bytes())=='735e687a44106ede4587e56b3150692fb5a653973733a634bc46a8181369a593'
 if not actual:assert (DEFAULT/wrapper).read_bytes()==pre
 protected=j(O/'support/preservation-before.json');assert len(protected['files'])==476
 custody_root=actual if actual else DEFAULT
 for f,h in protected['files'].items():assert sha((custody_root/f).read_bytes())==h,f
 # Verify every proposal include/reference against the actual published graph plus this overlay.
 def source(path,overlay):
  if actual:return (actual/path).read_text()
  p=O/'apply'/path
  return p.read_text() if overlay and p.exists() else git(DEFAULT,'show',PUB+':'+path).decode()
 def graph(overlay):
  labels=collections.Counter();refs=[];visited=[];stack=[]
  def visit(path):
   assert path not in stack,stack+[path];stack.append(path);visited.append(path);s=re.sub(r'(?m)(?<!\\)%.*$','',source(path,overlay))
   labels.update(re.findall(r'\\label\{([^}]+)\}',s));refs.extend(re.findall(r'\\(?:ref|eqref|pageref|autoref)\{([^}]+)\}',s))
   for f in re.findall(r'\\(?:include|input)\{([^}]+)\}',s):
    if '#' not in f:visit('report/'+f+('' if f.endswith('.tex') else '.tex'))
   stack.pop()
  visit('report/main.tex');return labels,refs,visited
 oldlabels,oldrefs,_=graph(False) if not actual else (collections.Counter(),[],[])
 labels,refs,paths=graph(True);duplicates={k:v for k,v in labels.items() if v>1};undefined=sorted(set(refs)-set(labels));olddups={k:v for k,v in oldlabels.items() if v>1};oldundef=set(oldrefs)-set(oldlabels)
 assert not (set(duplicates)-set(olddups)),duplicates
 assert not (set(undefined)-oldundef),undefined
 log=(O/'standalone/build-pass8.log').read_text();assert not re.search(r'Overfull|undefined|multiply defined|! LaTeX Error',log)
 readback=(O/'standalone/component-readback.txt').read_text();compact=re.sub(r'\s+','',readback)
 for token in ['qualified-unmeasured','23.83053','23.97070','41048856763','cb16efbb733aa529267cdf4f5da25d64830ea272ae0668be4b2beb13ec9299b5','round47','0.49','ROOTpreflightanddispatchcheckpoint']:
  assert token in compact,token
 info=subprocess.check_output(['pdfinfo',str(O/'standalone/component.pdf')],text=True);pages=int(re.search(r'Pages:\s+(\d+)',info).group(1))
 am=O/'application-manifest.json'
 if am.exists():
  m=j(am)
  for f,e in m['apply_files'].items():assert sha((A/f).read_bytes())==e['sha256'],f
  for f,e in m['support_publication'].items():assert sha((O/f).read_bytes())==e['sha256'],f
 result={'status':'PASS','scope':'Read-only proposal integrity and component/graph verification; no independent mathematical/source review and no actual report rebuild.','mode':'actual-application' if actual else 'proposal','preserved_local_user_files':476,'original_author_files':215,'content_payload_files':174,'final_manifest_files':212,'before_manifest_dependencies':316,'ROOT_records':20,'ROOT_preflight_input_bindings':3902,'external_full_corpus_identities':1599,'preserved_official_native_cohort_nonmatch_fixtures':10,'historical_unavailable_intermediate_source_versions':1,'historical_hash_references_to_that_version':2,'evidence_entries':len(rows),'actions':dict(collections.Counter(e['action'] for e in rows)),'component_pages':pages,'new_undefined_references':len(set(undefined)-oldundef),'new_duplicate_labels':len(set(duplicates)-set(olddups)),'component_overfull_boxes':0,'graph_source_files':len(paths),'changed_scientific_inputs':'one exact-prefix wrapper append and one byte-identical author leaf','actual_ROOT_application_and_full_report_gate':'PENDING' if not actual else 'Integrity verified; full build/readback/two fresh entire-actual-report reviews remain separately required.'}
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
