"""Final fresh readback and create-only sealing of this review directory."""
from pathlib import Path
import datetime
import hashlib
import json
import os
import subprocess
import sys

D = Path(__file__).parent
O = D.parent
P = O.parent
F = O.parents[2]
R = Path('/home/sgusev/worktrees/minlp-campaign-report')
H = Path('/home/sgusev/repo/minlp-bench')
def descriptor(path):
    raw = path.read_bytes()
    return {'path':str(path),'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw)}
def save(name,value):
    with (D/name).open('x') as f: json.dump(value,f,indent=2);f.write('\n')
def git(repo,*args):
    env = {k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
    p = subprocess.run(['git','--no-optional-locks','-C',str(repo),*args],env=env,capture_output=True,check=True)
    return p.stdout

bindings = {}
for name in ['input-bindings.json','supplement-v2-input-bindings.json']:
    for path,expected in json.loads((D/name).read_text()).items():
        assert path not in bindings or expected == bindings[path]
        bindings[path] = expected
for name in ['ninth-integration-preview-02-pdflatex','ninth-integration-preview-02-text','ninth-overview']:
    for leaf in ['command.json','result.json','stdout','stderr']:
        path = O/'commands'/name/leaf
        bindings[str(path)] = {k:v for k,v in descriptor(path).items() if k!='path'}
stable = []
for path,expected in bindings.items():
    actual = descriptor(Path(path))
    assert actual['sha256'] == expected['sha256'] and actual['bytes'] == expected['bytes'], path
    stable.append(path)
save('final-input-bindings.json',bindings)
save('final-input-readback.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                                'verified_unchanged_inputs':len(stable),'mismatches':[]})
spec_path = Path('/home/sgusev/work/minlp-theory-speed-20261030/preserved-worktree.json')
spec = json.loads(spec_path.read_text())
staged = set(git(R,'diff','--cached','--name-only','-z').decode().split('\0'))-{''}
protected = {}
assert len(spec['files']) == 476
for name,expected in spec['files'].items():
    actual = descriptor(R/name)
    assert actual['sha256'] == expected and name not in staged
    protected[name] = {'sha256':actual['sha256'],'bytes':actual['bytes'],'unstaged':True}
head = git(H,'rev-parse','HEAD').decode().strip()
status = git(H,'status','--porcelain=v1','-uall').decode()
assert head == '255831890a6a446257916e8f9e2df039976a9456' and status == ''
save('integrity-final.json',{
    'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'preserved_worktree':descriptor(spec_path),'protected':protected,'all476_exact_unstaged':True,
    'H_head':head,'H_status':status,'all_inherited_GIT_variables_removed':True,
    'R_head':git(R,'rev-parse','HEAD').decode().strip(),'R_staged_paths':sorted(staged),
    'R_H_mutations_by_reviewer':False})
save('reader-diagnostics.json',{
    'initial_missing_path':{
        'expression':"f=p.parents[3]; q=f/n/'review.md' (missing delegated directory)",
        'error':"FileNotFoundError: [Errno 2] No such file or directory: '/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/frozen-extension-ninth-SOURCE-a/review.md'",
        'disposition':'Read-only display error corrected to the existing delegated path; both complete reviews subsequently read and bound.'},
    'overlarge_displays':'Two early display commands produced truncated terminal output by printing a complete large loader or graph object. Original inputs remain retained; subsequent readers use complete bytes and concise summaries.',
    'font_resource_equality':{
        'failed_attempt':'supplement.py / supplement-01.command.json / supplement-01.stderr',
        'actual_differences':'resource-differences.json',
        'disposition':'Full object equality was overstrict. Content streams, geometry, font programs, character widths, ToUnicode and each font character-range encoding match. Font descriptor heights and extra encoding entries outside the font range differ on import.',
        'successful_corrected_reader':'supplement-v2.py / supplement-02.command.json / supplement-v2-results.json'},
    'overview_count':'Initial audit count field assumes51 main table links; retained false. Exact main table has47 valid links to46 distinct, individually unambiguous destinations. Corrected in supplement-v2-results.json.',
    'input_or_product_mutation':False,'unresolved_reader_failure':False})
save('visual-readback.json',{
    'PDF':descriptor(O/'ninth-integration-preview-02/wrapper.pdf'),
    'pages_fully_text_read_and_personally_viewed':[11,12],
    'renders':[descriptor(D/'preview-page-11.png'),descriptor(D/'preview-page-12.png'),descriptor(D/'page12-heading.png')],
    'text':descriptor(D/'preview-pages11-12.txt'),
    'no_clipping_overlap_or_unreadable_text':True,
    'page12_heading_complete_confirmed_in_larger_view':True,
    'render_commands':[
        ['pdftoppm','-f','11','-l','12','-scale-to','1800','-png',str(O/'ninth-integration-preview-02/wrapper.pdf'),str(D/'preview-page')],
        ['pdftoppm','-f','12','-l','12','-scale-to','2400','-x','100','-y','130','-W','1600','-H','170','-singlefile','-png',str(O/'ninth-integration-preview-02/wrapper.pdf'),str(D/'page12-heading')]],
    'render_commands_exit_codes':[0,0],
    'original10pages':'Existing complete original visual and scientific coverage reused; this review independently checks all10 imported page content streams, order, geometry, scale, fonts, text and dropped annotations.'})
save('receipt.json',{
    'schema':1,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'role':'Actual independent review child; no implementation authority exercised',
    'verdict':'PASS','full_assigned_scope':True,'conditional':False,
    'scope':'Actual installed ninth source/pin/data/report/include/layout/link/advice plus exact-preamble12page integration preview',
    'findings':[],'blockers':[],'required_corrections':[],'objections':[],
    'parent_TASK':descriptor(P/'TASK.md'),
    'COMMON':descriptor(F/'ROOT-next-publication-and-intake-20261101/COMMON.md'),
    'ROOT_tooling_adoption':descriptor(F/'ROOT-frozen-extension-tooling-adoption.json'),
    'ROOT_ninth_adoption':descriptor(F/'ROOT-ninth-normalization-and-application-adoption.json'),
    'adoption_inspection':descriptor(F/'ROOT-ninth-adoption-inspection/inspection.json'),
    'application':descriptor(F/'ROOT-frozen-extension-comparison-repair/proposed-ninth-application.json'),
    'canonical':descriptor(F/'delegated/prepare-count-jc04-serial-normalizations/prefixes-v2/09-jc04-fixed-selector/CANONICAL.json'),
    'real_actual_loader':{leaf:descriptor(O/'commands/ninth-real-loader'/leaf) for leaf in ['command.json','result.json','stdout','stderr']},
    'counts':[78,91,51,2],
    'subject':{n:descriptor(R/n) for n in json.loads((O/'ninth-owned.json').read_text())},
    'preview':descriptor(O/'ninth-integration-preview-02/wrapper.pdf'),'preview_pages':12,
    'review':descriptor(D/'review.md'),
    'exact_all_inputs':descriptor(D/'final-input-bindings.json'),
    'audit':descriptor(D/'audit-results.json'),'supplement':descriptor(D/'supplement-v2-results.json'),
    'visual_readback':descriptor(D/'visual-readback.json'),
    'reused_coverage':{
        'complete_adopted_SOURCE_a_b':True,'original_full_science_DATA_math_and10page_coverage':True,
        'new_full_code_science_or_math_vote':False,'new_tests':False},
    'inherited_limitations':[
        'Seven unchanged unrelated global duplicate-label groups remain real checker debt.',
        'Historical graph/baseline/base-ref refusals and original missing receipt/failed-fixture nonconformities remain preserved under their existing dispositions.',
        'The tracked2122page main is historical; no current full-main or final changed-range review claim.',
        'Candidate link targets verified locally; no hosted availability or fresh network check.'],
    'integrity':descriptor(D/'integrity-final.json'),
    'writes_confined_to':str(D),'R_H_writes':False,'network_children_PR_watch':False,
    'solver_native_benchmark_runs':False,'retained_programs_executed_or_imported':False,
    'deleted_paths':[],'reclaimed_bytes':0,'diagnostics':descriptor(D/'reader-diagnostics.json')})
files = {}
for path in sorted(D.rglob('*')):
    if path.is_file() and path.name not in ['MANIFEST.json','SEAL.json','SEAL.sha256']:
        assert not path.is_symlink()
        files[str(path.relative_to(D))] = {k:v for k,v in descriptor(path).items() if k!='path'}
save('MANIFEST.json',{'schema':1,'root':str(D),'files':files,
                      'rule':'All regular output files except MANIFEST.json, SEAL.json and SEAL.sha256; no self-hash cycle.'})
save('SEAL.json',{'schema':1,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  'status':'COMPLETE_SCOPED_REVIEW_PASS','manifest':descriptor(D/'MANIFEST.json'),
                  'receipt':descriptor(D/'receipt.json'),'review':descriptor(D/'review.md'),
                  'exact_input_bindings':descriptor(D/'final-input-bindings.json')})
with (D/'SEAL.sha256').open('x') as f:f.write(descriptor(D/'SEAL.json')['sha256']+'  SEAL.json\n')
for name,expected in files.items():
    actual = descriptor(D/name)
    assert actual['sha256']==expected['sha256'] and actual['bytes']==expected['bytes']
print(json.dumps({'verdict':'PASS','full_assigned_scope':True,'findings':[],
                  'manifest_files':len(files),'exact_input_bindings':len(bindings),
                  'seal_sha256':descriptor(D/'SEAL.json')['sha256'],
                  'protected_originals_exact_unstaged':476,'H_pinned_clean':True},indent=2))
