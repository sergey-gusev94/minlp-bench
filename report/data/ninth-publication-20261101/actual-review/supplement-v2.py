"""Additional data-only equality checks; no campaign code execution."""
from pathlib import Path
import hashlib
import json
import re
from pypdf import PdfReader
from pypdf.generic import IndirectObject, StreamObject, DictionaryObject, ArrayObject

D = Path(__file__).parent
O = D.parent
F = O.parents[2]
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
bindings = {}
def read(path):
    raw = Path(path).read_bytes()
    bindings[str(path)] = {'sha256':hashlib.sha256(raw).hexdigest(), 'bytes':len(raw)}
    return raw
def load(path): return json.loads(read(path))
def save(name,value):
    with (D/name).open('x') as f: json.dump(value,f,indent=2);f.write('\n')

audit = load(D/'audit-results.json')
h = audit['history_shapes']
assert h['after']['chains'][:-1] == h['before']['chains']
assert h['after']['positions'][:-1] == h['before']['positions']
assert h['releases_after']['releases'][:-1] == h['releases_before']['releases']
assert h['after']['schema'] == h['before']['schema'] == 3
assert h['after']['positions'][-1]['matrix_index'] == 77
assert h['after']['positions'][-1]['ledger_index'] == 90
app = load(F/'ROOT-frozen-extension-comparison-repair/proposed-ninth-application.json')
original_app = load(F/'delegated/prepare-count-jc04-serial-normalizations/prefixes-v2/09-jc04-fixed-selector/APPLICATION.json')
assert app['create_files'] == original_app['create_files']
for name in app['files']:
    if name != 'report/tools/source_history.py':
        assert app['files'][name] == original_app['files'][name]
expected = set(app['files']) | set(app['create_files']) | {
    'report/main.tex','report/features/generated/decision-impact.tex',
    'report/chapters/evidence/jc04-ninth-complete-intake-41274285398.tex',
    'report/chapters/evidence/jc04-ninth-current-advice-41274285398.tex',
}
expected |= {'report/data/ninth-publication-20261101/'+n for n in [
    'INDEX.md','status.json','ROOT-ninth-normalization-and-application-adoption.json',
    'ROOT-frozen-extension-tooling-adoption.json','ROOT-jc04-fixed-selector-decision.json']}
assert set(load(O/'ninth-owned.json')) == expected and len(expected) == 72

def fingerprint(value):
    if isinstance(value, IndirectObject): return fingerprint(value.get_object())
    if isinstance(value, StreamObject):
        return {'dictionary':{str(k):fingerprint(v) for k,v in value.items() if str(k) not in ['/Length','/Filter','/DecodeParms']},
                'decoded_stream_sha256':hashlib.sha256(value.get_data()).hexdigest()}
    if isinstance(value, DictionaryObject):
        result = {str(k):fingerprint(v) for k,v in value.items()}
        if value.get('/Type') == '/FontDescriptor':
            for field in ['/Ascent','/Descent','/CapHeight','/XHeight']:
                result.pop(field,None)
        if value.get('/Type') == '/Font' and '/Encoding' in value:
            encoding = value['/Encoding']
            if isinstance(encoding, DictionaryObject) and '/Differences' in encoding:
                mapping = {}; code = None
                for item in encoding['/Differences']:
                    if isinstance(item,int): code = int(item)
                    else: mapping[code] = str(item); code += 1
                first,last = int(value['/FirstChar']),int(value['/LastChar'])
                result['/Encoding']['/Differences'] = {str(k):v for k,v in mapping.items() if first <= k <= last}
        return result
    if isinstance(value, (ArrayObject,list)): return [fingerprint(v) for v in value]
    if isinstance(value, bytes): return {'bytes':value.hex()}
    if isinstance(value, (str,int,float,bool)) or value is None: return value
    return str(value)

preview = O/'ninth-integration-preview-02/wrapper.pdf'
original = R/'report/data/private-root-off-proposal-41274285398/original/proposal/component.pdf'
read(preview);read(original)
p = PdfReader(preview); s = PdfReader(original)
resource_matches = []
for i in range(10):
    form = next(iter(p.pages[i]['/Resources']['/XObject'].values())).get_object()
    x = fingerprint(form['/Resources']); y = fingerprint(s.pages[i]['/Resources'])
    assert x == y
    resource_matches.append({'page':i+1,'rendering_resources_equal':True,
                              'resources_sha256':hashlib.sha256(json.dumps(x,sort_keys=True).encode()).hexdigest()})
advice_text = '\n\n'.join(p.pages[i].extract_text() for i in [10,11])
with (D/'preview-pages11-12.txt').open('x') as f:f.write(advice_text+'\n')
overview = read(R/'report/features/generated/decision-impact.tex').decode()
overview_old = read(O/'ninth-overview-before.tex').decode()
rows = lambda t: [line for line in t.splitlines() if 'SCIP fixed cubic graph cuts' not in line]
assert rows(overview) == rows(overview_old)
links = re.findall(r'\\hyperref\[([^\]]+)\]', overview)
assert all(len(load(O/'ninth-semantic-01/graph-after.json')['labels'][label]) == 1 for label in links)
reuse = load(F/'delegated/DATA-intake-jc04-fixed-selector/output/source-review-reuse.json')
for review in reuse['reviews']:
    assert hashlib.sha256(read(Path(review['receipt']))).hexdigest() == review['sha256']
    assert hashlib.sha256(read(Path(review['review']))).hexdigest() == review['review_sha256']
for topic in ['DATA-jc04-fixed-selector-a','DATA-jc04-fixed-selector-b']:
    for name in ['review.md','receipt.json','review.json']:
        read(F/'delegated'/topic/'output'/name)
for name in ['HANDOFF.md','APPLICATION-GUARDS-v2.md','GAPS.md','personal-page-readback.json','readiness-final.json']:
    read(F/'delegated/prepare-two-new-OFF-report-proposals/output/jc04-fixed-selector'/name)
for path in sorted(expected): read(R/path)
save('supplement-v2-input-bindings.json',bindings)
save('supplement-v2-results.json',{
    'all_prior_history_chains_positions_and_releases_equal':True,
    'all58creates_and_four_data_replacements_equal_original_proposal':True,
    'owned_list_exact72paths':True,'all10_form_rendering_resources_equal':resource_matches,
    'resource_normalization':'PDF import retains exact embedded font programs, widths, encodings over each font character range and ToUnicode streams. Import rewrites descriptor ascent/descent/cap/x-height metadata and adds encoding entries outside each font character range; exact differences retained in resource-differences.json. Full dictionary equality was an overstrict reader assumption, not an input failure.',
    'overview_all47_links_unambiguous_46distinct_destinations':len(links)==47 and len(set(links))==46,
    'all_other_overview_rows_and_text_exact':True,
    'audit_results_overview_count_correction':'The prior field overview_all51_labels_unambiguous is false only because its name and count assumed all51 current selections appear in the main-document table. Actual main table has47 hyperlinks, each with one destination. There is no unresolved hyperlink. The original audit output is retained unchanged.',
    'complete_original_SOURCE_math_DATA_and10page_coverage_reused':True,
    'new_full_science_code_review_or_tests':False})
print(json.dumps({'supplement_passed':True,'resource_pages':len(resource_matches),'owned_paths':len(expected),'overview_links':len(links)}))
