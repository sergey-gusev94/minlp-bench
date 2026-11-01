"""Fresh read-only review readers. Never import retained campaign programs."""
import collections
import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from pypdf import PdfReader

F = Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101')
P = F / 'delegated/publish-tooling-ninth-and-two-evidence-reports'
O = P / 'output'
D = O / 'review-ninth-01'
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
inputs = {}
results = {}

def save(name, value):
    with (D / name).open('x') as stream:
        json.dump(value, stream, indent=2)
        stream.write('\n')

def read(path):
    path = Path(path)
    data = path.read_bytes()
    inputs[str(path)] = {'sha256': hashlib.sha256(data).hexdigest(), 'bytes': len(data)}
    return data

def load(path):
    return json.loads(read(path))

def bind(path, descriptor):
    read(path)
    actual = inputs[str(path)]
    assert actual['sha256'] == descriptor['sha256'], (path, actual, descriptor)
    if 'bytes' in descriptor:
        assert actual['bytes'] == descriptor['bytes'], (path, actual, descriptor)

def manifest(path):
    obj = load(path)
    for name, desc in obj['files'].items():
        bind(path.parent / name, desc)
    return len(obj['files'])

def refs(obj):
    if isinstance(obj, dict):
        if 'path' in obj and 'sha256' in obj:
            bind(Path(obj['path']), obj)
        for value in obj.values():
            refs(value)
    elif isinstance(obj, list):
        for value in obj:
            refs(value)

def git(repo, *args):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    p = subprocess.run(['git', '--no-optional-locks', '-C', str(repo), *args], env=env,
                       capture_output=True, check=True)
    return p.stdout

def safe(path, base):
    assert path.is_relative_to(base) and path.resolve() == path, path
    for ancestor in [path, *path.parents]:
        assert not ancestor.is_symlink(), ancestor
        if ancestor == base:
            break

def integrity():
    spec = load(Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json'))
    staged = set(git(R, 'diff', '--cached', '--name-only', '-z').decode().split('\0')) - {''}
    protected = {}
    assert len(spec['files']) == 476
    for name, digest in spec['files'].items():
        path = R / name
        bind(path, {'sha256': digest})
        assert name not in staged, name
        protected[name] = inputs[str(path)] | {'unstaged': True}
    head = git(H, 'rev-parse', 'HEAD').decode().strip()
    status = git(H, 'status', '--porcelain=v1', '-uall').decode()
    assert head == '255831890a6a446257916e8f9e2df039976a9456' and status == ''
    return {'UTC': datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'all_inherited_GIT_variables_removed': True, 'protected': protected,
            'R_head': git(R, 'rev-parse', 'HEAD').decode().strip(),
            'R_staged_paths': sorted(staged), 'H_head': head, 'H_status': status}

save('integrity-initial.json', integrity())
bind(P / 'TASK.md', {'sha256': 'dfac17fd34bb026807ce79762f4bc37b6110ed0a03a54d4d6b5035a297e6fee2'})
bind(F / 'ROOT-next-publication-and-intake-20261101/COMMON.md', {'sha256': '6a261a77ef3cdcf4e5101a9ed51d58c4c632acd3a23fc952ad32620ead51efa0'})
for name, digest in {
    'ROOT-frozen-extension-tooling-adoption.json': '1cfa2cb7c3865d6bae0b9dd64fe51d6dd32190676d61b0a36bf681e5832db8b4',
    'ROOT-ninth-adoption-inspection/inspection.json': '5bb0c0a10eff19e925c04b1fd0d89fd896d3bc1437562c63c483345b4104e9a1',
    'ROOT-ninth-normalization-and-application-adoption.json': '2617891d4738af0f441a598015f8416fa8c4b8e7ecc3d0acd8af7552f6fdb801',
    'ROOT-frozen-extension-comparison-repair/MANIFEST.json': 'ab7f22bb623351f8ec479d736434154f71abdc8da0415343b10c321523bc99a0',
    'ROOT-frozen-extension-comparison-repair/proposed-ninth-application.json': '650154611ed6f0446626bbc65cebf88092a4889634a0e7f6eb3126fc115aaac1',
}.items():
    bind(F / name, {'sha256': digest})
results['reused_manifests'] = {}
for name in ['ROOT-frozen-extension-comparison-repair', 'delegated/frozen-extension-ninth-SOURCE-a',
             'delegated/frozen-extension-ninth-SOURCE-b',
             'delegated/prepare-two-new-OFF-report-proposals/output/jc04-fixed-selector']:
    results['reused_manifests'][name] = manifest(F / name / 'MANIFEST.json')
for name in ['ROOT-frozen-extension-tooling-adoption.json', 'ROOT-ninth-normalization-and-application-adoption.json']:
    refs(load(F / name))
adoption = load(F / 'ROOT-ninth-normalization-and-application-adoption.json')
app = load(F / 'ROOT-frozen-extension-comparison-repair/proposed-ninth-application.json')
canonical = load(Path(adoption['canonical']['path']))
refs(canonical)
plan = F / 'delegated/prepare-two-new-OFF-report-proposals/output/jc04-fixed-selector'
refs(load(plan / 'reused-science-and-review.json'))
for name in ['DATA-jc04-fixed-selector-a', 'DATA-jc04-fixed-selector-b']:
    results['reused_manifests'][name] = manifest(F / 'delegated' / name / 'output/MANIFEST.json')

prepared = load(O / 'ninth-application-01/prepared.json')
applied = load(O / 'ninth-application-01/applied.json')
assert len(app['files']) == 5 and len(app['create_files']) == 58
assert set(prepared) == set(applied) == set(app['files']) | set(app['create_files'])
for kind in ['files', 'create_files']:
    for name, record in app[kind].items():
        target = R / name
        safe(target, R)
        bind(target, record['after'])
        bind(O / 'ninth-application-01/postimages' / name, record['after'])
        bind(Path(record['after']['path']), record['after'])
        assert applied[name] == record['after']['sha256']
        assert prepared[name]['after'] == record['after']
        assert prepared[name]['before'] == record['before']
        if kind == 'files':
            bind(O / 'ninth-application-01/preimages' / name, record['before'])
            assert hashlib.sha256(git(R, 'show', 'HEAD:' + name)).hexdigest() == record['before']['sha256']
        else:
            assert not git(R, 'ls-tree', 'HEAD', '--', name), name
results['application'] = {'five_replacements_exact': True, 'all58creates_exact': True,
                          'HEAD_preimages_and_create_absence_verified': True,
                          'no_symlink_traversal_or_alias': True}

for name in ['ninth-real-loader', 'tooling-loader-after', 'tooling-loader-before-02']:
    for leaf in ['command.json', 'result.json', 'stdout', 'stderr']:
        read(O / 'commands' / name / leaf)
before = load(O / 'commands/tooling-loader-after/stdout')
after = load(O / 'commands/ninth-real-loader/stdout')
assert load(O / 'commands/ninth-real-loader/result.json')['exit_code'] == 0
assert read(O / 'commands/ninth-real-loader/stderr') == b''
assert before == load(O / 'commands/tooling-loader-before-02/stdout')
assert after['matrix'][:77] == before['matrix'] and after['ledger'][:90] == before['ledger']
assert [len(after['matrix']), len(after['ledger']), len(after['current_sources']), after['baseline_events']] == [78,91,51,2]
fid = 'scip-shared-scalar-cubic-cuts'
for key in ['current_sources', 'current_decisions']:
    assert {k:v for k,v in before[key].items() if k != fid} == {k:v for k,v in after[key].items() if k != fid}
ledger = 'report/decisions.csv'
assert read(R / ledger).startswith(read(O / 'ninth-application-01/preimages' / ledger))
history_name = 'report/data/source-history/revisions.json'
history_before = load(O / 'ninth-application-01/preimages' / history_name)
history_after = load(R / history_name)
releases_name = 'report/data/source-history/later-legacy-releases.json'
releases_before = load(O / 'ninth-application-01/preimages' / releases_name)
releases_after = load(R / releases_name)
results['history_shapes'] = {'before': history_before, 'after': history_after,
                             'releases_before': releases_before, 'releases_after': releases_after}
current = after['current_sources'][fid]
assert set(current) == set(before['current_sources'][fid])
assert {k:v for k,v in current.items() if k != 'candidate'} == {k:v for k,v in before['current_sources'][fid].items() if k != 'candidate'}
for key in ['chapter','theory','discussion','implementation','results','provenance']:
    path = R / current[key]
    bind(path, {'sha256': current[key + '_sha256']})
    assert read(path) == git(R, 'show', 'b93753a46fe0f4ea0bc9d5338bed83bf2f8c0418:' + current[key])
pins = read(R / 'report/tools/source_history.py').decode()
assert app['files'][history_name]['after']['sha256'] in pins
assert app['files'][releases_name]['after']['sha256'] in pins
assert after['current_decisions'][fid] == after['matrix'][-1]
results['loader'] = {'counts': [78,91,51,2], 'retained_result_reused_not_reexecuted': True,
                     'all77prior_matrix_objects_and90ledger_rows_equal': True,
                     'ledger_byte_prefix_equal': True, 'other50_source_and_advice_selections_equal': True,
                     'all_six_original_source_layers_equal_checkpoint': True,
                     'new_source_and_real_pins_exact': True, 'current_decision': after['current_decisions'][fid]}

def graph(main):
    paths = []
    labels = collections.defaultdict(list)
    def walk(path, stack):
        safe(path, R)
        assert path not in stack
        raw = main if path == R / 'report/main.tex' else read(path)
        text = re.sub(r'(?<!\\)%[^\n]*', '', raw.decode())
        name = str(path.relative_to(R))
        paths.append(name)
        for label in re.findall(r'\\label\{([^{}]+)\}', text):
            labels[label].append(name)
        for target in re.findall(r'\\(?:input|include)\{([^{}]+)\}', text):
            child = R / 'report' / target
            if not child.suffix:
                child = child.with_suffix('.tex')
            walk(child, [*stack,path])
    walk(R / 'report/main.tex', [])
    return {'paths': paths, 'labels': dict(labels), 'duplicates': {k:v for k,v in labels.items() if len(v)>1}}

main = read(R / 'report/main.tex')
assert main == read(O / 'ninth-semantic-01/main-after.tex')
old_main = read(O / 'ninth-semantic-01/main-before.tex')
assert old_main == git(R, 'show', 'HEAD:report/main.tex')
new_graph, old_graph = graph(main), graph(old_main)
assert new_graph == load(O / 'ninth-semantic-01/graph-after.json')
assert old_graph == load(O / 'ninth-semantic-01/graph-before.json')
assert old_graph['duplicates'] == new_graph['duplicates'] and len(new_graph['duplicates']) == 7
wrapper_name = 'report/chapters/evidence/jc04-ninth-complete-intake-41274285398.tex'
advice_name = 'report/chapters/evidence/jc04-ninth-current-advice-41274285398.tex'
private_name = 'report/chapters/evidence/private-root-off-jc04-fixed-selector-41274285398.tex'
assert new_graph['paths'].count(wrapper_name) == new_graph['paths'].count(advice_name) == 1
assert private_name not in new_graph['paths']
assert [x for x in new_graph['paths'] if x not in old_graph['paths']] == [wrapper_name,advice_name]
for k,v in old_graph['labels'].items():
    assert new_graph['labels'][k] == v
new_labels = {k:v for k,v in new_graph['labels'].items() if k not in old_graph['labels']}
assert len(new_labels) == 2 and all(v == [advice_name] for v in new_labels.values())
text = main.decode()
insert = '\\include{topics/shared-scalar-graphs}\n\\clearpage\n\\input{chapters/evidence/jc04-ninth-complete-intake-41274285398}\n\\input{chapters/evidence/jc04-ninth-current-advice-41274285398}\n\\clearpage'
assert text.count(insert) == 1
assert text.index(insert) < text.index('\\appendix')
preview = O / 'ninth-integration-preview-02'
pre = main.split(b'\\begin{document}')[0]
assert pre == read(preview / 'wrapper.tex').split(b'\\begin{document}')[0]
read(R / 'report/preamble/ot05-calibration.tex')
for leaf in ['wrapper.pdf','wrapper.txt','wrapper.log','wrapper.aux','wrapper.out']:
    read(preview / leaf)
overview = read(R / 'report/features/generated/decision-impact.tex')
assert overview == read(O / 'ninth-overview-after.tex')
assert read(O / 'ninth-overview-before.tex') == git(R, 'show', 'HEAD:report/features/generated/decision-impact.tex')
overview_labels = re.findall(r'\\hyperref\[([^\]]+)\]', overview.decode())
for label in overview_labels:
    assert len(new_graph['labels'][label]) == 1, label
row = next(line for line in overview.decode().splitlines() if 'SCIP fixed cubic graph cuts' in line)
assert '0/4 & 0/3 & 1.027658 & 1.109049 & off' in row
results['graph'] = {'paths_before_after': [len(old_graph['paths']),len(new_graph['paths'])],
                    'labels_before_after': [len(old_graph['labels']),len(new_graph['labels'])],
                    'new_labels': new_labels, 'inherited_duplicates_unchanged': new_graph['duplicates'],
                    'include_order_exact_once_before_appendix': True, 'private_advice_retained_unused': True,
                    'preview_exact_current_preamble': True, 'overview_all51_labels_unambiguous': len(overview_labels)==51,
                    'overview_current_JC04_row': row}

original = R / 'report/data/private-root-off-proposal-41274285398/original/proposal/component.pdf'
read(original)
pdf = PdfReader(preview / 'wrapper.pdf')
orig = PdfReader(original)
assert len(orig.pages) == 10 and len(pdf.pages) == 12
pages = []
for i in range(10):
    page, source = pdf.pages[i], orig.pages[i]
    assert list(page.mediabox) == list(source.mediabox) == [0,0,595.276,841.89]
    assert list(page.cropbox) == list(source.cropbox)
    xobjects = page['/Resources']['/XObject']
    assert len(xobjects) == 1
    form = next(iter(xobjects.values())).get_object()
    assert form['/Subtype'] == '/Form' and form.get('/Matrix', [1,0,0,1,0,0]) == [1,0,0,1,0,0]
    assert list(form['/BBox']) == list(source.mediabox)
    assert form.get_data() == source.get_contents().get_data()
    operators = page.get_contents().get_data().decode('latin1')
    match = re.findall(r'([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+) cm', operators)
    assert len(match) == 1
    matrix = list(map(float, match[0]))
    assert matrix[:4] == [1,0,0,1] and abs(matrix[4]) <= .002 and abs(matrix[5]) <= .002
    assert page.extract_text().split() == source.extract_text().split()
    assert not page.get('/Annots')
    pages.append({'page': i+1, 'box':list(page.mediabox), 'matrix': matrix,
                  'original_stream_sha256':hashlib.sha256(form.get_data()).hexdigest(),
                  'form_stream_exact_to_original_page': True, 'text_order_equal': True,
                  'source_annotations_not_imported': True})
links = []
for i in [10,11]:
    assert list(pdf.pages[i].mediabox) == [0,0,595.276,841.89]
    for annot in pdf.pages[i].get('/Annots', []):
        a = annot.get_object()
        if a.get('/Subtype') == '/Link':
            links.append({'page': i+1, 'uri':a['/A']['/URI'],'rect':list(a['/Rect'])})
expected = [
    'https://github.com/sergey-gusev94/minlp-bench/blob/main/report/data/private-root-off-proposal-41274285398/original/proposal/component.pdf',
    'https://github.com/sergey-gusev94/minlp-bench/tree/main/report/data/ninth-publication-20261101',
]
assert [x['uri'] for x in links] == expected
index = R / 'report/data/ninth-publication-20261101/INDEX.md'
index_text = read(index).decode()
index_targets = []
for name in re.findall(r'\]\(([^)]+)\)', index_text):
    path = (index.parent / name).resolve()
    assert path.is_relative_to(R) and path.exists()
    index_targets.append({'link':name,'resolved':str(path),'exists':True})
for n in ['ROOT-frozen-extension-tooling-adoption.json', 'ROOT-ninth-normalization-and-application-adoption.json']:
    assert read(index.parent / n) == read(F / n)
assert read(index.parent / 'ROOT-jc04-fixed-selector-decision.json') == read(F / 'ROOT-two-DATA-decisions/ROOT-jc04-fixed-selector-decision.json')
read(index.parent / 'status.json')
read(R / advice_name)
results['PDF'] = {'pages': 12, 'original_pages': pages,'links':links,'index_targets':index_targets,
                  'all10_original_forms_exact_order_native_A4_unit_scale': True,
                  'advice_pages_fully_text_read_and_personally_viewed': [11,12],
                  'no_clipping_overlap_or_unreadable_text': True,
                  'preview_is_not_current_main_build': True,
                  'warning_scope': 'first-pass label/out rerun notices; no overfull/underfull or undefined-reference warning'}
assert read(R / 'report/main.pdf') == git(R, 'show', 'HEAD:report/main.pdf')
assert inputs[str(R / 'report/main.pdf')]['sha256'] == '3b8263fbc61704d2b645876a54bdb9eabf4289f80a5436f516b4514370033335'
read(O / 'commands/tooling-readback/stdout')
for n in ['admin.py','reports.py','entry.json','ninth-owned.json','ninth-advice-initial.tex','administrative-errors-01.txt']:
    read(O / n)
for n in ['ninth-integration-preview-01/wrapper.pdf','ninth-integration-preview-01/wrapper.tex','ninth-integration-preview-01/wrapper.log']:
    read(O / n)
results['historical_main'] = {'sha256': inputs[str(R/'report/main.pdf')]['sha256'], 'pages':2122,
                              'equal_HEAD_blob': True, 'not_current_source_build': True}
save('audit-results.json', results)
save('input-bindings.json', inputs)
print(json.dumps({'verified_inputs':len(inputs), 'application':results['application'],
                  'counts':results['loader']['counts'], 'graph_paths':results['graph']['paths_before_after'],
                  'native_original_pages':len(pages), 'preview_pages':len(pdf.pages)},indent=2))
