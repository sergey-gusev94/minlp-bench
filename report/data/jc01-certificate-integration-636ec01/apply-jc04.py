"""ROOT's exact storage, normalization and append-only JC04 adoption.

This does not grant the final actual-report publication gate or release code.
"""
from pathlib import Path
import csv
import hashlib
import io
import json
import re
import shutil
import subprocess

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = B / 'report-jc01-integration-636ec01'
N = R / 'report/data/jc01-certificate-integration-636ec01'
P = B / 'jc04-first-admission-proposal-636'
T = B / 'jc04-official-evidence-transport-636'
C = '636ec0144a52910bc9a98f7e78457dd47e7ba715'
FID = 'scip-shared-scalar-cubic-cuts'
TID = 'jc04-shared-scalar-graphs'


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def sha(path):
    return digest(path.read_bytes())


def load(path):
    return json.loads(path.read_bytes())


def dump(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def oh(value):
    return digest(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode())


def git(path):
    return subprocess.check_output(['git', '-C', str(R), 'show', C + ':' + path])


owned = set(load(D / 'publication-paths.json'))
assert sha(P / 'packet-manifest.json') == '18c086c824fa75df614dbc28982eba766e1f00bf356e622e864b4c1a38756f37'
assert sha(T / 'ready.json') == '6a822cfce07548619f8cc98a0ea5f46cf97643af378526bf1c7febd98a5d0723'
transport = load(T / 'application-manifest.json')
proposal = load(P / 'application-manifest.json')

# Check every preimage before any mutation. Both private verifiers already pass.
for row in transport['files']:
    assert sha(T / row['source']) == row['sha256']
    assert not (R / row['path']).exists(), row['path']
for row in proposal['files']:
    assert sha(P / row['proposal_path']) == row['sha256']
    dest = R / row['destination']
    if row['preimage'] is None:
        assert not dest.exists(), dest
    else:
        assert sha(dest) == row['preimage']['sha256'], dest

for row in transport['files']:
    dest = R / row['path']
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(T / row['source'], dest)
    owned.add(row['path'])
for row in proposal['files']:
    dest = R / row['destination']
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(P / row['proposal_path'], dest)
    owned.add(row['destination'])

controls = load(R / 'report/data/jc04-official-DATA-41048856763/role-controls.json')
judgment_ref = {k: controls['ROOT_judgment'][k] for k in ('path', 'sha256')}
assert sha(R / judgment_ref['path']) == judgment_ref['sha256'] == 'c6002425b2dedf3da25dfa026ae13f11c046141b1d985cda1e3e6db5c443e959'
judgment = load(R / judgment_ref['path'])
assert judgment['official_DATA_accepted'] and judgment['ROOT_performance_judgment'] == 'OFF'
assert not judgment['judgment_override'] and not judgment['losses_explained']

base = 'report/data/measured-topic-extension/jc04-r1/'
qual = load(R / (base + 'qualification.json'))
for name in ('original_ready', 'original_source_capture_and_native_qualification'):
    ref = qual[name]
    assert sha(R / ref['path']) == ref['sha256']
qual['normalization_status'] = 'ROOT_ADOPTED_EXACT_PATH_EQUIVALENCE'
qual['authority_scope'] = 'ROOT adopts the already completed source/native qualification and exact original paths; this restatement grants no new source approval, DATA vote or actual-report acceptance.'
dump(R / (base + 'qualification.json'), qual)

receipt = load(R / (base + 'acceptance.json'))
for role in ('a', 'b'):
    rev = load(R / (base + f'data-review-{role}.json'))
    refs = controls['roles'][role]
    for ref in refs.values():
        assert sha(R / ref['path']) == ref['sha256']
    original = load(R / refs['review_json']['path'])
    original_receipt = load(R / refs['receipt']['path'])
    # ROOT has inspected the full originals; do not change their bytes or vote.
    root_vote = next(x for x in judgment['reviews'] if x['role'] == role)
    assert root_vote['verdict'] == 'PASS' and root_vote['full_scope']
    assert root_vote['recommendation'] == 'OFF' and not root_vote['override']
    assert root_vote['receipt']['sha256'] == refs['receipt']['sha256']
    rev.update(status='ROOT_ADOPTED_COMPLETE_ORIGINAL_OFFICIAL_DATA', reviewer_id=root_vote['identity'],
               model='gpt-6.1-sol', verdict='PASS', numerical_default='OFF', recommendation='OFF', override=False,
               normalization_status='ROOT_ADOPTED_EXACT_EVIDENCE_PATH_NORMALIZATION',
               scope='Existing complete independent official DATA accuracy/completeness vote. Original bytes and whole output packet preserved; no new vote or signed model/runtime attestation.')
    rev.pop('original_official_receipt')
    rev.pop('original_complete_output_manifest')
    rev['original_review'] = {k: refs['review_json'][k] for k in ('path', 'sha256')}
    rev['original_report'] = {k: refs['review_md'][k] for k in ('path', 'sha256')}
    rev['original_receipt'] = {k: refs['receipt'][k] for k in ('path', 'sha256')}
    rev['original_output_manifest'] = {k: refs['complete_output_manifest'][k] for k in ('path', 'sha256')}
    rev['original_ROOT_judgment'] = judgment_ref
    rev['model_identity_basis'] = 'Distinct native agent identity, inherited parent gpt-6.1-sol without override; original receipts and original release are preserved. No signed runtime attestation claimed.'
    dump(R / (base + f'data-review-{role}.json'), rev)

# Current editorial context changes only new mapped layers and a new owner suffix.
p = R / 'report/topics/shared-scalar-graphs.tex'
p.write_text(r'''\chapter{Shared-scalar cubic graph cuts}
\label{ch:topic-jc04-shared-scalar}
This first measured SCIP port belongs to the existing JC04 family. Both
complete official DATA reviews pass. ROOT accepts the finite recorded DATA
and recommends OFF, without override. No runtime default changes or speed
benefit follow. The full earlier derivation, native qualification and
119-page observation remain in Chapter~\ref{ch:shared-scalar-graphs}.
\input{topics/theory/shared-scalar-graphs}
\label{ch:scip-shared-scalar-cubic-cuts}
\input{features/scip-shared-scalar-cubic-cuts}
\input{results/scip-shared-scalar-cubic-cuts}
\input{topics/discussion/shared-scalar-graphs}
''')
p = R / 'report/topics/discussion/shared-scalar-graphs.tex'
s = p.read_text()
s = s[:s.index('The proposed disposition is OFF')] + r'''ROOT's disposition is OFF for this isolated SCIP source, without override,
after two independent complete official DATA PASS reviews. Discopt stays
independently source/cost deferred. This is one first measured port in
existing JC04. Main membership is now 24 topics and 45 assessments, with
13 ON and 32 OFF; master membership is 28 topics, 49 features, 67 matrix
records and 78 ledger rows. Five first ports, six extension measurements
and one source successor are recorded. Theory packets cover 26 of the
45 inventory families; 19 remain.

The complete original chapter remains once in the report. Its dated
UNMEASURED/UNACCEPTED and 22/43 or 23/44 statements are retained checkpoints.
The current appended owner context and this first-admission chapter state
the new DATA acceptance and OFF decision. All old matrix objects, ledger
bytes, admission receipts, first-source identities and book R2 selection
remain unchanged. The fuller centered cubic localizers are existing theory;
they need separate strength, native cost and experiment qualification. They
cannot retrospectively turn this fixed-row observation into an ON result.
'''
p.write_text(s)
p = R / 'report/results/scip-shared-scalar-cubic-cuts.tex'
s = p.read_text().replace('Recorded results and proposed numerical disposition', 'Recorded results and accepted OFF disposition')
s = s.replace('This proposal therefore presents numerical OFF and proposes no override.\nOfficial DATA votes, ROOT\'s finite correctness acceptance, performance\njudgment and first-admission gate are still pending. No accepted advice,\nsolver speed claim or registry change is created here.',
'''Both complete official DATA reviews pass. ROOT accepts the finite recorded
DATA and recommends OFF, without override. The exact inherited wrong/error
identities remain limitations, not a global solver correctness clearance.
The separate final actual-report gate is required before publishing this
first admission. No solver speed benefit or runtime-default change follows.''')
assert 'still pending' not in s
p.write_text(s)
p = R / 'report/provenance/scip-shared-scalar-cubic-cuts.tex'
s = p.read_text().replace('SCIP JC04 first-port proposal provenance', 'SCIP JC04 first-port provenance')
s = s[:s.index('Qualification and review files under')] + r'''ROOT adopts the qualification and exact official DATA path normalizations
under \path{data/measured-topic-extension/jc04-r1/}. Both complete original
review packets, their manifests and receipts, every failed private check,
the original review release and ROOT's OFF judgment are preserved by
\path{data/jc04-official-DATA-41048856763/transport.json}. Byte-exact controls
are directly indexed by its \path{role-controls.json}. Previously published
reviewer snapshot files use verified immutable 636ec014 Git references;
other originals are copied or stored as lossless gzip with decoded hashes.
Distinct native reviewers inherited gpt-6.1-sol without override; no signed
model or server runtime attestation is claimed. Normalization changes paths
and field names, not the original votes or their finite scope.

Schema 3 appends this first admission after IM02 at matrix index 66 and
ledger index 77, both zero-based. All old rows, history and receipts remain
unchanged; the current book source remains c16c3f43. JC01 remains pending
and only SCIP is removed from JC04's pending ports; Discopt stays deferred.
ROOT accepts the normalized DATA and OFF event subject to the separate full
actual-report build/readback and two fresh whole-actual reviews before
publication. No merge, runtime default, solver baseline or tag changes.
'''
p.write_text(s)
owner = R / 'report/chapters/shared-scalar-graphs.tex'
old_owner = git('report/chapters/shared-scalar-graphs.tex')
assert digest(old_owner) == '9cec3c6a36a01f3828b4a3f25c842eaf9aae142d169e6d26c9893d16bb68ad29'
owner.write_bytes(old_owner + r'''

\section{Current official DATA and OFF decision}
\label{sec:jc04-current-official-data}
The preceding complete body is the immutable published 636ec014 checkpoint.
Its UNMEASURED/UNACCEPTED and earlier membership statements retain their
original dates and meanings. Both later complete independent official DATA
reviews pass; ROOT accepts the recorded finite DATA and recommends OFF,
without override. Four unexplained completion losses and all 331 adverse
cases remain. No causal explanation, global correctness clearance or speed
benefit is established. Chapter~\ref{ch:topic-jc04-shared-scalar} owns the
new first-port decision, exact provenance and separate Discopt deferral.
The existing full centered-localizer theory was not implemented by this
fixed-row pilot. It remains a separate source/strength/cost hypothesis.
'''.encode())

main = R / 'report/main.tex'
s = main.read_text()
anchor = '\\include{topics/onehot-transport-floor}'
assert s.count(anchor) == 1 and '\\include{topics/shared-scalar-graphs}' not in s
main.write_text(s.replace(anchor, anchor + '\n\\include{topics/shared-scalar-graphs}'))
owned.add('report/main.tex')
prov = R / 'report/chapters/measurement-provenance.tex'
assert '\\input{provenance/scip-shared-scalar-cubic-cuts}' not in prov.read_text()
prov.write_text(prov.read_text() + '\n\\input{provenance/scip-shared-scalar-cubic-cuts}\n')
owned.add('report/chapters/measurement-provenance.tex')

# Refresh source and semantic hashes only after the final layer bytes exist.
mapping_path = R / 'report/data/campaign-execution/topic-map.json'
source_path = R / 'report/data/campaign-execution/current-source-chapters.json'
matrix_path = R / 'report/data/campaign-decisions/measured-decisions.json'
mapping, sources, matrix = map(load, (mapping_path, source_path, matrix_path))
topic = next(x for x in mapping['topics'] if x['id'] == TID)
feature = topic['features'][0]
source = next(x for x in sources['features'] if x['feature'] == 'shared-scalar-cubic-cuts' and x['solver'] == 'scip')
record = matrix[-1]
assert record['feature'] == FID
record['judgment_reason'] = judgment['reason']
for layer in ('chapter', 'theory', 'discussion', 'implementation', 'results', 'provenance'):
    source[layer + '_sha256'] = sha(R / source[layer])

ledger_path = R / 'report/decisions.csv'
old_ledger = git('report/decisions.csv')
rows = list(csv.DictReader(io.StringIO(ledger_path.read_text(), newline='')))
event = rows[-1]
event['note'] = 'ROOT accepted OFF first admission after two complete independent official DATA PASS reviews; no override. Four unexplained losses and all 331 adverse cases retained; inherited four wrong/seven errors remain. No server activation/runtime or causal waiver; unmerged/default OFF.'
writer_buf = io.StringIO(newline='')
writer = csv.DictWriter(writer_buf, fieldnames=list(event), lineterminator='\n')
writer.writerow(event)
ledger_path.write_bytes(old_ledger + writer_buf.getvalue().encode())
assert list(csv.DictReader(io.StringIO(ledger_path.read_text(), newline='')))[-1] == event

receipt.update(status='ACCEPTED', correctness_passed=True,
               correctness_scope=judgment['correctness_scope'],
               normalization_status='ROOT_ADOPTED_EXACT_NORMALIZATION_FOR_FINAL_ACTUAL_REPORT_REVIEW',
               actual_admission_gate_status='REQUIRED_BEFORE_PUBLICATION')
receipt['original_root_judgment'] = judgment_ref
receipt['authority_basis'] = 'ROOT accepts both original independent complete official DATA votes and the OFF judgment, adopts exact source/qualification/evidence normalization, and approves the append-only first admission subject to this batch separate final whole-actual-report gate before publication.'
receipt['root_actual_admission_integration_receipt'] = {
    'path': 'report/data/jc01-certificate-integration-636ec01/root-integration.json',
    'hash_contract': 'Separate final publication gate binds this exact acceptance via publication-inputs.json; no future or circular gate hash is embedded here.'}
receipt['protocol'] = dict(numerical_default='OFF', recommendation='OFF', override=False,
                           losses=judgment['losses'], borderline_losses=judgment['borderline_losses'],
                           loss_causes='unknown', all_331_adverse_retained=True)
receipt['qualification']['sha256'] = sha(R / receipt['qualification']['path'])
for role, ref in zip(('a', 'b'), receipt['data_reviews']):
    ref['sha256'] = sha(R / ref['path'])
receipt.update(topic_sha256=oh({k: v for k, v in topic.items() if k != 'features'}),
               feature_map_sha256=oh(feature), source_sha256=oh(source),
               record_sha256=oh({k: v for k, v in record.items() if k not in ('root_receipt', 'root_receipt_sha256')}),
               ledger_sha256=oh(event))
receipt['evidence_preservation'] = {
    'path': 'report/data/jc04-official-DATA-41048856763/transport.json',
    'sha256': sha(R / 'report/data/jc04-official-DATA-41048856763/transport.json')}
dump(R / (base + 'acceptance.json'), receipt)
record['root_receipt_sha256'] = sha(R / (base + 'acceptance.json'))
dump(source_path, sources)
dump(matrix_path, matrix)
tranche_path = R / 'report/data/measured-topic-extension/tranche.json'
tranche = load(tranche_path)
assert tranche['admissions'][-1]['feature'] == FID
tranche['admissions'][-1]['acceptance']['sha256'] = record['root_receipt_sha256']
dump(tranche_path, tranche)

for module, constant, data in (
    ('report/tools/measured_extension.py', 'TRANCHE_SHA256', tranche_path),
    ('report/tools/source_history.py', 'HISTORY_SHA256', R / 'report/data/source-history/revisions.json')):
    path = R / module
    text = path.read_text()
    text, count = re.subn(r'(?m)^' + constant + r" = '[0-9a-f]{64}'$", constant + " = '" + sha(data) + "'", text)
    assert count == 1, (module, constant)
    path.write_text(text)
    owned.add(module)

# Store original proposal controls and new unadopted normalization bodies as history.
support = N / 'jc04-proposal-support'
for rel in ('packet-manifest.json', 'application-manifest.json', 'ROOT-APPLY.md', 'ready.json', 'verify.py'):
    dest = support / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(P / rel, dest)
    owned.add(dest.relative_to(R).as_posix())
for rel in ('application-manifest.json', 'manifest.json', 'ready.json', 'verification.json', 'ROOT-APPLY.md'):
    dest = N / 'jc04-transport-support' / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(T / rel, dest)
    owned.add(dest.relative_to(R).as_posix())
pending = R / 'report/data/jc04-first-admission-evidence/pending-official-inputs.json'
# This remains an exact author proposal checkpoint, explicitly superseded here.
adoption = N / 'ROOT-jc04-normalization.json'
dump(adoption, dict(status='ROOT_ADOPTED_PENDING_FINAL_WHOLE_ACTUAL_GATE',
    original_proposal_sha256=sha(P / 'packet-manifest.json'),
    original_ROOT_judgment=judgment_ref, official_review_controls=controls['roles'],
    pending_proposal_checkpoint=dict(path=pending.relative_to(R).as_posix(), sha256=sha(pending)),
    accepted_receipt=dict(path=base + 'acceptance.json', sha256=record['root_receipt_sha256']),
    source_and_votes_not_changed=True, no_new_native_or_scientific_execution=True,
    original_66_matrix_objects_preserved=matrix[:66] == json.loads(git('report/data/campaign-decisions/measured-decisions.json')),
    original_77_ledger_rows_preserved_as_byte_prefix=ledger_path.read_bytes().startswith(old_ledger),
    official_DATA_judgment='OFF', override=False, final_actual_report_gate_pending=True,
    native_code_release=False, merge=False, defaults_baselines_tags_changed=False))
owned.add(adoption.relative_to(R).as_posix())
script = N / 'apply-jc04.py'
shutil.copyfile(Path(__file__), script)
owned.add(script.relative_to(R).as_posix())
protected = load(B / 'preserved-worktree.json')['files']
assert not owned & set(protected)
assert all(sha(R / p) == h for p, h in protected.items())
dump(D / 'publication-paths.json', sorted(owned))
print(json.dumps(dict(status='JC04_OFF_FIRST_ADMISSION_ADOPTED_PENDING_FINAL_ACTUAL_GATE',
    owned_paths=len(owned), official_originals_preserved=24853, main_topics=24,
    main_assessments=45, matrix_records=len(matrix), ledger_rows=len(rows),
    receipt_sha256=record['root_receipt_sha256'], protected_unchanged=476), indent=2))
