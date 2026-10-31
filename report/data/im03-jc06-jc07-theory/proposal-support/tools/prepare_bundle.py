#!/usr/bin/env python3
"""Prepare this isolated proposal. Writes only below its own bundle root.
No checker/capture imports, solver execution, report application or remote access.
"""
import collections, gzip, hashlib, json, pathlib, subprocess

OUT=pathlib.Path(__file__).resolve().parents[1]
EXPECTED=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im03-jc06-jc07-proposal')
assert OUT==EXPECTED, 'This preparation script is scoped to its original owned output root.'
BASE=OUT.parent
REPO=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
COMMIT='9b332a9fed93a04c11213296581c923cbefb78e5'
PREFIX='report/data/im03-jc06-jc07-theory'
DATA=OUT/'proposed'/PREFIX
DATA.mkdir(parents=True,exist_ok=True)

def sha(b):return hashlib.sha256(b).hexdigest()
def write(p,b):
 p=OUT/p if not isinstance(p,pathlib.Path) else p
 assert p.resolve().is_relative_to(OUT),p
 p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def js(p,d):write(p,(json.dumps(d,indent=2,ensure_ascii=False)+'\n').encode())
def desc(b):return {'sha256':sha(b),'bytes':len(b)}
def git(*args):return subprocess.check_output(['git','-C',str(REPO),*args])
def records(m):
 fs=m['files']
 return fs if isinstance(fs,list) else [dict(path=k,sha256=v) for k,v in fs.items()]
def verify_manifest(p):
 d=json.loads(p.read_bytes());rs=records(d)
 for r in rs:
  b=(p.parent/r['path']).read_bytes();assert sha(b)==r['sha256'],(p,r)
  if 'bytes'in r:assert len(b)==r['bytes'],(p,r)
 return dict(path=str(p.relative_to(BASE)),**desc(p.read_bytes()),files_verified=len(rs),unlisted_current_files=sorted(str(x.relative_to(p.parent)) for x in p.parent.rglob('*') if x.is_file() and str(x.relative_to(p.parent)) not in {r['path'] for r in rs}))

# Build a byte-identity index of published blobs. Local paths are never publication refs.
tree=[]
for line in git('ls-tree','-r','-l',COMMIT).decode().splitlines():
 meta,path=line.split('\t',1);mode,typ,oid,size=meta.split()
 if typ=='blob':tree.append((path,oid,int(size)))
rawmap={}
for path,oid,size in sorted(tree):rawmap.setdefault(oid,(path,size))
gzmap={}
gzrows=sorted((path,oid,size) for path,oid,size in tree if path.endswith('.gz'))
# --batch reads immutable objects in one read-only Git process, then checks every byte count.
proc=subprocess.run(['git','-C',str(REPO),'cat-file','--batch'],input=''.join(oid+'\n' for path,oid,size in gzrows).encode(),stdout=subprocess.PIPE,check=True)
pos=0
for path,oid,size in gzrows:
 end=proc.stdout.index(b'\n',pos);header=proc.stdout[pos:end].decode().split();assert header==[oid,'blob',str(size)]
 stored=proc.stdout[end+1:end+1+size];assert proc.stdout[end+1+size:end+2+size]==b'\n';pos=end+2+size
 try:b=gzip.decompress(stored)
 except (gzip.BadGzipFile,EOFError):continue
 gzmap.setdefault(sha(b),dict(path=path,git_blob_sha1=oid,encoding='gzip',stored_sha256=sha(stored),stored_bytes=size,uncompressed_bytes=len(b)))
assert pos==len(proc.stdout)

PACKETS=[
 ('IM03','theory/concave-resource-projections',['payload-manifest.json','final-manifest.json']),
 ('JC06','theory/low-resource-rank-products',['content-manifest.json','inputs-manifest.json','final-artifacts-manifest.json']),
 ('JC07-diagnostic','diagnostics/jc07-diagonal-post-default',['content-manifest.json','final-artifacts-manifest.json'])]
all_manifest_rows=[];packet_summaries=[];auth=[];before={};storage=collections.Counter()
for ident,local,manifests in PACKETS:
 src=BASE/local
 auth.extend(verify_manifest(src/m) for m in manifests)
 rows=[]
 for p in sorted(x for x in src.rglob('*') if x.is_file()):
  rel=str(p.relative_to(src));b=p.read_bytes();h=sha(b);before[local+'/'+rel]=h
  row=dict(path=rel,**desc(b))
  oid=hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
  # Authored leaves always have new physical, byte-identical copies for TeX inclusion.
  if rel!='report-theory.tex' and oid in rawmap:
   path,size=rawmap[oid];assert size==len(b)
   row['storage']=dict(kind='published-git-reference',repository='https://github.com/sergey-gusev94/minlp-bench',commit=COMMIT,path=path,git_blob_sha1=oid,encoding='identity')
  elif rel!='report-theory.tex' and h in gzmap:
   ref=gzmap[h];assert ref['uncompressed_bytes']==len(b)
   row['storage']=dict(kind='published-git-reference',repository='https://github.com/sergey-gusev94/minlp-bench',commit=COMMIT,**ref)
  else:
   target=f'{PREFIX}/packets/{ident}/{rel}';encoded=b;encoding='identity'
   try:b.decode('utf-8');istext=b'\0' not in b
   except UnicodeDecodeError:istext=False
   if len(b)>100000 and istext:
    encoded=gzip.compress(b,compresslevel=9,mtime=0);target+='.gz';encoding='gzip'
   write(OUT/'proposed'/target,encoded)
   row['storage']=dict(kind='new-copy',path=target,encoding=encoding,stored_sha256=sha(encoded),stored_bytes=len(encoded))
  storage[row['storage']['kind']]+=1
  rows.append(row)
 complete=dict(schema=1,packet=ident,original_local_root=str(src),original_local_root_role='local immutable intake; not a publication reference',coverage='EVERY original regular file, including historical variants, failures, final reviews, build products, manifests and seals',files=len(rows),original_bytes=sum(r['bytes'] for r in rows),omissions=[],entries=rows)
 path=DATA/f'{ident}-complete-packet-manifest.json';js(path,complete)
 all_manifest_rows.append(dict(packet=ident,path=f'{PREFIX}/{path.name}',**desc(path.read_bytes())))
 packet_summaries.append(dict(packet=ident,files=len(rows),original_bytes=complete['original_bytes'],storage=dict(collections.Counter(r['storage']['kind'] for r in rows)),manifest=all_manifest_rows[-1]))

# Authenticate final seals and exact complete-packet review receipts without executing their programs.
review_auth=[]
p=BASE/PACKETS[0][1];seal=json.loads((p/'seal.json').read_bytes());ready=json.loads((p/'readiness.json').read_bytes())
for key in ['payload','final_manifest','readiness']:
 r=seal[key];assert desc((p/r['path']).read_bytes())=={k:r[k] for k in ['sha256','bytes']}
for r in ready['independent_final_reviews']:
 assert r['verdict']=='PASS' and r['payload_manifest_sha256']==seal['payload']['sha256']
 for key in ['review_json','review_md']:
  q=r[key];assert desc((p/q['path']).read_bytes())=={k:q[k] for k in ['sha256','bytes']}
 receipt=json.loads((p/r['review_json']['path']).read_bytes());assert receipt['verdict']=='PASS' and receipt['payload_manifest_sha256']==seal['payload']['sha256']
 review_auth.append(dict(packet='IM03',reviewer=r['reviewer'],verdict='PASS',payload_manifest_sha256=seal['payload']['sha256'],receipt=r['review_json'],report=r['review_md']))
p=BASE/PACKETS[1][1];seal=json.loads((p/'FINAL-SEAL.json').read_bytes())
for key in ['content_manifest','readiness']:
 r=seal[key];assert desc((p/r['path']).read_bytes())=={k:r[k] for k in ['sha256','bytes']}
for r in seal['reviews']:
 for key in ['receipt','report']:
  q=r[key];assert desc((p/q['path']).read_bytes())=={k:q[k] for k in ['sha256','bytes']}
 receipt=json.loads((p/r['receipt']['path']).read_bytes());assert receipt['status']=='PASS' and receipt['independent'] is True and receipt['content_manifest_sha256']==seal['content_manifest']['sha256'] and receipt['review_sha256']==r['report']['sha256']
 review_auth.append(dict(packet='JC06',reviewer=receipt['reviewer'],verdict='PASS',payload_manifest_sha256=seal['content_manifest']['sha256'],receipt=r['receipt'],report=r['report']))
p=BASE/PACKETS[2][1];seal=json.loads((p/'FINAL-SEAL.json').read_bytes())
for key in ['scientific_manifest','final_artifacts_manifest']:
 r=seal[key];assert sha((p/r['path']).read_bytes())==r['sha256']
for r in seal['fresh_independent_entire_final_reviews']:
 for key in ['receipt','report']:
  q=r[key];assert sha((p/q['path']).read_bytes())==q['sha256']
 receipt=json.loads((p/r['receipt']['path']).read_bytes());assert receipt['verdict']=='PASS' and receipt['content_manifest_sha256']==seal['scientific_manifest']['sha256'] and receipt['review_sha256']==r['report']['sha256']
 review_auth.append(dict(packet='JC07-diagnostic',reviewer=r['identity'],verdict='PASS',payload_manifest_sha256=seal['scientific_manifest']['sha256'],receipt=r['receipt'],report=r['report']))
js(DATA/'original-authentication.json',dict(status='PASS',method='Direct SHA256/size verification only; no frozen checker/capture or native process executed',manifests=auth,final_whole_packet_reviews=review_auth,review_count=6,proposal_author_is_independent_reviewer=False))
js(DATA/'complete-packet-index.json',dict(schema=1,total_original_files=len(before),total_original_bytes=sum(x['original_bytes'] for x in packet_summaries),packets=packet_summaries,storage=dict(storage),omissions=[]))
js(OUT/'evidence/source-packets-before.json',dict(files=before))

# Inventory the protected local bytes only as custody; never describe them as all published.
custody=BASE/'preserved-worktree.json';assert sha(custody.read_bytes())=='3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4'
d=json.loads(custody.read_bytes());assert len(d['files'])==476
for rel,h in d['files'].items():assert sha((pathlib.Path(d['root'])/rel).read_bytes())==h,rel
write(DATA/'custody/preserved-worktree.json',custody.read_bytes())
js(DATA/'custody/receipt-before.json',dict(status='PASS',role='476 local protected bytes, not proof of publication',inventory_sha256=sha(custody.read_bytes()),verified_files=476,modified=False))

# Current publication binding uses immutable Git objects, plus supplied local receipt as custody.
current=dict(schema=1,repository='https://github.com/sergey-gusev94/minlp-bench',PR='https://github.com/sergey-gusev94/minlp-bench/pull/1',commit=COMMIT,PDF=dict(path='report/main.pdf',sha256='6699a9d44cbc333aa184ebf4031d51420ec325d883062ed56c6c08b4b4e60a68',pages=1028),actual_gate=dict(path='report/data/growth-cutoff-r2-integration/root-integration.json',sha256='52615f7c0f2b4204ce9185bdd920a1d27992cbc4d9e442833e5c8f68d59df741'),custody_gate=dict(path='report/data/growth-cutoff-r2-integration/custody-followup/root-closeout.json',sha256='6477c1119bc28ebcbad39bf061e74e681bf946df4b6e1430bdbd7e3c15da8c92'),scope='Prior published report authority; no IM03/JC06/JC07 diagnostic integration or implementation release')
for key in ['PDF','actual_gate','custody_gate']:
 r=current[key];b=git('show',COMMIT+':'+r['path']);assert sha(b)==r['sha256'],key
js(DATA/'current-publication.json',current)
write(DATA/'custody/prior-published-verification.json',(BASE/'report-batch-next/published-verification.json').read_bytes())

# Exact original context files are retained for ROOT preimage review.
context=['PROTOCOL.md','README.md','report/README.md','report/tools/README.md','report/main.tex','report/chapters/budget-star-support.tex','report/data/measured-topic-extension/tranche.json','report/tools/measured_extension.py','report/chapters/evidence/current-work-remaining.tex','report/data/growth-cutoff-r2-integration/work-remaining.json']
preimages=[]
for rel in context:
 b=git('show',COMMIT+':'+rel)
 assert (REPO/rel).read_bytes()==b,rel
 p=OUT/'preimages'/rel;write(p,b);preimages.append(dict(path=rel,preimage='preimages/'+rel,commit=COMMIT,**desc(b)))
js(OUT/'preimages/index.json',dict(schema=1,entries=preimages))

# New chapter wrappers include the authors' exact LaTeX leaves, with fresh unique labels.
common='''This UNMEASURED chapter preserves the complete authored result below byte for
byte. Its earlier publication and pre-integration statements describe the
sealed packet checkpoint. The current proposal is bound to report commit
\\texttt{9b332a9}; actual ROOT integration, full report build/readback and two
fresh reviews remain pending. A separate explicit ROOT release would still
be required for any production work. No measured topic, implementation,
recommendation or ledger event is added. The 45-family inventory and main
22 topics, 43 implementations, 13 ON and 30 OFF remain unchanged.
Complete original files, including failures, old variants, build/readback
records and both final whole-packet reviews, are accounted for in
\\path{data/im03-jc06-jc07-theory/complete-packet-index.json}.
'''
wrappers={
 'report/chapters/concave-resource-projections.tex':r'''\chapter{Continuous concave-resource projections: bounded source deferral}
\label{chap:im03-concave-resource-projections}
'''+common+'''
IM03 is an existing roadmap family. Both solvers remain source/cost deferred:
no official source qualified in the bounded screen. The projection can give
safe coordinate or subset interval hulls; disconnected holes are retained
when an interval hull cannot express them. Native FBBT/OBBT comparison and
recognition, arithmetic and publication costs remain unmeasured.
\\begingroup
\\sloppy
\\input{data/im03-jc06-jc07-theory/packets/IM03/report-theory.tex}
\\endgroup
''',
 'report/chapters/low-resource-rank-products.tex':r'''\chapter{Low-resource-rank product support: source and cost deferral}
\label{chap:jc06-low-resource-rank-products}
'''+common+'''
JC06 is an existing roadmap family. Both solvers remain deferred, with
no qualifying native query or end-to-end consumer cost.
\\begingroup
\\sloppy
\\input{data/im03-jc06-jc07-theory/packets/JC06/report-theory.tex}
\\endgroup
''',
 'report/chapters/late-jc07-diagonal-acquisition.tex':r'''% Append this input to the existing budget-star-support chapter.
\phantomsection
\label{sec:jc07-later-diagonal-acquisition}
\paragraph{Later diagnostic and source gate.}
This later UNMEASURED diagnostic belongs to the existing JC07 budget-star
chapter. It adds no family or measured count and does not duplicate the
generic budget-star theory. The original diagnostic below is unchanged;
its prior-publication statements date its sealed checkpoint. The current
proposal is bound to report commit \texttt{9b332a9}. The exact lower-only
support 6387 survives, while the requested current post-default primal and
live original/square ownership were not acquired. The outcome is
\texttt{ACQUISITION\_DEFERRED}, with both production gates closed and
\texttt{ready\_for\_code=false}. Acquisition limits establish no redundancy,
absence, original optimum, infeasibility or solver-speed conclusion.

Complete diagnostic and antecedent files, final reviews, failed observations
and build/readback history are inventoried in
\path{data/im03-jc06-jc07-theory/complete-packet-index.json}.
Actual ROOT application, full report build/readback and two fresh integrated
reviews remain pending; code release is a separate later decision.
\begingroup
\sloppy
\input{data/im03-jc06-jc07-theory/packets/JC07-diagnostic/report-theory.tex}
\endgroup
'''}
for rel,body in wrappers.items():write(OUT/'proposed'/rel,body.encode())
main=(OUT/'preimages/report/main.tex').read_text();needle='\\include{chapters/pending-book-r2}\n\n\\appendix\n';assert main.count(needle)==1
replacement='\\include{chapters/pending-book-r2}\n\n\\include{chapters/concave-resource-projections}\n\\include{chapters/low-resource-rank-products}\n\n\\appendix\n'
budget=(OUT/'preimages/report/chapters/budget-star-support.tex').read_bytes();append=b'\n% Later bounded acquisition diagnostic; original chapter and theory retained above.\n\\input{chapters/late-jc07-diagonal-acquisition}\n'
insertions=[dict(path='report/main.tex',operation='single-exact-replacement',preimage_sha256=sha(main.encode()),needle=needle,replacement=replacement,expected_postimage_sha256=sha(main.replace(needle,replacement).encode())),dict(path='report/chapters/budget-star-support.tex',operation='append-only',preimage_sha256=sha(budget),append=append.decode(),expected_postimage_sha256=sha(budget+append))]
js(OUT/'insertions.json',dict(schema=1,applied=False,root_application_only=True,insertions=insertions))
js(OUT/'pending-entry-proposals.json',dict(schema=1,proposed_only=True,root_owns_descriptor_pin_and_planning=True,pending=[dict(topic_id='im03-concave-resource-projections',solvers=dict(discopt='deferred',scip='deferred')),dict(topic_id='jc06-low-resource-rank-products',solvers=dict(discopt='deferred',scip='deferred'))],JC07=dict(topic_id='jc07-budget-star-support',action='retain existing entry; append acquisition diagnostic only'),accounting=dict(inventory_families=45,full_current_packets_before=17,full_current_packets_after_ROOT_integration=19,remaining_before=28,remaining_after_ROOT_integration=26,main_measured_topics=22,main_measured_implementations=43,ON=13,OFF=30,new_packets_ready_for_code=False),native_code_release=False))
# Capture previous command failures rather than hiding investigative gaps.
js(OUT/'evidence/preparation-notes.json',dict(scope='Proposal-author investigation only; no scientific checker/native run',preserved_observations=[dict(command='rg ... report/sections ...',exit=2,reason='Current report has no report/sections directory; read actual chapters/main instead.'),dict(command='cat theory/.../source-cost-gates.json from report worktree',exit=1,reason='Wrong working directory; corrected by reading three exact BASE packet paths.'),dict(observation='Large combined documentation listings truncated',correction='Read complete authored development/TeX and final reviews separately; read report instructions in bounded ranges.')]))
js(OUT/'evidence/preparation-summary.json',dict(status='PASS',original_files=len(before),original_bytes=sum(x['original_bytes'] for x in packet_summaries),packet_manifests_verified=7,final_whole_reviews_authenticated=6,storage=dict(storage),original_checkers_rerun=0,native_solves=0,report_application=False,independent_proposal_review=False))
print(json.dumps(dict(status='PASS',files=len(before),storage=dict(storage),packet_manifests=all_manifest_rows),indent=2))
