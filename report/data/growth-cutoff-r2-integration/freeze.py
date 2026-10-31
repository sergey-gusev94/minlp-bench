"""Freeze the actual report inputs; never stage the user's pre-existing files."""
from pathlib import Path
import datetime, hashlib, json, re, shutil, subprocess, sys

B = Path('/home/sgusev/work/minlp-theory-speed-20261030')
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
O = R / 'report/data/growth-cutoff-r2-integration'
PARENT = 'a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def git(*args):
    return subprocess.check_output(['git', '-C', str(R), *args])

def write(p, data):
    p.write_text(json.dumps(data, indent=2) + '\n')

assert git('rev-parse', 'HEAD').decode().strip() == PARENT
protected = json.loads((B/'preserved-worktree.json').read_text())['files']
assert len(protected) == 476
assert all(sha(R/p) == h for p, h in protected.items())
paths = set(json.loads((B/'report-batch-next/publication-paths.json').read_text()))
manifest_rel = str((O/'publication-inputs.json').relative_to(R))
paths.discard(manifest_rel)
assert not paths.intersection(protected)

# Application records retain their original transport hashes. These final
# records explicitly supersede the intermediate hashes of ROOT-edited wrappers.
changes = []
for name, key in [('application.json', 'transport'), ('im02-application.json', 'copies')]:
    d = json.loads((O/name).read_text())
    for row in d[key]:
        p = R/row['destination']
        if sha(p) != row['sha256']:
            changes.append({'path': row['destination'], 'proposal_sha256': row['sha256'],
                            'actual_sha256': sha(p), 'application_record': name})
assert {x['path'] for x in changes} == {
    'report/chapters/integer-cutoff-events.tex',
    'report/chapters/pending-book-r2.tex',
    'report/data/pending-book-r2/pending-r2-results.tex',
    'report/chapters/scip-ot02-native-deferral.tex'}
final_wrappers = ['report/chapters/onehot-transport-monge.tex',
                  'report/chapters/development-status.tex', 'report/main.tex',
                  'report/README.md', 'report/chapters/introduction.tex',
                  'report/chapters/features.tex', 'report/chapters/final.tex']
write(O/'root-final-corrections.json', {
    'schema': 1, 'status': 'FINAL_INPUTS_FOR_REVIEW',
    'input_report_commit': PARENT,
    'supersession': 'Application hashes describe intermediate application stages. This record and publication-inputs.json bind the final actual inputs.',
    'changed_proposal_wrappers': changes,
    'root_final_wrappers': {p: sha(R/p) for p in final_wrappers},
    'reasons': ['Qualify the old deterministic 600-second seed-clock claim and preserve original receipts.',
                'Keep pending R2 arithmetic separate from official DATA acceptance and ROOT judgment.',
                'Add the conditional dual-price proof and finite exact replay without native qualification.',
                'Document the qualified IM02 pilot, dispatch and prospective scalar-bound consumer question.',
                'Update the 45-family planning checkpoint and the three current summary chapters.',
                'Widen table-of-contents page numbers for the four-digit evidence appendix.'],
    'original_author_leaves_unchanged': True,
    'original_proposals_preserved': True,
    'R2_DATA_accepted': False, 'source_history_successor': False,
    'measurement_advice_changed': False, 'merge_authorized': False})

validation = O/'root-validation'
validation.mkdir(exist_ok=True)
for src, dest in [('/tmp/growth-r2-check.json', 'structure.json'),
                  ('/tmp/growth-r2-check.log', 'structure.log'),
                  ('/tmp/growth-r2-admission-tests.log', 'admission-tests.log'),
                  ('/tmp/growth-r2-history-tests.log', 'history-tests.log'),
                  ('/tmp/growth-r2-impact-tests.log', 'impact-tests.log'),
                  ('/tmp/growth-r2-latexmk.log', 'latexmk.log'),
                  ('/tmp/growth-r2-main.txt', 'main-readback.txt')]:
    shutil.copyfile(src, validation/dest)
for p in (B/'report-batch-next').glob('readback-page-*.png'):
    shutil.copyfile(p, validation/p.name)
shutil.copyfile(B/'report-batch-next/structure-cli-error.log', validation/'structure-cli-error.log')
shutil.copyfile(B/'report-batch-next/initial-publication-inputs.json', validation/'initial-publication-inputs.json')
write(validation/'preparation-errors.json', {
    'scope': 'Administrative preparation failures; no scientific or solver execution was performed by these commands.',
    'items': ['The optional fitz PDF reader was not installed; existing pdftotext and pdftoppm completed text and visual readback.',
              'An initial structural-check command used --json instead of the existing --out option. The corrected command passed.',
              'An initial explicit git add refused eight ignored TeX auxiliary files in the preserved clock packet. Explicit force-add of only the owned manifest paths preserves those original packet bytes.',
              'Both actual reviewers found that the final summary update added one physical PDF page. The initial manifest incorrectly retained 1027 pages. The corrected manifest derives 1028 from pdfinfo; final visual-page indices were regenerated.',
              'Review A found an inherited current-topic-map/forty-implementations ambiguity. The final chapter now distinguishes the original forty from the three accepted extension measurements. The resulting final PDF was rebuilt and is bound by the final manifest.'],
    'superseded_visual_previews': [389, 405, 485, 487],
    'current_actual_visual_pages': [390, 406, 486, 488, 13]})
shutil.copyfile(B/'report-batch-next/pdf-phrase-pages.json', validation/'pdf-phrase-pages.json')
shutil.copyfile(Path(__file__), O/'freeze.py')
paths.update(str(p.relative_to(R)) for p in validation.iterdir())
paths.update([str((O/'root-final-corrections.json').relative_to(R)), str((O/'freeze.py').relative_to(R))])
paths.add('report/main.pdf')

# All 20 previously published canonical artifact files remain exact Git blobs.
canonical = {}
for rel in ['report/data/discopt-book-star-cuts/40995788260',
            'report/data/discopt-book-star-cuts/41010901828',
            'report/data/discopt-quadratic-path-cuts/41002436370',
            'report/data/scip-quadratic-path-cuts/41010769189']:
    files = git('ls-tree', '-r', '--name-only', PARENT, '--', rel).decode().splitlines()
    assert len(files) == 5, (rel, files)
    for p in files:
        original = git('show', PARENT+':'+p)
        assert (R/p).read_bytes() == original
        canonical[p] = sha(R/p)
assert len(canonical) == 20
for p in ['report/decisions.csv', 'report/data/campaign-execution/topic-map.json',
          'report/data/campaign-execution/current-source-chapters.json',
          'report/data/campaign-decisions/measured-decisions.json']:
    assert (R/p).read_bytes() == git('show', PARENT+':'+p)

dirty = set(git('diff', '--name-only').decode().splitlines())
assert dirty <= paths | set(protected), sorted(dirty-paths-set(protected))
assert all((R/p).is_file() for p in paths)
assert not paths.intersection(protected)
for start in range(0, len(paths), 100):
    subset = sorted(paths)[start:start+100]
    subprocess.run(['git', '-C', str(R), 'add', '-f', '--', *subset], check=True)
staged = set(git('diff', '--cached', '--name-only').decode().splitlines())
assert staged <= paths | {manifest_rel} and not staged.intersection(protected)
staged.discard(manifest_rel)

sys.path.insert(0, str(R/'report/tools'))
from check_topic_report import include_graph
graph = include_graph(R/'report', 'main.tex')
dependencies = {str(p.relative_to(R)): sha(p) for p in graph['visited']}
assert len(dependencies) == 708
pdf_info = subprocess.check_output(['pdfinfo', str(R/'report/main.pdf')]).decode()
page_count = int(re.search(r'^Pages:\s+(\d+)$', pdf_info, re.MULTILINE).group(1))
assert page_count == 1028
manifest = {
    'schema': 1, 'recorded_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'input_report_commit': PARENT,
    'scope': 'Whole actual report integration. This is not an official R2 DATA acceptance or a native implementation release.',
    'publication_files': {p: sha(R/p) for p in sorted(paths)},
    'actual_main_graph': dependencies,
    'canonical_prior_artifacts': canonical,
    'protected_files': {'inventory': str(B/'preserved-worktree.json'), 'sha256': sha(B/'preserved-worktree.json'), 'unchanged_and_unstaged': 476},
    'tranche_sha256': sha(R/'report/data/measured-topic-extension/tranche.json'),
    'PDF': {'path': 'report/main.pdf', 'sha256': sha(R/'report/main.pdf'), 'pages': page_count,
            'text_readback': True, 'root_visual_pages': [390, 406, 486, 488, 13]},
    'main_counts': {'topics': 22, 'implementations': 43, 'on': 13, 'off': 30},
    'planning': {'families': 45, 'completed_full_theory_packets': 17, 'remaining_family_packets': 28,
                 'accepted_measured_ports': 3, 'conditional_first_port_ceiling': 90},
    'focused_tests': {'admission': 19, 'source_history': 19, 'impact': 4, 'all_pass': True},
    'R2_official_DATA_accepted': False, 'source_history_successors': 0,
    'merge_authorized': False,
    'excluded_to_avoid_circularity': ['publication-inputs.json itself', 'fresh actual-review receipts', 'ROOT final integration gate']}
mp = O/'publication-inputs.json'
write(mp, manifest)
subprocess.run(['git', '-C', str(R), 'add', '--', str(mp.relative_to(R))], check=True)
paths.add(str(mp.relative_to(R)))
write(B/'report-batch-next/publication-paths.json', sorted(paths))
assert all(git('show', ':'+p) == (R/p).read_bytes() for p in staged|{str(mp.relative_to(R))})
assert all(sha(R/p) == h for p,h in protected.items())
print(json.dumps({'status': 'FROZEN_FOR_TWO_ACTUAL_REVIEWS', 'manifest': str(mp),
                  'manifest_sha256': sha(mp), 'publication_payloads': len(manifest['publication_files']),
                  'staged_changed_files': len(staged)+1, 'main_sources': len(dependencies),
                  'PDF_sha256': sha(R/'report/main.pdf'), 'canonical_artifacts': len(canonical),
                  'protected_unchanged_and_unstaged': len(protected)}))
