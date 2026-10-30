import pathlib,json,hashlib,subprocess,datetime
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report'); O=pathlib.Path(__file__).parent; N=R/'report/data/ot02-jc04-side-count-correction-r2';j=json.loads((N/'publication-inputs.json').read_text()); H=lambda b:hashlib.sha256(b).hexdigest()
bind={}
for key in ('publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts'):
 for p,h in j[key].items():
  assert p not in bind or bind[p]==h;bind[p]=h
bind[j['PDF']['path']]=j['PDF']['sha256']
for p,h in json.loads((N/'staged-check.json').read_text())['staged_report_reads'].items():
 assert p not in bind or bind[p]==h
 bind[p]=h
errors=[]
idx=subprocess.check_output(['git','ls-files','--stage','-z'],cwd=R).split(b'\0'); entries={}
for e in idx:
 if not e:continue
 fields,p=e.split(b'\t');mode,oid,stage=fields.decode().split();entries[p.decode()]=(oid,stage)
p=subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,h in bind.items():
 b=(R/name).read_bytes()
 if H(b)!=h:errors.append(['working',name])
 if name not in entries:errors.append(['unstaged',name]);continue
 oid,stage=entries[name];p.stdin.write((oid+'\n').encode());p.stdin.flush();hdr=p.stdout.readline().decode().split();d=p.stdout.read(int(hdr[2]));p.stdout.read(1)
 if H(d)!=h or stage!='0':errors.append(['index',name])
p.stdin.close();p.wait()
trans=json.loads((R/j['private_originals']['transport_path']).read_text());private=[]
for x in trans['files']:
 b=(R/x['destination']).read_bytes()
 if H(b)!=x['sha256'] or len(b)!=x['bytes']:private.append(x['original'])
recovery=json.loads((N/'superseded-subject-recovery.json').read_text());re=[]
for x in recovery['files']:
 if H((R/x['recovery_path']).read_bytes())!=x['sha256']:re.append(x['rejected_path'])
prot=json.loads(pathlib.Path(j['protected_files']['inventory_path']).read_text()); print('protected structure',str(prot)[:1800])
res={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'subject':H((N/'publication-inputs.json').read_bytes()),'task':H((N/'ROOT-checks/WHOLE-actual-review-task.txt').read_bytes()),'PDF':H((R/'report/main.pdf').read_bytes()),'distinct_bindings':len(bind),'binding_errors':errors,'private_originals':len(trans['files']),'private_errors':private,'rejected_bindings':len(recovery['files']),'rejected_errors':re}
(O/'bindings.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
