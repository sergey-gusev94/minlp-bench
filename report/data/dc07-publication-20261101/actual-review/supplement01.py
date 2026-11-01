from pathlib import Path
import json,re,subprocess,hashlib,xml.etree.ElementTree as ET
from pypdf import PdfReader
O=Path(__file__).parent;U=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');A=R/'report/data/dc07-scflp-affine-residual-obstruction';D=O/'supplement01';D.mkdir();(D/'streams').mkdir();(D/'pages').mkdir()
def h(b):return hashlib.sha256(b).hexdigest()
def put(n,v):
 with (D/n).open('x') as f:f.write(json.dumps(v,indent=2,default=str,ensure_ascii=False)+'\n')
def run(n,args):
 p=subprocess.run(args,capture_output=True)
 for ext,b in [('stdout',p.stdout),('stderr',p.stderr)]: (D/'streams'/f'{n}.{ext}').write_bytes(b)
 put('streams/'+n+'.receipt.json',dict(args=args,returncode=p.returncode));assert p.returncode==0
 return p
new=(O/'attempt03/main-layout.txt').read_text().split('\f');old=(O/'pdf03/old-main-layout.txt').read_text().split('\f');ranges=json.loads((O/'pdf03/chapter-shift-reuse.json').read_text());ranges=sorted(ranges,key=lambda e:e['old_page']);changed=json.loads((O/'old-to-current-text-reuse02.json').read_text())['changed_old_pages'];selected=set(json.loads((O/'pdf03/selected-physical-pages.json').read_text()));extra=set();mapping=[]
for p in changed:
 if p<=17:continue
 chapter=max((x for x in ranges if x['old_page']<=p),key=lambda e:e['old_page']);np=p+chapter['shift'];mapping.append(dict(old=p,actual=np,chapter=chapter))
 if p==563:extra.add(564)
 if 593<=p<=597:extra.update(range(594,600))
 else:extra.add(np)
extra-=selected
put('additional-affected-pages.json',sorted(extra));put('changed-reference-pages-map.json',mapping)
for p in sorted(extra):run('render-'+str(p),['pdftoppm','-f',str(p),'-l',str(p),'-r','145','-singlefile','-png',str(R/'report/main.pdf'),str(D/'pages'/f'{p:04d}')])
# Fresh actual bbox for full new body and continuation context; retain all control characters before sanitizing own reader input.
run('newbody-bbox',['pdftotext','-f','1501','-l','1541','-bbox-layout',str(R/'report/main.pdf'),str(D/'newbody-bbox.html')])
b=(D/'newbody-bbox.html').read_text();safe=''.join(c for c in b if ord(c)>=32 or c in '\n\r\t');(D/'newbody-bbox-sanitized.html').write_text(safe);root=ET.fromstring(safe);pages=root.findall('.//{*}page');bounds=[]
for ix,page in enumerate(pages,1501):
 words=page.findall('.//{*}word');bounds.append(dict(page=ix,width=page.attrib['width'],height=page.attrib['height'],minx=min(float(w.attrib['xMin']) for w in words),maxx=max(float(w.attrib['xMax']) for w in words),miny=min(float(w.attrib['yMin']) for w in words),maxy=max(float(w.attrib['yMax']) for w in words)))
put('newbody-and-boundary-word-bounds.json',bounds)
# Reuse exact BT11 19-page actual geometry with footer-only normalization and shifted actual destinations.
def norm(t):return re.sub(r'\s+','',re.sub(r'^\s*\d+\s*$','',t,flags=re.M))
checks=[]
for p in range(1368,1387):
 assert norm(old[p-1])==norm(new[p+1]);checks.append(dict(prior=p,current=p+2,text_equal_except_page_footer=True))
put('bt11-complete19page-reuse.json',checks)
# Current table/body science is unchanged by the graph amendment; destination shifts are metadata checked in full.
oldbindings=json.loads((U/'final-main-build-05/source-bindings.json').read_text());newbindings=json.loads((U/'final-main-build-06/source-bindings.json').read_text());delta=[k for k in oldbindings if k in newbindings and oldbindings[k]!=newbindings[k]]
put('05-to06-active-source-delta.json',dict(changed=delta,added=sorted(set(newbindings)-set(oldbindings)),removed=sorted(set(oldbindings)-set(newbindings))))
# All full build outputs retained, with current source hashes checked earlier; no build rerun.
passes=[]
for i in [1,2,3]:
 d=U/'final-main-build-06'/f'pass-{i:02d}';pdf=PdfReader(d/'main.pdf');log=(d/'main.log').read_text();warnings=[l for l in log.splitlines() if 'Warning' in l or 'Overfull' in l or 'Underfull' in l]
 passes.append(dict(pass_number=i,pages=len(pdf.pages),pdf_sha=h((d/'main.pdf').read_bytes()),warnings=warnings,inputs=json.loads((d/'retained-input-state.json').read_text())))
put('full-three-pass-readback.json',passes)
# Fonts used on every new native page; page geometry and macro group boundary remain actual.
pdf=PdfReader(R/'report/main.pdf');fonts=[]
for p in range(1501,1533):
 page=pdf.pages[p-1];assert list(page.mediabox)==[0,0,595.276,841.89] and page.get('/Rotate',0)==0
 for name,font in page['/Resources']['/Font'].items():
  f=font.get_object();fonts.append(dict(page=p,name=str(name),base=str(f.get('/BaseFont')),subtype=str(f.get('/Subtype')),encoding=str(f.get('/Encoding'))))
put('all-new-page-fonts.json',fonts)
print('Extra affected pages rendered',len(extra),sorted(extra),'source delta',delta)
