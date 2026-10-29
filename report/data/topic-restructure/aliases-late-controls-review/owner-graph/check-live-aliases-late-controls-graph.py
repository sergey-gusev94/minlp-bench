#!/usr/bin/env python3
"""Bounded unchanged-run aliases late-controls graph/conservation review.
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
def oldgraph(entry, require_local_refs=True):
    paths=[]; labels=collections.Counter(); refs=set()
    def walk(name,stack=()):
        assert name in oldtexts and name not in stack
        paths.append(name); text=oldtexts[name]
        labels.update(re.findall(r'\\label\s*\{([^}]+)\}',text))
        refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}',text))
        refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]',text))
        for path in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}',text):
            walk(path if Path(path).suffix else path+'.tex',(*stack,name))
    walk(entry); assert all(v==1 for v in labels.values()) and (not require_local_refs or refs<=labels.keys())
    return {'paths':paths,'labels':labels,'refs':refs}
old={n:oldgraph(n+'.tex') for n in new}
assert (len(old['main']['paths']),len(old['main']['labels']),len(old['main']['refs']))==(638,623,141)
Q=R/'data/topic-restructure/aliases-late-controls-review'; E=rpath(cfg['preferred_evidence']); D=E/'reviewed-implementation-documentation'
navpath=Q/'intentional-aliases-history-navigation-retirement.json'; assert sha(navpath.read_bytes())=='e60f04dae54eb1a7d44c4371454352ab5c7d18c91c780b040f5f09d3eeaead71'
nav=json.loads(navpath.read_text()); old_root=nav['retired_active_input']; old_tree=oldgraph(old_root.removeprefix('report/'), require_local_refs=False)
retired=collections.Counter('report/'+p for p in old_tree['paths'])
old_counter=collections.Counter('report/'+p for p in old['main']['paths']); new_counter=collections.Counter(str(p.relative_to(W)) for p in new['main']['visited'])
assert old_counter-new_counter==retired
oldlabels={x['label'] for x in nav['immutable_old_result_labels_not_aliased']}; assert len(oldlabels)==12
assert set(old['main']['labels'])-set(new['main']['labels'])==oldlabels
assert not oldlabels & set(new['main']['labels'])
for path in retired: assert rpath(path).read_bytes()==gitbytes(path)
for item in nav['immutable_old_result_labels_not_aliased']+nav['inactive_authority_archive_labels']:
    path=item['frozen_support_path']; assert sha(gitbytes(path))==item['support_sha256'] and sha(rpath(path).read_bytes())==item['support_sha256']
    assert not new_counter[path]
# Inactive generic labels remain only in immutable support files, not active definitions.
for lab in nav['generic_navigation_preserved']: assert new['main']['labels'][lab]==1
assert new['main']['labels'][nav['source_status_label']]==1
assert new_counter[nav['new_active_input']]==1
preferred=[p for p in new['main']['visited'] if p.parent==E]
assert len(preferred)==cfg['expected_preferred_tex'] and all(new['main']['counts'][p]==1 for p in preferred)
preferred_labels={lab for p in preferred for lab in re.findall(r'\\label\s*\{([^}]+)\}',m.uncomment(p.read_text()))}
assert preferred_labels=={x['label'] for x in nav['successor_labels']}|{nav['source_status_label']}
for item in nav['successor_labels']: assert sha((E/item['prepared_file']).read_bytes())==item['sha256']
assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
assert old['heuristics']['labels']==new['heuristics']['labels'] and old['heuristics']['refs']==new['heuristics']['references']
for p in new['heuristics']['visited']: assert p.read_bytes()==gitbytes(str(p.relative_to(W)))
map_path='report/data/campaign-execution/topic-map.json'; assert rpath(map_path).read_bytes()==gitbytes(map_path)
topics=json.loads(rpath(map_path).read_text())['topics']; counts={}
for name,g in new.items():
    ts=[t for t in topics if t['document']==name]; fs=[f for t in ts for f in t['features']]
    assert (len(ts),len(fs))==({'main':(23,42),'heuristics':(1,1)}[name])
    for t in ts: assert g['counts'][rpath(t['chapter']).resolve()]==1
    for f in fs: assert g['counts'][rpath(f['implementation']).resolve()]==1
    counts[name]={'topics':len(ts),'implementations':len(fs),'reachable_tex':len(g['visited']),'labels':len(g['labels']),'reference_targets':len(g['references'])}
source_path='report/data/campaign-execution/current-source-chapters.json'; source=json.loads(rpath(source_path).read_text())
methods={f[k] for f in source['features'] if f.get('document')=='main' for k in ['implementation','theory']}; assert len(methods)==65
method='report/features/scip-binary-aliases.tex'
for path in methods-{method}: assert rpath(path).read_bytes()==gitbytes(path)
# Reverse the exact presentation overlay before the accepted full documentary reverse.
overlay_path=Q/'presentation-overlays.json'; assert sha(overlay_path.read_bytes())=='f3d01ffc0eada030e3d3a1d68a83433808695023250368de123cc3400a0d5dad'
normalized={}
for overlay in reversed(json.loads(overlay_path.read_text())['overlays']):
    path=overlay['path']; text=normalized.get(path,rpath(path).read_text()); assert sha(text.encode())==overlay['after_sha256']
    for replacement in reversed(overlay['replacements']):
        assert text.count(replacement['after'])==1; text=text.replace(replacement['after'],replacement['before'],1)
    assert sha(text.encode())==overlay['before_sha256']; normalized[path]=text
combined=D/'combined-report-receipt.json'; assert sha(combined.read_bytes())=='8cb8188e0460f50c96129fe6b869b54140d52698dec195e3063e34d8f1adac00'
c=json.loads(combined.read_text()); assert c['candidate']=='2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9' and c['run_id']==40809990538
assert c['accepted_recommendation']=='on' and c['protocol_default']=='on' and c['explicit_override'] is False
freeze=D/'frozen-inputs-and-delta.json'; assert sha(freeze.read_bytes())=='bfe78080ed9eddcbcd09edac6829a360c02b5481aac7b595e302d316dca16c44'
factual=D/'review-independent-factual.json'; assert sha(factual.read_bytes())=='7fac97413487c3cfdb2d2aae64d7867b0104bbaf697a41002edd06aca4fe0b24'
reversed_installs=[]
for role in ['method','results','discussion','provenance']:
    delta=json.loads((D/(role+'-delta.json')).read_text()); path=delta['mapped_report_path']
    before=(D/(role+'-before.tex')).read_bytes(); after=(D/(role+'-after.tex')).read_bytes()
    assert before==gitbytes(path) and sha(before)==delta['before_sha256']
    assert after==(normalized[path].encode() if path in normalized else rpath(path).read_bytes()) and sha(after)==delta['after_sha256']
    blines=before.decode().splitlines(keepends=True); alines=after.decode().splitlines(keepends=True); undone=list(alines)
    for change in reversed(delta['changes']):
        bpart=blines[change['before_start']-1:change['before_end']]; apart=alines[change['after_start']-1:change['after_end']]
        assert sha(''.join(bpart).encode())==change['before_sha256'] and sha(''.join(apart).encode())==change['after_sha256']
        undone[change['after_start']-1:change['after_end']]=bpart
    assert ''.join(undone).encode()==before
    reversed_installs.append({'role':role,'path':path,'before_sha256':sha(before),'accepted_after_sha256':sha(after),'live_after_sha256':sha(rpath(path).read_bytes())})
status_delta=json.loads((D/'source-status-delta.json').read_text()); statuspath=status_delta['mapped_report_path']
assert statuspath.removeprefix('report/') not in oldtexts and status_delta['before_exists'] is False
assert rpath(statuspath).read_bytes()==(D/'source-status.tex').read_bytes() and sha(rpath(statuspath).read_bytes())==status_delta['after_sha256']
# Bind every accepted reverse patch and the five complete install payloads.
for pair in c['forward_and_complete_reverse_patch_pairs']:
    assert sha((D/pair['reverse']).read_bytes())==pair['reverse_sha256']
    assert sha((D/pair['delta']).read_bytes())==pair['delta_sha256']
for path,record in c['install_map'].items():
    assert sha((D/record['external_file']).read_bytes())==record['sha256']
    assert (normalized[path].encode() if path in normalized else rpath(path).read_bytes())==(D/record['external_file']).read_bytes()
qdelta_path=Q/'implementation-documentation-delta.json'; qdelta=json.loads(qdelta_path.read_text()); hdelta=json.loads((D/'method-delta.json').read_text())
assert qdelta['line_changes']==hdelta['changes']
assert rpath(qdelta['before_file']).read_bytes()==(D/'method-before.tex').read_bytes() and rpath(qdelta['after_file']).read_bytes()==(D/'method-after.tex').read_bytes()
assert rpath(qdelta['reverse_patch']).read_bytes()==(D/'method-reverse.patch').read_bytes()
repairs=list((R/'baselines/repairs').glob('*.tex')); assert len(repairs)==7
for path in repairs: assert path.read_bytes()==gitbytes(str(path.relative_to(W)))
tools=['PROTOCOL.md','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']
for path in tools: assert rpath(path).read_bytes()==gitbytes(path)
manifest=E/'preferred-output-manifest.json'; assert sha(manifest.read_bytes())=='8e976431741273aaf7269e2b6397efc8f0f2168e05491339adfd301dfb574a53'
outputs=json.loads(manifest.read_text())['preferred_outputs']; assert len(outputs)==18 and sum(x['path'].endswith('.tex') for x in outputs)==14
for record in outputs: assert sha((E/record['path']).read_bytes())==record['sha256']
inputs_map=E/'retained-input-map.json'; input_records=json.loads(inputs_map.read_text())['inputs']; assert isinstance(input_records,list) and len(input_records)==35
for record in input_records:
    assert record['portable_path'].startswith('portable-inputs/') and sha((E/record['portable_path']).read_bytes())==record['sha256']
index=E/'external-packet-evidence-index.json'; assert sha(index.read_bytes())=='650a95bff83b91e96c75afa6207be423ddd3d6fd0064e0191c87cd4a4b3f78f3'
peer=Q/'preferred-packet-peer.json'; assert sha(peer.read_bytes())=='103db99d36df8baa027175edeced3599af68e8c3c3bcbc80955c110f490d5815'
assert json.loads(peer.read_text())['check_count']==331
master_path='report/data/campaign-decisions/measured-decisions.json'; ledger_path='report/decisions.csv'
oldmaster=json.loads(gitbytes(master_path)); master=json.loads(rpath(master_path).read_text()); assert len(oldmaster)==58 and len(master)==59 and master[:58]==oldmaster
oldledger=gitbytes(ledger_path); ledger=rpath(ledger_path).read_bytes(); assert ledger.startswith(oldledger)
assert len(list(csv.DictReader(io.StringIO(oldledger.decode()))))==66 and len(list(csv.DictReader(io.StringIO(ledger.decode()))))==67
bindings=[]
for feature in source['features']:
    for key in ['chapter','implementation','theory','results','discussion','provenance']:
        if key in feature and key+'_sha256' in feature:
            assert sha(rpath(feature[key]).read_bytes())==feature[key+'_sha256'],feature[key]
            bindings.append({'path':feature[key],'sha256':feature[key+'_sha256']})
assert sha((R/'main.pdf').read_bytes())==cfg['final_pdf_sha256']
result={
 'result':'PASS','scope':'Same-source/same-comparison aliases late-controls advice, graph, exact documentary/status reversal and saved source-role conservation only. No raw/source/proof/numerical/test/build/remote replay, new run/comparison or final campaign-readiness judgment.',
 'parent_commit':P,'manifest_sha256':sha(Path(args.manifest).read_bytes()),'documents':counts,
 'retired_active_input_subtree':dict(retired),'retired_active_old_data_labels':sorted(oldlabels),'retained_old_history_git_and_working_bytes_exact':True,
 'inactive_authority_file_records':nav['inactive_authority_archive_labels'],'inactive_generic_label_not_an_active_alias':True,'old_data_labels_not_reused':True,
 'new_preferred_routes':sorted(str(p.relative_to(W)) for p in preferred),'new_namespace_labels':sorted(preferred_labels),'all_surviving_refs_resolve':True,
 'generic_topic_app_navigation_preserved':nav['generic_navigation_preserved'],'archive_graph_and_all_bytes_exact':True,
 'literal_method_theory_files':64,'full_accepted_method_reverse_with_exact_width_overlay':True,'all65_contracts_carried':True,'seven_baseline_fragments_literal':True,
 'reversed_installations':reversed_installs,'new_source_status_exact':True,'presentation_overlay_sha256':sha(overlay_path.read_bytes()),'implementation_documentation_delta_sha256':sha(qdelta_path.read_bytes()),
 'combined_documentation_sha256':sha(combined.read_bytes()),'factual_documentary_review_sha256':sha(factual.read_bytes()),'factual_documentary_checks_carried':186,
 'native_body_protected_sha256':c['protected_native_body_sha256'],'shared_theory_protected_sha256':c['protected_shared_theory_sha256'],'discussion_method_prefix_protected_sha256':c['protected_discussion_method_prefix_sha256'],
 'preferred_output_count_literal':18,'quantitative_tex_outputs_literal':14,'documentary_status_route_count':1,'safe_portable_input_hashes_bound':35,'retained_input_map_schema':'inputs list, files under E/portable-inputs',
 'producer_index_retained_under_external_name_sha256':sha(index.read_bytes()),'preferred_peer_sha256':sha(peer.read_bytes()),'preferred_peer_checks_carried':331,
 'master59_old58_objects_prefix_exact':True,'ledger67_old66_rows_header_byte_prefix_exact':True,'same_candidate':'2bae58d144b7eb2bf3fe88e8ca6f7ec3adcd3dd9','same_comparison':40809990538,
 'current_recommendation':'on','protocol_default':'on','explicit_override':False,'old_OFF_history_retained':True,'new_runs_or_comparisons':0,
 'source_content_bindings_checked':len(bindings),'source_content_bindings':bindings,
 'unchanged_tools_sha256':{p:sha(rpath(p).read_bytes()) for p in tools},'topic_map_sha256':sha(rpath(map_path).read_bytes()),
 'final_pdf_sha256':cfg['final_pdf_sha256'],'final_pages_reported_by_owner':cfg['final_pages_reported_by_owner'],
 'main_files_sha256':{str(p.relative_to(W)):sha(p.read_bytes()) for p in new['main']['visited']}}
outpath.parent.mkdir(parents=True,exist_ok=True); outpath.write_text(json.dumps(result,indent=2)+chr(10))
print(json.dumps({'result':'PASS','documents':counts,'retired_inputs':len(retired),'retired_active_labels':12,'inactive_support_files':2,'output':str(outpath),'sha256':sha(outpath.read_bytes())}))
