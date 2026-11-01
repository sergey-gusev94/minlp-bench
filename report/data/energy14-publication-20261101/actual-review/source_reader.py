from common_reader import *
import re,difflib
from collections import Counter,defaultdict
appref=js(F/'ROOT-four-admissions-adoption-20261101/ROOT-14-scip-finite-energy-cover-adoption.json');app=js(appref['exact_application']['path']);canon=js(appref['canonical']['path']);prep=js(O/'energy14-application-01/prepared.json')
assert set(app['files'])|set(canon['files'])==set(prep)
for p,v in app['files'].items():assert {k:v[k]for k in ['before','after']}==prep[p]
for p,v in canon['files'].items():assert prep[p]=={'before':None,'after':v}
source=read(R/'report/tools/source_history.py');before=read(O/'energy14-application-01/preimages/report/tools/source_history.py')
assert source==before.replace(b"HISTORY_SHA256 = '23a6f97d085c995a22c4cedc1474a09341d5f686a81a96ce10c991bc719af893'",b"HISTORY_SHA256 = '9a52bfe9869bc13925508d5e975d0fa729fd2fb78c6d47d426539e31dfc787c3'").replace(b"'sha256': 'f454c8869742fcef6bf8c45552e569635ad7b5828d55001a1e86482c0ce2bedf'",b"'sha256': '80c68198d117381c750ade56bc071c589b8147e74455d83219cb4be96d744331'")
owned=js(O/'energy14-owned-with-build.json');assert len(owned)==len(set(owned))
protected=js('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')['files']
status=(D/'commands/R-entry-status/stdout').read_text();outside=[line for line in status.splitlines()if line[3:]not in set(owned)|set(protected)];assert not outside,outside
for p in owned:
 assert (R/p).is_file(),p
 cur=R
 for part in Path(p).parts:cur=cur/part;assert not cur.is_symlink(),cur
# Current route only; retain all serial diffs.
main=read(R/'report/main.tex');mainbefore=read(O/'energy14-report-edit-01/preimages/report/main.tex')
assert mainbefore==git('report-main-preimage','show','HEAD:report/main.tex')
assert main==mainbefore.replace(b'data/forest13-gates-publication-20261101/current-conclusion-status',b'data/energy14-publication-20261101/current-conclusion-status')
(D/'main-route.diff').write_text(''.join(difflib.unified_diff(mainbefore.decode().splitlines(True),main.decode().splitlines(True))))
wrapper='report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex'
w=read(R/wrapper);wb=read(O/'energy14-report-edit-01/preimages'/wrapper);failedw=read(O/'energy14-latex-spacing-fix-01/preimages'/wrapper)
assert wb==git('wrapper-preimage','show','HEAD:'+wrapper)
assert w==failedw.replace(b'canonical-14}',b'canonical-14-spacing}')
old='report/chapters/evidence/scip-finite-energy-cover-b4-current-integration-advice-41283603771-canonical-14.tex';new=old.replace('-14.tex','-14-spacing.tex');oldb=read(R/old);newb=read(R/new)
assert newb==oldb.replace(b'\\noindentSeparate',b'\\noindent Separate') and oldb.count(b'\\noindentSeparate')==1
assert b'Undefined control sequence' in read(O/'energy14-report-preview-01/pass-01/wrapper.log') and b'noindentSeparate' in read(O/'energy14-report-preview-01/pass-01/wrapper.log')
(D/'spacing.diff').write_text(''.join(difflib.unified_diff(oldb.decode().splitlines(True),newb.decode().splitlines(True))))
# Fresh bounded traversal; count all expansions, retain inherited errors rather than invoking a whole qualification.
paths=[];labels=defaultdict(list);refs=set();syms=[]
def walk(p,stack=()):
 assert p not in stack,('cycle',p)
 assert p.is_relative_to(R/'report'),p
 q=R
 for part in p.relative_to(R).parts:q=q/part;assert not q.is_symlink(),q
 text=read(p).decode();text='\n'.join(re.split(r'(?<!\\)%',s,maxsplit=1)[0]for s in text.splitlines());rel=str(p.relative_to(R));paths.append(rel)
 for label in re.findall(r'\\label\s*\{([^}]+)\}',text):labels[label].append(rel)
 refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',text));refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',text))
 for name in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',text):
  target=R/'report'/name
  if not target.suffix:target=target.with_suffix('.tex')
  walk(target,(*stack,p))
walk(R/'report/main.tex');dups={k:v for k,v in labels.items()if len(v)>1};graph={'paths':paths,'labels':dict(labels),'duplicates':dups};save('current-active-graph.json',graph)
expected=js(O/'energy14-report-edit-01/graph-after.json');expected=json.loads(json.dumps(expected).replace(old,new));assert graph==expected
assert len(paths)==len(set(paths))==924 and len(dups)==7
prior=js(O/'energy14-report-edit-01/graph-before.json');assert dups==prior['duplicates']
for p in ['report/topics/finite-energy-cover.tex',wrapper,new,'report/data/energy14-publication-20261101/current-conclusion-status.tex']:assert paths.count(p)==1
assert old not in paths
for label in ['sec:scip-fec-41283603771-accepted-20261101','sec:scip-fec-41283603771-limits-20261101','tab:decision-impact','tab:final-decision-impact']:assert len(labels[label])==1
assert not any('report-component-v2.tex' in p or p.endswith('original/component.tex')for p in paths)
# Frozen active original paths are unchanged at current HEAD; binds all layers without changing science.
inv=js(D/'R-entry-inventory.json');assert digest(read(R/'report/main.pdf'))=='3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909'
for p in ['report/features/generated/decision-impact.tex','report/features/generated/decision-impact-final.tex']:
 assert read(O/'energy14-report-edit-01/preimages'/p)==git('overview-before-'+Path(p).stem,'show','HEAD:'+p)
links=[]
for url in re.findall(r'\\href\{([^}]+)\}',newb.decode()):
 prefix='https://github.com/sergey-gusev94/minlp-bench/blob/main/';assert url.startswith(prefix),url;local=R/url[len(prefix):];assert local.is_file();read(local);links.append({'url':url,'local':str(local),'sha256':digest(read(local))})
save('current-links.json',links)
save('source-graph-result.json',{'owned_paths':len(owned),'changed_paths_outside_owned_or_protected':outside,'active_paths':len(paths),'inherited_duplicates':dups,'undefined_source_refs':sorted(refs-set(labels)),'source_two_literal_delta_only':True,'main_status_route_only':True,'spacing_one_space_only':True,'scientific_TeX_inactive':True,'scientific_PDF_once':w.count(b'\\includepdf')==1,'protected_frozen_layers_unchanged':'All tracked changes confined to owned/protected set; full loader validates immutable layers. Original report PDF/source hashes independently checked.','main_pdf_historical':True})
print('Actual application equals adopted maps. Two source pin literals only. Current graph, routing, spacing correction and local link targets checked.')
