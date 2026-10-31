from pathlib import Path
import hashlib,json,subprocess,datetime,re

P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/passive-mixed-port-gas')
B=P.parents[1]
O=B/'dc10-root-intake-20261031/independent'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
checks=[]
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ck(name,value,detail=None):
    checks.append({'check':name,'pass':bool(value),'detail':detail})
    if not value:raise AssertionError(name)
def read(n):return json.loads((P/n).read_text())
def save(n,x):(O/n).write_text(json.dumps(x,indent=2)+'\n')
inputs={}
for f in sorted(P.rglob('*')):
    if f.is_file():inputs[str(f.relative_to(P))]={'bytes':f.stat().st_size,'sha256':h(f)}
save('packet-input-inventory.json',inputs)

seal=read('SEAL.json');manifest=read('manifest.json');content=read('content-manifest.json');target=read('review-target.json')
ck('final manifest seal',h(P/'manifest.json')==seal['manifest_sha256'])
ck('review target seal',h(P/'review-target.json')==seal['review_target_sha256'])
ck('content manifest target',h(P/'content-manifest.json')==target['content_manifest_sha256'])
for name,m in [('manifest.json',manifest),('content-manifest.json',content)]:
    seen=set()
    for entry in m['files']:
        n=entry['path'];ck(name+' unique path '+n,n not in seen);seen.add(n)
        q=P/n
        ck(name+' safe path '+n,q.resolve().is_relative_to(P.resolve()))
        ck(name+' bytes '+n,q.stat().st_size==entry['bytes'])
        ck(name+' hash '+n,h(q)==entry['sha256'])
    ck(name+' reported count',len(seen)==(193 if name=='manifest.json' else 129))
listed={x['path'] for x in manifest['files']}
ck('complete outer coverage',set(inputs)==listed|{'manifest.json','SEAL.json'}, {'physical':len(inputs),'manifest':len(listed)})
for entry in target['primary']:
    q=P/entry['path'];ck('target primary '+entry['path'],q.stat().st_size==entry['bytes'] and h(q)==entry['sha256'])
for who in ['A','B']:
    q=P/'reviews'/who/'review.json';v=json.loads(q.read_text())
    ck('review '+who+' seal',h(q)==seal['reviews'][who])
    ck('review '+who+' ACCEPT independent complete',v['verdict']=='ACCEPT' and v['independent_non_author'] and v['complete_scoped_review'])
    ck('review '+who+' identical final target',v['review_target_sha256']==h(P/'review-target.json'))
    ck('review '+who+' no code or speed release',v['ready_for_code'] is False and v['report_integration_pending'] is True and v['native_speed_established'] is False)

receipts=read('inputs/receipts.json');ck('29 full input receipts',len(receipts)==29)
trees={}
for receipt in receipts:
    n=receipt['copy'];q=P/n
    ck('receipt byte '+n,q.stat().st_size==receipt['bytes'])
    ck('receipt hash '+n,h(q)==receipt['sha256'])
    if 'tree' in receipt:
        entries={}
        for line in q.read_text().splitlines():
            meta,path=line.split('\t',1);mode,kind,oid=meta.split();entries[path]=(mode,kind,oid)
        trees[n]=(receipt,entries)
    if 'blob' in receipt:
        data=q.read_bytes();blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        ck('git blob '+n,blob==receipt['blob'])
blobs=0
for receipt in receipts:
    if 'blob' not in receipt:continue
    blobs+=1;origin=receipt['origin'];revpath=origin.split('@',1)[1];revision,path=revpath.split(':',1)
    hits=[entries[path] for tr,entries in trees.values() if revision in tr['origin'] and path in entries]
    ck('blob tree membership '+receipt['copy'],len(hits)==1 and hits[0][1]=='blob' and hits[0][2]==receipt['blob'])
ck('15 selected complete Git blobs',blobs==15)

def tree_oid(entries):
    root={}
    for path,meta in entries.items():
        cur=root;parts=path.split('/')
        for part in parts[:-1]:cur=cur.setdefault(part,{})
        cur[parts[-1]]=meta
    def rec(node):
        records=[]
        for name,v in node.items():
            if isinstance(v,dict):mode,oid='40000',rec(v);key=name+'/'
            else:mode,kind,oid=v;key=name
            records.append((key.encode(),mode.encode()+b' '+name.encode()+b'\0'+bytes.fromhex(oid)))
        body=b''.join(data for _,data in sorted(records))
        return hashlib.sha1(b'tree '+str(len(body)).encode()+b'\0'+body).hexdigest()
    return rec(root)
tree_results=[]
for n,(receipt,entries) in trees.items():
    actual=tree_oid(entries);ck('complete captured tree root '+n,actual==receipt['tree'])
    tree_results.append({'path':n,'entries':len(entries),'tree':actual})
save('source-authentication.json',{'receipts':len(receipts),'git_blobs':blobs,'trees':tree_results})

fixtures=read('fixtures.json');results=read('results/checker.json');constructed=read('results/constructed-states.json')
ck('21 complete fixtures/results',len(fixtures)==len(results['fixtures'])==21)
ck('fixture result IDs', [x['id'] for x in fixtures]==[x['id'] for x in results['fixtures']])
for f,x in zip(fixtures,results['fixtures']):ck('fixture expected '+f['id'],f['expected']==x['result']['status'])
ck('scalar and square root counts',results['cubic_pairs']==361 and results['sqrt_enclosures']==2337)
ck('90 constructed cases',constructed['status']=='PASS' and constructed['cases']==len(constructed['records'])==90)
ck('no native evidence misclaimed',results['native_execution'] is False)
for who in ['A','B']:
    base=P/'reviews'/who
    if who=='A':base=base/'final'
    for n in ['checker.json','constructed-states.json']:
        ck('review '+who+' retained replay '+n,h(base/'results'/n)==h(P/'results'/n))
rejection=read('reviews/A/round1/review.json')
ck('rejected alias finding retained',rejection['verdict']=='REJECT' and rejection['theorem_change_required'] is False)
ck('prior target distinct',rejection['review_target_sha256']!=h(P/'review-target.json'))
checker=(P/'checker.py').read_text()
ck('canonical string ID check precedes conversion',checker.index('k==str(int(k))')<checker.index('B={int(k)'))
ck('conditional residual status remains unresolved',"status='ENCLOSED_PASSIVE_STATE' if mode=='comparison' and contained else 'UNRESOLVED'" in checker)
ck('comparison retains unconditional bracket',"if mode=='residual':p=clipped" in checker)

proc=subprocess.run(['pdftotext','-layout',str(P/'report-ready.pdf'),str(O/'fresh-pdf-text.txt')],capture_output=True,text=True)
(O/'pdftotext.stderr').write_text(proc.stderr)
ck('fresh PDF text extraction',proc.returncode==0)
ck('fresh PDF text matches sealed readback',(O/'fresh-pdf-text.txt').read_bytes()==(P/'readback/report-ready.txt').read_bytes())
tex=(P/'report-ready.tex').read_bytes();start=tex.index(b'\\maketitle')+len(b'\\maketitle');end=tex.rindex(b'\\end{document}')
body=tex[start:end]
(O/'exact-article-body.tex').write_bytes(body)
labels=re.findall(rb'\\label\{([^}]+)\}',body);anchors=re.findall(rb'\\hypertarget\{([^}]+)\}',body)
save('body-extraction.json',{'source_sha256':h(P/'report-ready.tex'),'start_byte':start,'end_byte_exclusive':end,'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'labels':[x.decode() for x in labels],'hypertargets':[x.decode() for x in anchors],'normalization':'none; exact byte slice after maketitle and before end document','caveats':['full Pandoc article preamble must not be imported into main document','namespace generic labels/anchors and corresponding references with a local wrapper','article section/subsection levels need a local display wrapper under the new report chapter','retain private-packet status and old report revision as historical text; annotate current integration outside immutable body','main report needs longtable/booktabs/array/calc and tightlist; verify affected actual preamble and layout']})

protected=json.loads((B/'preserved-worktree.json').read_text())['files']
ck('476 protected original entries',len(protected)==476)
staged=subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z'])
staged_names=set(staged.decode().split('\0'))
for n,want in protected.items():
    ck('protected hash '+n,h(R/n)==want)
    ck('protected UNSTAGED '+n,n not in staged_names)
(O/'initial-index-paths.bin').write_bytes(staged)
ck('index paths unchanged',subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z'])==staged)
for n,v in inputs.items():ck('input stable '+n,h(P/n)==v['sha256'])
save('checks.json',{'status':'PASS','count':len(checks),'checks':checks})
save('audit-summary.json',{'status':'PASS','checks':len(checks),'physical_packet_files':len(inputs),'outer_manifest_members':len(manifest['files']),'content_members':len(content['files']),'full_input_receipts':len(receipts),'selected_git_blobs':blobs,'complete_captured_tree_roots':len(trees),'fixtures':len(fixtures),'constructed_cases':constructed['cases'],'protected_exact_UNSTAGED':len(protected),'native_execution':False,'saved_program_execution':False,'SOURCE_or_DATA_or_whole_report_vote':False,'ready_for_code':False,'report_integration_pending':True,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat()})
print(json.dumps(json.loads((O/'audit-summary.json').read_text())))
