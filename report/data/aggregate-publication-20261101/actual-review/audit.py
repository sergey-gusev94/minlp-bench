from common import *

def manifest(q):
 x=J(q);fs=x.get('files',x.get('entries'))
 assert fs is not None,(q,list(x))
 items=fs.items() if isinstance(fs,dict) else ((e['path'],e) for e in fs)
 n=0
 for name,e in items:
  p=Path(name);p=p if p.is_absolute() else q.parent/p
  assert not p.is_symlink(),str(p)
  checkbound(p,e);n+=1
 return n
for q,h in [(P.parent/'TASK.md','dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'),(F/'ROOT-next-publication-and-intake-20261101/COMMON.md','6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'),(F/'ROOT-aggregate-evidence-report-application-adoption.json','7273c9a331afa3ceb6172bd3ca194b8ea5718aeedc3028b367f8c4140301464e'),(A/'MANIFEST.json','8c60f04508e9f10f55eab7fba3e348126a81034f203955be1e9e6cc9b4a1ef74')]:
 assert digest(read(q))==h,str(q)
for n in ['HANDOFF.md','APPLICATION.json','GUARDED-APPLICATION.md','CURRENT-REVIEW.md','CUSTODY.json','RECOVERY.md']:read(A/n)
counts={'private':manifest(A/'MANIFEST.json')}
c=J(A/'CUSTODY.json');app=J(A/'APPLICATION.json')
for e in c['verified_manifests']:
 q=Path(e['manifest']['path']);checkbound(q,e['manifest']);counts[str(q)]=manifest(q)
 assert counts[str(q)]==e['members_verified']
 for se in e['seals']:checkbound(se['path'],se)
for e in c['key_recovery_bindings']:checkbound(e['path'],e)
for x in c['reviews']:
 for e in x['bindings'].values():
  if isinstance(e,dict) and 'path' in e and 'sha256' in e: checkbound(e['path'],e)
for n in ['review-ninth-01','review-path-01','review-potts-01']:
 read(P/n/'review.md');read(P/n/'receipt.json');read(P/n/'SEAL.json');counts[n]=manifest(P/n/'MANIFEST.json')
for n in ['aggregate-original-input-audit.json','final-owner-inspection.json','aggregate-final-table-repair.json','administrative-errors-01.txt','administrative-incidents-02.json','administrative-incidents-03.json','administrative-incidents-04.json','accidental-placeholder-remediation.json','accidental-placeholder-dependency-readback.json']:
 read(P/n)
# Inspect administration as data only; no import or execution.
for n in ['admin.py','reports.py','aggregate.py','close_handoff.py','final_build.py','final_checks.py','pdf_proof.py']:read(P/n)
for e in app['create_only_payload']:
 n=e['destination_relative_to_R'];assert not Path(n).is_absolute() and '..' not in Path(n).parts
 for q in [A/e['source'],P/'aggregate-application-01/postimages'/n,R/n]:checkbound(q,e)
 q=R/n;assert not any(v.is_symlink() for v in [q,*q.parents])
prep=J(P/'aggregate-application-01/prepared.json');applied=J(P/'aggregate-application-01/applied.json')
assert len(prep)==len(applied)==14
for n,e in prep.items():assert e['before'] is None and applied[n]==e['after']['sha256']
owned=J(P/'aggregate-owned-with-build.json')
for n in owned:
 q=R/n;assert q.is_relative_to(R) and '..' not in q.parts and not any(v.is_symlink() for v in [q,*q.parents]),n
 if n not in ['report/main.tex','report/main.pdf','report/features/generated/decision-impact-final.tex']:
  z=cmd('absent-head-'+str(owned.index(n)),['git','cat-file','-e','HEAD:'+n]);assert z.returncode!=0,n
headmain=cmd('HEAD-main',['git','show','HEAD:report/main.tex']).stdout
assert headmain==read(P/'aggregate-semantic-01/main-before.tex')
b=read(P/'aggregate-semantic-01/main-before.tex').decode();a=read(P/'aggregate-semantic-01/main-after.tex').decode();current=read(R/'report/main.tex').decode()
anchor=app['fresh_semantic_edit']['anchor'];assert b.count(anchor)==1
insert='\n\\clearpage\n\\input{chapters/evidence/scip-integer-aggregate-row-b4-complete-intake-41281883653-current}\n\\input{chapters/evidence/scip-integer-aggregate-row-b4-current-advice-41281883653-current}\n\\clearpage'
assert a==b.replace(anchor,anchor+insert,1)
status='\\input{chapters/evidence/current-campaign-conclusion-status-20261101}\n'
assert current==a.replace('\\include{chapters/final}',status+'\\include{chapters/final}',1)
assert read(P/'final-status-semantic-01/main-before.tex')==a.encode()
assert read(P/'final-status-semantic-01/main-after.tex')==current.encode()
assert read(P/'final-main-build-02/main-source.tex')==current.encode()
pre=current.split('\\begin{document}')[0];assert digest(pre.encode())==app['preamble_guard']['sha256']
for e in app['preamble_guard']['inputs']+app['preamble_guard']['pdfpages_dependencies']:checkbound(e['path'],e)
# Explicit includes only; review macro/conditional constructs below for this current graph.
paths=[];labels=collections.defaultdict(list);constructs=[]
def walk(q,stack):
 assert q not in stack and q.is_relative_to(R/'report') and not q.is_symlink()
 s=re.sub(r'(?<!\\)%[^\n]*','',read(q).decode());rel=str(q.relative_to(R));paths.append(rel)
 for lab in re.findall(r'\\label\{([^{}]+)\}',s): labels[lab].append(rel)
 for z in re.findall(r'\\(?:includeonly|if[a-zA-Z@]*|else|fi|newcommand|renewcommand|def|let)\b[^\n]*',s):constructs.append({'path':rel,'text':z})
 for match in re.finditer(r'\\(?:input|include)\{([^{}]+)\}',s):
  name=match.group(1);assert '\\' not in name and '#' not in name and '..' not in Path(name).parts,name
  p=R/'report'/name
  if not p.suffix:p=p.with_suffix('.tex')
  walk(p,[*stack,q])
walk(R/'report/main.tex',[])
# pdfpages addtotoc creates the actual labels; collect these separately.
for rel in paths:
 s=read(R/rel).decode()
 for lab in re.findall(r'addtotoc=\{[^\n]*?,(sec:[^{}\n]+)\}',s): labels[lab].append(rel)
dups={k:v for k,v in labels.items() if len(v)>1}
saved=J(P/'final-main-build-02/final-graph.json');assert paths==saved['paths']
assert dups==saved['duplicates']==J(P/'aggregate-semantic-01/graph-before.json')['duplicates']
for e in app['labels']['original_affected_labels']:assert labels[e['label']]==[str(Path(e['file']).relative_to(R))]
for lab in app['labels']['new_named_labels']:assert len(labels[lab])==1
assert paths.count('report/chapters/evidence/current-campaign-conclusion-status-20261101.tex')==1
assert not any('private-integer-aggregate-row-accepted' in n for n in paths)
for e in app['create_only_payload'][:2]:assert e['destination_relative_to_R'] not in paths
for n in ['report/chapters/final.tex','report/preamble/ot05-calibration.tex']:
 assert read(R/n)==cmd('head-original-'+Path(n).stem,['git','show','HEAD:'+n]).stdout
# All fresh source/build bindings still exact.
source=J(P/'final-main-build-02/source-bindings.json')
assert set(source)==set(paths)
for n,e in source.items():checkbound(R/n,e)
for passno in [1,2,3]:
 d=P/f'final-main-build-02/pass-{passno:02d}'
 for n,e in J(d/'retained-input-state.json').items():assert digest(read(d/n))==e
 for ext in ['pdf','log','aux','toc','out']:read(d/f'main.{ext}')
# INPUT state hashes name files as they were before a pass, so later output can differ.
W('source-guard-proof.json',{'manifest_counts':counts,'payloads':14,'owned_paths':len(owned),'preamble_sha256':digest(pre.encode()),'source_paths':len(paths),'unique_source_paths':len(set(paths)),'new_aggregate_labels':{k:labels[k] for k in app['labels']['new_named_labels']},'duplicates_actual_FAIL':dups,'macro_condition_constructs':constructs,'source_bindings':len(source),'original_final_narrative_exact':True,'main_narrow_edits_exact':True})
print('source guards complete',counts,'paths',len(paths),'duplicates',len(dups))
