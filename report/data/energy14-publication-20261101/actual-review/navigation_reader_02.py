from common_reader import *
from pypdf import PdfReader
import io,re,xml.etree.ElementTree as ET
p=PdfReader(io.BytesIO(read(O/'energy14-spacing-report-preview-01/pass-02/wrapper.pdf')));orig=PdfReader(io.BytesIO(read(R/'report/data/scip-finite-energy-cover-b4/41283603771/accepted-report-20261101/original/component.pdf')))
aux=read(O/'energy14-spacing-report-preview-01/pass-02/wrapper.aux').decode()
for label,page,dest in [('sec:scip-fec-41283603771-original-20261101',1,'section.0.1'),('sec:scip-fec-41283603771-accepted-20261101',16,'section*.1'),('sec:scip-fec-41283603771-limits-20261101',17,'section*.3')]:
 assert '\\newlabel{'+label+'}'in aux and p.get_destination_page_number(p.named_destinations[dest])+1==page
for i in range(1,16):assert p.get_destination_page_number(p.named_destinations['scip-fec-41283603771-original-20261101.'+str(i)])+1==i
assert [p.get_destination_page_number(x)+1 for x in p.outline]==[1,16]
fonts=[]
def enc(f):
 x=f.get('/Encoding');x=x.get_object()if x is not None else None
 if not isinstance(x,dict):return str(x),{}
 pos=0;values={}
 for v in x.get('/Differences',[]):
  if isinstance(v,int):pos=v
  else:values[pos]=str(v);pos+=1
 return str(x.get('/BaseEncoding')),values
for i in range(15):
 assert list(p.pages[i].cropbox)==list(orig.pages[i].cropbox)
 form=next(iter(p.pages[i]['/Resources']['/XObject'].values())).get_object()
 for name,a in orig.pages[i]['/Resources']['/Font'].items():
  a=a.get_object();b=form['/Resources']['/Font'][name].get_object();ea,ma=enc(a);eb,mb=enc(b)
  assert ea==eb,(i,name,ea,eb)
  assert all(mb.get(k)==v for k,v in ma.items()),(i,name)
  fonts.append({'page':i+1,'font':name,'original_glyph_mappings_preserved':True,'imported_extra_encoding_codes':sorted(set(mb)-set(ma))})
save('font-glyph-mappings-02.json',fonts)
# Compare original extraction, reporting geometry precision without imposing resource/raster identity.
a=ET.fromstring(re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',read(D/'actual-bbox.html').decode()));b=ET.fromstring(re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]','',read(D/'original-bbox.html').decode()));ns={'x':'http://www.w3.org/1999/xhtml'};pa=a.findall('.//x:page',ns);pb=b.findall('.//x:page',ns);ex=[]
for i in range(15):
 wa=pa[i].findall('.//x:word',ns);wb=pb[i].findall('.//x:word',ns)
 ex.append({'page':i+1,'word_sequence_equal':[x.text for x in wa]==[x.text for x in wb],'word_count_imported':len(wa),'word_count_original':len(wb),'max_x_coordinate_difference':max((abs(float(x.attrib[k])-float(y.attrib[k])) for x,y in zip(wa,wb)for k in ['xMin','xMax']),default=0)if len(wa)==len(wb)else None})
save('original-page-extraction-comparison.json',ex)
for i in [1,35,38,39]:
 rc,_=run('scope-extra-raster-%02d'%i,['pdftoppm','-f',str(i),'-l',str(i),'-singlefile','-scale-to','1400','-png',D/'scoped-preview/pass-02/scope.pdf',D/('scope-page-%02d'%i)]);assert rc==0
rc,_=run('scope-qpdf-check',['qpdf','--check',D/'scoped-preview/pass-02/scope.pdf']);assert rc==0
warnings=js(D/'scoped-warnings.json');assert not any('Overfull'in s or 'Underfull'in s or 'duplicate'in s for s in warnings)
graph=js(D/'current-active-graph.json')
warnrefs={re.search(r"Hyper reference `([^']+)'",s).group(1)for s in warnings if 'Hyper reference'in s};assert warnrefs<=set(graph['labels'])
# Every canonical table target is unique in actual full source; scoped omissions are deliberate.
for tab in ['decision-impact','decision-impact-final']:
 text=read(R/('report/features/generated/'+tab+'.tex')).decode()
 for target in re.findall(r'\\hyperref\[([^]]+)\]',text):assert len(graph['labels'][target])==1,target
save('navigation-result.json',{'actual_preview_aux_labels':[1,16,17],'outline_pages':[1,16],'15_original_destinations':True,'external_URI_targets':js(D/'current-links.json'),'scope_warnings_only_deliberately_omitted_targets':True,'all_table_source_targets_unique':True,'glyph_mappings_preserved':True,'crop_geometry_preserved':True,'scope_pdf_qpdf':True})
print('TOC, labels, all15 original destinations, glyph mappings, crop geometry and table targets verified. Scoped warnings only cover deliberately omitted targets.')
