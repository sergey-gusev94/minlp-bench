from pathlib import Path
import json,subprocess,hashlib,concurrent.futures
T=Path('/home/sgusev/work/minlp-theory-speed-20261030/four-family-correction-publication-20261031');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=T/'remote-targeted';O.mkdir(exist_ok=True)
head=subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip();pub=json.loads((T/'publication-files.json').read_text());expected=pub['files']
def get(route,name):
 p=O/name
 with p.open('wb') as out,p.with_suffix(p.suffix+'.stderr').open('wb') as err:subprocess.run(['gh','api','repos/sergey-gusev94/minlp-bench/'+route],stdout=out,stderr=err,check=True)
 return json.loads(p.read_text())
def canonical_tree(z,oid):
 assert z['sha']==oid and not z['truncated']
 payload=b''
 for x in sorted(z['tree'],key=lambda x:(x['path']+('/' if x['type']=='tree' else '')).encode()):
  assert '/' not in x['path'];payload+=oct(int(x['mode'],8))[2:].encode()+b' '+x['path'].encode()+b'\0'+bytes.fromhex(x['sha'])
 assert hashlib.sha1(b'tree '+str(len(payload)).encode()+b'\0'+payload).hexdigest()==oid
 return {x['path']:x for x in z['tree']}
c=get('git/commits/'+head,'commit.json');assert c['sha']==head;rootid=c['tree']['sha'];assert rootid==subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD^{tree}'],text=True).strip()
root=canonical_tree(get('git/trees/'+rootid,'root.json'),rootid);reportid=root['report']['sha'];report=canonical_tree(get('git/trees/'+reportid,'report.json'),reportid);dataid=report['data']['sha'];data=canonical_tree(get('git/trees/'+dataid,'data.json'),dataid)
subtrees={'report/chapters':report['chapters']['sha']}
for name in ['dc03-dc06-evidence-20261031','dc04-feasible-affine-low-cycle-grids','dc07-certified-scenario-grouping-completion','dc04-dc07-proposal-support','scip-allocation-correction-41167673425','four-family-correction-actual-integration-20261031']:subtrees['report/data/'+name]=data[name]['sha']
files={'report/'+x['path']:x['sha'] for x in report.values() if x['type']=='blob'}
def subtree(item):
 prefix,oid=item;z=get('git/trees/'+oid+'?recursive=1',prefix.replace('/','_')+'.json');assert not z['truncated'] and z['sha']==oid;return prefix,{prefix+'/'+x['path']:x['sha'] for x in z['tree'] if x['type']=='blob'}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 for prefix,entries in pool.map(subtree,subtrees.items()):files.update(entries)
for name,x in expected.items():assert files.get(name)==x['Git_blob'],name
proof={'status':'PASS_EXACT_COMMIT_ANCESTRY_AND_COMPLETE_PUBLICATION_SUBTREES','head':head,'commit_tree':rootid,'root_report_data_nonrecursive_tree_hashes_reconstructed':True,'global_recursive_query_performed':False,'prior_global_recursive_truncation_record':'im09-ot03-publication-20261031/history/global-remote-tree-truncation','global_recursive_tree_complete':False,'all_selected_subtrees_complete':True,'subtree_ids':subtrees,'all_publication_blobs_exact':len(expected),'files':{k:files[k] for k in expected},'raw_files':{str(p.relative_to(T)):{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(O.iterdir()) if p.is_file()}}
(T/'remote-targeted-proof.json').write_text(json.dumps(proof,indent=2)+'\n');print('TARGETED_REMOTE_PASS',len(expected))
