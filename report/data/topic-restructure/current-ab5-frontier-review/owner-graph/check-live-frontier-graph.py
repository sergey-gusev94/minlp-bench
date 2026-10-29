#!/usr/bin/env python3
"""Bounded final frontier report graph, documentary and source-role conservation check.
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
assert (len(old['main']['paths']),len(old['main']['labels']),len(old['main']['refs']))==(640,629,141)
Q=R/'data/topic-restructure/current-ab5-frontier-review'; E=rpath(cfg['preferred_evidence']); D=E/'reviewed-implementation-documentation'
nav_path=Q/'intentional-frontier-history-navigation-retirement.json'; assert sha(nav_path.read_bytes())=='9fc411b5d2054d30119dbe1392f435aaff97e451b49a82515401fbedf32fb63a'
nav=json.loads(nav_path.read_text()); retired_labels=set(nav['proposal']['retire_only_from_live_graph']); assert len(retired_labels)==4
retired_paths={'report/'+p for label in retired_labels for p in nav['targets'][label]['definitions']}; assert len(retired_paths)==3
old_counter=collections.Counter('report/'+p for p in old['main']['paths']); new_counter=collections.Counter(str(p.relative_to(W)) for p in new['main']['visited'])
assert old_counter-new_counter==collections.Counter(retired_paths)
assert set(old['main']['labels'])-set(new['main']['labels'])==retired_labels
assert not retired_labels & set(new['main']['labels']) and not retired_labels & old['main']['refs']
for label in retired_labels: assert nav['targets'][label]['incoming_refs']==[]
for path in retired_paths:
    assert rpath(path).read_bytes()==gitbytes(path) and (D/'before'/path).read_bytes()==gitbytes(path)
for label in nav['proposal']['keep']: assert new['main']['labels'][label]==1
assert old['main']['refs']<=new['main']['references']
assert old['heuristics']['paths']==[str(p.relative_to(R)) for p in new['heuristics']['visited']]
assert old['heuristics']['labels']==new['heuristics']['labels'] and old['heuristics']['refs']==new['heuristics']['references']
for path in new['heuristics']['visited']: assert path.read_bytes()==gitbytes(str(path.relative_to(W)))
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
method='report/features/scip-count-frontier.tex'
for path in methods-{method}: assert rpath(path).read_bytes()==gitbytes(path)
delta_path=Q/'implementation-documentation-delta.json'; delta=json.loads(delta_path.read_text())
assert delta['path']==method and sha(rpath(method).read_bytes())==delta['after_sha256']
assert rpath(delta['before_file']).read_bytes()==gitbytes(method) and rpath(delta['after_file']).read_bytes()==rpath(method).read_bytes()
reversed_method=rpath(method).read_text()
for replacement in reversed(delta['replacements']):
    assert reversed_method.count(replacement['after'])==1
    reversed_method=reversed_method.replace(replacement['after'],replacement['before'],1)
assert sha(reversed_method.encode())==delta['before_sha256'] and reversed_method.encode()==gitbytes(method)
doc_manifest=D/'manifest.json'; assert sha(doc_manifest.read_bytes())=='a5f4054aabf1f058d1055a791f754d735331701bd3a47ea0e9411a2b32c054e1'
packet_path=D/'packet.json'; assert sha(packet_path.read_bytes())=='34081c63f24a7fd64ebde4bbc1b9832883f84fc49e641ccdb7bfc1c6b61c357c'
packet=json.loads(packet_path.read_text()); assert packet['candidate']=='f6a65b63666e5eddaf86b81e451dc85908f7b49b' and packet['run_id']==40909287519
assert packet['recommendation']=='off' and packet['numerical_default']=='off' and packet['override'] is False
factual=E/'reviewed-implementation-documentation-review/review.json'; assert sha(factual.read_bytes())=='96a518c4abe2fe5b91b0bac0445c26baf5cc9644151d755caaedad6dd3e449be'
assert json.loads(factual.read_text())['result']=='PASS'
publication=E/'reviewed-publication-interface/addendum.json'; assert sha(publication.read_bytes())=='dcba14f86be577da51ba0a1a731f24aafc67d97da6e8419b97be4e26915b895c'
interface=json.loads(publication.read_text())
installs=[]
for record in interface['five_file_install_map']:
    path=Path(record['target']); prepared=D/'templates'/Path(record['source']).name
    assert sha(prepared.read_bytes())==record['sha256'] and path.read_bytes()==prepared.read_bytes()
    installs.append({'path':str(path.relative_to(W)),'sha256':record['sha256']})
assert len(installs)==5
for path in ['report/results/scip-count-frontier.tex','report/provenance/scip-count-frontier.tex','report/topics/discussion/count-frontier.tex']:
    assert (D/'before'/path).read_bytes()==gitbytes(path)
status_interface=interface['source_status_interface']; input_token=chr(92)+'input{'+status_interface['relative_input']+'}'
assert rpath(method).read_text().count(input_token)==1 and input_token not in (R/'results/scip-count-frontier.tex').read_text()
status=E/'source-status.tex'; assert new['main']['counts'][status]==1
preferred=[path for path in new['main']['visited'] if path.parent==E]; assert len(preferred)==cfg['expected_preferred_tex'] and all(new['main']['counts'][p]==1 for p in preferred)
assert sha((E/'results.tex').read_bytes())==interface['numeric_owner_driver']['sha256']
for path in retired_paths:
    relative=str(Path(path).relative_to('report'))
    assert relative in (R/'provenance/scip-count-frontier.tex').read_text()
repairs=list((R/'baselines/repairs').glob('*.tex')); assert len(repairs)==7
for path in repairs: assert path.read_bytes()==gitbytes(str(path.relative_to(W)))
tools=['PROTOCOL.md','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']
for path in tools: assert rpath(path).read_bytes()==gitbytes(path)
checklist=E/'checklist.json'; assert sha(checklist.read_bytes())=='3293d82b6cd8461cefbaf4137c164af00840de45b919a5089c8e39c2a836471a'
outputs=json.loads(checklist.read_text())['output_hash_manifest']; assert len(outputs)==14
for path,h in outputs.items(): assert sha((E/Path(path).name).read_bytes())==h,path
peer=Q/'preferred-packet-peer.json'; assert sha(peer.read_bytes())=='997a581c9ea5de6f49296a7be813f050847b2e701593ca8d8ef09a942d93fea4'
assert json.loads(peer.read_text())['check_count']==1255
portable=Q/'portable-input-manifest.json'; assert sha(portable.read_bytes())=='b53cd181cd7625aa0868728d3474a0aeeb47e4bb64e09f15d0b60939018ab6b4'
assert json.loads(portable.read_text())['input_count']==69
master_path='report/data/campaign-decisions/measured-decisions.json'; ledger_path='report/decisions.csv'
oldmaster=json.loads(gitbytes(master_path)); master=json.loads(rpath(master_path).read_text()); assert len(oldmaster)==59 and len(master)==60 and master[:59]==oldmaster
oldledger=gitbytes(ledger_path); ledger=rpath(ledger_path).read_bytes(); assert ledger.startswith(oldledger)
assert len(list(csv.DictReader(io.StringIO(oldledger.decode()))))==67 and len(list(csv.DictReader(io.StringIO(ledger.decode()))))==68
bindings=[]
for feature in source['features']:
    for key in ['chapter','implementation','theory','results','discussion','provenance']:
        if key in feature and key+'_sha256' in feature:
            assert sha(rpath(feature[key]).read_bytes())==feature[key+'_sha256'],feature[key]
            bindings.append({'path':feature[key],'sha256':feature[key+'_sha256']})
assert sha((R/'main.pdf').read_bytes())==cfg['final_pdf_sha256']
result={
 'result':'PASS','scope':'Final frontier graph, exact reviewed documentary status reverse, saved source-head/data-role bindings and chronological conservation only. No source/math/raw/numerical/test/build/remote replay or final campaign/PDF-readiness gate.',
 'parent_commit':P,'manifest_sha256':sha(Path(args.manifest).read_bytes()),'documents':counts,
 'retired_old_generated_inputs':sorted(retired_paths),'retired_old_data_labels':sorted(retired_labels),'retired_labels_have_no_incoming_refs':True,'retained_old_git_working_and_before_snapshot_bytes_exact':True,
 'generic_topic_app_legacy_navigation_preserved':nav['proposal']['keep'],'no_old_value_aliases':True,'all_other_old_paths_labels_and_ref_targets_retained':True,'archive_graph_and_all_bytes_exact':True,
 'literal_method_theory_files':64,'full_current_implementation_text_reverse_restores_parent':True,'all65_contracts_carried':True,'seven_baseline_math_fragments_literal':True,
 'implementation_documentation_delta_sha256':sha(delta_path.read_bytes()),'approved_doc_manifest_sha256':sha(doc_manifest.read_bytes()),'approved_doc_packet_sha256':sha(packet_path.read_bytes()),'factual_doc_review_sha256':sha(factual.read_bytes()),
 'five_exact_installs':installs,'source_status_included_by_implementation_once_only':True,'quantitative_driver_has_no_doc_or_topic_provenance_role':True,'publication_install_interface_sha256':sha(publication.read_bytes()),
 'preferred_outputs_literal':14,'preferred_evidence_tex_including_doc_status':len(preferred),'safe_portable_inputs_carried':69,'preferred_peer_sha256':sha(peer.read_bytes()),'preferred_peer_checks_carried':1255,
 'master60_prior59_objects_prefix_exact':True,'ledger68_prior67_rows_header_byte_prefix_exact':True,'current_candidate':'f6a65b63666e5eddaf86b81e451dc85908f7b49b','only_new_run':40909287519,
 'current_recommendation':'off','full_protocol_default':'off','explicit_override':False,'old_cf987_a767_and_820_history_not_current_result':True,
 'source_content_bindings_checked':len(bindings),'source_content_bindings':bindings,
 'unchanged_tools_sha256':{path:sha(rpath(path).read_bytes()) for path in tools},'topic_map_sha256':sha(rpath(map_path).read_bytes()),
 'final_pdf_sha256':cfg['final_pdf_sha256'],'final_pages_reported_by_owner':cfg['final_pages_reported_by_owner'],
 'main_files_sha256':{str(path.relative_to(W)):sha(path.read_bytes()) for path in new['main']['visited']}}
outpath.parent.mkdir(parents=True,exist_ok=True); outpath.write_text(json.dumps(result,indent=2)+chr(10))
print(json.dumps({'result':'PASS','documents':counts,'retired_inputs':3,'retired_data_labels':4,'output':str(outpath),'sha256':sha(outpath.read_bytes())}))
