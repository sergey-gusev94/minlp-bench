from readers import *
import re,difflib,collections,urllib.parse

# Follow only literal TeX include edges in the real current source.
paths=[];labels=collections.defaultdict(list);edges=[];active=[]
def walk(p):
    no_links(p); rel=str(p.relative_to(R))
    assert rel not in active, ('cycle',active,rel)
    assert rel not in paths, ('repeated active include',rel)
    paths.append(rel);active.append(rel)
    text=read(p).decode()
    text=re.sub(r'(?<!\\)%[^\n]*','',text)
    for label in re.findall(r'\\label\s*\{([^}]+)\}',text): labels[label].append(rel)
    for m in re.finditer(r'\\(?:input|include)\s*\{([^}]+)\}',text):
        target=m.group(1)
        q=R/'report'/target
        if not q.suffix:q=q.with_suffix('.tex')
        assert q.is_file(),(rel,target)
        edges.append([rel,str(q.relative_to(R))]);walk(q)
    active.pop()
walk(R/'report/main.tex')
graph=dict(paths=paths,labels=dict(labels),duplicates={k:v for k,v in labels.items() if len(v)>1},edges=edges)
put('actual-active-graph-02.json',graph)
prior=js(OLD/'current-active-graph.json')
oldbridge='report/data/energy14-publication-20261101/current-conclusion-status.tex'
newbridge='report/data/energy14-corrected-publication-20261101/current-conclusion-status.tex'
oldadvice='report/chapters/evidence/scip-finite-energy-cover-b4-current-integration-advice-41283603771-canonical-14-spacing.tex'
newadvice=oldadvice.replace('-spacing.tex','-spacing-current.tex')
replacement={oldbridge:newbridge,oldadvice:newadvice}
assert paths==[replacement.get(v,v) for v in prior['paths']]
assert graph['duplicates']==prior['duplicates']
assert graph['labels']=={k:[replacement.get(v,v) for v in vs] for k,vs in prior['labels'].items()}
for rel in [newbridge,newadvice,'report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex']:
    assert paths.count(rel)==1
assert oldbridge not in paths and oldadvice not in paths

old=read(R/oldadvice).decode();new=read(R/newadvice).decode()
assert old.replace('/energy14-publication-20261101/INDEX.md','/energy14-publication-20261101/current-INDEX.md')==new
(O/'advice-uri-only-02.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True))))
before=read(R/oldbridge).decode();after=read(R/newbridge).decode()
expected=before.replace('energy report is integrated with separately adopted canonical comparison13.','energy report is integrated with separately adopted canonical comparison14.').replace('\\paragraph{Canonical admission 13.}','\\paragraph{Earlier installed prefix13 checkpoint.}\nThe following counts record that earlier installation checkpoint and are not the current prefix14 totals.')
expected=expected.replace('ninth, tenth and eleventh advice panels','ninth, tenth, eleventh and prefix13 advice panels')
assert expected==after
(O/'bridge-only.diff').write_text(''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True))))
for rel,oldtoken,newtoken in [('report/main.tex','data/energy14-publication-20261101/current-conclusion-status','data/energy14-corrected-publication-20261101/current-conclusion-status'),('report/chapters/evidence/scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex',oldadvice[7:-4],newadvice[7:-4])]:
    pre=read(P/'energy14-R1-R2-correction-01/preimages'/rel)
    assert pre.replace(oldtoken.encode(),newtoken.encode())==read(R/rel)

index=R/'report/data/energy14-publication-20261101/current-INDEX.md'
indextext=read(index).decode()
links=[]
for label,url in re.findall(r'\[([^\]]+)\]\(([^)]+)\)',indextext):
    parsed=urllib.parse.urlsplit(url);assert not parsed.scheme and not parsed.netloc
    target=(index.parent/urllib.parse.unquote(parsed.path)).resolve()
    target.relative_to(R/'report');no_links(index.parent/urllib.parse.unquote(parsed.path))
    assert target.exists(),str(target)
    item=dict(label=label,relative_action=url,actual_target=str(target),directory=target.is_dir())
    if target.is_file():item.update(info(target))
    if parsed.fragment:
        assert parsed.fragment in re.findall(r'(?:id|name)=[\"\']([^\"\']+)',read(target).decode())
    links.append(item)
assert len(links)==7
assert links[0]['actual_target']==str(R/newadvice)
assert links[1]['sha256']=='d3f91925f6fdc62da0c1117c77097a8dc5bb335f3aa9effca10feb04a1107f7f'
assert links[2]['sha256']=='ba7057009a946e4c3cd2a3d14819166319304a847896bff51f99c57d0f81194a'
for i in [3,5,6]:read(links[i]['actual_target'])
custody=Path(links[4]['actual_target'])
put('linked-custody-payload-hashes.json',{str(f.relative_to(custody)):info(f) for f in custody.rglob('*') if f.is_file()})
put('current-index-navigation.json',links)
put('source-navigation-result.json',dict(active_paths=len(paths),active_affected_paths_once=True,symlink_free_active_ancestors=True,no_cycles=True,unchanged_labels_and_seven_duplicate_groups=True,advice_only_current_INDEX_URI_changed=True,bridge_only_R1_identity_and_checkpoint_qualifier_changed=True,main_and_wrapper_only_routes_changed=True,current_index_local_links=len(links),hosted_navigation_queried=False,original_science_and_current_facts_reused_by_exact_hash=True))
print(json.dumps(dict(active_paths=len(paths),inherited_duplicate_label_groups=len(graph['duplicates']),relative_index_links=len(links),all_exact_deltas=True)))
