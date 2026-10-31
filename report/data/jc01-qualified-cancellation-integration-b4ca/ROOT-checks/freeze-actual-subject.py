"""Freeze the complete actual JC01 source/limitation report for fresh reviews.

This records custody and application, not DATA acceptance or code release.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
from datetime import datetime, timezone

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
D = B / 'jc01-qualified-cancellation-root-integration'
N = R / 'report/data/jc01-qualified-cancellation-integration-b4ca'
ANCHOR = 'b4ca89ba883060ac8eca0db0fc93c4c606ad006e'


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def cp(source, dest):
    assert source.is_file() and not dest.exists(), (source, dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, dest)


assert subprocess.check_output(['git', '-C', str(R), 'rev-parse', 'HEAD'], text=True).strip() == ANCHOR
readback_dir = B / 'jc01-qualified-cancellation-actual-readback'
assert (readback_dir / 'receipt.json').is_file(), 'independent actual readback unfinished'
receipt = json.loads((readback_dir / 'receipt.json').read_text())
# Validate the readback explicitly before using this script, not by guessing its schema.
assert (D / 'independent-readback-root-binding.json').is_file()
binding = json.loads((D / 'independent-readback-root-binding.json').read_text())
assert binding['status'] == 'PASS' and binding['PDF_sha256'] == sha(R / 'report/main.pdf')
assert binding['receipt_sha256'] == sha(readback_dir / 'receipt.json')

# All ROOT application and failure controls are retained, but the later full-results
# analysis/calculator is a separate task and is not smuggled into this review subject.
controls = ['apply-proposals.py', 'application-completed.json',
            'update-current-context.py', 'complete-context-after-first-attempt.py',
            'check-current-integration.py', 'current-integration-check.json',
            'topic-report-check.json', 'actual-build2.stdout', 'actual-build2.stderr',
            'actual-build3.stdout', 'actual-build3.stderr', 'actual-readback.txt',
            'final-owner-static-source.json', 'root-spot-readback.json', 'independent-readback-root-binding.json',
            'freeze-actual-subject.py']
for rel in controls:
    cp(D / rel, N / 'ROOT-checks' / rel)
for subtree in ['preimages', 'history', 'root-pages']:
    for p in sorted(x for x in (D / subtree).rglob('*') if x.is_file()):
        cp(p, N / 'ROOT-checks' / p.relative_to(D))
for p in sorted(x for x in readback_dir.rglob('*') if x.is_file()):
    cp(p, N / 'preliminary-actual-readback' / p.relative_to(readback_dir))
for rel in ['main.log', 'main.fls']:
    cp(R / 'report' / rel, N / 'ROOT-checks' / ('final-' + rel))

previous_path = R / 'report/data/ot02-jc04-side-count-correction-r2/publication-inputs.json'
previous = json.loads(previous_path.read_text())
selected = set(previous['publication_files'])
selected |= {'PROTOCOL.md', previous_path.relative_to(R).as_posix(),
             'report/data/ot02-jc04-side-count-correction-r2/root-integration.json'}
app = json.loads((N / 'ROOT-application.json').read_text())
selected |= {x['path'] for x in app['application_records']}
selected |= {p.relative_to(R).as_posix() for p in N.rglob('*') if p.is_file()}
pending_dir = R / 'report/data/discopt-jc01-pending-results-41125218340'
selected |= {p.relative_to(R).as_posix() for p in pending_dir.rglob('*') if p.is_file()}
selected |= {'report/main.tex', 'report/main.pdf', 'report/README.md',
             'report/chapters/development-status.tex', 'report/chapters/evidence/current-work-remaining.tex',
             'report/data/measured-topic-extension/tranche.json', 'report/tools/measured_extension.py',
             'report/tools/source_history.py', 'report/tools/check_topic_report.py',
             'report/chapters/evidence/jc01-root-current-context-b4ca.tex'}

graph = {}
expansions = collections.Counter()
labels = collections.Counter()
refs = set()


def walk(p, stack=()):
    p = p.resolve()
    assert p not in stack
    rel = p.relative_to(R).as_posix()
    text = '\n'.join(re.split(r'(?<!\\)%', line, maxsplit=1)[0] for line in p.read_text().splitlines())
    graph[rel] = sha(p)
    expansions[rel] += 1
    labels.update(re.findall(r'\\label\s*\{([^}]+)\}', text))
    refs.update(re.findall(r'\\(?:ref|pageref|eqref|autoref)\s*\{([^}]+)\}', text))
    refs.update(re.findall(r'\\hyperref\s*\[([^]]+)\]', text))
    for stem in re.findall(r'\\(?:include|input)\s*\{([^}]+)\}', text):
        q = R / 'report' / stem
        if not q.suffix:
            q = q.with_suffix('.tex')
        walk(q, (*stack, p))


walk(R / 'report/main.tex')
assert all(v == 1 for v in labels.values())
assert refs <= labels.keys()
selected |= set(graph)
compiler = {}
for line in (R / 'report/main.fls').read_text().splitlines():
    if not line.startswith('INPUT '):
        continue
    p = Path(line[6:])
    p = (p if p.is_absolute() else R / 'report' / p).resolve()
    if p.is_relative_to(R) and p.is_file() and p.suffix in {'.tex', '.txt', '.pdf', '.png', '.sty'}:
        rel = p.relative_to(R).as_posix()
        assert rel != 'report/main.pdf'
        compiler[rel] = sha(p)
selected |= set(compiler)

protected = json.loads((B / 'preserved-worktree.json').read_text())['files']
assert not selected.intersection(protected)
for name, digest in protected.items():
    assert sha(R / name) == digest
staged = subprocess.check_output(['git', '-C', str(R), 'diff', '--cached', '--name-only', '-z']).split(b'\0')
assert not any(x.decode() in protected for x in staged if x)

files = {name: sha(R / name) for name in sorted(selected)}
canonical = dict(previous['canonical_artifacts'])
canonical.update({p.relative_to(R).as_posix(): sha(p) for p in (pending_dir / 'canonical').iterdir()})
assert len(canonical) == 40
log = (R / 'report/main.log').read_text()
assert 'Overfull' not in log and not re.search(r'undefined|multiply defined|Missing character', log, re.I)
check = json.loads((D / 'topic-report-check.json').read_text())
plan = json.loads((N / 'work-remaining.json').read_text())
subject = {
    'schema': 1, 'recorded_utc': datetime.now(timezone.utc).isoformat(),
    'input_report_commit': ANCHOR,
    'scope': 'Complete actual report: qualified Discopt JC01 source and both complete adverse affine-cancellation theory/native developments, current Root context and disjoint 45-family planning. Original completed JC01 artifacts retained as uninterpreted acquisition; complete result exposition and official DATA/ROOT decisions remain separate. Two NEW independent whole-actual reviews required before publication.',
    'publication_files': files, 'actual_main_graph': graph, 'actual_compiler_report_sources': compiler,
    'literal_unique_source_expansions': len(graph), 'literal_label_count': len(labels),
    'canonical_artifacts': canonical,
    'PDF': {'path': 'report/main.pdf', 'sha256': sha(R / 'report/main.pdf'),
            'bytes': (R / 'report/main.pdf').stat().st_size,
            'physical_pages': (D / 'actual-readback.txt').read_text().count('\f'),
            'layout_log_sha256': sha(R / 'report/main.log'), 'Overfull': 0,
            'undefined': 0, 'multiply_defined': 0, 'missing_glyphs': 0,
            'inherited_warning': 'amsmath Foreign command over'},
    'required_current_page_views': [*range(7, 11), *range(439, 443), *range(908, 944), 954, 955],
    'current': check['current'], 'planning': {'path': (N / 'work-remaining.json').relative_to(R).as_posix(), 'sha256': sha(N / 'work-remaining.json'), 'counts': plan['counts']},
    'protected_files': {'count': 476, 'inventory_path': str(B / 'preserved-worktree.json'), 'inventory_sha256': sha(B / 'preserved-worktree.json'), 'unchanged_and_unstaged': True},
    'private_originals': {'count': 2949, 'transport_path': (N / 'private-proposals-transport.json').relative_to(R).as_posix(), 'transport_sha256': sha(N / 'private-proposals-transport.json')},
    'underlying_complete_packet_recovery': {'source_dispatch_preflight_files': 7915, 'diagnostic_old_intake_files': 410, 'containers': 16, 'hardlink_groups': 14},
    'preliminary_actual_readback': {'receipt_path': (N / 'preliminary-actual-readback/receipt.json').relative_to(R).as_posix(), 'receipt_sha256': sha(N / 'preliminary-actual-readback/receipt.json'), 'not_a_final_whole_actual_vote': True},
    'prior_publication': {'commit': ANCHOR, 'publication_inputs_path': previous_path.relative_to(R).as_posix(), 'publication_inputs_sha256': sha(previous_path), 'gate_path': 'report/data/ot02-jc04-side-count-correction-r2/root-integration.json', 'gate_sha256': sha(R / 'report/data/ot02-jc04-side-count-correction-r2/root-integration.json')},
    'tranche_sha256': sha(R / 'report/data/measured-topic-extension/tranche.json'),
    'source_history_sha256': sha(R / 'report/data/source-history/revisions.json'),
    'production_tool_algorithms_changed': False,
    'metadata_delta': 'Only existing JC01 Discopt pending status and exact compiled TRANCHE pin; no accepted admission, history, ledger or advice changes.',
    'JC01': {'qualified_source': 'bd5948afd2051bf44833dd07fbbbf405dbbea83c', 'PR': 'https://github.com/sergey-gusev94/discopt-dev/pull/29', 'default': False, 'run': '41125218340', 'DATA': 'UNACCEPTED_ORIGINAL_ACQUISITION_ONLY_FULL_EXPOSITION_SEPARATE', 'server_activation': 'UNKNOWN', 'SCIP': 'INDEPENDENTLY_DEFERRED', 'static_final_owner_result_replacement': 'Observed in frozen source; runtime route and per-case cause unknown; no production correction in this subject'},
    'cancellation': {'exact_original_optimum': 4000, 'false_baseline_bound': 5000, 'zero_control': 'feasible/node_limit, not ordinary certified optimum', 'first_internal_destructive_inference': 'UNKNOWN', 'post_native_current_leaf_content': 'UNQUALIFIED', 'native_processes': 8, 'ordinary_solves': 4, 'extra_explicit_calls': 30, 'quota_renewed': False, 'production_implementation': 'DEFERRED'},
    'new_official_DATA_acceptance': False, 'new_ROOT_performance_judgment': False,
    'new_measurement_admission': False, 'new_code_release_by_this_gate': False,
    'merge_authorized': False, 'baseline_tag_default_changes_authorized': False,
    'new_native_or_scientific_replays': False,
    'one_separate_saved_result_calculator_invocation': 'Completed outside this frozen subject for later complete results proposal, independently agrees; not a new solve or scientific producer.',
    'excluded_to_avoid_circularity': ['This publication-inputs.json', 'Future actual-review outputs, gate and publication-closeout controls', 'Later full JC01 results intake/calculator/proposal and code repair; separate work, no current DATA authority'],
}
dest = N / 'publication-inputs.json'
assert not dest.exists()
dest.write_text(json.dumps(subject, indent=2) + '\n')
(D / 'frozen-subject.json').write_text(json.dumps({'status': 'FROZEN_FOR_TWO_NEW_WHOLE_ACTUAL_REVIEWS', 'path': str(dest), 'sha256': sha(dest), 'files': len(files), 'graph': len(graph), 'compiler': len(compiler), 'labels': len(labels), 'PDF': subject['PDF']}, indent=2) + '\n')
print((D / 'frozen-subject.json').read_text())
