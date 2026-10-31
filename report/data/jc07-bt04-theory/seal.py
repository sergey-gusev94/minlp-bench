from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=R/'report/data/jc07-bt04-theory'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
mp=O/'publication-inputs.json';m=json.loads(mp.read_text());mh=sha(mp)
assert mh=='6782b78df99994eb63873cffedcf50d84d15c9c4796e7105b7f68d37acf97bb6'
assert all(sha(R/p)==h for p,h in m['files'].items())
paths=set(json.loads((B/'jc07-bt04-root/publication-paths.json').read_text()));reviewrefs=[];mapping=[]
for letter in ['a','b']:
    rp=Path('/tmp')/f'jc07-bt04-actual-{letter}.json';d=json.loads(rp.read_text());assert d['verdict']=='PASS' and d['publication_manifest_sha256']==mh
    assert d['PDF']['sha256']==sha(R/'report/main.pdf')
    files={rp:None,Path('/tmp')/f'jc07-bt04-actual-{letter}.md':None}
    files.update({Path(p):h for p,h in d.get('supporting_artifacts',{}).items()})
    for src,expected in files.items():
        assert expected is None or sha(src)==expected
        name='receipt.json' if src==rp else 'review.md' if src.suffix=='.md' else src.name
        dst=O/'actual-reviews'/letter/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);rel=str(dst.relative_to(R));paths.add(rel);mapping.append({'original':str(src),'published':rel,'sha256':sha(dst)})
    reviewrefs.append({'identity':d.get('reviewer',d.get('reviewer_id')),'model':d['model'],'verdict':'PASS','receipt':f'report/data/jc07-bt04-theory/actual-reviews/{letter}/receipt.json','receipt_sha256':sha(rp),'report':f'report/data/jc07-bt04-theory/actual-reviews/{letter}/review.md','report_sha256':sha(Path('/tmp')/f'jc07-bt04-actual-{letter}.md')})
dump(O/'actual-reviews/publication-map.json',mapping);paths.add(str((O/'actual-reviews/publication-map.json').relative_to(R)))
src=B/'jc07-bt04-root/staged-check.json';dst=O/'staged-check.json';shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
gate={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','root':'/root','actual_report_integration_reviewed':True,'report_ready':True,'input_report_commit':m['input_report_commit'],'publication_commit':'The Git commit containing this receipt; exact remote head and published blobs are verified separately after push.','manifest':{'path':str(mp.relative_to(R)),'sha256':mh,'frozen_payloads':325,'staged_inputs_including_manifest':326},'PDF':{'path':'report/main.pdf','sha256':sha(R/'report/main.pdf'),'pages':957,'root_text_readback':True,'root_visual_pages':[452,459]},'two_fresh_whole_actual_reviews':reviewrefs,'scientific_content_files_verified':366,'original_evidence_inventory_entries':420,'exact_author_report_leaves':2,'original_topic_whole_reviews':4,'focused_tests':{'admission':19,'source_history':19,'impact':4,'all_pass':True},'main_graph':{'sources':682,'labels':701},'main_counts_unchanged':{'topics':22,'implementations':43,'on':13,'off':30},'inventory_families_unchanged':45,'tranche_sha256':sha(R/'report/data/measured-topic-extension/tranche.json'),'pending_added':['jc07-budget-star-support','bt04-pform-batch-screens'],'accepted_admissions_matrix_ledger_source_records_unchanged':True,'canonical_prior_benchmark_files_unchanged':20,'protected_files_unchanged_and_unstaged':476,'source_history_successor_descriptor_present':False,'HISTORY_SHA256':None,'ready_for_code':{'JC07':False,'BT04':False},'native_source_cost_gate':{'JC07':'Deferred in both solvers; retain two-type diagonal lower-only diagnostic lead.','BT04':'Deferred in both solvers; no admitted complete live-state witness, pending endpoint workload or marginal screen cost.'},'automatic_native_diagnostic_or_implementation_release':False,'automatic_experiment_dispatch':False,'speed_or_global_absence_claim':False,'R2_DATA_admission':False,'merge_authorized':False,'scope':'ROOT approves actual theory/source/report integration after full mathematical reading, exact transport/metadata/history checks, actual PDF build/text/visual readback and two independent entire-final integration reviews. This gate adds no measured recommendation or native release.'}
dump(O/'root-integration.json',gate);paths.add(str((O/'root-integration.json').relative_to(R)))
src=Path(__file__);dst=O/'seal.py';shutil.copyfile(src,dst);paths.add(str(dst.relative_to(R)))
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];assert not paths&set(prot);assert all(sha(R/p)==h for p,h in prot.items())
res=subprocess.run(['git','add','-f','--pathspec-from-file=-','--pathspec-file-nul'],cwd=R,input='\0'.join(sorted(paths)).encode()+b'\0',stdout=subprocess.PIPE,stderr=subprocess.PIPE);assert res.returncode==0,res.stderr.decode()
staged={p for p in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0') if p};assert staged==paths
dump(B/'jc07-bt04-root/final-publication-paths.json',sorted(paths));print(json.dumps({'status':'PASS','two_actual_reviews':2,'publication_paths':len(paths),'root_gate_sha256':sha(O/'root-integration.json')}))
