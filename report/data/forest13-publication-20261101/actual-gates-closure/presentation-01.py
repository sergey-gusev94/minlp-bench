from pathlib import Path
import datetime, hashlib, json, os, shutil, subprocess
from pypdf import PdfReader
N=Path(__file__).resolve().parent
O=N.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
V=O/'review-forest13-01'
def put(name,obj):
    with (N/name).open('x') as f:json.dump(obj,f,indent=2);f.write('\n')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
env['GIT_OPTIONAL_LOCKS']='0'
for name in ['tmp','texmf-var','texmf-config']:(N/name).mkdir()
env.update(TMPDIR=str(N/'tmp'),TEXMFVAR=str(N/'texmf-var'),TEXMFCONFIG=str(N/'texmf-config'))
def command(tag,args,cwd=R/'report'):
    d=N/tag;d.mkdir();put(tag+'/command.json',{'argv':args,'cwd':str(cwd),'start_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
    with (d/'stdout').open('xb') as out,(d/'stderr').open('xb') as err:
        p=subprocess.run(args,cwd=cwd,env=env,stdout=out,stderr=err)
    put(tag+'/result.json',{'exit':p.returncode,'end_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
    assert p.returncode==0,(tag,p.returncode)
main=(R/'report/main.tex').read_bytes();preamble=main.split(b'\\begin{document}')[0]
old_source=(V/'presentation-04/boundary.tex').read_bytes()
assert old_source.split(b'\\begin{document}')[0]==preamble
source=old_source.replace(b'\\input{data/forest13-publication-20261101/current-conclusion-status}',b'\\input{data/forest13-gates-publication-20261101/current-conclusion-status}')
with (N/'boundary.tex').open('xb') as f:f.write(source)
for number in (1,2):
    name=f'pass-{number:02d}';d=N/name;d.mkdir();(d/'topics').mkdir()
    if number==2:
        for p in (N/'pass-01').rglob('*'):
            if p.suffix in ('.aux','.out','.toc'):
                dest=d/p.relative_to(N/'pass-01');dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dest)
    put(name+'/initial-state.json',{str(p.relative_to(d)):h(p) for p in d.rglob('*') if p.is_file()})
    command(f'latex-{number:02d}',['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory='+str(d),str(N/'boundary.tex')])
pdf=N/'pass-02/boundary.pdf'
actual=O/'forest13-gates-report-preview-01/pass-02/wrapper.pdf'
command('qpdf-actual',['qpdf','--check',str(actual)])
command('qpdf-scoped',['qpdf','--check',str(pdf)])
command('pdfinfo-main',['pdfinfo',str(R/'report/main.pdf')])
command('text-actual',['pdftotext','-layout',str(actual),str(N/'actual-wrapper.txt')])
command('text-scoped',['pdftotext','-layout',str(pdf),str(N/'boundary.txt')])
for number in (1,2):
    command(f'render-advice-{number:02d}',['pdftoppm','-f',str(number),'-l',str(number),'-singlefile','-scale-to','1600','-png',str(actual),str(N/f'advice-page-{number:02d}')])
reader=PdfReader(str(pdf));selected=[]
for i,page in enumerate(reader.pages):
    text=page.extract_text()
    if 'Current status of the retained campaign conclusion' in text or 'Administrative execution limits.' in text or 'Remaining serial gates at this checkpoint.' in text or 'Canonical admission 13.' in text:
        selected.append(i+1)
for page in selected:
    command(f'render-bridge-{page:02d}',['pdftoppm','-f',str(page),'-l',str(page),'-singlefile','-scale-to','1600','-png',str(pdf),str(N/f'bridge-page-{page:02d}')])
original=R/'report/data/scip-binary-count-forest-b4/41283635455/accepted-private-report-v1/original-report.pdf'
old=PdfReader(str(O/'forest13-report-preview-01/pass-02/wrapper.pdf'));new=PdfReader(str(actual));orig=PdfReader(str(original))
assert len(new.pages)==len(old.pages)==11 and len(orig.pages)==9
forms=[]
for i in range(2,11):
    a=old.pages[i];b=new.pages[i]
    def form(page):
        return [x.get_object() for x in page['/Resources']['/XObject'].values() if x.get_object()['/Subtype']=='/Form']
    af=form(a);bf=form(b);assert len(af)==len(bf)==1
    assert af[0].get_data()==bf[0].get_data()==orig.pages[i-2].get_contents().get_data()
    assert a.get_contents().get_data()==b.get_contents().get_data()
    assert list(a.mediabox)==list(b.mediabox)==list(orig.pages[i-2].mediabox)
    assert a.get('/Annots') is None and b.get('/Annots') is None
    assert list(af[0]['/BBox'])==list(bf[0]['/BBox'])
    assert af[0].get('/Matrix')==bf[0].get('/Matrix')
    forms.append({'page':i+1,'form_sha256':hashlib.sha256(bf[0].get_data()).hexdigest(),'original_page':i-1,'placement_and_geometry_exact_to_reviewed_preview':True})
def links(reader):
    result=[]
    for i,page in enumerate(reader.pages):
        for ref in page.get('/Annots',[]):
            a=ref.get_object()
            if a.get('/Subtype')=='/Link':
                action=a.get('/A');result.append({'page':i+1,'dest':str(a.get('/Dest')),'URI':str(action.get('/URI')) if action else None})
    return result
assert links(old)==links(new)
destinations={k:new.get_destination_page_number(v)+1 for k,v in new.named_destinations.items()}
for name,page in [('section*.1',1),('section*.2',2),('sec:bcf-b4-41283635455-original',3)]:
    pass
old_dest={k:old.get_destination_page_number(v)+1 for k,v in old.named_destinations.items()}
assert old_dest==destinations
for lab in ['sec:bcf-b4-41283635455-advice','sec:bcf-b4-41283635455-limits','sec:bcf-b4-41283635455-original']:
    assert lab in (O/'forest13-gates-report-preview-01/pass-02/wrapper.aux').read_text()
def warnings(path):
    lines=path.read_text().splitlines();return [x for x in lines if 'Warning' in x or 'Overfull' in x or 'destination with' in x]
put('presentation.json',{'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'actual_preview':{'path':str(actual),'sha256':h(actual),'pages':len(new.pages),'links':links(new),'destinations':destinations,'outlines':str(new.outline),'warnings':warnings(O/'forest13-gates-report-preview-01/pass-02/wrapper.log')},'original_pdf':{'sha256':h(original),'pages':len(orig.pages)},'nine_imported_forms':forms,'scoped_preview':{'path':str(pdf),'sha256':h(pdf),'pages':len(reader.pages),'bridge_pages':selected,'warnings':warnings(N/'pass-02/boundary.log')},'preamble_sha256':hashlib.sha256(preamble).hexdigest(),'main_pdf_sha256':h(R/'report/main.pdf')})
print(json.dumps({'actual_pages':len(new.pages),'scoped_pages':len(reader.pages),'bridge_pages':selected,'nine_forms_exact':True,'links_destinations_exact_to_original_review':True}))
