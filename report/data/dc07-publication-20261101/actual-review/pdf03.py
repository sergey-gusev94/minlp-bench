from pathlib import Path
import json,hashlib,re,subprocess,os
from pypdf import PdfReader
from pypdf.generic import ContentStream
U=Path(__file__).parent.parent; O=Path(__file__).parent/'pdf03'; O.mkdir(); (O/'streams').mkdir();R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=Path('/home/sgusev/work/minlp-theory-speed-20261030/baseline-resume-20261031/ROOT-final-build-and-publication-20261101/ROOT-bt11-dc07-adoptions-and-followups-20261101/dc07-private-report')
def h(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 p=O/n;p.parent.mkdir(exist_ok=True,parents=True)
 with p.open('x') as f:f.write(json.dumps(v,indent=2,default=str,ensure_ascii=False)+'\n')
def run(n,args):
 p=subprocess.run(args,capture_output=True)
 for ext,b in [('stdout',p.stdout),('stderr',p.stderr)]: (O/'streams'/f'{n}.{ext}').write_bytes(b)
 put('streams/'+n+'.receipt.json',dict(args=args,returncode=p.returncode));return p
pdf=PdfReader(R/'report/main.pdf');old=PdfReader(U/'final-main-build-05/pass-03/main.pdf');ds=pdf.named_destinations;ods=old.named_destinations
D={n:pdf.get_destination_page_number(v)+1 for n,v in ds.items()};OD={n:old.get_destination_page_number(v)+1 for n,v in ods.items()};put('fresh-destinations.json',D)
aux=(U/'final-main-build-06/pass-03/chapters/dc07-scflp-affine-residual-obstruction-complete.aux').read_text();app=json.loads((P/'application-map-complete.json').read_text());labels=[]
for name in app['new_labels']:
 line=next(l for l in aux.splitlines() if l.startswith('\\newlabel{'+name+'}'))
 fields=re.match(r'\\newlabel\{[^}]+\}\{\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}\{([^}]*)\}',line);assert fields,line
 number,printed,title,dest=fields.groups();assert int(printed)+17==D[dest]
 labels.append(dict(label=name,number=number,printed=int(printed),destination=dest,physical=D[dest]))
assert len(labels)==82;put('82-labels-actual.json',labels)
start=D['chapter.80'];end=D['chapter.81']-1;assert (start,end)==(1501,1532)
# Full actual navigation is metadata, not science review.
nav=[];external=[];invalid=[];outlines=[]
for i,page in enumerate(pdf.pages,1):
 for a in page.get('/Annots',[]):
  a=a.get_object();act=a.get('/A',{});dest=a.get('/Dest',act.get('/D') if act.get('/S')=='/GoTo' else None)
  if dest is not None:
   target=D.get(str(dest)) if isinstance(dest,str) else None
   if isinstance(dest,str) and target is None:invalid.append(dict(page=i,dest=str(dest)))
   if isinstance(dest,list):
    target=next((j+1 for j,p in enumerate(pdf.pages) if p.indirect_reference==dest[0]),None)
    if target is None: invalid.append(dict(page=i,dest=str(dest)))
   nav.append(dict(page=i,destination=str(dest),target=target))
  if act.get('/S') in ['/URI','/GoToR','/Launch']:
   uri=str(act.get('/URI',act.get('/F','')));entry=dict(page=i,action=str(act.get('/S')),uri=uri)
   if uri and not re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',uri):
    q=R/'report'/uri.split('#')[0];entry['local_exists']=q.exists();entry['local_path']=str(q)
   external.append(entry)
def walk(v):
 for x in v:
  if isinstance(x,list):walk(x)
  else:
   try: page=pdf.get_destination_page_number(x)+1
   except Exception: page=None
   outlines.append(dict(title=str(x.title),page=page));assert page and 1<=page<=len(pdf.pages)
walk(pdf.outline);assert not invalid
put('complete-actual-navigation.json',dict(destinations=D,internal=nav,external=external,outlines=outlines,invalid=invalid))
# Inspect original page Form payload/order/placement without rereviewing its science.
proof=json.loads((U/'final-main-build-06/original-form-and-navigation-proof.json').read_text());forms=[]
for topic,info in proof.items():
 if topic=='navigation':continue
 original=PdfReader(R/info['original_path']);assert h((R/info['original_path']).read_bytes())==info['original_sha256']
 for e in info['pages']:
  original_page=original.pages[e['original_page']-1];page=pdf.pages[e['final_page']-1];ops=ContentStream(page.get_contents(),pdf).operations;dos=[args[0] for args,op in ops if op==b'Do'];assert len(dos)==1
  f=page['/Resources']['/XObject'][dos[0]].get_object();assert f['/Subtype']=='/Form';assert h(f.get_data())==h(original_page.get_contents().get_data())==e['decoded_original_content_sha256']
  matrices=[[float(v) for v in args] for args,op in ops if op==b'cm'];assert matrices==[[1,0,0,1,.001,.001]]
  assert list(page.mediabox)==list(original_page.mediabox)==list(f['/BBox']);assert page.get('/Rotate',0)==0 and page.get('/UserUnit',1)==1
  forms.append(dict(topic=topic,source=str(R/info['original_path']),original_page=e['original_page'],physical=e['final_page'],decoded_sha=h(f.get_data()),matrix=matrices,box=list(page.mediabox)))
assert len(forms)==88;put('fresh-88-original-forms.json',forms)
# Scope/geometry reuse by exact stable body text, then explicit affected page list.
texts=(O.parent/'attempt03/main-layout.txt').read_text().split('\f');oldtexts=(U/'final-main-build-05/main.txt').read_text().split('\f')
# Generate same fresh layout extraction for old frozen artifact for meaningful comparison.
run('old-main-layout',['pdftotext','-layout',str(U/'final-main-build-05/pass-03/main.pdf'),str(O/'old-main-layout.txt')]);oldtexts=(O/'old-main-layout.txt').read_text().split('\f')
def norm(t):
 lines=t.splitlines();return '\n'.join(l.rstrip() for l in lines if not re.fullmatch(r'\s*(?:[0-9]+|[ivxlcdm]+)\s*',l)).strip()
reuse=[];changed=[]
for i in range(18,2247):
 # Prior book start physical18 too; both front offsets17, insertion is32 and final total delta34 due other status flow.
 # Named chapter destinations derive each chapter-relative old/new pair instead of assumed shift.
 pass
for n,op in OD.items():
 if n.startswith(('chapter.','appendix.')):
  if n.startswith('chapter.') and int(n.split('.')[1])>=80:nn='chapter.'+str(int(n.split('.')[1])+1)
  else:nn=n
  if nn not in D:continue
  reuse.append(dict(old_destination=n,new_destination=nn,old_page=op,new_page=D[nn],shift=D[nn]-op))
put('chapter-shift-reuse.json',reuse)
for op in range(1,len(old.pages)+1):
 # Before insertion positions identical; after insertion native chapter adds32;2 additional pages arise downstream actual final status.
 candidates=[np for np in [op,op+32,op+34] if np<=len(pdf.pages) and norm(oldtexts[op-1])==norm(texts[np-1])]
 if not candidates:changed.append(op)
put('old-to-current-text-reuse.json',dict(unchanged_old_pages=len(old.pages)-len(changed),changed_old_pages=changed,qualification='Footer-only normalization; chapter/section/page reference changes are separately affected. Not a new whole scientific review.'))
# Every new body page, all TOC, changed status/current and adjacent chapter pages.
selected=set(range(2,18))|set(range(start,end+1))|{1490,1500,1533,1534}|set(range(91,99))|set(range(563,569))|set(range(592,602))
# Inspect any changed prior page by its derived relevant shift, including final conclusion bridge.

put('selected-physical-pages.json',sorted(selected))
(O/'page-text').mkdir();(O/'pages').mkdir()
for page in sorted(selected):
 (O/'page-text'/f'{page:04d}.txt').write_text(texts[page-1])
 r=run('render-'+str(page),['pdftoppm','-f',str(page),'-l',str(page),'-r','145','-singlefile','-png',str(R/'report/main.pdf'),str(O/'pages'/f'{page:04d}')]);assert r.returncode==0
put('actual-ranges.json',dict(physical=[start,end],printed=[1484,1515],new_body_count=32,previous_chapter=[D['chapter.79'],start-1],following_chapter_start=D['chapter.81'],new_label_count=len(labels),selected=sorted(selected)))
print('Derived',start,end,'rendered',len(selected),'changed old pages',changed)
