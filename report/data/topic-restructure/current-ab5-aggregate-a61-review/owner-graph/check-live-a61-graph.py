#!/usr/bin/env python3
"""Bounded a61 report graph/conservation check. Prepared; run only after owner LIVE.
No report writes, source/proof/raw/numerical/test/build/remote replay.
The required manifest pins final documentary bytes, route exception and PDF.
"""
import argparse, collections, csv, hashlib, importlib.util, io, json, re, subprocess, sys
from pathlib import Path
sys.dont_write_bytecode = True
ap = argparse.ArgumentParser()
ap.add_argument('--manifest', required=True)
ap.add_argument('--output', required=True, help='External JSON path; W output is refused')
args = ap.parse_args()
cfg = json.loads(Path(args.manifest).read_text())
assert cfg.get('live_authorized') is True, 'NOT LIVE: prepared manifest cannot yield PASS'
assert cfg.get('status') == 'LIVE', 'Owner must provide an actual final LIVE manifest'
for key in ['expected_preferred_tex', 'final_pdf_sha256', 'final_pages_reported_by_owner']:
    assert cfg.get(key) is not None, 'Missing actual final input: '+key
W = Path(cfg['worktree']).resolve(); R = W/'report'; outpath = Path(args.output).resolve()
assert not outpath.is_relative_to(W), 'External output only; no W writes'
P = cfg['parent_commit']
def sha(b): return hashlib.sha256(b).hexdigest()
def gitbytes(path): return subprocess.check_output(['git','show',P+':'+path],cwd=W)
def rpath(path): return W/path
spec = importlib.util.spec_from_file_location('topiccheck',R/'tools/check_topic_report.py')
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
# Only the lightweight graph helper is used; no full legacy validator.
new = {n:m.include_graph(R,n+'.tex') for n in ['main','heuristics']}
items=[]
for line in subprocess.check_output(['git','ls-tree','-r',P,'report'],cwd=W).decode().splitlines():
    info,path=line.split('\t',1)
    if path.endswith('.tex'): items.append((path,info.split()[2]))
batch=io.BytesIO(subprocess.check_output(['git','cat-file','--batch'],input=''.join(h+'\n' for _,h in items).encode(),cwd=W))
oldtexts={}
for path,h in items:
    header=batch.readline().decode().split(); assert header[0]==h
    data=batch.read(int(header[2])); assert batch.read(1)==b'\n'
    oldtexts[path.removeprefix('report/')]=m.uncomment(data.decode())
def oldgraph(entry):
    paths=[]; labels=collections.Counter(); refs=set()
    def walk(name,stack=()):
        assert name in oldtexts and name not in stack
        paths.append(name); text=oldtexts[name]
        labels.update(re.findall(r'\\label\s*\{([^}]+)\}',text))
        refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',text))
        refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',text))
        for path in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',text):
            walk(path if Path(path).suffix else path+'.tex',(*stack,name))
    walk(entry); assert all(v==1 for v in labels.values()) and refs<=labels.keys()
    return {'paths':paths,'labels':labels,'refs':refs}
old={n:oldgraph(n+'.tex') for n in new}
assert (len(old['main']['paths']),len(old['main']['labels']),len(old['main']['refs']))==(625,606,141)
navpath=Path(cfg['navigation_interface']); assert sha(navpath.read_bytes())==cfg['navigation_interface_sha256']
nav=json.loads(navpath.read_text()); assert nav['frozen_report_commit']==P
retired=nav['before_active_oldE_files']; labels={x['label'] for x in nav['retired_active_table_labels']}
assert len(retired)==17 and len(labels)==14
old_counter=collections.Counter('report/'+p for p in old['main']['paths'])
new_counter=collections.Counter(str(p.relative_to(W)) for p in new['main']['visited'])
assert old_counter-new_counter==collections.Counter(retired.keys()), 'Only declared17 routes may retire'
assert set(old['main']['labels'])-set(new['main']['labels'])==labels, 'Only declared14 labels may retire'
assert not labels & set(new['main']['labels']), 'Old data labels cannot alias current values'
for path,h in retired.items():
    assert old_counter[path]==1 and not new_counter[path]
    assert sha(gitbytes(path))==h and sha(rpath(path).read_bytes())==h
for item in nav['retired_active_table_labels']:
    assert retired[item['retained_report_path']]==item['file_sha256']
for label in nav['preserved_topic_navigation']: assert new['main']['labels'][label]==1
assert new['main']['labels'][nav['own_source_status_label']]==1
for path in nav['after_current_roots']: assert new_counter[path]==1
# Archive complete paths, labels, refs and bytes are unchanged.
assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
assert old['heuristics']['labels']==new['heuristics']['labels'] and old['heuristics']['refs']==new['heuristics']['references']
for p in new['heuristics']['visited']: assert p.read_bytes()==gitbytes(str(p.relative_to(W)))
map_path='report/data/campaign-execution/topic-map.json'
assert rpath(map_path).read_bytes()==gitbytes(map_path)
topics=json.loads(rpath(map_path).read_text())['topics']; counts={}
for name,g in new.items():
    ts=[t for t in topics if t['document']==name]; fs=[f for t in ts for f in t['features']]
    assert (len(ts),len(fs))==({'main':(23,42),'heuristics':(1,1)}[name])
    for t in ts: assert g['counts'][rpath(t['chapter']).resolve()]==1
    for f in fs: assert g['counts'][rpath(f['implementation']).resolve()]==1
    counts[name]={'topics':len(ts),'implementations':len(fs),'reachable_tex':len(g['visited']),'labels':len(g['labels']),'reference_targets':len(g['references'])}
source=json.loads((R/'data/campaign-execution/current-source-chapters.json').read_text())
methods={f[k] for f in source['features'] if f.get('document')=='main' for k in ['implementation','theory']}
assert len(methods)==65 and cfg['implementation'] in methods
for path in methods-{cfg['implementation']}: assert rpath(path).read_bytes()==gitbytes(path)
D=rpath(cfg['reviewed_documentation']); before=(D/'method-before.tex').read_bytes(); after=(D/'method-after.tex').read_bytes()
assert before==gitbytes(cfg['implementation']) and after==rpath(cfg['implementation']).read_bytes()
assert sha(after)==cfg['expected_method_after_sha256']
delta_path=rpath(cfg['implementation_documentation_delta']); delta=json.loads(delta_path.read_text())
original_line_delta=json.loads((D/cfg['method_delta_name']).read_text())
assert delta['line_changes']==original_line_delta['changes']
assert sha(before)==delta['before_sha256'] and sha(after)==delta['after_sha256']
assert rpath(delta['before_file']).read_bytes()==before and rpath(delta['after_file']).read_bytes()==after
assert rpath(delta['reverse_patch']).read_bytes()==(D/'method-reverse.patch').read_bytes()
# H line ranges are one-based/inclusive. Reverse all recorded splices to recover the full predecessor.
blines=before.decode().splitlines(keepends=True); alines=after.decode().splitlines(keepends=True); undone=list(alines)
for change in reversed(delta['line_changes']):
    bpart=blines[change['before_start']-1:change['before_end']]
    apart=alines[change['after_start']-1:change['after_end']]
    assert sha(''.join(bpart).encode())==change['before_sha256']
    assert sha(''.join(apart).encode())==change['after_sha256']
    undone[change['after_start']-1:change['after_end']]=bpart
assert ''.join(undone).encode()==before
assert (D/'discussion-before.tex').read_bytes()==gitbytes(cfg['discussion'])
assert (D/'discussion-after.tex').read_bytes()==rpath(cfg['discussion']).read_bytes()
assert sha(rpath(cfg['discussion']).read_bytes())==cfg['expected_discussion_after_sha256']
# Bind the approved history-link presentation; do not reactivate its old tables.
E=rpath(cfg['preferred_evidence']); source_status=E/'source-status.tex'
assert source_status.read_bytes()==(D/'source-status.tex').read_bytes()
history_links=re.findall(r'\\href\s*\{(data/[^{}]+)\}',source_status.read_text())
assert history_links
for link in history_links:
    assert (R/link).is_file(),link
    if link.startswith('data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/decision-evidence/'):
        assert (R/link).read_bytes()==gitbytes('report/'+link),link
preferred=[p for p in new['main']['visited'] if p.parent==E]
assert len(preferred)==cfg['expected_preferred_tex'] and all(new['main']['counts'][p]==1 for p in preferred)
preferred_labels={lab for p in preferred for lab in re.findall(r'\\label\s*\{([^}]+)\}',m.uncomment(p.read_text()))}
quantitative_binding=nav['actual_quantitative_labels_binding']
assert sha((D/quantitative_binding['path']).read_bytes())==quantitative_binding['sha256']
assert preferred_labels==set(quantitative_binding['labels'])|{nav['own_source_status_label']}
assert all(lab.startswith(nav['expected_current_quantitative_table_namespace']) or lab=='sec:scip-aggregate-a61-40848954543-results' for lab in quantitative_binding['labels'])
repairs=list((R/'baselines/repairs').glob('*.tex')); assert len(repairs)==7
for path in repairs: assert path.read_bytes()==gitbytes(str(path.relative_to(W)))
tools=['PROTOCOL.md','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']
for path in tools: assert rpath(path).read_bytes()==gitbytes(path)
# Present keys only: aggregate has no dedicated provenance key/path.
bindings=[]
for feature in source['features']:
    for key in ['chapter','implementation','theory','results','discussion','provenance']:
        if key in feature and key+'_sha256' in feature:
            assert sha(rpath(feature[key]).read_bytes())==feature[key+'_sha256'],feature[key]
            bindings.append({'path':feature[key],'sha256':feature[key+'_sha256']})
aggregate=[f for f in source['features'] if f.get('solver')=='scip' and f.get('feature')=='integer-aggregate-row']
assert len(aggregate)==1 and 'provenance' not in aggregate[0]
# Carry final documentation/factual/producer reviews by exact hashes, without replay.
Q=R/'data/topic-restructure/current-ab5-aggregate-a61-review'
combined=D/'combined-report-receipt.json'; freeze_path=D/'frozen-inputs-and-delta.json'
assert sha(combined.read_bytes())=='2199d21c83be4af812dcfac4d62159031768a85fa0e8feb25a17538d6c4661bf'
assert sha(freeze_path.read_bytes())=='62eb29b31c22bde3e85bd18706d4eaac652297f0a529cfa32dadc61d88ca6620'
freeze=json.loads(freeze_path.read_text())
for path,h in freeze['output_hash_manifest'].items(): assert sha((D/path).read_bytes())==h,path
factual=D/'reviews-final/scip-aggregate-revision-docs-a61bd394-v1-factual-review.json'
assert sha(factual.read_bytes())=='0175f26c1a28812357942cc5533eed16cdf48c03e40615f2d204b171f8198ed3'
assert (D/'results-after.tex').read_bytes()==(R/'results/scip-integer-aggregate-row.tex').read_bytes()
checklist=E/'checklist.json'; assert sha(checklist.read_bytes())=='ebba3de3af470fcb7da939ef2a86dc9f5891f4722e82b92e60c5d3da116a8506'
preferred_outputs=json.loads(checklist.read_text())['output_hash_manifest']; assert len(preferred_outputs)==15
for path,h in preferred_outputs.items(): assert sha((E/Path(path).name).read_bytes())==h,path
assert sha((Q/'preferred-packet-peer.json').read_bytes())=='e70876f66eb844a965fd7451405e5a4ffd426aee6910942b77a60bd73ba025f8'
portable=Q/'portable-input-manifest.json'; assert json.loads(portable.read_text())['input_count']==51
history_custody=Q/'history-link-binding.json'; custody=json.loads(history_custody.read_text()); assert custody['pinned_commit']==P
for ref in custody['refs']:
    path=ref['repo_path']; assert sha(gitbytes(path))==ref['local_retained_sha256'] and sha(rpath(path).read_bytes())==ref['local_retained_sha256']
    assert '/blob/'+P+'/'+path in ref['href']
master_path='report/data/campaign-decisions/measured-decisions.json'; ledger_path='report/decisions.csv'
oldmaster=json.loads(gitbytes(master_path)); master=json.loads(rpath(master_path).read_text())
assert len(oldmaster)==57 and master[:len(oldmaster)]==oldmaster
oldledger=gitbytes(ledger_path); ledger=rpath(ledger_path).read_bytes(); assert ledger.startswith(oldledger)
oldrows=list(csv.DictReader(io.StringIO(oldledger.decode()))); rows=list(csv.DictReader(io.StringIO(ledger.decode())))
assert len(oldrows)==65
if cfg.get('master_records_expected') is not None: assert len(master)==cfg['master_records_expected']
if cfg.get('ledger_rows_expected') is not None: assert len(rows)==cfg['ledger_rows_expected']
assert sha((R/'main.pdf').read_bytes())==cfg['final_pdf_sha256']
result={
 'result':'PASS','scope':'Bounded a61 graph, approved documentary reverse, saved source-content bindings and historical prefix conservation only; no source/proof/raw/numerical/test/build/remote replay and no overall campaign-readiness judgment.',
 'parent_commit':P,'manifest_sha256':sha(Path(args.manifest).read_bytes()),'documents':counts,
 'supported_history_retirement':{'tex_paths':retired,'labels':sorted(labels),'retained_git_and_working_bytes_exact':True,'old_data_labels_not_reassigned':True,'history_links':history_links,'surviving_references_resolve':True},
 'literal_method_theory_files':64,'full_documentary_reverse_files':1,'all65_contracts_carried':True,
 'method_after_sha256':sha(after),'method_delta_sha256':sha(delta_path.read_bytes()),'carried_authority':cfg['carried_authority'],
 'combined_documentation_sha256':sha(combined.read_bytes()),'final_documentation_freeze_sha256':sha(freeze_path.read_bytes()),'factual_review_sha256':sha(factual.read_bytes()),'factual_review_checks_carried':245,'preferred_outputs_literal':15,'preferred_evidence_tex_with_doc_source_status':15,'portable_input_manifest_sha256':sha(portable.read_bytes()),'portable_input_count_carried':51,'producer_peer_sha256':sha((Q/'preferred-packet-peer.json').read_bytes()),'producer_peer_checks_carried':2183,'history_link_custody_sha256':sha(history_custody.read_bytes()),'source_content_bindings_checked':len(bindings),'source_content_bindings':bindings,
 'seven_baseline_fragments_literal':True,'archive_graph_and_all_bytes_exact':True,'topic_map_sha256':sha(rpath(map_path).read_bytes()),
 'unchanged_tools_sha256':{p:sha(rpath(p).read_bytes()) for p in tools},
 'master_records':len(master),'old57_master_objects_exact_prefix':True,'ledger_rows':len(rows),'old65_ledger_rows_and_header_byte_exact_prefix':True,
 'source_map_sha256':sha((R/'data/campaign-execution/current-source-chapters.json').read_bytes()),
 'final_pdf_sha256':cfg['final_pdf_sha256'],'final_pages_reported_by_owner':cfg['final_pages_reported_by_owner'],
 'main_files_sha256':{str(p.relative_to(W)):sha(p.read_bytes()) for p in new['main']['visited']}}
outpath.parent.mkdir(parents=True,exist_ok=True); outpath.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'result':'PASS','documents':counts,'retired_paths':17,'retired_labels':14,'output':str(outpath),'sha256':sha(outpath.read_bytes())}))
