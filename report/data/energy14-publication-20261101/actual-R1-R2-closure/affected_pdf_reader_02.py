from readers import *
from pypdf import PdfReader
import re,urllib.parse

pdf=P/'energy14-corrected-report-preview-01/pass-02/wrapper.pdf'
assert info(pdf)['sha256']=='108ad83fccd5df81a4e025b32a64df726e1be854330145faaa4ab0f706f94c9f'
r=PdfReader(str(pdf));assert len(r.pages)==17
run('affected-qpdf',['qpdf','--check',pdf])
run('affected-pdfinfo',['pdfinfo',pdf])
run('affected-text',['pdftotext','-f','16','-l','17','-layout',pdf,str(O/'affected-advice.txt')])
run('affected-raster',['pdftoppm','-f','16','-l','17','-r','110','-png',pdf,str(O/'advice-page')])
log=read(pdf.with_suffix('.log')).decode()
warning_lines=[s for s in log.splitlines() if re.search(r'Warning|Overfull|Underfull|Undefined control|Error',s)]
fls=read(pdf.with_suffix('.fls')).decode()
for token in ['scip-finite-energy-cover-b4-accepted-report-v4-41283603771.tex','scip-finite-energy-cover-b4-current-integration-advice-41283603771-canonical-14-spacing-current.tex']:
    assert token in fls
assert 'canonical-14-spacing.tex' not in fls
links=[]; affected=[]
for index in [15,16]:
    p=r.pages[index]
    affected.append(dict(page=index+1,media=list(map(float,p.mediabox)),crop=list(map(float,p.cropbox)),rotate=p.get('/Rotate',0)))
    for ref in p.get('/Annots',[]):
        ann=ref.get_object()
        if ann.get('/Subtype')!='/Link':continue
        a=ann.get('/A',{}).get_object()
        if a.get('/S')!='/URI':continue
        uri=str(a['/URI']);parsed=urllib.parse.urlsplit(uri)
        assert parsed.netloc=='github.com' and parsed.path.startswith('/sergey-gusev94/minlp-bench/blob/main/report/')
        rel=urllib.parse.unquote(parsed.path.split('/blob/main/',1)[1]);target=R/rel
        no_links(target);assert target.is_file()
        links.append(dict(page=index+1,action='/URI',uri=uri,rect=list(map(float,ann['/Rect'])),local_target=str(target),target_info=info(target)))
assert len(links)==3
expected=['report/data/scip-finite-energy-cover-b4/41283603771/accepted-report-20261101/original/component.pdf','report/data/scip-finite-energy-cover-b4/41283603771/accepted-report-20261101/original/report-component-v2.tex','report/data/energy14-publication-20261101/current-INDEX.md']
assert [v['local_target'] for v in links]==[str(R/v) for v in expected]
# Inspect only metadata for the original starting destination; scientific pages are reused.
outline=[]
def outline_walk(entries):
    for dest in entries:
        if isinstance(dest,list):outline_walk(dest)
        else:outline.append(dict(title=str(dest.title),page=r.get_destination_page_number(dest)+1))
outline_walk(r.outline)
assert [x['page'] for x in outline]==[1,16]
aux=read(pdf.with_suffix('.aux')).decode()
for label,page in [('sec:scip-fec-41283603771-original-20261101',1),('sec:scip-fec-41283603771-accepted-20261101',16),('sec:scip-fec-41283603771-limits-20261101',17)]:
    m=re.search(r'\\newlabel\{'+re.escape(label)+r'\}\{\{[^}]*\}\{(\d+)\}',aux)
    assert m and int(m.group(1))==page,(label,m)
prior=PdfReader(str(P/'energy14-spacing-report-preview-01/pass-02/wrapper.pdf'))
for i in [15,16]:
    assert r.pages[i].extract_text()==prior.pages[i].extract_text()
    assert list(r.pages[i].mediabox)==list(prior.pages[i].mediabox)
# Named destinations used by the affected outline/labels remain distinct.
put('affected-pdf-navigation.json',dict(links=links,outline=outline,affected_pages=affected,warnings=warning_lines,pdf=info(pdf),affected_text_and_page_boxes_equal_previous=True,full_page_count=17,personally_reviewed_original15=False,hosted_availability_queried=False))
print(json.dumps(dict(pdf_sha256=info(pdf)['sha256'],affected_pages=[16,17],links=len(links),outline=outline,warnings=warning_lines)))
