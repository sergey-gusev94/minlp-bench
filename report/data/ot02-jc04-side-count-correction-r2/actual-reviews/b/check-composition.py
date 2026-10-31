from pathlib import Path
import json,hashlib,subprocess,re,collections
B=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');N=R/'report/data/ot02-jc04-side-count-correction-r2';H='b88359fc660a6f595e92334c5240b6a87ca0bff8';load=lambda p:json.loads(p.read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest();git=lambda *x:subprocess.run(['git',*x],cwd=R,check=True,stdout=subprocess.PIPE).stdout
manifest=load(N/'publication-inputs.json');stage=load(N/'staged-check.json')['staged_report_reads'];idx=git('ls-files','-s','-z');im={}
for l in idx.split(b'\0'):
 if l:a,p=l.split(b'\t');im[p.decode()]=a.split()[1].decode()
proc=subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def blob(h):
 proc.stdin.write((h+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().split();n=int(header[2]);z=proc.stdout.read(n);assert proc.stdout.read(1)==b'\n';return z
for p,h in stage.items():assert sha((R/p).read_bytes())==h and sha(blob(im[p]))==h
pmap=load(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files'];protected=[];staged=set(git('diff','--cached','--name-only','-z').decode().split('\0'))
for p,h in pmap.items():
 assert sha((R/p).read_bytes())==h;assert p not in staged;protected.append(p)
recovery=load(N/'superseded-subject-recovery.json')
for e in recovery['files']:assert sha((R/e['recovery_path']).read_bytes())==e['sha256']
old=load(R/'report/data/jc01-certificate-integration-636ec01/publication-inputs.json');oldunchanged=0
# The frozen old manifest itself is historical; compare only every binding still identical in this subject.
for k in ['publication_files','actual_main_graph','canonical_artifacts']:
 for p,h in old[k].items():
  assert sha(blob(git('rev-parse',H+':'+p).decode().strip()))==h
  if sha((R/p).read_bytes())==h:oldunchanged+=1
# Recover the literal current graph independently. TeX input names are literal throughout this graph.
seen={};counts=collections.Counter()
def walk(p):
 p=p.resolve();counts[str(p.relative_to(R))]+=1
 if p in seen:return
 t=p.read_text();seen[p]=t
 for name in re.findall(r'\\(?:input|include)\{([^{}]+)\}',re.sub(r'(?m)(?<!\\)%.*','',t)):
  if '#' in name or '\\'in name:continue
  q=(R/'report'/name).with_suffix('.tex') if not Path(name).suffix else R/'report'/name
  if q.exists():walk(q)
walk(R/'report/main.tex');actual={str(p.relative_to(R)):sha(p.read_bytes()) for p in seen};assert actual==manifest['actual_main_graph'],(len(actual),len(manifest['actual_main_graph']))
labels=collections.Counter(x for t in seen.values() for x in re.findall(r'\\label\{([^{}]+)\}',re.sub(r'(?m)(?<!\\)%.*','',t)));assert len(labels)==manifest['literal_label_count'] and max(labels.values())==1
changes=[]
for p,h in actual.items():
 r=subprocess.run(['git','rev-parse',H+':'+p],cwd=R,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 if r.returncode:changes.append({'path':p,'status':'new'});continue
 if sha(blob(r.stdout.decode().strip()))!=h:changes.append({'path':p,'status':'changed_context_or_owner'})
log=(N/'ROOT-checks/main.log').read_text();issues={k:len(re.findall(v,log,re.I)) for k,v in {'overfull':r'Overfull \\hbox','undefined':r'(?:reference|citation).*undefined','multiply_defined':r'multiply defined','missing_glyphs':r'Missing character'}.items()};assert all(x==0 for x in issues.values())
proc.stdin.close();proc.wait()
result={'staged_checker_reads':len(stage),'protected_unchanged_unstaged':len(protected),'rejected_bindings_recovered':len(recovery['files']),'prior_manifest_checks':oldunchanged,'main_graph':len(actual),'unique_labels':len(labels),'historical_changes':changes,'layout_log_checks':issues,'prior_gate_sha256':sha((R/manifest['prior_publication']['gate_path']).read_bytes()),'PDF_sha256':sha((R/'report/main.pdf').read_bytes())}
(B/'composition-results.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',result)
