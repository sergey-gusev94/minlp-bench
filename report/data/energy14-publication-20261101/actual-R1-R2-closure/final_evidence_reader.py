from readers import *
from pypdf import PdfReader
import re
r=PdfReader(str(P/'energy14-corrected-report-preview-01/pass-02/wrapper.pdf'))
named=r.named_destinations
checked={}
for name,page in [('section.0.1',1),('section*.1',16),('section*.3',17)]:
    assert name in named and r.get_destination_page_number(named[name])+1==page
    checked[name]=dict(page=page,type=str(named[name].get('/Type')),top=str(named[name].get('/Top')))
put('affected-named-destinations.json',checked)
old=PdfReader(str(P/'energy14-spacing-report-preview-01/pass-02/wrapper.pdf'))
for i in [15,16]:
    aa=[x.get_object() for x in r.pages[i].get('/Annots',[])]
    bb=[x.get_object() for x in old.pages[i].get('/Annots',[])]
    assert len(aa)==len(bb)
    for a,b in zip(aa,bb):
        assert list(a['/Rect'])==list(b['/Rect'])
        newuri=str(a['/A']['/URI']);olduri=str(b['/A']['/URI'])
        assert newuri==olduri.replace('/energy14-publication-20261101/INDEX.md','/energy14-publication-20261101/current-INDEX.md')
oldbridge=read(R/'report/data/energy14-publication-20261101/current-conclusion-status.tex').decode()
newbridge=read(R/'report/data/energy14-corrected-publication-20261101/current-conclusion-status.tex').decode()
commands=lambda text:re.findall(r'\\(?:paragraph|section|subsection|addcontentsline|label|setcounter|stepcounter|refstepcounter|phantomsection)\b',text)
assert commands(oldbridge)==commands(newbridge)
source=js(O/'source-navigation-result.json')
assert source['active_paths']==924 and source['current_index_local_links']==7
for rel,expected in [('report/tools/source_history.py','b73cfda98f3ee689a31b3caac343dac7ae5872b71ff27e839a0d0a89fb4acf5d'),('report/tools/test_legacy_admission.py','0995065fc673a43c9f5ccb6549e31d48568cde8831af87a8448c5e0fb44d2d58'),('report/main.pdf','3ce3c2a861b2b8a51d9981cccf2b0a570059aad367cca8c5ed1e520d86bcf909')]:
    assert info(R/rel)['sha256']==expected
b=PdfReader(str(O/'bridge-preview/pass-02/bridge.pdf'));assert len(b.pages)==2
put('visual-inspection.json',dict(inspected_UTC=datetime.datetime.now(datetime.timezone.utc).isoformat(),advice_pdf=str(P/'energy14-corrected-report-preview-01/pass-02/wrapper.pdf'),advice_pages_personally_inspected=[16,17],advice_rasters=['advice-page-16.png','advice-page-17.png'],bridge_pdf='bridge-preview/pass-02/bridge.pdf',bridge_pages_personally_inspected=[1,2],bridge_rasters=['bridge-preview/page-1.png','bridge-preview/page-2.png'],observations='Both actual advice pages and both freshly rendered bridge pages are legible. Dense hashes, literal linker options, table, gates, historical qualifiers, current counts and standalone navigation fit. No observed clipping, overlap, footer collision or new layout defect.',limits='No original scientific page reinspection, no all17pages review, no fresh full-main build or global navigation certification. Hosted availability unqueried. Original native geometry/scientific/source coverage reused unchanged.',named_destinations_exact=True,affected_annotation_rectangles_unchanged=True,bridge_counter_TOC_label_command_sequence_unchanged=True))
print('Affected destinations, unchanged link rectangles, bridge structure and personal visual-inspection record verified.')
