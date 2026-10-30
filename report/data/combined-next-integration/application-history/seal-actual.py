from pathlib import Path
import datetime,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=R/'report/data/combined-next-integration'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
manifest=O/'publication-inputs.json';mh=sha(manifest);m=json.loads(manifest.read_text())
assert mh=='e8f1df26354baa9e16ddb58c07f586f369c8e01d56a1ec69336f4594aba6bd05'
assert all(sha(R/p)==h for p,h in m['files'].items())
paths=[];reviews=[];support=[]
for letter in ['a','b']:
    receipt=Path('/tmp')/f'combined-actual-{letter}.json';d=json.loads(receipt.read_text())
    assert d['verdict']=='PASS' and d['publication_manifest_sha256']==mh
    pdf=d['PDF']['sha256'] if isinstance(d['PDF'],dict) else d['PDF_sha256']
    assert pdf==sha(R/'report/main.pdf')
    files={receipt:None,Path('/tmp')/f'combined-actual-{letter}.md':None}
    for key in ['supporting_artifacts','own_check_artifacts']:
        for p,h in d.get(key,{}).items():files[Path(p)]=h
    if letter=='b':
        for name in ['combined-actual-b-p347.png','combined-actual-b-p439.png']:
            p=Path('/tmp')/name
            if p.exists():files[p]=None
    for src,expected in files.items():
        assert expected is None or sha(src)==expected,src
        name='receipt.json' if src==receipt else ('review.md' if src.name==f'combined-actual-{letter}.md' else src.name)
        dst=O/'actual-reviews'/letter/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
        rel=str(dst.relative_to(R));paths.append(rel);support.append({'source':str(src),'destination':rel,'sha256':sha(dst)})
    reviews.append({'reviewer':d.get('reviewer_id',d.get('reviewer')),'model':d['model'],'verdict':'PASS','receipt':f'report/data/combined-next-integration/actual-reviews/{letter}/receipt.json','receipt_sha256':sha(receipt),'report':f'report/data/combined-next-integration/actual-reviews/{letter}/review.md','report_sha256':sha(Path('/tmp')/f'combined-actual-{letter}.md')})
src=B/'root-integration-next/staged-publication-check.json';dst=O/'staged-publication-check.json';shutil.copyfile(src,dst);paths.append(str(dst.relative_to(R)))
dump(O/'actual-reviews/publication-map.json',{'files':support,'scope':'Exact independent reviewer artifacts copied without rewriting original absolute references.'});paths.append(str((O/'actual-reviews/publication-map.json').relative_to(R)))
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];assert all(sha(R/p)==h for p,h in prot.items())
gate={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'PASS','report_ready':True,'actual_report_integration_reviewed':True,'root_author':'/root','input_report_commit':m['input_head'],'publication_commit':'The commit containing this receipt; exact published commit/Git blob verification is recorded separately after publication.',
 'publication_manifest':{'path':'report/data/combined-next-integration/publication-inputs.json','sha256':mh,'payload_files':len(m['files']),'staged_paths_including_manifest':2811},
 'PDF':{'path':'report/main.pdf','sha256':sha(R/'report/main.pdf'),'pages':945,'root_text_readback':True,'root_visual_physical_pages':[348,385,440,447]},
 'reviews':reviews,'tests':{'admission':19,'source_history':19,'impact':4,'total':42,'all_pass':True,'scope':'Focused report/tooling contracts only, not native solver or speed qualification.'},
 'main':{'topics':22,'implementations':43,'on':13,'off':30},'master':{'topics':26,'features':47,'performance_records':64,'ledger_rows':75},
 'current_tranche_sha256':sha(R/'report/data/measured-topic-extension/tranche.json'),'canonical_files':m['canonical_files'],'exact_staged_publication_check':{'path':'report/data/combined-next-integration/staged-publication-check.json','sha256':sha(dst)},
 'preservation':{'protected_files_unchanged_and_unstaged':476,'original_8e5_and_a023_prefixes_unchanged':True,'book_R1_authority_unchanged':True,'original_sealed_packets_unchanged':True},
 'source_history':{'installed':True,'HISTORY_SHA256':None,'successor_descriptor_present':False,'book_R2_DATA_accepted':False,'book_R2_admitted':False},
 'separate_gates':{'automatic_solver_implementation_release':False,'automatic_experiment_dispatch':False,'speed_guarantee':False,'merge_authorized':False,'runtime_defaults_changed':False},
 'receipt_paths':['report/data/combined-next-integration/root-integration.json','report/data/path-seven-integration/root-integration.json'],
 'scope':'ROOT approves actual integrated theory, explanation, source/DATA normalization, tooling, historical preservation and built/read-back PDF after two fresh independent whole-final reviews. Conditional IM02/OT02/JC04/cheap-square pilots still require a separate explicit source/native/cost release. Theory readiness is not native speed readiness. R2 artifacts are pending only; original R1 judgments remain source-bound.'}
for rel in gate['receipt_paths']:dump(R/rel,gate);paths.append(rel)
src=Path(__file__);dst=O/'application-history/seal-actual.py';shutil.copyfile(src,dst);paths.append(str(dst.relative_to(R)))
assert not set(paths)&set(prot)
allpaths=json.loads((B/'root-integration-next/publication-paths.json').read_text())+paths
dump(B/'root-integration-next/final-publication-paths.json',sorted(set(allpaths)))
s=subprocess.run(['git','add','-f','--pathspec-from-file=-','--pathspec-file-nul'],cwd=R,input='\0'.join(paths).encode()+b'\0',stdout=subprocess.PIPE,stderr=subprocess.PIPE);assert s.returncode==0,s.stderr.decode()
print(json.dumps({'status':'PASS','actual_reviews':2,'root_gate_sha256':sha(R/gate['receipt_paths'][0]),'alias_identical':sha(R/gate['receipt_paths'][0])==sha(R/gate['receipt_paths'][1]),'added_review_gate_paths':len(paths),'final_publication_paths':len(set(allpaths))}))
