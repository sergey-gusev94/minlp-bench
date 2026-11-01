from pathlib import Path
import json,re,hashlib
from pypdf import PdfReader
N=Path(__file__).resolve().parent;O=N.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def write(name,obj):
    with (N/name).open('x') as f:json.dump(obj,f,indent=2);f.write('\n')
actual=O/'forest13-gates-report-preview-01/pass-02/wrapper.pdf'
new=PdfReader(str(actual));old=PdfReader(str(O/'forest13-report-preview-01/pass-02/wrapper.pdf'))
def links(pdf):
    out=[]
    for i,page in enumerate(pdf.pages):
        for ref in page.get('/Annots',[]):
            a=ref.get_object()
            if a.get('/Subtype')=='/Link':
                action=a.get('/A',{});out.append({'page':i+1,'dest':str(a.get('/Dest')),'action':{str(k):str(v) for k,v in action.items()}})
    return out
current=links(new);assert current==links(old)
internal=[a for a in current if a['action'].get('/S')=='/GoTo'];assert len(internal)==1
target=internal[0]['action']['/D'];assert new.get_destination_page_number(new.named_destinations[target])+1==3
targets=[]
for a in current:
    uri=a['action'].get('/URI')
    if uri:
        prefix='https://github.com/sergey-gusev94/minlp-bench/blob/main/'
        assert uri.startswith(prefix)
        p=R/uri[len(prefix):];assert p.is_file()
        targets.append({'uri':uri,'local_path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
assert len({t['local_path'] for t in targets})==3
outlines=[{'title':str(x['/Title']),'page':new.get_destination_page_number(x)+1} for x in new.outline]
assert [x['page'] for x in outlines]==[1,3]
aux=(O/'forest13-gates-report-preview-01/pass-02/wrapper.aux').read_text()
for lab,page,dest in [('advice',1,'section*.2'),('limits',2,'section*.4'),('original',3,'section.0.1')]:
    line=next(x for x in aux.splitlines() if x.startswith('\\newlabel{sec:bcf-b4-41283635455-'+lab+'}'))
    assert '}{'+str(page)+'}' in line and dest in line
    assert new.get_destination_page_number(new.named_destinations[dest])+1==page
old_toc=O/'review-forest13-01/boundary-build/pass-02/boundary.toc'
added_toc=b'\\contentsline {paragraph}{Remaining serial gates at this checkpoint.}{30}{section*.15}%\n'
assert old_toc.read_bytes()+added_toc==(N/'pass-02/boundary.toc').read_bytes()
scoped=PdfReader(str(N/'pass-02/boundary.pdf'))
prior_scoped=PdfReader(str(O/'review-forest13-01/boundary-build/pass-02/boundary.pdf'))
assert scoped.pages[0].extract_text()==prior_scoped.pages[0].extract_text()
assert scoped.get_destination_page_number(scoped.named_destinations['section*.15'])+1==30
def warnings(path):return [x for x in path.read_text().splitlines() if 'Warning' in x or 'Overfull' in x or 'destination with' in x]
old_warnings=warnings(O/'review-forest13-01/boundary-build/pass-02/boundary.log')
new_warnings=warnings(N/'pass-02/boundary.log');assert old_warnings==new_warnings
fls=(O/'forest13-gates-report-preview-01/pass-02/wrapper.fls').read_text()
assert 'current-integration-advice-canonical-13-gates.tex' in fls
assert not re.search(r'INPUT .*current-integration-advice-canonical-13\.tex',fls)
assert (O/'forest13-gates-report-preview-01/wrapper.tex').read_bytes()==(O/'forest13-report-preview-01/wrapper.tex').read_bytes()
write('navigation.json',{'links':current,'internal_target_page':3,'local_targets':targets,'outlines':outlines,'aux_destinations':[1,2,3],'scoped_TOC_only_added_expected_gate_paragraph_record':True,'rendered_TOC_text_unchanged':True,'new_paragraph_destination_page':30,'scoped_warnings_exact_to_original':True,'new_scoped_clipping_overfull_duplicate_destination_warnings':False,'actual_current_successor_in_recorder':True,'parent_wrapper_build_source_exact':True})
write('visual-inspection.json',{'inspector':'Codex gpt-6.1-sol ultra','method':'Direct tool image inspection of four retained 1600px page renders','actual_preview':str(actual),'actual_pages_inspected':[1,2],'scoped_preview':str(N/'pass-02/boundary.pdf'),'scoped_bridge_pages_inspected':[29,30],'findings':[],'details':['Both actual advice pages are legible. Page2 has the complete gate sentence and standalone link text without clipping or overlap.','Scoped bridge29 preserves the current82/95/51/2 counts and prior limits; bridge30 clearly shows the added separate-adoption/not-applied sentence and freeze/hold.','No new clipping, overlap, footer collision or layout defect observed.','Exact original9page coverage reused by PDF identity and exact unchanged imported Form/placement checks.','All unchanged topic, overview/table and prior boundary-page visual coverage is reused from the sealed complete review.']})
print('PASS affected navigation, TOC, existing warnings and visual record')
