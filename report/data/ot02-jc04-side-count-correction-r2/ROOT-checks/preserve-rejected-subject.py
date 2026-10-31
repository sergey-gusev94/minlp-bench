from pathlib import Path
import json,hashlib
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=Path(__file__).parent;O=R/'report/data/ot02-jc04-followup-integration-b883';N=R/'report/data/ot02-jc04-side-count-correction-r2'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();j=lambda p:json.loads(p.read_bytes())
m=j(O/'publication-inputs.json');sc=j(R/m['staged_active_checker']['path']);expected={}
for group in ['publication_files','actual_main_graph','actual_compiler_report_sources','canonical_artifacts']:expected.update(m[group])
expected.update(sc['staged_report_reads'])
pre={x['original']:x for x in j(N/'ROOT-correction.json')['preimages']};records=[];changed=[]
for name,h in sorted(expected.items()):
 p=R/name
 if sha(p)==h:dest=name
 else:
  x=pre[name];assert x['sha256']==h;dest=x['path'];assert sha(R/dest)==h;changed.append(name)
 records.append({'rejected_path':name,'recovery_path':dest,'sha256':h})
assert set(changed)==set(pre) and len(changed)==4
out={'status':'PASS_LOSSLESS_REJECTED_SUBJECT_RECOVERY','scope':'Every distinct working/index/source/canonical binding of the rejected whole subject resolves to identical current historical bytes or exact preserved preimages. The rejected PDF is preserved; no failed vote transfers.','rejected_subject':{'path':(O/'publication-inputs.json').relative_to(R).as_posix(),'sha256':sha(O/'publication-inputs.json')},'distinct_bindings':len(records),'changed_paths':changed,'files':records}
(N/'superseded-subject-recovery.json').write_text(json.dumps(out,indent=2)+'\n')
owned=set(j(D/'publication-paths.json'));owned.add((N/'superseded-subject-recovery.json').relative_to(R).as_posix());(D/'publication-paths.json').write_text(json.dumps(sorted(owned),indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='files'},indent=2))
