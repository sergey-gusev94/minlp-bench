from pathlib import Path
import json,hashlib,zipfile,gzip,tarfile,io,re,collections,subprocess
O=Path(__file__).parent;B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/scip-allocation-correction-41167673425';I=P/'intake';N=P/'41167673425';E=B/'four-family-correction-locator-delta-20261031';A=R/'report/data/four-family-correction-actual-integration-20261031'
def load(p):return json.loads(p.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def save(n,x):
 with (O/n).open('x') as f:json.dump(x,f,indent=2);f.write('\n')
checks=[]
def check(n,b,d=None):checks.append({'name':n,'pass':bool(b),'detail':d if not b else None})
def verify_manifest(root,path):
 x=load(root/path);items=x['files'];items=items.items() if isinstance(items,dict) else [(r['path'],r) for r in items]
 count=0
 for rel,m in items:
  p=root/rel;d=p.read_bytes();check('manifest '+str(p),sha(d)==m['sha256'] and len(d)==m['bytes']);count+=1
 return count
expected={'remote-publication.json':('four-family-correction-publication-20261031/remote-publication.json','7b7ba59a02627170f7b2bd8f50a667c6601a18855d14864bb3e185a1724d5333'),'COMMON.md':('scip-correction-official-DATA-tasks-41167673425/COMMON.md','66516d7ff1ffd4a813491057b9170791630d3abf9339cf2ac3285cce7ecfddf6')}
for k,(rel,h) in expected.items():check(k,sha((B/rel).read_bytes())==h)
check('ROOT gate exact',sha((A/'root-integration.json').read_bytes())=='6c9b2779db716d8456d3b4b60ba5106cc7c83fc6ee3799d52f257fffb6cde9d6')
check('ROOT work snapshot exact',sha((A/'work-remaining.json').read_bytes())=='2459d564a9532890fcca6f23b3d7af21c9c07557fd71d2e102709da2cbdb1f34')
check('E immutable PDF exact',sha((E/'actual-report.pdf').read_bytes())=='cb5a3ec36a9dcd3fe5d99d34268d8831e43c853cfe605b1fb37ca6e9808211a5')
check('current PDF same entry E',sha((R/'report/main.pdf').read_bytes())==sha((E/'actual-report.pdf').read_bytes()))
binding=load(E/'actual-input-binding.json');check('E binding authority',sha((E/'actual-input-binding.json').read_bytes())==load(A/'actual-reviews/scip/receipt.json')['actual_input_binding_sha256'])
for rel,m in binding['source_inputs'].items():check('PDF source '+rel,sha((R/rel).read_bytes())==m['sha256'])
review=A/'actual-reviews/scip';rs=load(review/'SEAL.json');check('presentation manifest seal',sha((review/'output-manifest.json').read_bytes())==rs['manifest_sha256']);check('presentation receipt seal',sha((review/'receipt.json').read_bytes())==rs['receipt_sha256']);pc=verify_manifest(review,'output-manifest.json');check('presentation exact reused scope',pc==rs['payload_files']==445 and load(review/'receipt.json')['full_scope'] and load(review/'receipt.json')['actual_PDF_sha256']==binding['actual_report_pdf_sha256'])
intakes=load(I/'SEAL.json');check('intake manifest seal',sha((I/'output-manifest.json').read_bytes())==intakes['manifest_sha256']);ic=verify_manifest(I,'output-manifest.json');check('full 258 portable intake files',ic+2==258 and len([p for p in I.rglob('*') if p.is_file()])==258)
for p in I.rglob('*'):
 if p.is_file():check('original intake exact '+str(p.relative_to(I)),p.read_bytes()==(B/'scip-allocation-correction-DATA-intake-41167673425'/p.relative_to(I)).read_bytes())
J=I/'inputs/J';js=load(J/'CAPTURE-SEAL.json');check('capture manifest seal',sha((J/'CAPTURE-MANIFEST.json').read_bytes())==js['manifest_sha256']);jc=verify_manifest(J,'CAPTURE-MANIFEST.json');check('raw source seal',sha((J/'CAPTURE-SEAL.json').read_bytes())==intakes['source_J_seal_sha256'])
originalJ=B/'benchmarks/scip-allocation-correction-41167673425'
for p in J.rglob('*'):
 if p.is_file():check('original J exact '+str(p.relative_to(J)),p.read_bytes()==(originalJ/p.relative_to(J)).read_bytes())
zips=[]
for zpath in (J/'raw').glob('*.zip'):
 with zipfile.ZipFile(zpath) as z:
  check('ZIP CRC '+zpath.name,z.testzip() is None)
  target=I/'zip-members'/('workflow-logs' if zpath.stem=='workflow-logs' else zpath.stem)
  files=[m for m in z.infolist() if not m.is_dir()]
  for m in files:check('ZIP member '+zpath.name+':'+m.filename,z.read(m)==(target/m.filename).read_bytes())
  zips.append({'name':zpath.name,'members':len(files),'sha256':sha(zpath.read_bytes()),'bytes':zpath.stat().st_size})
for p in N.iterdir():check('standard run exact original extraction '+p.name,p.read_bytes()==(J/'extracted/bench-41167673425'/p.name).read_bytes())
api=load(J/'completion-intake-lookup-20261031.json');job=load(J/'jobs.json')['jobs'][0];artifact=load(J/'artifacts.json')['artifacts'][0];run=load(N/'run.json');dispatch=load(I/'inputs/scip-allocation-correction-dispatch-20261031/dispatch-inputs.json')['inputs'];source=load(I/'inputs/source-authority/source-identity.json')
check('API attempt/identity/completion',api['id']==41167673425 and api['run_attempt']==1 and api['head_sha']==run['bench_commit'] and api['status']=='completed' and api['conclusion']=='success')
check('job/steps identity',job['run_id']==api['id'] and job['id']==124438664930 and job['status']=='completed' and job['conclusion']=='success' and job['head_sha']==run['bench_commit'] and all(s['status']=='completed' and s['conclusion']=='success' for s in job['steps']))
benchzip=next(z for z in zips if z['name'].startswith('130301'))
check('artifact identity/digest',artifact['id']==13030118495 and artifact['workflow_run']['id']==api['id'] and artifact['workflow_run']['head_sha']==run['bench_commit'] and artifact['digest']=='sha256:'+benchzip['sha256'] and artifact['size_in_bytes']==benchzip['bytes'])
check('source role binding',run['arms']['base']['sha']==source['base']==dispatch['base'] and run['arms']['cand']['sha']==source['head']==dispatch['candidate'])
check('requested observed settings',run['solver']==dispatch['solver']=='scip' and run['set']==dispatch['set']=='full' and run['time_limit']==float(dispatch['time_limit'])==60 and run['workers']==int(dispatch['workers'])==24 and run['memory_mb']==16000 and run['cpus'] is None and dispatch['cpus']=='' and not dispatch['fresh_base'] and run['arms']['base']['opts']==run['arms']['cand']['opts']=={} and not dispatch['base_opts'] and not dispatch['cand_opts'])
log=(I/'zip-members/workflow-logs/bench/3_Run benchmark.txt').read_text(); raw=[json.loads(l) for l in (N/'results.jsonl').read_text().splitlines()];cand={r['name']:r for r in raw if r['arm']=='cand'}
progress=re.findall(r'\[(\d+)/1609\] (\S+) (base|cand): (\S+) (\d+\.\d)s',log)
check('workflow 1609 candidate only progress',len(progress)==1609 and {int(x[0]) for x in progress}==set(range(1,1610)) and {x[1] for x in progress}==set(cand) and all(x[2]=='cand' and x[3]==str(cand[x[1]]['status']) and x[4]==f"{cand[x[1]]['wall']:.1f}" for x in progress))
check('candidate build path in log',run['arms']['cand']['build']+'/build.log' in log)
# Authenticate all frozen context bytes locally, without reading live solver source.
context=load(I/'authentication/context-inputs.json')
for rec in context:check('context copy '+rec['copy'],sha((I/rec['copy']).read_bytes())==rec['sha256'])
# Verify lossless archived candidate source and indexed members. Data only.
idx=load(P/'source-archive/index.json'); compressed=(P/'source-archive/source-final.tar.gz.part000').read_bytes();tarbytes=gzip.decompress(compressed);check('source gzip sha256',sha(compressed)==idx['gzip_sha256']);check('source tar authentic original',sha(tarbytes)==source['archive_sha256'] and len(tarbytes)==idx['bytes']);index={x['path']:x for x in idx['members']}
with tarfile.open(fileobj=io.BytesIO(tarbytes),mode='r:') as tf:
 members=tf.getmembers();check('source tar all indexed names',set(m.name for m in members)==set(index))
 for m in members:
  x=index[m.name];check('source member metadata '+m.name,m.size==x['bytes'] and m.mode==x['mode'] and m.mtime==x['mtime_seconds'] and m.linkname==x['link_target'])
  if m.isfile():check('source member bytes '+m.name,sha(tf.extractfile(m).read())==x['sha256'])
 for path,h in source['sources'].items():check('source selected identity '+path,sha(tf.extractfile(path).read())==h)
# Old AB5 controls are bounded old-source lineage only; no new-source noise transfer.
controlbindings=[]
for name,rid in [('1','40817702688'),('2','40876751066')]:
 root=R/f'report/data/scip-corrected-ab5d7f0d/scip-baseline-control-{name}'/rid;rr=load(root/'run.json');su=load(root/'summary.json');cr=list(__import__('csv').DictReader((root/'instances.csv').open()));newrows=list(__import__('csv').DictReader((N/'instances.csv').open()));old={r['instance']:r for r in cr}
 check('old control '+rid+' same old source',rr['arms']['base']['sha']==rr['arms']['cand']['sha']==source['base']);check('old control '+rid+' same baseline CSV',all(all(row[k]==old[row['instance']][k] for k in row if k.startswith('base_') or k.startswith('ref_')) for row in newrows))
 controlbindings.append({'run':rid,'files':{p.name:{'sha256':sha(p.read_bytes()),'bytes':p.stat().st_size} for p in root.iterdir() if p.is_file()},'both_source':source['base'],'base_reused_from':rr['base_reused_from'],'classes':su['classes'],'raw_summary_SGM':su['sgm'],'cannot_supply_new_source_noise':True})
# Keep a new extraction of the exact immutable 94-page subject; no visual re-review claimed.
pdfcmd=['pdftotext','-f','1338','-l','1431','-layout',str(E/'actual-report.pdf'),str(O/'published-chapter94-layout.txt')]
res=subprocess.run(pdfcmd,capture_output=True);(O/'pdftotext.stdout').write_bytes(res.stdout);(O/'pdftotext.stderr').write_bytes(res.stderr);check('ordinary PDF extraction',res.returncode==0);check('94 full extracted chapter pages',len((O/'published-chapter94-layout.txt').read_text().split('\f'))-1==94)
save('historical-controls-bindings.json',controlbindings)
save('authentication-checks.json',checks)
save('authentication-result.json',{'status':'PASS' if all(c['pass'] for c in checks) else 'FINDINGS','checks':len(checks),'failures':[c for c in checks if not c['pass']],'portable_intake_files':ic+2,'raw_capture_manifest_files':jc,'presentation_manifest_files':pc,'zips':zips,'API_observed':{k:api[k] for k in ['id','run_attempt','head_sha','status','conclusion','created_at']},'job_observed':{k:job[k] for k in ['id','started_at','completed_at']},'source_tar_members':len(index),'pdf_command':pdfcmd})
print(json.dumps(load(O/'authentication-result.json'),indent=2))
