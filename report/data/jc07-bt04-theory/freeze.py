from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=R/'report/data/jc07-bt04-theory'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
paths=set(json.loads((B/'jc07-bt04-root/publication-paths.json').read_text()))
paths.add('report/main.pdf')
for name in ['actual-check.json','actual-check.log','admission-tests.log','history-tests.log','impact-tests.log','latexmk.log']:
    src=Path('/tmp')/('jc07-bt04-'+name);dst=O/'validation'/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
pages=Path('/tmp/jc07-bt04-actual-pdf.txt').read_text().split('\f')
assert len(pages)-1==957
dst=O/'validation/new-chapters-readback.txt';dst.write_text('\f'.join(pages[450:462]));paths.add(str(dst.relative_to(R)))
for label in ['cells','forest']:
    src=Path('/tmp')/f'jc07-bt04-root-{label}.png';dst=O/'validation'/src.name;shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
for name,count in [('admission',19),('history',19),('impact',4)]:
    s=(O/'validation'/f'{name}-tests.log').read_text();assert f'Ran {count} tests' in s and s.rstrip().endswith('OK')
log=(R/'report/main.log').read_text(errors='replace')
assert not any(k in log for k in ['Overfull','undefined','multiply defined','LaTeX Warning'])
check=json.loads((O/'validation/actual-check.json').read_text());assert check['current']['documents']['main']=={'topics':22,'solver_features':43,'current_recommendations':43,'on':13,'off':30}
changes={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_head':'977bc55b0fdd7d724a2b17605525b12b52a94a2b','scope':'Two exact new theory leaves and their source/review evidence; two unmeasured pending entries only. Existing science, accepted admissions, source records, matrix and ledger unchanged.','tranche_sha256':sha(R/'report/data/measured-topic-extension/tranche.json'),'tool_behavior_change':'Only TRANCHE_SHA256 renewed; no validator algorithm change.','status_correction':'Development-status records the already passed977bc55 report gate and separately authorized DiscoptIM02/SCIPOT02 investigations; native qualification and experiments remain separate. JC07/BT04 code gates remain false.','PDF':{'path':'report/main.pdf','sha256':sha(R/'report/main.pdf'),'pages':957,'root_text_readback':True,'root_visual_pages':[452,459]},'source_inventory_entries':420,'scientific_source_files_verified':366,'two_original_whole_reviews_per_topic':True,'focused_tests':42,'main_graph':{'sources':682,'labels':701},'measured_counts_changed':False,'source_history_successors':0,'implementation_released':False}
dump(O/'root-changes.json',changes);paths.add(str((O/'root-changes.json').relative_to(R)))
src=Path(__file__);dst=O/'freeze.py';shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
protected=json.loads((B/'preserved-worktree.json').read_text())['files'];assert not set(protected)&paths
assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items())
manifest={'schema':1,'scope':'Actual frozen JC07/BT04 report integration, exact payloads, metadata/pin and PDF before two fresh final whole-actual reviews. Final reviews and root gate added separately to avoid circular binding.','input_report_commit':changes['input_head'],'files':{p:sha(R/p) for p in sorted(paths)},'protected_files_unchanged':476,'PDF_sha256':sha(R/'report/main.pdf')}
dump(O/'publication-inputs.json',manifest);paths.add(str((O/'publication-inputs.json').relative_to(R)))
dump(B/'jc07-bt04-root/publication-paths.json',sorted(paths))
result=subprocess.run(['git','add','-f','--pathspec-from-file=-','--pathspec-file-nul'],cwd=R,input='\0'.join(sorted(paths)).encode()+b'\0',stdout=subprocess.PIPE,stderr=subprocess.PIPE);assert result.returncode==0,result.stderr.decode()
index={}
for s in subprocess.check_output(['git','ls-files','-s','-z'],cwd=R).split(b'\0'):
    if s:
        fields,p=s.split(b'\t',1);mode,oid,stage=fields.decode().split();assert stage=='0';index[p.decode()]=oid
for p in paths:
    data=(R/p).read_bytes();assert index[p]==hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),p
actual={s for s in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0') if s};assert actual==paths
dump(B/'jc07-bt04-root/staged-check.json',{'status':'PASS','paths':len(paths),'manifest_sha256':sha(O/'publication-inputs.json'),'exact_git_index_blobs':len(paths),'protected_files_unchanged':476,'protected_paths_staged':0})
print(json.dumps({'status':'FROZEN_AND_STAGED','manifest_sha256':sha(O/'publication-inputs.json'),'paths':len(paths),'PDF_sha256':sha(R/'report/main.pdf'),'pages':957,'protected':476}))
