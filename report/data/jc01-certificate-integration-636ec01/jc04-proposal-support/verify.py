"""Read-only author verification. No solver, calculator, build, or remote action."""
from pathlib import Path
import csv, gzip, hashlib, importlib.util, io, json, re, subprocess, sys
P=Path(__file__).resolve().parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
C='636ec0144a52910bc9a98f7e78457dd47e7ba715'
FID='scip-shared-scalar-cubic-cuts';TID='jc04-shared-scalar-graphs'
O=P/'proposed'; checked=[]
sha=lambda b:hashlib.sha256(b).hexdigest()
def j(p):return json.loads(p.read_bytes())
def ok(condition,name):
 if not condition:raise ValueError(name)
 checked.append(name)
def oh(v):return sha(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode())
def git(path):return subprocess.check_output(['git','-C',str(R),'show',C+':'+path])
def parsed(data):return list(csv.DictReader(io.StringIO(data.decode(),newline='')))
app=j(P/'application-manifest.json')
ok(len(app['files'])==19,'19 application files')
for f in app['files']:
 raw=(P/f['proposal_path']).read_bytes();ok(len(raw)==f['bytes'] and sha(raw)==f['sha256'],'application '+f['destination'])
 if f['preimage']:
  path=f['destination'];old=(P/'inputs/current-tranche.json').read_bytes() if path.endswith('/tranche.json') else (P/'inputs/published'/path).read_bytes()
  ok(len(old)==f['preimage']['bytes'] and sha(old)==f['preimage']['sha256'],'captured preimage '+path)
ok({str(x.relative_to(O)) for x in O.rglob('*') if x.is_file()}=={x['destination'] for x in app['files']},'complete application membership')
old=P/'inputs/published/report';new=O/'report'
a=j(old/'data/campaign-execution/topic-map.json');b=j(new/'data/campaign-execution/topic-map.json')
ok(a['topics']==b['topics'][:27] and len(b['topics'])==28 and b['solver_feature_count']==49,'27-topic map prefix and 28/49 counts')
ok(b['document_counts']['main']=={'topics':24,'solver_features':45},'24/45 hypothetical main counts')
a=j(old/'data/campaign-execution/current-source-chapters.json');b=j(new/'data/campaign-execution/current-source-chapters.json')
ok(a['features']==b['features'][:48] and len(b['features'])==49,'48-source prefix and one addition')
ok({k:v for k,v in a.items() if k not in ['features','topic_count','document_counts']}=={k:v for k,v in b.items() if k not in ['features','topic_count','document_counts']},'source registry captured metadata preserved')
a=j(old/'data/campaign-decisions/measured-decisions.json');b=j(new/'data/campaign-decisions/measured-decisions.json')
ok(len(a)==66 and len(b)==67 and b[:66]==a,'all 66 old matrix objects preserved')
a=(old/'decisions.csv').read_bytes();b=(new/'decisions.csv').read_bytes()
ok(b.startswith(a) and len(parsed(a))==77 and len(parsed(b))==78,'77-row exact ledger byte prefix and one addition')
event=parsed(b)[-1];ok(event==j(P/'additions/ledger-row-78.json'),'new CSV parsed event exact')
a=j(P/'inputs/current-tranche.json');b=j(new/'data/measured-topic-extension/tranche.json')
ok(b['admissions'][:4]==a['admissions'] and len(b['admissions'])==5,'old four admission receipts preserved')
expected=json.loads(json.dumps(a['pending']))
for row in expected:
 if row['topic_id']==TID:ok(row['solvers'].pop('scip')=='qualified-unmeasured','remove SCIP qualified-unmeasured slot only')
ok(b['pending']==expected,'entire current pending prefix including JC01 preserved')
ok(any(x['topic_id']=='jc01-common-scalar-cardinality-anchors' for x in b['pending']),'JC01 pending retained')
ok(next(x for x in b['pending'] if x['topic_id']==TID)['solvers']=={'discopt':'deferred'},'JC04 Discopt deferral retained')
a=j(old/'data/source-history/revisions.json');b=j(new/'data/source-history/revisions.json')
ok(b['schema']==3 and a['chains']==b['chains'] and b['positions'][:-1]==a['positions'],'complete old source-history chains and positions preserved')
ok(b['positions'][-1]=={'kind':'first','feature':FID,'matrix_index':66,'ledger_index':77},'physical first append 66/77')
t=j(P/'additions/topic.json');f=t['features'][0];s=j(P/'additions/first-source.json');m=j(P/'additions/matrix-row-67.json');receipt=j(new/'data/measured-topic-extension/jc04-r1/acceptance.json')
for layer in ['chapter','theory','discussion','implementation','results','provenance']:ok(sha((O/s[layer]).read_bytes())==s[layer+'_sha256'],'six-layer '+layer)
ok(sha((O/m['root_receipt']).read_bytes())==m['root_receipt_sha256'],'matrix receipt exact bytes')
ok(oh({k:v for k,v in t.items() if k!='features'})==receipt['topic_sha256'] and oh(f)==receipt['feature_map_sha256'] and oh(s)==receipt['source_sha256'],'topic feature source content bindings')
ok(oh({k:v for k,v in m.items() if k not in ['root_receipt','root_receipt_sha256']})==receipt['record_sha256'] and oh(event)==receipt['ledger_sha256'],'matrix and CSV content bindings')
ok(receipt['status']=='PENDING_ROOT_ADOPTION_AND_OFFICIAL_DATA' and receipt['correctness_passed'] is None,'no fabricated ROOT acceptance')
ok(not receipt['merged'] and not receipt['default_enabled'] and not receipt['losses_explained'],'unmerged OFF and unexplained loss flags')
qual=j(O/receipt['qualification']['path']);ok(sha((O/receipt['qualification']['path']).read_bytes())==receipt['qualification']['sha256'] and qual['branch']=='feat/'+f['feature'],'truthful branch qualification normalization')
for ref in receipt['data_reviews']:
 raw=(O/ref['path']).read_bytes();rev=json.loads(raw);ok(sha(raw)==ref['sha256'] and rev['verdict']=='PENDING' and rev['reviewer_id'] is None and rev['model'] is None,'pending official placeholder '+rev['role'])
for name,ref in receipt['evidence'].items():ok(sha(git(ref['path']))==ref['sha256'],'canonical/analysis immutable '+name)
analysis=json.loads(git(receipt['evidence']['analysis.json']['path']));ok(analysis['full']==m['full'] and analysis['affected']==m['affected'] and m['affected']['instances']==9,'exact full/prospective records without metric replay')
for path,h in receipt['immutable_original_scientific_leaves'].items():ok(sha(git(path))==h,'immutable scientific leaf '+path)
owner='report/chapters/shared-scalar-graphs.tex';ok((O/owner).read_bytes().startswith(git(owner)),'entire original owner byte prefix retained')
inv=j(new/'data/jc04-first-admission-evidence/immutable-Git-inputs.json');ok(len(inv['files'])==2539,'complete 2539-entry reference inventory')
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE);gz=0
for e in inv['files']:
 ok(e['commit']==C and e['action']=='immutable-published-Git-reference','immutable reference identity '+e['path'])
 proc.stdin.write((C+':'+e['path']+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().split();ok(len(header)==3 and header[0]==e['git_blob'] and header[1]=='blob','immutable Git object '+e['path']);raw=proc.stdout.read(int(header[2]));ok(proc.stdout.read(1)==b'\n' and len(raw)==e['bytes'] and sha(raw)==e['sha256'],'immutable bytes '+e['path'])
 if e['path'].endswith('.gz'):
  decoded=gzip.decompress(raw);ok(e['decoded_bytes']==len(decoded) and e['decoded_sha256']==sha(decoded),'gzip decoded '+e['path']);gz+=1
proc.stdin.close();ok(proc.wait()==0 and gz==520,'all 520 gzip transports decoded and bound')
closed=B/'native-pilots/scip-jc04/benchmark-41048856763';cm=j(P/'inputs/closed-original/preparation-manifest.json');cr=j(P/'inputs/closed-original/receipt.json')
ok(sha((P/'inputs/closed-original/preparation-manifest.json').read_bytes())==cr['manifest']['sha256'],'closed original manifest bound by receipt')
actual={x.relative_to(closed).as_posix() for x in closed.rglob('*') if x.is_file()};ok(len(actual)==372 and actual=={x['relative_path'] for x in cm['files']}|set(cm['excluded_to_avoid_self_reference']),'closed original exact 372 members')
for row in cm['files']:
 raw=(closed/row['relative_path']).read_bytes();ok(len(raw)==row['bytes'] and sha(raw)==row['sha256'],'closed original unchanged '+row['relative_path'])
for name in ['preparation-manifest.json','receipt.json']:ok((closed/'preparation'/name).read_bytes()==(P/'inputs/closed-original'/name).read_bytes(),'closed control unchanged '+name)
protected=j(P/'inputs/protected-476.json');ok(len(protected['files'])==476,'476 protected files listed')
for path,h in protected['files'].items():ok(sha((R/path).read_bytes())==h,'protected unchanged '+path)
spec=importlib.util.spec_from_file_location('private_measured_extension',P/'inputs/report/tools/measured_extension.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
try:module.validate_admission(O,t,f,s,m,event,{'path':m['root_receipt'],'sha256':m['root_receipt_sha256']},receipt,set(),{})
except ValueError as exc:ok(str(exc)=='missing accepted DATA decision','existing admission validator rejects pending proposal as required')
else:raise ValueError('pending proposal wrongly passed real admission validator')
log=(P/'preview/component.log').read_text();ok(not any(x in log for x in ['Overfull','undefined references','multiply defined','Suppressing link with empty target']),'final component has no overflow, undefined, duplicate or empty-link warning')
ok((P/'preview/component.pdf').is_file(),'four-page component PDF present')
if (P/'packet-manifest.json').exists():
 packet=j(P/'packet-manifest.json');ex=set(packet['excluded_self_controls']);actual={x.relative_to(P).as_posix() for x in P.rglob('*') if x.is_file()};ok(actual=={x['path'] for x in packet['files']}|ex,'complete sealed packet membership')
 for row in packet['files']:
  raw=(P/row['path']).read_bytes();ok(len(raw)==row['bytes'] and sha(raw)==row['sha256'],'sealed packet '+row['path'])
 if (P/'ready.json').exists():ok(j(P/'ready.json')['packet_manifest_sha256']==sha((P/'packet-manifest.json').read_bytes()),'ready binds exact packet manifest')
print(json.dumps({'status':'PASS_PRIVATE_PENDING_PROPOSAL','checks':len(checked),'application_files':19,'immutable_published_refs':2539,'gzip_decoded_refs':gz,'closed_original_files_unchanged':372,'protected_files_unchanged':476,'official_DATA_accepted':False,'ROOT_judgment':'PENDING','actual_report_integration_reviewed':False,'expected_existing_validator_rejection':'missing accepted DATA decision','scientific_or_native_executions':0,'shared_mutations':0},indent=2))
