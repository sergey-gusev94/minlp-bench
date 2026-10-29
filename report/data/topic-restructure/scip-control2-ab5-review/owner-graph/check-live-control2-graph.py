#!/usr/bin/env python3
"""Bounded descriptive control2 report graph/conservation check; run only after owner LIVE.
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
assert cfg.get('checklist_sha256') and cfg.get('authority_sha256'), 'Actual sealed checklist/peer/operator authority pins required'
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
assert (len(old['main']['paths']),len(old['main']['labels']),len(old['main']['refs']))==(623,606,141)
old_counter=collections.Counter('report/'+p for p in old['main']['paths'])
new_counter=collections.Counter(str(p.relative_to(W)) for p in new['main']['visited'])
assert not old_counter-new_counter, 'All old623 input expansions must remain'
assert old['main']['labels'].keys()<=new['main']['labels'].keys()
assert old['main']['refs']<=new['main']['references']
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
source_path='report/data/campaign-execution/current-source-chapters.json'; source=json.loads(rpath(source_path).read_text()); oldsource=json.loads(gitbytes(source_path))
assert source['features']==oldsource['features'], 'No current feature/source-map entry changes'
methods={f[k] for f in source['features'] if f.get('document')=='main' for k in ['implementation','theory']}; assert len(methods)==65
for path in methods: assert rpath(path).read_bytes()==gitbytes(path)
repairs=list((R/'baselines/repairs').glob('*.tex')); assert len(repairs)==7
for path in repairs: assert path.read_bytes()==gitbytes(str(path.relative_to(W)))
tools=['PROTOCOL.md','report/tools/analyze_run.py','report/tools/decision_impact_table.py','report/tools/check_topic_report.py']
for path in tools: assert rpath(path).read_bytes()==gitbytes(path)
master_path='report/data/campaign-decisions/measured-decisions.json'; ledger_path='report/decisions.csv'
assert rpath(master_path).read_bytes()==gitbytes(master_path) and len(json.loads(rpath(master_path).read_text()))==58
assert rpath(ledger_path).read_bytes()==gitbytes(ledger_path)
assert len(list(csv.DictReader(io.StringIO(rpath(ledger_path).read_text()))))==66
E=rpath(cfg['preferred_evidence']); wrapper=rpath(cfg['control_wrapper'])
preferred=[p for p in new['main']['visited'] if p.parent==E]
assert len(preferred)==cfg['expected_preferred_tex'] and all(new['main']['counts'][p]==1 for p in preferred)
added=list((new_counter-old_counter).elements())
assert all(Path(p).parent==Path(cfg['preferred_evidence']) or p==cfg['control_wrapper'] for p in added)
assert new_counter[cfg['control_wrapper']]==1
changed_old=[]
for path in old_counter:
    if rpath(path).read_bytes()!=gitbytes(path): changed_old.append(path)
assert set(changed_old)<=set(cfg['allowed_editorial_paths']), changed_old
# Revert only the owner's declared current editorial/status changes in memory.
Q=R/'data/topic-restructure/scip-control2-ab5-review'; status_delta=Q/'status-deltas.json'
assert sha(status_delta.read_bytes())=='bb0a82b23f4042cd4e3675e273dff741a55a47bf85e764688dd737cb54a21699'
deltas=json.loads(status_delta.read_text())['files']; restored={}
for change in reversed(deltas):
    path=change['path']; text=restored.get(path,rpath(path).read_text())
    assert sha(text.encode())==change['after_sha256']
    assert sha(rpath(change['before_snapshot']).read_bytes())==change['before_sha256']
    for replacement in reversed(change['replacements']):
        assert text.count(replacement['after'])==1
        text=text.replace(replacement['after'],replacement['before'],1)
    assert sha(text.encode())==change['before_sha256']; restored[path]=text
for path,text in restored.items(): assert text.encode()==gitbytes(path),path
impact='report/features/generated/decision-impact.tex'; assert rpath(impact).read_bytes()==gitbytes(impact)
portable=Q/'portable-input-manifest.json'; assert sha(portable.read_bytes())=='fa0c67f8af54ba217a86bbc6d044cd12e4deb7d09d81e7a8b6773469eddf91ea'
assert json.loads(portable.read_text())['input_count']==62
checklist=E/'checklist.json'; assert sha(checklist.read_bytes())==cfg['checklist_sha256']
packet=json.loads(checklist.read_text()); outputs=packet['output_hash_manifest']; assert len(outputs)==15
for path,h in outputs.items(): assert sha((E/Path(path).name).read_bytes())==h,path
for path,h in cfg['authority_sha256'].items(): assert sha(rpath(path).read_bytes())==h,path
bindings=[]
for feature in source['features']:
    for key in ['chapter','implementation','theory','results','discussion','provenance']:
        if key in feature and key+'_sha256' in feature:
            assert sha(rpath(feature[key]).read_bytes())==feature[key+'_sha256'],feature[key]
            bindings.append({'path':feature[key],'sha256':feature[key+'_sha256']})
assert sha((R/'main.pdf').read_bytes())==cfg['final_pdf_sha256']
result={
 'result':'PASS','scope':'Descriptive current control2 graph, literal contracts/advice and saved authority bindings only. No source/proof/raw/numerical/test/build/remote replay, feature decision or overall campaign-readiness judgment.',
 'parent_commit':P,'manifest_sha256':sha(Path(args.manifest).read_bytes()),'documents':counts,
 'all623_old_input_expansions_retained':True,'all606_old_labels_retained':True,'all141_old_reference_targets_retained':True,
 'new_input_paths':added,'changed_old_editorial_paths':changed_old,
 'all65_method_theory_files_literal':True,'seven_baseline_math_fragments_literal':True,'archive_graph_and_complete_bytes_exact':True,
 'feature_source_map_entries_literal':True,'owner_status_delta_sha256':sha(status_delta.read_bytes()),'all_declared_status_changes_fully_reverse_to_parent':True,'impact_table_literal':True,'portable_input_manifest_sha256':sha(portable.read_bytes()),'producer_peer_checks_carried':1335,'master58_bytes_unchanged':True,'ledger66_bytes_unchanged':True,'no_feature_or_baseline_event_or_advice_change':True,
 'source_content_bindings_checked':len(bindings),'source_content_bindings':bindings,
 'preferred_outputs_literal':15,'preferred_evidence_tex_inputs':len(preferred),'portable_inputs_carried':62,
 'checklist_sha256':sha(checklist.read_bytes()),'saved_authority_sha256':cfg['authority_sha256'],
 'control_role_limits':'Four actual user logical slots remain separate from source-specific feature advice, self/noise authority and historical diagnostics. Four fresh AB5 arms across three dedicated workflows give six derived pairs; cached BASE counts once. No new baseline/noise event, causal attribution or inherited risk waiver follows.',
 'topic_map_sha256':sha(rpath(map_path).read_bytes()),'unchanged_tools_sha256':{p:sha(rpath(p).read_bytes()) for p in tools},
 'final_pdf_sha256':cfg['final_pdf_sha256'],'final_pages_reported_by_owner':cfg['final_pages_reported_by_owner'],
 'main_files_sha256':{str(p.relative_to(W)):sha(p.read_bytes()) for p in new['main']['visited']}}
outpath.parent.mkdir(parents=True,exist_ok=True); outpath.write_text(json.dumps(result,indent=2)+chr(10))
print(json.dumps({'result':'PASS','documents':counts,'output':str(outpath),'sha256':sha(outpath.read_bytes())}))
