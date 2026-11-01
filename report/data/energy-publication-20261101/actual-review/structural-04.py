from reader import *
import re,difflib
base_command=command
command=lambda name,args,cwd=R:base_command(name+"-04",args,cwd)
head=command('structural-head',['git','rev-parse','HEAD']).decode().strip()
assert head=='933d7ad794390e0adf1d736c38316c72e14c8076'
tracked=set(command('tracked-paths',['git','ls-tree','-rz','--name-only','HEAD']).decode().split('\0'))
staged=command('staged-paths',['git','diff','--cached','--name-only','-z']).decode().split('\0');assert not any(staged)
prot=js(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))['files'];assert len(prot)==476
for n,h in prot.items():assert sha(read(R/n))==h,n
prepared=js(O/'energy-application-01/prepared.json');applied=js(O/'energy-application-01/applied.json');mp=js(P/'payload-map-final.json'); rows=mp['entries']; assert len(rows)==46
changed=[]
for row in rows:
 n=row['destination'];assert n not in tracked and prepared[n]['before'] is None
 sb=read(P/row['source']);pb=read(O/'energy-application-01/postimages'/n);assert sb==pb and sha(sb)==row['sha256']==applied[n]
 if read(R/n)!=sb:changed.append(n)
assert changed==['report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex'],changed
for g in js(P/'application-map-final.json')['frozen_body_guards']:assert sha(read(g['original']))==g['sha256']
E=O/'energy-report-edit-01';pre=read(E/'preimages/report/main.tex');post=read(E/'postimages/report/main.tex');ins=js(P/'application-map-final.json')['existing_topic_anchor'];anchor=ins['anchor'].encode();frag=ins['insert_bytes_utf8'].encode();assert pre.count(anchor)==1
assert read(E/'main-after-report-insertion.tex')==pre.replace(anchor,anchor+frag)
actual=read(R/'report/main.tex');assert actual==read(E/'status-route/postimages/report/main.tex'); assert post==read(E/'main-after-report-insertion.tex')
assert read(E/'status-route/preimages/report/main.tex')==pre.replace(anchor,anchor+frag)
old=b'data/forest-publication-20261101/current-conclusion-status';new=b'data/energy-publication-20261101/current-conclusion-status';assert actual==pre.replace(anchor,anchor+frag).replace(old,new)
headmain=command('HEAD-main',['git','show','HEAD:report/main.tex']);assert headmain==pre
w=changed[0];wp=read(E/'preimages'/w);wpost=read(E/'postimages'/w);assert wp==read(O/'energy-application-01/postimages'/w)
assert wpost==read(R/w)==wp.replace(b'scip-finite-energy-cover-b4-current-advice-v3-',b'scip-finite-energy-cover-b4-current-integration-advice-')
main=actual.decode();preamble=main.split('\\begin{document}')[0];assert sha(preamble.encode())=='6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'
# Fresh semantic source traversal; archived source is excluded by construction.
paths=[];edges=[];labels={}
def walk(n,stack=()):
 assert n not in stack,('cycle',n)
 p=R/n; assert p.resolve().is_relative_to(R.resolve())
 for a in [p]+list(p.parents):
  if a==R.parent:break
  assert not a.is_symlink(),a
 s=read(p).decode();s=re.sub(r'(?m)(?<!\\)%.*$','',s);paths.append(n)
 for label in re.findall(r'\\label\{([^}]+)\}',s):labels.setdefault(label,[]).append(n)
 for typ,t in re.findall(r'\\(input|include)\{([^}]+)\}',s):
  child='report/'+t+('' if t.endswith('.tex') else '.tex');edges.append([n,child]);walk(child,stack+(n,))
walk('report/main.tex');assert len(paths)==len(set(paths))
parent=js(O/'final-main-build-04/source-graph.json');assert set(paths)==set(parent['paths'])
assert not any('/original/report-component' in n or 'current-advice-v3-' in n for n in paths)
for l in ['sec:scip-fec-41283603771-accepted-20261101','sec:scip-fec-41283603771-limits-20261101']:assert len(labels[l])==1
assert actual.count(b'\\include{topics/finite-energy-cover}')==1
assert actual.count(b'scip-finite-energy-cover-b4-accepted-report-v4-41283603771')==1
own=js(O/'energy-owned-with-build.json')
for n in own:
 p=R/n;assert p.exists() and p.resolve().is_relative_to(R)
 for a in [p]+list(p.parents):
  if a==R.parent:break
  assert not a.is_symlink(),a
 assert n not in prot
status=read(D/'entry-status/stdout').decode(); statuspaths={line[3:] for line in status.splitlines()};assert not statuspaths-set(prot)-set(own),statuspaths-set(prot)-set(own)
# Eight bodies are protected independently; whole-source graph binding checks source/build concordance.
bind=js(O/'final-main-build-04/source-bindings.json')
for n,sp in bind.items():
 b=read(R/n);assert sha(b)==sp['sha256'] and len(b)==sp['bytes'],n
assert actual==read(O/'final-main-build-04/main-source.tex')
artifact=js(O/'final-main-build-04/artifact.json');assert read(R/'report/main.pdf')==read(artifact['path']);assert sha(read(R/'report/main.pdf'))==artifact['sha256']
# H is independently pinned and clean; this is no global shared-ref claim.
assert command('H-head',['git','rev-parse','HEAD'],H).decode().strip()=='255831890a6a446257916e8f9e2df039976a9456'
assert command('H-status',['git','status','--porcelain=v1','--untracked-files=all'],H)==b''
save('structural-proof.json',{'HEAD':head,'protected_exact':476,'index_empty':True,'initial_creates':46,'initial_exact':True,'subsequently_changed_mapped':changed,'main_only_fragment_and_status_route':True,'wrapper_only_current_advice_route':True,'active_paths':len(paths),'edges':edges,'paths':paths,'duplicate_literal_labels':{k:v for k,v in labels.items() if len(v)>1},'source_bindings':len(bind),'owned_paths':len(own),'preamble':sha(preamble.encode()),'H_clean_pinned':True})
print('PASS structural',len(paths),'paths',len(bind),'bindings')
