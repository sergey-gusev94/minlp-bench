from pathlib import Path
import hashlib,json,subprocess
R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/next-theory-im02-integration/publication-inputs.json';d=json.loads(P.read_text());sha=lambda b:hashlib.sha256(b).hexdigest();e=[]
for group in ['publication_files','actual_main_graph','canonical_prior_artifacts','canonical_new_unaccepted_IM02_artifacts']:
 for p,h in d[group].items():
  if sha((R/p).read_bytes())!=h:e.append([group,p,'hash'])
for p in d['canonical_prior_artifacts']:
 if subprocess.check_output(['git','show',d['input_report_commit']+':'+p],cwd=R)!=(R/p).read_bytes():e.append(['canonical_head',p])
protected=json.loads(Path(d['protected_files']['inventory']).read_text())['files'];staged=set(subprocess.check_output(['git','diff','--cached','--name-only'],cwd=R).decode().splitlines())
for p,h in protected.items():
 if sha((R/p).read_bytes())!=h or p in staged:e.append(['protected',p])
proc=subprocess.Popen(['git','cat-file','--batch'],cwd=R,stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for p in list(d['publication_files'])+[str(P.relative_to(R))]:
 proc.stdin.write((':'+p+'\n').encode());proc.stdin.flush();head=proc.stdout.readline().decode().split()
 if len(head)!=3:e.append(['index missing',p]);continue
 data=proc.stdout.read(int(head[2]));proc.stdout.read(1)
 if data!=(R/p).read_bytes():e.append(['index bytes',p])
proc.stdin.close();proc.wait()
result={'head':subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip(),'manifest_sha256':sha(P.read_bytes()),'payload_count':len(d['publication_files']),'main_source_count':len(d['actual_main_graph']),'canonical_old_count':len(d['canonical_prior_artifacts']),'canonical_new_count':len(d['canonical_new_unaccepted_IM02_artifacts']),'protected_count':len(protected),'protected_inventory_sha256':sha(Path(d['protected_files']['inventory']).read_bytes()),'pdf_sha256':sha((R/d['PDF']['path']).read_bytes()),'nonmanifest_staged_additions':sorted(staged-set(d['publication_files'])-{str(P.relative_to(R))}),'errors':e}
Path('/tmp/followup-9b-actual-b-integrity.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
