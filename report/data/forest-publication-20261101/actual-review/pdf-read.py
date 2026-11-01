from pathlib import Path
import pypdf,json
D=Path(__file__).parent;O=D.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report/report')
pp=O/'forest-report-preview-01/pass-02/wrapper.pdf'; p=pypdf.PdfReader(pp)
o=pypdf.PdfReader(R/'data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/original-report.pdf')
print('pages',len(p.pages),len(o.pages)); print('named',p.named_destinations);print('outline',p.outline)
print('form1page',p.pages[2].get_contents().get_data().decode('latin1'))
for name,ref in p.pages[2]['/Resources']['/XObject'].items():
 f=ref.get_object();print('FORM',name,'keys',list(f.keys()),'bbox',f.get('/BBox'),'matrix',f.get('/Matrix'),'length',len(f.get_data()),'orig',len(o.pages[0].get_contents().get_data()),'same',f.get_data()==o.pages[0].get_contents().get_data())
for i,page in enumerate(p.pages):
 print('page',i+1,'size',list(page.mediabox),'annotations',len(page.get('/Annots',[])))
 if i<2:
  for a in page.get('/Annots',[]):print(str(a.get_object()))
print('AUX\n'+(O/'forest-report-preview-01/pass-02/wrapper.aux').read_text())

