from pathlib import Path
import collections, datetime, gzip, hashlib, json, shutil, subprocess

BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030')
ACTUAL=Path('/home/sgusev/worktrees/minlp-campaign-report')
OUT=BASE/'jc07-bt04-report-proposal'
PROPOSED=OUT/'proposed'
PIN='977bc55b0fdd7d724a2b17605525b12b52a94a2b'
DATA='report/data/jc07-bt04-theory'
SPECS=[('jc07','budget-star-support','report-component.tex','budget-star-support','One-resource budget-star support: reviewed source deferral'),('bt04','pform-batch-screens','bt04.tex','pform-batch-screens','Direct P-form singleton screens: reviewed source deferral')]
def sha(data):return hashlib.sha256(data).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
def write(rel,data):
    p=PROPOSED/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data if isinstance(data,bytes) else data.encode());return p
def validate_manifest(root,path,key='path'):
    d=json.loads(path.read_text());entries=d['files'] if isinstance(d,dict) else d
    count=0
    for e in entries:
        rel=e.get(key)
        if rel:
            p=root/rel;assert p.is_file(),p;data=p.read_bytes();assert sha(data)==e['sha256'],p
            assert len(data)==e['bytes'],p;count+=1
    return count

OUT.mkdir(parents=True,exist_ok=True)
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ACTUAL).decode().strip()==PIN
protected=json.loads((BASE/'preserved-worktree.json').read_text())['files']
assert len(protected)==476 and all(sha((ACTUAL/p).read_bytes())==h for p,h in protected.items())
tree=subprocess.check_output(['git','ls-tree','-r','-z',PIN],cwd=ACTUAL)
objects=collections.defaultdict(list)
for row in tree.split(b'\0'):
    if row:
        meta,path=row.split(b'\t',1);mode,kind,oid=meta.decode().split()
        if kind=='blob':objects[oid].append(path.decode())
for oid in objects:objects[oid].sort(key=lambda x:(not x.startswith('report/data/'),len(x),x))

inventory=[];bindings=[];chapter_paths=[]
for topic,dirname,leaf,slug,title in SPECS:
    srcroot=BASE/'theory'/dirname
    count=validate_manifest(srcroot,srcroot/'content-manifest.json')
    if topic=='jc07':
        assert count==274
        assert validate_manifest(srcroot,srcroot/'final-artifacts-manifest.json')==308
        sealfile='FINAL-SEAL.json';seal=json.loads((srcroot/sealfile).read_text())
        rs=seal['fresh_independent_entire_final_reviews']
        manifestsha=seal['scientific_manifest']['sha256']
        assert validate_manifest(srcroot,srcroot/'inputs-manifest.json')==61
    else:
        assert count==92
        assert validate_manifest(srcroot,srcroot/'source-manifest.json','snapshot')==63
        sealfile='seal.json';seal=json.loads((srcroot/sealfile).read_text());rs=seal['final_entire_packet_reviews'];manifestsha=seal['content_manifest']['sha256']
        external=[e for e in json.loads((srcroot/'source-manifest.json').read_text()) if e.get('role')=='external baseline artifact, not copied']
        assert len(external)==1 and sha(Path(external[0]['origin']).read_bytes())==external[0]['sha256']
    assert sha((srcroot/'content-manifest.json').read_bytes())==manifestsha
    assert len(rs)==2 and all(r['verdict']=='PASS' for r in rs)
    for r in rs:
        for key in ['receipt','report']:
            p=srcroot/r[key]['path'];assert sha(p.read_bytes())==r[key]['sha256']
        receipt=json.loads((srcroot/r['receipt']['path']).read_text())
        assert receipt['verdict']=='PASS'
        accepted_bindings=[receipt.get(k) for k in ['manifest_sha256','target_manifest_sha256','content_manifest_sha256']]
        accepted_bindings.extend(v for k,v in receipt.get('binding',{}).items() if 'sha256' in k)
        assert manifestsha in accepted_bindings,(topic,r['receipt']['path'])
    bindings.append({'topic':topic.upper(),'original_directory':str(srcroot),'content_files':count,'content_manifest_sha256':manifestsha,'seal':{'path':sealfile,'sha256':sha((srcroot/sealfile).read_bytes())},'reviews':rs,'ready_for_code':False,'source_cost':'DEFERRED for both solvers; JC07 preserves a separate two-type lower-only diagnostic lead.' if topic=='jc07' else 'DEFERRED for both solvers; no admitted complete live state or native witness.'})
    for p in sorted(srcroot.rglob('*')):
        if not p.is_file() or '__pycache__' in p.parts:continue
        rel=str(p.relative_to(srcroot));data=p.read_bytes();h=sha(data)
        e={'packet':topic,'source':str(p),'source_relative':rel,'source_bytes':len(data),'source_sha256':h}
        if rel in ['standalone.pdf','standalone.aux','standalone.out','report-driver.pdf','report-driver.aux','report-driver.out']:
            e.update(action='omit',reason='Reproducible standalone compiled PDF/LaTeX auxiliary; complete original TeX/build log/readback remains inventoried. ROOT builds the actual integrated report. This is not a scientific calculator .out omission.')
        else:
            oid=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            if oid in objects:
                target=objects[oid][0];gitdata=subprocess.check_output(['git','show',PIN+':'+target],cwd=ACTUAL);assert gitdata==data
                e.update(action='reference',reference_commit=PIN,reference_repository=str(ACTUAL),reference_path=target,reference_git_blob=oid,reason='Exact byte-identical already-published immutable Git blob; use this commit rather than a mutable live file.')
            else:
                dest=f'{DATA}/packets/{topic}/{rel}'
                if len(data)>180000 and p.suffix in ['.json','.py','.c','.cpp','.rs','.txt','.log','.md','.lp','.osil']:
                    payload=gzip.compress(data,compresslevel=9,mtime=0);dest+='.gz';assert gzip.decompress(payload)==data
                    e.update(action='gzip',destination=dest,payload_sha256=sha(payload),payload_bytes=len(payload),encoding='gzip');write(dest,payload)
                else:
                    e.update(action='copy',destination=dest,payload_sha256=h,payload_bytes=len(data),encoding='identity');write(dest,data)
        inventory.append(e)
    leafpath=f'report/chapters/evidence/{slug}.tex';write(leafpath,(srcroot/leaf).read_bytes())
    chapter=f'report/chapters/{slug}.tex'
    intro=('''The original report component below is preserved byte for byte. It proves the stated support reduction and retains a valid two-type diagonal lower-only lead. The capped one-type proposal is deferred for both solvers: an early-query violation does not qualify final post-default efficacy, auxiliary publication or total solve-work savings. Original attainer absence does not invalidate the proved lower-only contract.''' if topic=='jc07' else '''The original report component below is preserved byte for byte. It proves the fixed-input circulation and physical-forest singleton contracts. The authenticated lee2 graph is cyclic; the forest batch does not apply to it. Neither solver supplied a complete admitted live state or native witness, so both source/cost gates remain deferred. An objective ceiling alone is not an endpoint certificate.''')
    wrapper='\\chapter{'+title+'}\n\\label{chap:'+slug+'}\n\n'+intro+'\n\nThis UNMEASURED chapter adds no measured topic, implementation, recommendation or ledger event. The original sealed readiness and pre-integration wording describe their dated packet checkpoint; actual report approval and any later native release are separate. Production implementation and feature measurements remain \\textbf{NOT STARTED}. Complete source, checking, adverse-evidence and final-review identities are inventoried at \\path{data/jc07-bt04-theory/copy-omission-manifest.json}.\n\n\\begingroup\n\\sloppy\n\\input{chapters/evidence/'+slug+'}\n\\endgroup\n'
    write(chapter,wrapper);chapter_paths.append(chapter)

counts=dict(collections.Counter(e['action'] for e in inventory))
dump(PROPOSED/DATA/'copy-omission-manifest.json',{'schema':1,'scope':'Every non-cache original file in both completed packets. Exact already-published Git objects are references; large text payloads have reversible deterministic gzip; only six standalone compiled artifacts are omitted. No scientific program was rerun.','packets':bindings,'files':inventory,'actions':counts,'relocation_limit':'Original packet scripts retain their original absolute paths and external baseline dependencies. This publication is complete scientific evidence or explicit immutable references, not a relocatable native replay environment.'})
dump(PROPOSED/DATA/'packet-bindings.json',{'schema':1,'packets':bindings,'actual_report_gate':'ROOT actual application, build/readback and two fresh whole-actual integration reviews remain pending.','ready_for_code':False,'new_measurements':0,'counts_unchanged':{'main_topics':22,'main_implementations':43,'on':13,'off':30,'theory_families':45}})

snippet='\n'.join('\\include{'+p.removeprefix('report/').removesuffix('.tex')+'}' for p in chapter_paths)+'\n'
(OUT/'main-insertion.tex').write_text(snippet)
preamble=(ACTUAL/'report/main.tex').read_text().split('\\begin{document}')[0]
(PROPOSED/'report/standalone.tex').write_text(preamble+'\\begin{document}\n'+snippet+'\\end{document}\n')
dump(OUT/'pending-entries.json',{'planning_only':True,'entries':[{'topic_id':'jc07-budget-star-support','solvers':{'discopt':'deferred','scip':'deferred'}},{'topic_id':'bt04-pform-batch-screens','solvers':{'discopt':'deferred','scip':'deferred'}}],'authority':'ROOT may add these pending entries with an explicitly renewed descriptor pin after actual integration reviews. No performance advice/count or source-history successor is implied.'})
dump(OUT/'application-inputs.json',{'required_report_commit':PIN,'main_tex_preimage_sha256':sha((ACTUAL/'report/main.tex').read_bytes()),'insert_before':'\\appendix','insertion':snippet,'protected_files_unchanged':476,'original_packet_file_hashes_unchanged':True,'packet_file_count':len(inventory),'inventory_actions':counts,'packet_bindings':bindings})
print(json.dumps({'original_files':len(inventory),'actions':counts,'proposal_input_files':len([p for p in PROPOSED.rglob('*') if p.is_file()]),'proposal_payload_bytes':sum(p.stat().st_size for p in PROPOSED.rglob('*') if p.is_file()),'all_source_seals_and_reviews':'PASS','shared_writes':0}))
