from pathlib import Path
import collections,gzip,hashlib,json,re,subprocess

R=Path('/home/sgusev/worktrees/minlp-campaign-report')
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
O=R/'report/data/jc07-bt04-theory'
EXPECTED='6782b78df99994eb63873cffedcf50d84d15c9c4796e7105b7f68d37acf97bb6'
HEAD='977bc55b0fdd7d724a2b17605525b12b52a94a2b'
def sha(data):return hashlib.sha256(data).hexdigest()
def read(p):return json.loads(p.read_text())
def git(spec,repo=R):return subprocess.check_output(['git','show',spec],cwd=repo)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()==HEAD
mp=O/'publication-inputs.json';assert sha(mp.read_bytes())==EXPECTED
m=read(mp);files=dict(m['files']);files[str(mp.relative_to(R))]=EXPECTED
for p,h in files.items():assert sha((R/p).read_bytes())==h,p
index={}
for record in subprocess.check_output(['git','ls-files','-s','-z'],cwd=R).split(b'\0'):
    if record:
        fields,path=record.split(b'\t',1);mode,oid,stage=fields.decode().split();assert stage=='0'
        index[path.decode()]=oid
for p in files:
    data=(R/p).read_bytes();assert index[p]==hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(),p
staged={x for x in subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).decode().split('\0') if x}
assert staged==set(files) and len(staged)==326
prot=read(B/'preserved-worktree.json')['files'];assert len(prot)==476 and not staged&set(prot)
assert all(sha((R/p).read_bytes())==h for p,h in prot.items())
changed_existing=set(subprocess.check_output(['git','diff','--cached','--diff-filter=M','--name-only'],cwd=R).decode().splitlines())
assert changed_existing=={'report/main.pdf','report/main.tex','report/README.md','report/chapters/development-status.tex','report/data/measured-topic-extension/tranche.json','report/tools/measured_extension.py','report/tools/README.md'}
for p in ['report/data/campaign-execution/topic-map.json','report/data/campaign-execution/current-source-chapters.json','report/data/campaign-decisions/measured-decisions.json','report/decisions.csv','report/tools/source_history.py']:
    assert (R/p).read_bytes()==git(HEAD+':'+p),p
assert not (R/'report/data/source-history/revisions.json').exists()
assert re.search(r'(?m)^HISTORY_SHA256\s*=\s*None', (R/'report/tools/source_history.py').read_text())
tranche=read(R/'report/data/measured-topic-extension/tranche.json');prior=json.loads(git(HEAD+':report/data/measured-topic-extension/tranche.json'))
assert tranche['admissions']==prior['admissions'] and tranche['authority']==prior['authority']
assert tranche['pending'][:-2]==prior['pending']
assert tranche['pending'][-2:]==[
 {'topic_id':'jc07-budget-star-support','solvers':{'discopt':'deferred','scip':'deferred'}},
 {'topic_id':'bt04-pform-batch-screens','solvers':{'discopt':'deferred','scip':'deferred'}}]
tp=sha((R/'report/data/measured-topic-extension/tranche.json').read_bytes())
assert tp=='5a432553fa2d10b4de137ae51c60d0a2b77d698efa13177bca9f74186da39a47'
new=(R/'report/tools/measured_extension.py').read_text();old=git(HEAD+':report/tools/measured_extension.py').decode()
assert re.sub(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]+'",'',new)==re.sub(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]+'",'',old)
inventory=read(O/'copy-omission-manifest.json');counts=collections.Counter();gitcache={}
for item in inventory['files']:
    source=Path(item['source']).read_bytes();assert len(source)==item['source_bytes'] and sha(source)==item['source_sha256']
    action=item['action'];counts[action]+=1
    if action in ['copy','gzip']:
        payload=(R/item['destination']).read_bytes();assert len(payload)==item['payload_bytes'] and sha(payload)==item['payload_sha256']
        assert (gzip.decompress(payload) if action=='gzip' else payload)==source
    elif action=='reference':
        key=(item['reference_repository'],item['reference_commit'],item['reference_path'])
        if key not in gitcache:gitcache[key]=git(key[1]+':'+key[2],Path(key[0]))
        assert gitcache[key]==source
    else:
        assert action=='omit' and item['source_relative'] in ['standalone.pdf','standalone.aux','standalone.out','report-driver.pdf','report-driver.aux','report-driver.out']
assert len(inventory['files'])==420 and dict(counts)=={'copy':271,'reference':136,'gzip':7,'omit':6}
scientific=0;reviewers=[];extra_artifacts=0
for folder,sealname,key,leaf in [('budget-star-support','FINAL-SEAL.json','fresh_independent_entire_final_reviews','report-component.tex'),('pform-batch-screens','seal.json','final_entire_packet_reviews','bt04.tex')]:
    p=B/'theory'/folder;cm=p/'content-manifest.json';content=read(cm);seal=read(p/sealname)
    assert (R/f'report/chapters/evidence/{folder}.tex').read_bytes()==(p/leaf).read_bytes()
    for e in content['files']:
        raw=(p/e['path']).read_bytes();assert sha(raw)==e['sha256'] and len(raw)==e['bytes'];scientific+=1
    for rev in seal[key]:
        assert rev['verdict']=='PASS' and rev['model']=='gpt-6.1-sol';reviewers.append(rev['identity'])
        for label in ['receipt','report']:
            e=rev[label];assert sha((p/e['path']).read_bytes())==e['sha256']
        receipt=read(p/rev['receipt']['path'])
        binding=receipt.get('manifest_sha256',receipt.get('target_manifest_sha256',receipt.get('content_manifest_sha256',receipt.get('binding',{}).get('sha256'))))
        assert binding==sha(cm.read_bytes())
    assert seal['ready_for_code'] is False and seal['ready_for_implementation'] is False
    if folder=='budget-star-support':
        for e in read(p/'final-artifacts-manifest.json')['files']:
            raw=(p/e['path']).read_bytes();assert sha(raw)==e['sha256'] and len(raw)==e['bytes'];extra_artifacts+=1
    else:
        for e in read(p/'source-manifest.json'):
            if 'snapshot' in e:
                raw=(p/e['snapshot']).read_bytes();assert sha(raw)==e['sha256'] and len(raw)==e['bytes'];extra_artifacts+=1
                origin=e['origin']
                match=re.match(r'([\w-]+)@([0-9a-f]{40}):(.*)',origin)
                if match:assert git(match[2]+':'+match[3],Path('/home/sgusev/repo')/match[1])==raw
            elif 'sha256' in e:
                q=Path(e['origin']);assert sha(q.read_bytes())==e['sha256'] and q.stat().st_size==e['bytes'];extra_artifacts+=1
assert scientific==366 and len(set(reviewers))==4
canonical=read(R/'report/data/combined-next-integration/publication-inputs.json')['canonical_files']
assert len(canonical)==20
for p,h in canonical.items():assert sha((R/p).read_bytes())==sha(git(HEAD+':'+p))==h,p
checks=read(O/'validation/actual-check.json')
assert checks['current']['documents']['main']=={'topics':22,'solver_features':43,'current_recommendations':43,'on':13,'off':30}
assert checks['documents']['main']['reachable_tex_files']==682 and checks['documents']['main']['unique_labels']==701
for n,count in [('admission',19),('history',19),('impact',4)]:
    log=(O/'validation'/f'{n}-tests.log').read_text();assert f'Ran {count} tests' in log and log.rstrip().endswith('OK')
result={'status':'PASS','manifest_sha256':EXPECTED,'frozen_staged_paths':326,'protected_unchanged_unstaged':476,'inventory_entries':420,'actions':dict(counts),'immutable_reference_objects':len(gitcache),'scientific_bindings':scientific,'reviewer_identities':reviewers,'extra_seal_source_artifact_bindings':extra_artifacts,'old_canonical_Git_blobs_unchanged':20,'existing_modified_paths':sorted(changed_existing),'validator_change':'one tranche pin only','new_performance_admissions':0,'new_pending_topics':2,'source_history_successors':0,'counts':checks['current']['documents']['main'],'actual_PDF_sha256':sha((R/'report/main.pdf').read_bytes()),'parent_tests_inspected':42}
Path('/tmp/jc07-bt04-actual-b-integrity.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
