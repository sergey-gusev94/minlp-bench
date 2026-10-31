from pathlib import Path
import json,subprocess,hashlib,datetime
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');T=B/'bt07-ot06-publication-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
p=json.loads((T/'remote-PR.json').read_text());tree=json.loads((T/'remote-tree.json').read_text());assert not tree['truncated']
head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip();assert p['headRefOid']==head and p['state']=='OPEN';assert p['body'].rstrip('\n')==(T/'PR-body.md').read_text().rstrip('\n')
files=json.loads((T/'publication-files.json').read_text())['files'];remote={x['path']:x['sha'] for x in tree['tree'] if x['type']=='blob'}
for f,x in files.items():assert remote[f]==x['Git_blob'],f
assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only'])
prot=json.loads((B/'preserved-worktree.json').read_text())['files']
for f,x in prot.items():assert hashlib.sha256((R/f).read_bytes()).hexdigest()==x,f
status=subprocess.check_output(['git','-C',str(R),'status','--porcelain=v1','--untracked-files=all','-z']);dirty={rec[3:].decode() for rec in status.split(b'\0') if rec};assert dirty==set(prot)
z={'status':'PUBLISHED_REMOTE_VERIFIED_OPEN_UNMERGED','head':head,'url':p['url'],'gate_sha256':files['report/data/bt07-ot06-actual-integration-20261031/root-integration.json']['sha256'],'current_work_sha256':files['report/data/bt07-ot06-actual-integration-20261031/work-remaining.json']['sha256'],'remote_recursive_tree_complete':True,'all_publication_blobs_exact':len(files),'PR_body_exact':True,'PDF_sha256':files['report/main.pdf']['sha256'],'integrated_families':34,'remaining':11,'BT07_missing_intermediate_original_exception_retained':True,'OT06_historical_full_certificate_limit':1,'protected_exact_UNSTAGED':476,'only_original_dirty_files':True,'index_empty':True,'both_feature_comparison_holds':True,'new_SOURCE_DATA_speed_baseline_or_default_change':False,'whole_report_review_repeated':False,'recorded_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()}
(T/'remote-publication.json').write_text(json.dumps(z,indent=2)+'\n');print(json.dumps(z))
