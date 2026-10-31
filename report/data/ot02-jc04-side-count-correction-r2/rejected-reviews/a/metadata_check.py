from pathlib import Path
import hashlib,json,subprocess,datetime,re,uuid
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=Path(__file__).parent
N=R/'report/data/ot02-jc04-followup-integration-b883'
def digest(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  while b:=f.read(1024*1024):h.update(b)
 return h.hexdigest()
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args])
j=json.loads((N/'publication-inputs.json').read_text())
s=json.loads((N/'staged-check.json').read_text())
sets={k:j[k] for k in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']}
sets['active_checker_reads']=s['staged_report_reads']
expected={}; conflicts=[]
for group,items in sets.items():
 for k,v in items.items():
  if k in expected and expected[k]!=v:conflicts.append(k)
  expected[k]=v
mismatches=[]; bindings=[]
staged={}
for row in git('ls-files','-s','-z').split(b'\0'):
 if not row:continue
 head,path=row.split(b'\t',1);mode,obj,stage=head.split()
 if stage!=b'0':raise ValueError('unmerged index')
 staged[path.decode()]=(mode.decode(),obj.decode())
proc=subprocess.Popen(['git','--no-optional-locks','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for name,sha in expected.items():
 working=digest(R/name); ix=None
 if name in staged:
  obj=staged[name][1];proc.stdin.write((obj+'\n').encode());proc.stdin.flush()
  header=proc.stdout.readline().split();size=int(header[2]);h=hashlib.sha256()
  remaining=size
  while remaining:
   b=proc.stdout.read(min(remaining,1024*1024));h.update(b);remaining-=len(b)
  assert proc.stdout.read(1)==b'\n'
  ix=h.hexdigest()
 if working!=sha or ix!=sha:mismatches.append({'path':name,'expected':sha,'working':working,'index':ix})
 bindings.append({'path':name,'expected_sha256':sha,'working_sha256':working,'index_sha256':ix})
proc.stdin.close();proc.wait()
protected_path=Path(j['protected_files']['inventory_path']);protected=json.loads(protected_path.read_text())
changed_staged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))
protected_checks=[{'path':k,'expected':v,'actual':digest(R/k),'staged_change':k in changed_staged} for k,v in protected['files'].items()]
t=json.loads((N/'private-originals-transport.json').read_text())
transport_checks=[]
for e in t['files']:
 p=R/e['destination'];actual=digest(p)
 transport_checks.append({'packet':e['packet'],'original':e['original'],'destination':e['destination'],'sha256':actual,'bytes':p.stat().st_size,'matches':actual==e['sha256'] and p.stat().st_size==e['bytes']})
# Independent literal main input graph, without interpreting TeX or executing any producer.
visited={};labels={};refs=set();missing=[];duplicates=[]
def walk(name):
 if name in visited:return
 p=R/name
 if not p.is_file():missing.append(name);return
 text=p.read_text();visited[name]=digest(p)
 # remove nonescaped comments
 text=re.sub(r'(?m)(?<!\\)%.*$', '', text)
 for label in re.findall(r'\\label\{([^}]+)\}',text):
  if label in labels:duplicates.append([label,labels[label],name])
  labels[label]=name
 refs.update(re.findall(r'\\(?:ref|eqref|pageref|autoref|cref|Cref)\{([^}]+)\}',text))
 for child in re.findall(r'\\(?:input|include)\{([^}]+)\}',text):
  if not child.endswith('.tex'):child+='.tex'
  walk('report/'+child)
walk('report/main.tex')
log=R/'report/main.log'
logtxt=log.read_text(errors='replace') if log.exists() else ''
result={'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'task_sha256':digest(N/'ROOT-checks/WHOLE-actual-review-task.txt'),'subject_sha256':digest(N/'publication-inputs.json'),'pdf_sha256':digest(R/j['PDF']['path']),'pdf_bytes':(R/j['PDF']['path']).stat().st_size,'sets':{k:len(v) for k,v in sets.items()},'unique_bindings':len(expected),'conflicting_expected_bindings':conflicts,'binding_mismatches':mismatches,'protected_inventory_sha256':digest(protected_path),'protected_count':len(protected_checks),'protected_failures':[x for x in protected_checks if x['expected']!=x['actual'] or x['staged_change']],'transport_count':len(transport_checks),'transport_failures':[x for x in transport_checks if not x['matches']],'literal_graph_count':len(visited),'literal_graph_equals_subject':visited==j['actual_main_graph'],'literal_graph_missing':missing,'literal_labels':len(labels),'duplicate_labels':duplicates,'undefined_literal_refs':sorted(refs-labels.keys()),'layout_log_sha256':digest(log) if log.exists() else None,'layout_warning_lines':[line for line in logtxt.splitlines() if any(k in line for k in ['Overfull','undefined','multiply defined','Missing character','foreign over'])]}
(O/'bindings.json').write_text(json.dumps(bindings,indent=2)+'\n')
(O/'protected-checks.json').write_text(json.dumps(protected_checks,indent=2)+'\n')
(O/'transport-checks.json').write_text(json.dumps(transport_checks,indent=2)+'\n')
(O/'metadata-results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
