"""Read immutable evidence and prepare an additive private document proposal only."""
import ast
import gzip
import hashlib
import json
import pathlib
import subprocess

P = pathlib.Path(__file__).resolve().parent
B = pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030')
S = B / 'upstream-fixes/discopt-absolute-deadlines-followup'
R = pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report')
D = pathlib.Path('/home/sgusev/repo/discopt-dev')
COMMIT = '3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
HEAD = '784f986e92b6b76f45c915d3fd928ce80c923100'
BASE = '8740242d1688072bd9b444cc106a5b2370ccad86'
PRIOR = 'fd23b5645440da93167f5a6f8bbbabe432548ac6'
NS = 'report/data/discopt-absolute-deadlines-followup'
OUT = P / 'apply' / NS
OWNER = 'report/chapters/discopt-clock-qualification.tex'

def sha(b):
    return hashlib.sha256(b).hexdigest()

def ident(b):
    return {'sha256': sha(b), 'bytes': len(b)}

def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data.encode() if isinstance(data, str) else data)

def js(path, obj):
    write(path, json.dumps(obj, indent=2, sort_keys=True) + '\n')

def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args])

def blob(repo, commit, path):
    return git(repo, 'show', commit + ':' + path)

def check_identity(data, record):
    assert sha(data) == record['sha256']
    if 'bytes' in record:
        assert len(data) == record['bytes']

ready_bytes = (S / 'ready.json').read_bytes()
ready = json.loads(ready_bytes)
manifest_bytes = (S / 'payload-manifest.json').read_bytes()
manifest = json.loads(manifest_bytes)['files']
assert len(manifest) == 90
check_identity(manifest_bytes, ready['payload_manifest'])
assert ready['source']['head'] == HEAD and ready['source']['base'] == BASE
assert ready['published_report_commit'] == COMMIT
assert ready['actual_report_gate_sha256'] == 'ade6ee7f6757c0a5603abd9438b5a599f0a880329a1dfb17f70702f306c7b598'
source_files = {str(p.relative_to(S)) for p in S.rglob('*') if p.is_file()}
controls = {'payload-manifest.json', 'ready.json', 'seal-verification.json'}
assert source_files == set(manifest) | controls
transport = []
for name in sorted(source_files):
    data = (S / name).read_bytes()
    if name in manifest:
        check_identity(data, manifest[name])
    compress = len(data) > 100000
    dest = f'{NS}/packet/{name}' + ('.gz' if compress else '')
    payload = gzip.compress(data, mtime=0) if compress else data
    write(P / 'apply' / dest, payload)
    assert (gzip.decompress(payload) if compress else payload) == data
    transport.append({
        'source': str(S / name), 'source_relative': name,
        'source_sha256': sha(data), 'source_bytes': len(data),
        'in_original_payload_manifest': name in manifest,
        'action': 'gzip' if compress else 'copy',
        'encoding': 'gzip-mtime-0' if compress else 'identity',
        'destination': dest, 'payload_sha256': sha(payload), 'payload_bytes': len(payload),
        'role': 'complete source/test, check, command, result, failure, review, authority, restoration or publication evidence; programs retained as evidence and not executed here',
    })

# Read complete final objects; never import or execute solver code.
source = json.loads((S / 'source.json').read_text())
changed = git(D, 'diff', '--name-only', BASE, HEAD).decode().splitlines()
assert sorted(changed) == sorted(source['changed_files']) and len(changed) == 5
patch = git(D, 'diff', BASE, HEAD, '--', *sorted(changed))
assert patch == (S / 'final.patch').read_bytes()
write(P / 'support/immutable-final.patch', patch)
changed_identities = {}
for name, expected in source['changed_files'].items():
    data = blob(D, HEAD, name)
    assert sha(data) == expected
    assert data == (S / 'final-source' / name).read_bytes()
    changed_identities[name] = {**ident(data), 'git_blob': git(D, 'rev-parse', HEAD + ':' + name).decode().strip()}
assert git(D, 'rev-parse', HEAD + '^{tree}').decode().strip() == source['tree']
assert git(D, 'merge-base', BASE, HEAD).decode().strip() == BASE
subprocess.run(['git', '-C', str(D), 'merge-base', '--is-ancestor', PRIOR, HEAD], check=True)
solver = blob(D, HEAD, 'python/discopt/solver.py')
old_solver = blob(D, BASE, 'python/discopt/solver.py')
def functions(data):
    text = data.decode(); lines = text.splitlines(keepends=True)
    return {n.name: ''.join(lines[n.lineno-1:n.end_lineno]).encode() for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)}
new_fn, old_fn = functions(solver), functions(old_solver)
helpers = ['_role1_deadline', '_role1_remaining', '_role2_budget', '_role2_horizon', '_role2_deadline']
for name in helpers:
    assert new_fn[name] == old_fn[name]
assert new_fn['_native_kernel_seed'] == functions(blob(D, PRIOR, 'python/discopt/solver.py'))['_native_kernel_seed']
for name in ['python/tests/test_native_seed_deadline.py', 'python/tests/test_912_wall_budget_inventory.py']:
    assert blob(D, PRIOR, name) == blob(D, HEAD, name)
package = []
for name, expected in sorted(source['package_python'].items()):
    data = blob(D, HEAD, name)
    assert sha(data) == expected
    package.append({'path': name, **ident(data), 'git_blob': git(D, 'rev-parse', HEAD + ':' + name).decode().strip(), 'action': 'immutable-source-reference', 'commit': HEAD})
assert len(package) == 377
js(OUT / 'immutable-source-inventory.json', {'source_repository': str(D), 'head': HEAD, 'tree': source['tree'], 'package_files': package, 'changed_files': changed_identities, 'scope': 'Immutable source identities. Complete five changed files are transported in packet/final-source; unchanged package files remain Git references. No source was imported, compiled or executed.'})

# Complete consumer context is preserved as source bytes, not an environment copy.
context = []
for name in ['python/discopt/_relax/primal_heuristics.py', 'python/discopt/solvers/nlp_backend.py', 'python/discopt/gdp/algorithms/loa.py']:
    data = blob(D, HEAD, name)
    dest = NS + '/immutable-source-context/' + name + '.gz'
    payload = gzip.compress(data, mtime=0)
    write(P / 'apply' / dest, payload)
    context.append({'path': name, 'commit': HEAD, 'git_blob': git(D, 'rev-parse', HEAD + ':' + name).decode().strip(), 'source_sha256': sha(data), 'source_bytes': len(data), 'destination': dest, 'payload_sha256': sha(payload), 'payload_bytes': len(payload), 'encoding': 'gzip-mtime-0', 'action': 'gzip'})
js(OUT / 'immutable-source-context/manifest.json', {'files': context, 'scope': 'Complete immutable source context for the consumer/helper inventory; source text only, not executed.'})

# Hash the published old packets and archives in place, with no duplicate packet tree.
prior_paths = git(R, 'ls-tree', '-r', '--name-only', COMMIT, '--',
    'report/data/discopt-clock-qualification', 'report/data/discopt-seed-deadline-implementation',
    'report/chapters/evidence/discopt-clock-qualification.tex', OWNER,
    'report/engineering.tex', 'report/engineering.pdf', 'report/heuristics.tex', 'report/heuristics.pdf').decode().splitlines()
published = []
for path in prior_paths:
    data = blob(R, COMMIT, path)
    current = (R / path).read_bytes()
    assert data == current, path
    published.append({'commit': COMMIT, 'path': path, 'git_blob': git(R, 'rev-parse', COMMIT + ':' + path).decode().strip(), **ident(data), 'current_equal': True, 'action': 'preserve-existing-immutable-publication'})
prior_ns = 'report/data/discopt-seed-deadline-implementation/'
prior_map_bytes = blob(R, COMMIT, prior_ns + 'copy-omission-manifest.json')
prior_map = json.loads(prior_map_bytes)
for record in prior_map['files']:
    data = blob(R, COMMIT, record['destination'])
    assert sha(data) == record['payload_sha256'] and len(data) == record['payload_bytes']
    if record.get('encoding') == 'gzip-mtime-0':
        data = gzip.decompress(data)
    assert sha(data) == record['source_sha256'] and len(data) == record['source_bytes']
prior_omission_bytes = blob(R, COMMIT, prior_ns + 'external-omission-inventory.json.gz')
prior_omission_decoded = gzip.decompress(prior_omission_bytes)
prior_omissions = json.loads(prior_omission_decoded)
assert len(prior_omissions['files']) == 7475
write(OUT / 'antecedents/prior-external-omission-inventory.json.gz', prior_omission_bytes)
js(OUT / 'antecedents/published-3db-inventory.json', {
    'published_commit': COMMIT, 'files': published,
    'prior_seed_source_head': PRIOR, 'prior_seed_original_payload_files': 62,
    'prior_seed_scientific_and_closeout_members': len(prior_map['files']),
    'prior_seed_all_dispositions_verified': True,
    'prior_seed_external_members': len(prior_omissions['files']),
    'prior_seed_external_original': {**ident(prior_omission_bytes), 'commit': COMMIT, 'path': prior_ns + 'external-omission-inventory.json.gz'},
    'scope': 'Preserve every frozen old correction/seed packet and full author leaf, component and engineering/heuristic archive at these exact immutable references. Original old concern statements remain dated history; no existing member is replaced.'})
external = []
inputs = json.loads((S / 'inputs.json').read_text())
prior_by_source = {x['source']: x for x in prior_map['files']}
for path, record in inputs['external_antecedents'].items():
    data = pathlib.Path(path).read_bytes()
    check_identity(data, record)
    item = {'source': path, **ident(data)}
    if path in prior_by_source:
        ref = prior_by_source[path]
        assert sha(data) == ref['source_sha256']
        item.update({'action': 'immutable-published-antecedent-reference', 'commit': COMMIT, 'destination': ref['destination'], 'encoding': ref['encoding'], 'payload_sha256': ref['payload_sha256']})
    elif path.endswith('/venv/pyvenv.cfg'):
        match = [x for x in prior_omissions['files'] if x['source'] == path]
        assert len(match) == 1 and match[0]['source_sha256'] == sha(data)
        item.update({'action': 'external-runtime-omission', 'role': 'private environment configuration; no environment copy', 'inventory': 'antecedents/prior-external-omission-inventory.json.gz', 'original_record': match[0]})
    else:
        assert sha(data) == sha((S / 'root-release.json').read_bytes())
        item.update({'action': 'already-copied-authority', 'destination': NS + '/packet/root-release.json'})
    external.append(item)
build = json.loads((S / 'build-reuse.json').read_text())
prior_build_data = pathlib.Path(build['prior_build_receipt']['path']).read_bytes()
check_identity(prior_build_data, build['prior_build_receipt'])
prior_build_refs = [x for x in published if x['sha256'] == sha(prior_build_data)]
assert prior_build_refs
runtime_facilities = []
for check_file in sorted((S / 'checks').glob('*/identity.json')):
    check = json.loads(check_file.read_text())
    relative = check_file.relative_to(S).as_posix()
    disposition = next(x for x in transport if x['source_relative'] == relative)
    runtime_facilities.append({
        'record': disposition['destination'], 'record_sha256': disposition['source_sha256'],
        'encoding': disposition['encoding'], 'python': check['python'],
        'version': check['version'], 'source_root': check['source_root'],
        'dependency_site_read_only': check['dependency_site_read_only'],
        'build': check['build'], 'git_head': check['git_head'],
        'legacy_seed_override': check['legacy_seed_override'],
        'legacy_root_stage_override': check['legacy_root_stage_override'],
        'complete_import_identity_count': len(check['imports']),
        'complete_import_identities': 'Preserved in full in the named original record, including resolved native identity and candidate Python hashes.',
        'action': 'external-runtime-facilities-omission',
    })
js(OUT / 'external-omission-inventory.json', {
    'external_antecedents': external,
    'native_artifact': build['artifact'],
    'native_action': 'external-native-artifact-omission',
    'prior_build_receipt': {'original': build['prior_build_receipt'], 'action': 'immutable-published-reference', 'matching_published_refs': prior_build_refs},
    'selected_native_build_source_omissions': [{'source': build['verified_against_build_source'] + '/' + name, **record, 'action': 'external-build-source-reference', 'source_commits': [BASE, HEAD]} for name, record in sorted(build['candidate_build_inputs'].items())],
    'recorded_runtime_facilities': runtime_facilities,
    'runtime_versions': {'private_optional_packages': NS + '/packet/private-environment-packages.json', 'observed_baseline_packages': NS + '/packet/baseline-packages.txt', 'observed_baseline_readback': NS + '/packet/baseline-environment-readback.json', 'claim_limit': 'Retained author readbacks; no live environment reproduction or complete transitive dependency attestation.'},
    'prior_complete_runtime_inventory': {'destination': NS + '/antecedents/prior-external-omission-inventory.json.gz', **ident(prior_omission_bytes), 'decoded': ident(prior_omission_decoded), 'members': 7475},
    'scope': 'Explicit external identities only. No environment, JAX library, tool cache, corpus, wheel, native executable or object collection is copied. Selected 140 build-input identities remain in packet/build-reuse.json. This preserves recorded reuse provenance without attesting a fresh or transitive build.'})

owner_bytes = blob(R, COMMIT, OWNER)
assert owner_bytes == (R / OWNER).read_bytes()
write(P / 'preimages' / OWNER, owner_bytes)
append = r'''

\paragraph{Extended absolute-deadline repair: 30 October 2026.}
Open, unmerged
\href{https://github.com/sergey-gusev94/discopt-dev/pull/28}{Discopt PR 28}
now covers the root \texttt{continuous\_multistart} call as well as the seed,
at separately qualified \texttt{784f986e} from frozen \texttt{8740242d}.
The earlier \texttt{fd23b564} qualification and the preceding concern remain
preserved as dated history. Both absolute consumers use the existing
absolute-deadline helper; the correct duration helper remains unchanged.
The complete unchanged author leaf, five final source/test files, commands,
failed attempts, negative controls, runtime identities, two fresh whole-source
reviews and sealed PR/restoration records are preserved in the separate
\href{data/discopt-absolute-deadlines-followup/component.pdf}{engineering follow-up component}
and its \path{data/discopt-absolute-deadlines-followup/copy-omission-manifest.json}.
The focused qualification passes 171 cases with 16 slow deselections.
Normal-mode stage budgets remain unchanged. This repair supplies no speed
result, experiment release or complete clock proof; it neither invalidates
historical normal-mode DATA nor makes the earlier invalid 600-second OFF
controls valid. Existing caps, floors, setup/verification latency and the
earlier seed caveats remain. ROOT owns actual report acceptance and dispatch;
no merge, baseline, tag or default change follows.
'''
write(P / 'appends' / OWNER, append)
write(P / 'preview' / OWNER, owner_bytes + append.encode())
write(OUT / 'report-ready.tex', (S / 'report-ready.tex').read_bytes())
preamble = r'''\documentclass[11pt,a4paper]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
'''
component = preamble + r'''
\title{Discopt absolute-deadline repair follow-up}
\author{Separate engineering implementation component}
\date{30 October 2026}
\begin{document}
\maketitle
\sloppy
\noindent This component preserves the complete unchanged author leaf below.
Its final source is \texttt{784f986e92b6b76f45c915d3fd928ce80c923100},
against frozen \texttt{8740242d1688072bd9b444cc106a5b2370ccad86}.
The earlier \texttt{fd23b564} seed qualification remains a separate frozen
checkpoint. These source reviews and document previews do not approve
ROOT's actual combined report; actual integration and its two fresh whole
reviews remain ROOT actions. No mathematical family, scientific admission,
measurement, performance advice or experiment is added.
\input{report-ready.tex}

\paragraph{Custody and interpretation.}
The original 90-file author manifest and its three excluded closeout controls
are preserved in \path{packet/}; large text members use deterministic gzip.
\path{copy-omission-manifest.json} records their original and transported
identities. It also maps the complete frozen earlier correction and seed
qualification through immutable published report \texttt{3dbdf186}.
Original runtime and build records describe reused artifacts; their hashes
do not reproduce an environment or attest all transitive dependencies.
The initial missing-JAX failure and private-environment repair remain in the
old packet; this follow-up reused that environment without installation.
The first follow-up's two inventory failures and both failing negative
controls remain in the new packet. The controls substitute only the named
source block/function and are not full-source benchmark experiments.
The unchanged normal-mode formula supplies no new performance evidence.
In particular, this repair does not invalidate old normal-mode DATA or turn
the earlier invalid 600-second OFF controls into valid nonbinding controls.
\end{document}
'''
write(OUT / 'component.tex', component)
write(P / 'components/clock-status.tex', preamble + '\n\\begin{document}\n\\sloppy\n\\input{../../appends/' + OWNER[:-4] + '}\n\\end{document}\n')

gate_path = 'report/data/next-theory-im02-integration/root-integration.json'
gate_data = blob(R, COMMIT, gate_path)
assert sha(gate_data) == ready['actual_report_gate_sha256']
assert (R / gate_path).read_bytes() == gate_data
protected_path = B / 'report-im06-ot02-clock-followups/support/preserved-worktree.json'
protected_bytes = protected_path.read_bytes()
assert sha(protected_bytes) == '3e41cc6798fb5f9970b4dccfaea487fcbafc6f8645e7f2211e57d137f75cd9c4'
protected = json.loads(protected_bytes)
assert len(protected['files']) == 476
for path, expected in protected['files'].items():
    assert sha((R / path).read_bytes()) == expected, path
write(P / 'support/preserved-worktree.json', protected_bytes)
js(P / 'support/protected-verification-before.json', {'status': 'PASS', 'files': 476, 'inventory': ident(protected_bytes), 'all_match': True, 'scope': 'Exact 476 explicit user files only; unrelated ROOT-authorized additions may proceed.'})
js(P / 'support/source-and-input-verification.json', {
    'status': 'PASS', 'source_head': HEAD, 'base': BASE, 'tree': source['tree'],
    'changed_files': changed_identities, 'complete_diff_matches': True,
    'five_clock_helpers_byte_identical_to_base': helpers,
    'seed_function_and_original_two_seed_test_files_identical_to_fd23': True,
    'package_source_identities': 377, 'solver_code_imported_or_executed': False,
    'whole_source_reviews_read_in_full': ['reviews/a/review.md', 'reviews/b/review.md'],
    'reading_scope': 'Complete all-five-file immutable Git diff; complete new/seed regressions; both full reviews; helper bodies, entire seed generator/verifier wrapper, full real multistart consumer and guarded caller, author audit/history, source and input identities. Existing caps/floors and stage-boundary isolation are preserved in report prose.',
    'published_report_commit': COMMIT, 'gate': {'path': gate_path, **ident(gate_data)},
    'owner_preimage': ident(owner_bytes), 'owner_current_matches_published': True,
    'source_ready': ident(ready_bytes), 'payload_manifest': ident(manifest_bytes),
    'payload_files_verified': 90, 'excluded_controls_verified': sorted(controls),
    'all_packet_regular_files': 93,
    'claim_limit': 'Saved source qualification is transported, not rerun. No solver test/build/checker/benchmark is executed.'})
js(OUT / 'copy-omission-manifest.json', {
    'schema': 1, 'source_packet': str(S), 'source_head': HEAD,
    'original_ready': ident(ready_bytes), 'original_payload_manifest': ident(manifest_bytes),
    'original_payload_members': 90, 'original_control_self_exclusions': sorted(controls),
    'original_regular_members_total': 93, 'files': transport,
    'complete_source_context': context,
    'antecedent_reference_inventory': NS + '/antecedents/published-3db-inventory.json',
    'external_omission_inventory': NS + '/external-omission-inventory.json',
    'full_author_leaf': {'source': str(S / 'report-ready.tex'), 'destination': NS + '/report-ready.tex', **ident((S / 'report-ready.tex').read_bytes()), 'byte_identical': True},
    'scope': 'Complete original evidence and closeout transport. Old packets stay frozen at immutable published references. No scientific claim is withheld in a private-only file, and no executable runtime environment is copied.',
    'relocation_limit': 'Original absolute command paths and records remain historical provenance; retained source programs are evidence only. This is not a relocatable runtime or transitive build attestation.'})
write(OUT / 'README.md', '''This is the separate engineering follow-up for open, unmerged Discopt PR 28 at 784f986e92b6b76f45c915d3fd928ce80c923100, against frozen 8740242d1688072bd9b444cc106a5b2370ccad86. The earlier fd23b564 seed qualification remains frozen in report/data/discopt-seed-deadline-implementation. The old 16-OFF correction and engineering/heuristic archives remain unchanged.

report-ready.tex is the complete byte-identical author leaf. component.tex includes it only in this standalone engineering component; there is no main-report include. component.pdf and component-readback.txt are document previews. They establish no actual combined-report approval.

copy-omission-manifest.json covers all original 90 author payload files plus the original payload-manifest.json, ready.json and seal-verification.json that are excluded from that payload seal. Each copied member is exact; gzip members use mtime=0 and decompress to the listed original bytes and SHA256. No member of the original sealed packet was silently omitted. Complete final source/test bytes, logs, failed attempts, partial-source negative controls, both fresh full source reviews, authority, PR publication/readback and restored-feature-checkout identities remain available.

antecedents/published-3db-inventory.json records every old correction/seed namespace file and frozen engineering/heuristic archive through immutable published commit 3dbdf186668e3c7b9817c269116f9a3c5b1e0b79. Their original manifests and ready receipts remain at the listed paths, including their self exclusions; these source reviews are historical approvals of their own heads. The complete earlier external inventory is preserved as antecedents/prior-external-omission-inventory.json.gz. external-omission-inventory.json maps all eight external input identities and the recorded native artifact. It describes custody, not environment reproduction. No private venv, JAX library, tool cache, corpus, executable or native object collection is copied. The source programs and complete consumer context are evidence only.

The new qualification records 171 focused passes, 16 slow deselections, the retained 169-pass/two-inventory-failure first run, eight root-stage and ten seed negative-control failures, and both fresh whole-source PASS reviews. The original missing-JAX failure and later repair remain in the old qualification. Native reuse of the existing extension and 140 unchanged build inputs is not a fresh or transitive build attestation. The stage harness is not a full synthetic-clock solve, global clock proof or hard real-time guarantee. Normal-mode budgets are unchanged; no speed, experiment release, old normal-mode DATA invalidation, rehabilitation of invalid 600-second OFF controls, merge, baseline/tag move or default flip follows. ROOT owns actual integration, its two fresh whole-actual reviews and any dispatch.
''')
print(json.dumps({'status': 'PREPARED', 'source_files': 93, 'prior_published_files': len(published), 'source_ready_sha256': sha(ready_bytes), 'owner_preimage': sha(owner_bytes)}))
