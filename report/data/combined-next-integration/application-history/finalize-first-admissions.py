from pathlib import Path
import csv
import datetime
import hashlib
import io
import json
import re
import shutil
import sys

base = Path('/home/sgusev/work/minlp-theory-speed-20261030')
root = Path('/home/sgusev/worktrees/minlp-campaign-report')
proposal = base / 'root-integration-next/scip-port-proposal'
sys.path.insert(0, str(root / 'report/tools'))
import measured_extension as gate
import check_topic_report as checker

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(name): return json.loads((root / name).read_text())
def write(name, value):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(value, indent=2) + '\n')
def replace(name, before, after):
    p = root / name
    text = p.read_text()
    assert text.count(before) == 1, (name, before)
    p.write_text(text.replace(before, after))

protected = json.loads((base / 'preserved-worktree.json').read_text())['files']
for n, h in protected.items(): assert sha(root / n) == h, n
plan = json.loads((proposal / 'application-manifest.json').read_text())
ready = json.loads((proposal / 'ready.json').read_text())
assert ready['ready_for_root_apply']
assert sha(proposal / 'application-manifest.json') == '151247e224586201045cb28452012a92a1c1258766540de7431e1b094fd0175d'
for item in plan['files']:
    p = root / item['destination']
    assert item['destination'] not in protected
    assert sha(Path(item['source'])) == item['sha256']
    before = item.get('required_input_sha256')
    assert (not p.exists()) if before is None else (p.is_file() and sha(p) == before), item['destination']
for item in plan['files']:
    p = root / item['destination']
    p.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(item['source'], p)

snapshot = root / 'report/data/combined-next-integration/preapplication-path'
snapshot.mkdir(parents=True, exist_ok=True)
for name in ('normalization.json', 'acceptance.json'):
    shutil.copyfile(root / 'report/data/measured-topic-extension/path-r1' / name, snapshot / name)
shutil.copyfile(base / 'report-path-seven/proposed/report/topics/quadratic-path-cuts.tex', snapshot / 'chapter.tex')
shutil.copyfile(base / 'report-path-seven/proposed/report/topics/discussion/quadratic-path-cuts.tex', snapshot / 'discussion.tex')

(root / 'report/topics/quadratic-path-cuts.tex').write_text(r'''\chapter{Quadratic path cuts: separate R1 OFF decisions}
\label{ch:theory-quadratic-path}
\label{ch:topic-quadratic-path-cuts}
ROOT accepted the two source-specific R1 comparisons as OFF without
overrides. They remain independent measurements against their respective
frozen baselines. The main registry now has 22 topics and 43 measured
implementations, with 13 ON and 30 OFF recommendations. The exact shared
theory below retains its earlier pre-implementation checkpoint; its
pending statements describe that historical stage.
\input{topics/theory/quadratic-path-cuts}
\section{Discopt implementation and local evidence}
\label{ch:discopt-quadratic-path-cuts}
\input{features/discopt-quadratic-path-cuts}
\input{results/discopt-quadratic-path-cuts}
\section{SCIP implementation and local evidence}
\label{ch:scip-quadratic-path-cuts}
\input{features/scip-quadratic-path-cuts}
\input{results/scip-quadratic-path-cuts}
\input{topics/discussion/quadratic-path-cuts}
''')
provenance = root / 'report/chapters/measurement-provenance.tex'
text = provenance.read_text()
assert text.count('\\input{provenance/discopt-quadratic-path-cuts}') == 1
provenance.write_text(text.replace('\\input{provenance/discopt-quadratic-path-cuts}',
    '\\input{provenance/discopt-quadratic-path-cuts}\n\\input{provenance/scip-quadratic-path-cuts}'))

# The old proposal is preserved verbatim above; the live report states its
# actual normalized admission instead of leaving a present-tense proposal.
p = root / 'report/provenance/discopt-quadratic-path-cuts.tex'
text = p.read_text()
text = text.replace('The normalized admission remains a\nproposal until ROOT applies it. No later workflow outcome is used here.',
    'ROOT has applied this exact normalization. Its original preapplication\nrecord remains under \\path{data/combined-next-integration/preapplication-path/}.\nThe separate ROOT integration receipt records the final actual report\nchecks, reviews and publication. Later SCIP evidence has its own independent\nadmission and does not change Discopt R1 DATA or its OFF judgment.')
p.write_text(text)
normalization = read('report/data/measured-topic-extension/path-r1/normalization.json')
normalization.pop('actual_report_integration_reviewed', None)
normalization['authority'] = 'ROOT accepted exact publication-path normalization of the unchanged external R1 DATA/OFF judgment.'
normalization['root_actual_integration_receipt'] = 'report/data/combined-next-integration/root-integration.json'
normalization['scope'] = 'Original inputs and DATA votes unchanged. Actual final report approval is separately recorded; preapplication proposal bytes remain preserved.'
write('report/data/measured-topic-extension/path-r1/normalization.json', normalization)

common_old = '''The original campaign remains completed 20-topic/40-implementation history,
with 13 ON and 27 OFF. Book R1 was the 21/41/13/28 checkpoint and remains
unchanged. Path R1 adds one Discopt OFF admission, giving 22/42/13/29.
SCIP path is qualified-unmeasured; the subsequent book repair is also
qualified without a new admitted result. The seven new theory chapters,
JC05 and BT03 remain UNMEASURED with separate per-solver source/cost gates.
Chapter~\\ref{ch:development-status} dates these distinctions and the exact
later-source qualifications. No isolated gains are combined.'''
common_new = '''The original 20-topic/40-implementation campaign and book R1 checkpoint
remain unchanged history. The quadratic-path chapter owns both independently
accepted R1 OFF decisions. The book repair has no admitted new-source result.
The nine additional theory families, JC05, BT03 and the cheap-quadratic
engineering follow-up remain unmeasured; their native source, publication
and cost gates are separate. Chapter~\\ref{ch:development-status} and the later
diagnostic chapters record the current boundaries. No isolated gains are pooled.'''
for name in ('report/chapters/introduction.tex', 'report/chapters/features.tex', 'report/chapters/final.tex'):
    replace(name, common_old, common_new)
    p = root / name
    text = p.read_text().replace('42 measured', '43 measured').replace('42 solver', '43 solver').replace('All 42', 'All 43')
    text = text.replace('13 ON and 29 OFF', '13 ON and 30 OFF')
    text = text.replace('six ON and fourteen OFF', 'six ON and fifteen OFF')
    text = text.replace('six ON and\nfourteen OFF', 'six ON and\nfifteen OFF')
    text = text.replace('The twenty current SCIP', 'The twenty-one current SCIP').replace('All twenty current SCIP', 'All twenty-one current SCIP')
    text = text.replace('Discopt R1 is accepted OFF and SCIP is qualified-unmeasured.', 'Both source-specific R1 comparisons are accepted OFF.')
    text = text.replace('Quadratic path cuts} & Off & Qualified, unmeasured', 'Quadratic path cuts} & Off & Off')
    text = text.replace('in both solvers. Book/star cuts and quadratic-path cuts add measured\nDiscopt implementations; both SCIP variants are deferred or unmeasured.',
        'in both solvers. Book/star cuts adds one measured Discopt implementation;\nquadratic-path cuts adds one measured implementation in each solver.')
    p.write_text(text)

replace('report/chapters/baselines.tex', 'All twenty corrected-source\nimplementations have their required qualification and measured advice:',
    'The twenty original corrected-source implementations have their required\nqualification and measured advice:')
replace('report/chapters/baselines.tex', 'advice for its existing run, not another measurement.',
    'advice for its existing run, not another measurement. The new SCIP path\nR1 comparison also uses AB5 and its own matching self/cache reference.')
replace('report/chapters/theory-roadmap.tex', '\\label{ch:theory-roadmap}', r'''\label{ch:theory-roadmap}
This planning chapter retains the original 20-topic/40-implementation
campaign checkpoint. Its counts and statements about candidates having no
new performance decision describe that earlier stage. Later book/star and
quadratic-path admissions are documented in their owning chapters and the
current development status. The deduplicated 45-family inventory remains
unchanged; conditional scopes are not ready implementation commitments.
''')

status = root / 'report/chapters/development-status.tex'
text = status.read_text()
start = text.index('This status records')
end = text.index('\\begin{longtable}')
text = text[:start] + r'''The current main registry contains 22 measured mathematical topics and
43 solver implementations, with 13 ON and 30 OFF recommendations. The
master has 26 topics, 47 features, 64 performance records and 75 ledger
rows. Original campaign and book R1 history remain unchanged. Both path
R1 comparisons are accepted OFF separately. The additional theory and
diagnostic chapters supply no measured counts or advice.

The following table preserves the earlier 06:02:43 UTC source/cost
checkpoint. Later nuclear and cubic diagnostics supersede only the stated
missing-map or missing-query evidence; the native diagnostic chapter records
those exact later findings. No source/cost deferral is a no-benefit theorem.

''' + text[end:]
text = text.replace('Family & Current evidence & Next gate in each solver', 'Family & Evidence at earlier checkpoint & Next gate in each solver')
text = text.replace('No result or DATA decision is ingested here. This is a dated later-source\nqualification only, with book R1 still OFF; it adds no book measurement,\nadvice, acceptance or ledger event. A separate source-history migration\nproposal owns future R2 admission. The existing one-current-decision\nruntime gate is unchanged, with no fake ID or count increase.',
    'The comparison completed and all five artifacts were preserved; its DATA\nreviews and repaired-source decision remain pending. Book R1 stays OFF at\nits original source and run. Installed source-history tooling preserves\nthat first admission and permits only an independently root-pinned accepted\nsuccessor. Its \\texttt{HISTORY\\_SHA256=None} authorizes no successor here.\nThis qualification adds no book measurement, advice or ledger event.')
text += r'''
\section{Conditional next implementation scopes}
The complete stored \path{nuclearva} model is now mapped independently in
both readers, and a certified finite final-lambda cap survives ordinary
presolve as a useful hypothesis. SCIP also has a genuine post-RLT cubic
checkpoint supporting a small fixed-row pilot; Discopt still lacks its
corresponding current native primal acquisition. These are later findings,
not new measured speed results. IM02's cheap complete-objective integer
floor and the cheap native quadratic follow-up supply separate narrow
Discopt pilot hypotheses. IM07 and JC09 remain source/cost deferred.
ROOT must finish actual report validation and separately release each
bounded default-OFF author. Native publication/readback, whole cost,
deterministic OFF and exact-option activation, two whole-source reviews
and an isolated comparison remain required. No merge is authorized.
'''
status.write_text(text)

readme = root / 'report/README.md'
text = readme.read_text().replace('22 topics /42', '22 topics /43').replace('22/42/13/29', '22/43/13/30')
text = text.replace('42 measured', '43 measured').replace('13 ON / 29 OFF', '13 ON / 30 OFF')
marker = 'The [book/star theory chapter]'
assert text.count(marker) == 1
text = text.replace(marker, 'The following two paragraphs preserve the earlier theory-only checkpoints.\nCurrent measured book and path results are in their owning topic chapters;\nimplementation/pending statements in these older checkpoints are historical.\n\n' + marker)
readme.write_text(text)
tools_readme = root / 'report/tools/README.md'
text = tools_readme.read_text().replace('main22 topics/42 implementations/13 ON/29 OFF', 'main22 topics/43 implementations/13 ON/30 OFF').replace('master26 topics/46 features/63 performance records/74 ledger rows', 'master26 topics/47 features/64 performance records/75 ledger rows')
text = text.replace('Pending entries retain qualified-unmeasured SCIP path plus JC05, BT03 and the\nseven new theory source/cost deferrals, without measured counts or advice.', 'Pending entries retain JC05, BT03 and the nine additional theory source/cost\ndeferrals, without measured counts or advice. Both path ports have separate\naccepted R1 OFF admissions.')
text = text.replace('SCIP\npath is qualified-unmeasured.', 'SCIP\npath has its own accepted OFF measurement.')
tools_readme.write_text(text)

mapping = read(gate.REGISTRIES[0]); source = read(gate.REGISTRIES[1]); matrix = read(gate.REGISTRIES[2])
topic = next(t for t in mapping['topics'] if t['id'] == 'jc02-path-cuts')
new_feature = json.loads((proposal / 'feature-map-fragment.json').read_text())
assert new_feature['id'] == 'scip-quadratic-path-cuts' and len(topic['features']) == 1
topic['features'].append(new_feature)
mapping['solver_feature_count'] += 1
mapping['document_counts'] = gate.counts(mapping['topics'])
source['document_counts'] = mapping['document_counts']
src = {key: (topic[key] if key in ('chapter', 'theory', 'discussion') else new_feature[key]) for key in gate.LAYERS}
src.update(solver='scip', feature='quadratic-path-cuts', topic=topic['id'], document='main',
    topic_label=topic['chapter_label'], implementation_labels=new_feature['implementation_labels'],
    candidate='9db9517c01fca08d866fc548565f6a3dfd37fe5e', pr='https://github.com/sergey-gusev94/scip-dev/pull/31')
source['features'].append(src)
fragment = json.loads((proposal / 'metadata-fragment.json').read_text())
keys = ('feature', 'solver', 'accepted_recommendation', 'numerical_default', 'judgment_override', 'judgment_reason', 'merged', 'branch_switch_default', 'baseline', 'candidate', 'run', 'runs', 'candidate_options', 'full', 'affected', 'artifacts', 'title', 'display_name')
record = {k: fragment[k] for k in keys}
record.update(chapter=topic['chapter'], chapter_label=topic['chapter_label'],
    root_receipt='report/data/measured-topic-extension/scip-path-r1/acceptance.json', root_receipt_sha256='PENDING_SEAL')
matrix.append(record)
ledger_path = root / gate.REGISTRIES[3]
old_bytes = ledger_path.read_bytes()
fields, rows = gate.ledger_bytes(old_bytes)
event = dict.fromkeys(fields, '')
event.update(date='2026-10-30', solver='scip', kind='feature', name='quadratic-path-cuts',
    pr=src['pr'], commit=record['candidate'], baseline=record['baseline'], runs=' '.join(record['runs']),
    outcome='off', chapter=topic['chapter'].removeprefix('report/'),
    note='SCIP JC02 R1 OFF/default OFF without override. Preserve all6 unexplained losses(4clear,2borderline),360 directional adverse names,4 inherited wrong/7errors and all process/reference limits. Own295 declaration and corrected-self407792; no native trace/causal attribution or self waiver. Separate Discopt R1 and later book source remain independent. No merge/default/baseline change.')
stream = io.StringIO(newline=''); csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(event)
assert old_bytes.endswith(b'\n')
ledger_path.write_bytes(old_bytes + stream.getvalue().encode())
rows.append(event)
write(gate.REGISTRIES[0], mapping)

descriptor = read(gate.DESCRIPTOR)
descriptor['pending'] = [p for p in descriptor['pending'] if p['topic_id'] != topic['id']]
for fid in ('im07-product-category-endpoints', 'jc09-middle-band-pooling-cuts'):
    assert not any(p['topic_id'] == fid for p in descriptor['pending'])
    descriptor['pending'].append({'topic_id': fid, 'solvers': {'discopt': 'deferred', 'scip': 'deferred'}})
descriptor['admissions'].append({'feature': new_feature['id'], 'acceptance': {'path': record['root_receipt'], 'sha256': 'PENDING_SEAL'}})

# Seal both first-admission sources against the final SHARED JC02 graph.
graph = checker.include_graph(root / 'report', 'main.tex')
for feature in topic['features']:
    fid = feature['id']
    s = next(x for x in source['features'] if x['solver'] + '-' + x['feature'] == fid)
    r = next(x for x in matrix if x['feature'] == fid)
    for key in gate.LAYERS: s[key + '_sha256'] = sha(root / s[key])
    if fid == 'scip-quadratic-path-cuts':
        receipt = {k: fragment[k] for k in ('solver', 'candidate', 'baseline', 'run', 'candidate_options', 'feature', 'pr')}
        receipt.update(schema=1, status='ACCEPTED', merged=False, default_enabled=False,
            correctness_passed=True, correctness_scope=fragment['correctness_passed_scope'], losses_explained=False,
            qualification=fragment['qualification'], evidence=fragment['evidence'], data_reviews=fragment['data_reviews'],
            original_root_judgment=fragment['original_root_judgment'],
            authority_basis='ROOT accepted unchanged exact DATA/source qualification and publication-path normalization; final actual report approval is separate.',
            root_actual_integration_receipt='report/data/combined-next-integration/root-integration.json')
    else:
        receipt = read(r['root_receipt'])
    event_for = next(e for e in rows if e['solver'] + '-' + e['name'] == fid)
    receipt.update(topic_sha256=gate.object_hash({k: v for k, v in topic.items() if k != 'features'}),
        feature_map_sha256=gate.object_hash(feature), source_sha256=gate.object_hash(s),
        record_sha256=gate.object_hash({k: v for k, v in r.items() if k not in ('root_receipt', 'root_receipt_sha256')}),
        ledger_sha256=gate.object_hash(event_for),
        source_dependencies={p.relative_to(root).as_posix(): sha(p) for p in sorted(gate.source_dependencies(root, topic, feature, graph))})
    write(r['root_receipt'], receipt)
    h = sha(root / r['root_receipt']); r['root_receipt_sha256'] = h
    next(a for a in descriptor['admissions'] if a['feature'] == fid)['acceptance']['sha256'] = h
write(gate.REGISTRIES[1], source); write(gate.REGISTRIES[2], matrix); write(gate.DESCRIPTOR, descriptor)
pin = sha(root / gate.DESCRIPTOR)
p = root / 'report/tools/measured_extension.py'
p.write_text(re.sub(r"^TRANCHE_SHA256 = '[0-9a-f]{64}'$", "TRANCHE_SHA256 = '" + pin + "'", p.read_text(), flags=re.M))
assert sha(root / 'report/topics/theory/quadratic-path-cuts.tex') == '71a7704d404c4259f1ef9cf5bd25b5d19b1d125ab4cab8063179f34642675770'
for n, h in protected.items(): assert sha(root / n) == h, n
write('report/data/combined-next-integration/root-first-admission-changes.json', {
    'schema': 1, 'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'SCIP_proposal_manifest_sha256': sha(proposal / 'application-manifest.json'),
    'SCIP_exact_files_applied': len(plan['files']), 'publication_paths': [x['destination'] for x in plan['files']],
    'root_modified_paths': ['report/topics/quadratic-path-cuts.tex', 'report/chapters/measurement-provenance.tex', 'report/provenance/discopt-quadratic-path-cuts.tex', 'report/data/measured-topic-extension/path-r1/normalization.json', 'report/data/measured-topic-extension/path-r1/acceptance.json', *gate.REGISTRIES, gate.DESCRIPTOR, 'report/tools/measured_extension.py', 'report/chapters/introduction.tex', 'report/chapters/features.tex', 'report/chapters/final.tex', 'report/chapters/baselines.tex', 'report/chapters/theory-roadmap.tex', 'report/chapters/development-status.tex', 'report/README.md', 'report/tools/README.md'],
    'main': {'topics': 22, 'implementations': 43, 'ON': 13, 'OFF': 30},
    'master': {'topics': 26, 'features': 47, 'performance_records': 64, 'ledger_rows': 75},
    'tranche_sha256': pin, 'successor_authorized': False, 'book_R1_unchanged': True,
    'Discopt_path_normalization': 'Rebound only before its first actual publication, to final shared path graph including independent SCIP first port; original DATA/source/metric/judgment unchanged and proposal snapshot preserved.',
    'SCIP_path_admission': 'ROOT accepted source-specific OFF without override after two independent DATA PASS reviews; no new source or vote manufactured.',
    'actual_report_integration_review': 'PENDING final bytes/PDF and two whole-final reviews', 'protected_files_unchanged': 476})
print(json.dumps({'SCIP_applied': len(plan['files']), 'tranche_sha256': pin, 'main': '22/43/13/30', 'ledger_rows': len(rows)}, indent=2))
