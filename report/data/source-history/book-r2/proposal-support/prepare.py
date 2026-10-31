"""Private report-only proposal; no checkout, solver import or shared writes."""
from pathlib import Path
import csv
import gzip
import hashlib
import io
import json
import os
import re
import subprocess

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
REPO = Path('/home/sgusev/worktrees/minlp-campaign-report')
ORIGIN = '9b332a9fed93a04c11213296581c923cbefb78e5'
R2 = BASE / 'book-star-cuts/discopt/benchmark-41010901828'
PREFIX = 'report/data/source-history/book-r2'
OUT = HERE / 'proposed'
LAYERS = ('chapter', 'theory', 'discussion', 'implementation', 'results', 'provenance')

def sha(b): return hashlib.sha256(b).hexdigest()
def encoded(v): return (json.dumps(v, indent=2, allow_nan=False) + '\n').encode()
def obj(v): return sha(json.dumps(v, sort_keys=True, separators=(',', ':'), allow_nan=False).encode())
def git(name): return subprocess.check_output(['git', '-C', str(REPO), 'show', ORIGIN + ':' + name])
def put(name, b):
    p = OUT / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b if isinstance(b, bytes) else b.encode())
    return {'path': name, 'sha256': sha(p.read_bytes())}
def putj(name, v): return put(name, encoded(v))

tree = subprocess.check_output(['git', '-C', str(REPO), 'ls-tree', '-rz', ORIGIN]).split(b'\0')
blob_paths = {}
paths = {}
for item in tree:
    if not item: continue
    meta, name = item.decode().split('\t')
    blob = meta.split()[2]
    paths[name] = blob
    blob_paths.setdefault(blob, []).append(name)

inventory = []
locations = {}
def retain(path, group, omit_binary=True):
    path = Path(path)
    if str(path) in locations: return locations[str(path)]
    b = path.read_bytes()
    entry = dict(source=str(path), source_bytes=len(b), source_sha256=sha(b), group=group)
    blob = hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()
    if blob in blob_paths:
        name = sorted(blob_paths[blob], key=lambda x: (not x.startswith('report/'), len(x), x))[0]
        assert git(name) == b
        entry.update(action='immutable-Git-reference', commit=ORIGIN, path=name, git_blob=blob,
                     stored_bytes=len(b), stored_sha256=sha(b))
        ref = {'path': name, 'sha256': sha(b)}
    elif omit_binary and (path.suffix in ('.so', '.o', '.a', '.rlib', '.rmeta', '.pyc') or '__pycache__' in path.parts):
        entry.update(action='explicit-omission', reason='Native/build/runtime binary or interpreter cache; exact identity retained, no native replay promised.')
        ref = None
    else:
        try: relative = path.relative_to(BASE).as_posix()
        except ValueError: relative = 'external/' + str(path).lstrip('/')
        name = PREFIX + '/packet/' + relative
        if len(b) > 32768 and path.suffix in ('.json', '.jsonl', '.txt', '.log', '.md', '.csv', '.html', '.tex'):
            stored = gzip.compress(b, mtime=0)
            name += '.gz'
            entry['action'] = 'deterministic-gzip'
            entry.update(decompressed_sha256=sha(b), decompressed_bytes=len(b))
        else:
            stored = b
            entry['action'] = 'copy'
        ref = put(name, stored)
        entry.update(path=name, stored_sha256=ref['sha256'], stored_bytes=len(stored))
    inventory.append(entry)
    locations[str(path)] = ref
    return ref

def retain_tree(path, group, excluded_parts=()):
    for p in sorted(Path(path).rglob('*')):
        if p.is_file() and not any(x in p.relative_to(path).parts for x in excluded_parts): retain(p, group)

# Verify every official reviewer output, then read/copy/reference the complete dirs,
# including controls, receipt sidecars and failed attempts excluded from self seals.
review_checks = []
for letter in 'ab':
    directory = R2 / ('data-review-' + letter)
    receipt = json.loads((directory / 'receipt.json').read_bytes())
    for name, expected in receipt['outputs'].items():
        b = (directory / name).read_bytes()
        assert sha(b) == expected['sha256'] and len(b) == expected['bytes'], name
    review_checks.append({'reviewer': letter, 'verified_outputs': len(receipt['outputs']),
                          'receipt_sha256': sha((directory / 'receipt.json').read_bytes()),
                          'review_json_sha256': sha((directory / 'review.json').read_bytes()),
                          'review_md_sha256': sha((directory / 'review.md').read_bytes())})
    retain_tree(directory, 'official-whole-DATA-review-' + letter)
assert sum(r['verified_outputs'] for r in review_checks) == 184
judgment = json.loads((R2 / 'root-r2-data-judgment.json').read_bytes())
assert sha((R2 / 'root-r2-data-judgment.json').read_bytes()) == 'c4059d13b074d2278c43f6d1720bd2d665b47727a6513ead0da119a5c1bfa02d'
assert judgment['accepted_judgment'] == 'off' and judgment['judgment_override'] is False
root_ref = retain(R2 / 'root-r2-data-judgment.json', 'ROOT-actual-R2-DATA-judgment')
retain_tree(BASE / 'export-refusal-assessment', 'current-repair-source-native-tests-build-preflight', ('__pycache__',))
retain_tree(R2 / 'review-preparation', 'R2-preparation-and-controls')
retain(R2 / 'artifact-intake.json', 'R2-intake')
retain_tree(R2 / 'analysis-full', 'R2-accepted-calculator')
retain_tree(R2 / 'report-proposal', 'dated-R2-author-proposal-and-failed-attempts')
retain_tree(BASE / 'book-star-cuts/discopt/benchmark-40995788260', 'R1-original-DATA-and-judgment', ('__pycache__',))
for name in ['README.md', 'DESIGN.md', 'MIGRATION.md', 'application.json', 'packet-sha256.json', 'seal.json']:
    retain(BASE / 'source-history-migration' / name, 'reviewed-source-history-migration')
retain_tree(BASE / 'source-history-migration/reviews', 'reviewed-source-history-migration-reviews', ('__pycache__',))

# The 476 protected files are local custody evidence, not all published Git blobs.
protected = BASE / 'preserved-worktree.json'
assert sha(protected.read_bytes()) == '3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4'
protected_inventory = json.loads(protected.read_bytes())
assert len(protected_inventory['files']) == 476
protected_checks = []
for name, expected in protected_inventory['files'].items():
    p = Path(protected_inventory['root']) / name
    assert sha(p.read_bytes()) == expected, 'protected custody changed: ' + name
    ref = retain(p, '476-local-protected-custody')
    protected_checks.append({'path': name, 'sha256': expected, 'publication': ref})
retain(protected, '476-local-protected-custody-control')

# Explicit immutable publication inventories cover the complete corrective clock
# and both canonical runs, plus original source/R1 receipts; no corpus copy.
published = []
prefixes = ('report/data/discopt-clock-qualification/', 'report/data/measured-topic-extension/book-r1/',
            'report/data/next-results-integration/', 'report/data/next-results-evidence/book-star-cuts/',
            'report/data/theory-development/jc03-solver-qualification/',
            'report/data/path-seven-evidence/export-refusal-assessment/',
            'report/data/discopt-book-star-cuts/', 'report/features/generated/book-star-r1/',
            'report/data/pending-book-r2/')
for name in sorted(paths):
    if name.startswith(prefixes) or name in ('report/chapters/discopt-clock-qualification.tex',
                                         'report/chapters/evidence/discopt-clock-qualification.tex'):
        b = git(name)
        record = dict(action='immutable-Git-reference', commit=ORIGIN, path=name,
                      git_blob=paths[name], bytes=len(b), sha256=sha(b))
        if name.endswith('.gz'):
            raw = gzip.decompress(b)
            record.update(decompressed_sha256=sha(raw), decompressed_bytes=len(raw))
        published.append(record)
putj(PREFIX + '/published-evidence.json', published)
putj(PREFIX + '/review-output-verification.json', review_checks)
putj(PREFIX + '/protected476-verification.json', protected_checks)

mapping = json.loads(git('report/data/campaign-execution/topic-map.json'))
topic = next(t for t in mapping['topics'] if t['id'] == 'jc03-book-star')
feature = topic['features'][0]
oldsrc = next(s for s in json.loads(git('report/data/campaign-execution/current-source-chapters.json'))['features']
              if s['solver'] + '-' + s['feature'] == feature['id'])
matrix_path = 'report/data/campaign-decisions/measured-decisions.json'
oldmatrix = json.loads(git(matrix_path))
oldrecord = next(r for r in oldmatrix if r['feature'] == feature['id'])

current_notice = r'''\paragraph{Current accepted source and preserved history.}
ROOT accepted repaired-source R2 DATA and judged it \textbf{OFF}, with no
override, on 30 October 2026. The current measured source is
\path{c16c3f4377dcb0c88a1e0a2d314ade7066c65437}, run
\texttt{41010901828}, against frozen \texttt{8740242d}, with sole option
\texttt{DISCOPT\_BOOK\_CUTS=1}. R1 remains accepted OFF at
\texttt{e6e0e0e8}, run \texttt{40995788260}, under its original receipt.
The following R1 exposition retains its earlier checkpoint wording;
its source and qualification claims belong to R1. Current R2 qualification,
decision and the exact dated author observation follow separately.
'''
chapter = git(oldsrc['chapter']).decode()
chapter = chapter.replace('Book/star cuts: measured Discopt R1 and deferred SCIP',
                          'Book/star cuts: measured Discopt R1 and R2, deferred SCIP', 1)
anchor = '\\label{ch:topic-book-star-cuts}\n'
chapter = chapter.replace(anchor, anchor + '\n' + current_notice + '\n', 1)
put(oldsrc['chapter'], chapter)
# Theory remains byte-identical. Other owning layers retain the old body in full.
put(oldsrc['theory'], git(oldsrc['theory']))
put(oldsrc['implementation'], current_notice + '\n' + git(oldsrc['implementation']).decode() + r'''
\subsection{Current repaired source R2 qualification}
The R2 measured head is c16 above. Its narrow corrected-RHS conversion handler
catches \texttt{OverflowError} and follows the existing refusal path. The real
producer/native regression and old-exporter negative control support this repair;
recorded focused tests passed 56 with two deselections. Two fresh whole-source
reviews and ROOT pre-dispatch authentication bind this exact head. The unchanged
139 Rust/build inputs justify reusing the original authenticated book extension;
no fresh Rust build is claimed. The complete source/native/test/build/preflight
packet and original reviews remain bound in the R2 provenance inventory.

The old 600-second deterministic outer-limit matches do not establish nonbinding
seed work. The published corrective clock packet supplies 16 observations across
baseline, book R1, book R2 and path, with a fixed $10^9$-second local budget,
actual future seed deadlines and finite seed exhaustion. Its 408 NLP calls
retain 168 internal errors; its 32 native calls and all six compared result
fields remain explicit. This is a local workaround for the unchanged deterministic
duration/absolute-clock mismatch, not a production fix or timing comparison.
Normal-mode R2 DATA is not invalidated by that bounded defect; no baseline move
or explanation of a performance loss follows. Exact corrective text and every
recorded observation remain in the separately published clock section/packet.
''')
put(oldsrc['results'], current_notice + '\n' + git(oldsrc['results']).decode() + r'''
\section{Discopt R2: accepted OFF successor}
\label{sec:book-r2-accepted}
ROOT's separate judgment accepts the two fresh official whole-DATA reviews
for exact source c16, PR 25 and run 41010901828. Both numerical default and
accepted judgment are \textbf{OFF}, without override. There are zero gains
and four unexplained completion losses: \path{cvxnonsep_psig20},
\path{squfl020-150}, \path{squfl040-080} and \path{tspn08}.
The first three are borderline; \path{tspn08} is clear. Full/primary CSV SGM
ratio is 1.0405484305137749, and common-finished ratio is 1.1362996176339848.
The 1000 paired limits include 296 names with material directional adverse
quality; the finer gap union is 345 and the combined disclosure union 364.
All favorable, adverse and missing observations remain in the exact tables below.
No new recorded wrong/error flag is present under finite scalar-reference
checks. Unverified results, missing server points/activation/executable,
dependency/cache attestations, process costs and unknown causes remain explicit.
This is no global correctness certificate and does not justify ON.

The accepted source-history event adds one measurement and one event for the
same feature. It adds no topic or implementation. R1's original source, receipt,
reviews and OFF event remain unchanged. No R2-versus-R1 difference is attributed
to the overflow repair. No merge, switch-default, baseline or tag change occurs.

\subsection{Exact dated author observation retained as history}
The following component is retained byte for byte from published report
\texttt{9b332a9} and describes its earlier pending capture. Its statements
that official reviews, judgment and admission are pending belong to that capture;
the accepted decision immediately above controls current R2 advice. The original
pending chapter wrapper is retained in Git but is no longer separately included.
\input{data/pending-book-r2/pending-r2-results}
''')
put(oldsrc['discussion'], current_notice + '\n' + git(oldsrc['discussion']).decode() + r'''
\section{Current R2 judgment and scope}
The later exact-source R2 judgment is OFF without override. Every completion
loss remains unexplained, and adverse timing/quality provides no supported ON
override. SCIP remains deferred; no advice for another family changes.
The reviewed ordered-suffix history mechanism retains three first admissions
followed by this single same-feature successor. A future first admission such
as IM02 or JC04 needs a separately reviewed migration; unsupported interleaving
is not admitted and validation must not be weakened to accept it.
''')
put(oldsrc['provenance'], git(oldsrc['provenance']).decode() + r'''
\section{Book/star repaired-source R2 acceptance provenance}
\label{sec:provenance-book-r2-accepted}
The exact ROOT R2 DATA judgment and both official independent whole-DATA review
directories, including their 184 sealed outputs, controls and failed attempts,
are retained by the copy/gzip/Git-reference inventory at
\path{data/source-history/book-r2/copy-omission-inventory.json}.
Normalized source qualification and DATA wrappers map original absolute paths
to exact publication identities without rewriting reviews or transferring R1 votes.
The six current source layers, transitive TeX inputs, predecessor R1 receipt,
canonical five files and accepted analysis are bound by the proposed successor
receipt and descriptor. The frozen first source is read at exact Git commit
\path{9b332a9fed93a04c11213296581c923cbefb78e5}.

The following provenance leaf retains its earlier pending author checkpoint
verbatim. Its application boundary describes that historical proposal. ROOT's
later actual integration, full PDF build/readback and two fresh reviews of the
final actual report remain separate publication requirements.
\input{data/pending-book-r2/pending-r2-provenance}
''')

src = dict(oldsrc, candidate=judgment['candidate'], current_status='R2 measured recommendation off; R1 preserved; unmerged')
for layer in LAYERS: src[layer + '_sha256'] = sha((OUT / src[layer]).read_bytes())
source_ref = putj(PREFIX + '/source.json', src)
identity = dict(solver='discopt', feature=feature['id'], candidate=judgment['candidate'],
                baseline=judgment['baseline'], run=str(judgment['run']),
                candidate_options=judgment['candidate_options'], pr=src['pr'])
evidence = {}
for name in ('run.json', 'summary.json', 'instances.csv', 'report.md', 'results.jsonl'):
    path = 'report/data/discopt-book-star-cuts/41010901828/' + name
    evidence[name] = {'path': path, 'sha256': sha(git(path))}
evidence['analysis.json'] = {'path': 'report/data/pending-book-r2/calculator-full/analysis.json',
                             'sha256': sha(git('report/data/pending-book-r2/calculator-full/analysis.json'))}
analysis = json.loads(git(evidence['analysis.json']['path']))
q = dict(identity)
q.pop('run')
q.update(status='QUALIFIED', default_enabled=False, branch='feat/book-star-cuts', base_ref='main',
         original_qualification=locations[str(BASE / 'export-refusal-assessment/repair/qualification.json')],
         original_source_seal=locations[str(BASE / 'export-refusal-assessment/seal.json')],
         original_preflight=locations[str(BASE / 'export-refusal-assessment/root-independent-preflight/review.json')],
         original_release=locations[str(BASE / 'export-refusal-assessment/publication/ready-for-root.json')],
         clock_correction={'path': 'report/data/discopt-clock-qualification/packet/ready.json',
                           'sha256': sha(git('report/data/discopt-clock-qualification/packet/ready.json'))},
         normalization_status='PROPOSED_EXACT_SOURCE_QUALIFICATION_MAPPING_FOR_ROOT_APPLICATION',
         scope='Recorded exact c16 qualification; no rerun. Old 600s nonbinding inference is superseded by the complete published 16-observation clock correction. No speed or causal inference.')
qref = putj(PREFIX + '/qualification.json', q)
votes = []
for letter in 'ab':
    d = R2 / ('data-review-' + letter)
    j = json.loads((d / 'review.json').read_bytes())
    who = j['reviewer'] if letter == 'a' else j['identity']
    reviewer_id = who['identity'] if letter == 'a' else who['reviewer_id']
    vote = dict(reviewer_id=reviewer_id, model=who['model'], verdict='PASS', identity=identity,
                evidence=evidence, numerical_default='off', recommended_judgment='off', override=False,
                original_verdict=j['verdict'], original_review=locations[str(d / 'review.json')],
                original_readable_review=locations[str(d / 'review.md')], original_receipt=locations[str(d / 'receipt.json')],
                normalization_scope='Exact identity/path mapping of the existing fresh official R2 vote. Original bytes and limits unchanged; no new independent review or author DATA vote.')
    votes.append(putj(PREFIX + '/data-review-' + letter + '.json', vote))

record = {k: v for k, v in oldrecord.items() if k not in ('root_receipt', 'root_receipt_sha256')}
record.update(candidate=identity['candidate'], run=identity['run'], runs=[identity['run']],
              full=analysis['full'], affected=analysis['affected'],
              artifacts='report/data/discopt-book-star-cuts/41010901828',
              judgment_reason=judgment['reason'])
fields = next(csv.reader(io.StringIO(git('report/decisions.csv').decode())))
event = dict(date='2026-10-30', solver='discopt', kind='feature', name='book-star-cuts', pr=src['pr'],
             commit=identity['candidate'], baseline=identity['baseline'], runs=identity['run'], outcome='off',
             chapter=topic['chapter'].removeprefix('report/'),
             note='R2 source successor; ROOT accepted DATA/OFF without override; 0 gains, 4 unexplained losses (1 clear, 3 borderline); R1 e6/run40995788260 OFF unchanged; no merge/default/baseline move')

# Exact six-layer transitive closure, using only proposed bodies and immutable 9b.
layers = {src[k] for k in LAYERS}
visited = set()
def walk(name):
    if name in visited: return
    visited.add(name)
    b = (OUT / name).read_bytes() if (OUT / name).exists() else git(name)
    for target in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}', b.decode()):
        walk('report/' + (target if Path(target).suffix else target + '.tex'))
for name in layers: walk(name)
dependencies = {name: sha(git(name)) for name in sorted(visited - layers)}
receipt = dict(identity, schema=1, status='ACCEPTED', merged=False, default_enabled=False,
               correctness_passed=True, losses_explained=False, qualification=qref, evidence=evidence,
               data_reviews=votes, source_dependencies=dependencies,
               predecessor={'path': oldrecord['root_receipt'], 'sha256': oldrecord['root_receipt_sha256']},
               revision_kind='source', original_root_judgment=root_ref,
               normalization_status='PROPOSED_NORMALIZATION_OF_EXISTING_ROOT_R2_DATA_ACCEPTANCE; ROOT_PIN_AND_ACTUAL_REPORT_GATE_REQUIRED',
               correctness_scope=judgment['correctness_scope'], causality=judgment['causality'],
               topic_sha256=obj({k: v for k, v in topic.items() if k != 'features'}),
               feature_map_sha256=obj(feature), source_sha256=obj(src), record_sha256=obj(record), ledger_sha256=obj(event))
acceptance = putj(PREFIX + '/acceptance.json', receipt)
record.update(root_receipt=acceptance['path'], root_receipt_sha256=acceptance['sha256'])
descriptor = {'schema': 2, 'chains': [{'feature': feature['id'], 'origin_commit': ORIGIN,
             'events': [{'acceptance': acceptance, 'source': source_ref, 'kind': 'source', 'snapshot_commit': None}],
             'current': acceptance}]}
descriptor_ref = putj('report/data/source-history/revisions.json', descriptor)
putj(PREFIX + '/normalization.json', dict(role='Private author mapping for ROOT review, not an independent DATA review or publication acceptance',
    original_root_judgment=root_ref, official_review_outputs=review_checks, identity=identity, evidence=evidence,
    qualification=qref, data_reviews=votes, predecessor=receipt['predecessor'], source=source_ref,
    source_dependencies=dependencies, frozen_first_source_commit=ORIGIN,
    mapping_rule='Original bytes retained. Gzip records include stored and decompressed identities; immutable Git references name full commit/blob/path. No native replay or relocation promised.',
    required_publication_gate='ROOT actual merge/check/build/readback and two fresh whole-actual-report reviews on identical final hashes; no event in shared report until that gate.'))
putj(PREFIX + '/copy-omission-inventory.json', {'origin_commit': ORIGIN, 'entries': inventory,
      'all_selected_inputs_accounted': True, 'protected476_inventory_sha256': sha(protected.read_bytes()),
      'official_review_output_counts': [r['verified_outputs'] for r in review_checks],
      'scope': 'Complete selected R1/R2 evidence directories and published corrective/source/native/test/build/preflight records, no corpus/build checkout copy. Published inventory separately covers exact immutable 9b evidence.',
      'manifest_controls': 'This inventory excludes itself, later proposal/application/ready/seal controls and private validation/build outputs to avoid recursive hashes. Those are explicitly inventoried by packet-manifest.json; packet-manifest and ready receipt each self-exclude and cross-bind one-way.'})

# Append only: retain exact old record serialization and every ledger byte.
rawmatrix = git(matrix_path)
assert rawmatrix.endswith(b'\n]\n')
appended_matrix = rawmatrix[:-3] + b',\n' + encoded(record).rstrip(b'\n') + b'\n]\n'
assert json.loads(appended_matrix) == oldmatrix + [record]
put(matrix_path, appended_matrix)
buffer = io.StringIO(newline='')
csv.DictWriter(buffer, fields, lineterminator='\n').writerow(event)
ledger_suffix = buffer.getvalue().encode()
put('report/decisions.csv', git('report/decisions.csv') + ledger_suffix)
(HERE / 'matrix-row.json').write_bytes(encoded(record))
(HERE / 'ledger-event.json').write_bytes(encoded(event))
(HERE / 'ledger-suffix.csv').write_bytes(ledger_suffix)
(HERE / 'history-pin.json').write_bytes(encoded({'path': 'report/tools/source_history.py',
    'old_literal': 'HISTORY_SHA256 = None', 'new_literal': "HISTORY_SHA256 = '" + descriptor_ref['sha256'] + "'",
    'descriptor': descriptor_ref, 'behavior_change': False,
    'instruction': 'Apply only this compiled pin hunk after ROOT gate; do not overwrite source_history.py or independent tranche pin.'}))
put('report/tools/source_history.py', git('report/tools/source_history.py').replace(b'HISTORY_SHA256 = None',
    ("HISTORY_SHA256 = '" + descriptor_ref['sha256'] + "'").encode(), 1))
tests = git('report/tools/test_measured_extension.py')
tests = tests.replace(b'        self.originals = {}\n',
    b'        self.originals = {}\n        # This synthetic v1 fixture has no successor descriptor, even after a real admission.\n        self.empty_history = patch.object(history, "HISTORY_SHA256", None)\n        self.empty_history.start()\n', 1)
tests = tests.replace(b'        self.checkpoint.stop()\n', b'        self.checkpoint.stop()\n        self.empty_history.stop()\n', 1)
put('report/tools/test_measured_extension.py', tests)
print(json.dumps({'inventory': len(inventory), 'published_references': len(published),
                  'dependencies': len(dependencies), 'HISTORY_SHA256': descriptor_ref['sha256'],
                  'acceptance': acceptance, 'review_checks': review_checks}, indent=2))
