import pathlib,json,subprocess,re,hashlib
from pypdf import PdfReader
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=P/'final-main-build-07/pass-03';pdf=R/'report/main.pdf';r=PdfReader(pdf);d=r.named_destinations
assert len(r.pages)==2310
chapter=d['chapter.69'];first=r.get_destination_page_number(chapter)+1;stop=r.get_destination_page_number(d['chapter.70'])+1
assert first==1390 and stop==1419
print('PHYSICAL',first,stop-1,'BODYCOUNT',stop-first,'DESTS',len(d))
print('FIRSTDEST',chapter,'NEXTDEST',d['chapter.70'])
for n in ['chapter.68','chapter.69','chapter.70','chapter.80','chapter.81','chapter.82']:
 print(n,r.get_destination_page_number(d[n])+1)
aux=(B/'chapters/bt11-probing-cutoff-source-audit-current-20261101.aux').read_text();assert '{1372}{chapter.69}' in aux
labels=re.findall(r'\\newlabel\{([^}]+)\}',aux);assert len(labels)==11
nav={n:{'page':r.get_destination_page_number(x)+1,'type':str(x.typ)} for n,x in d.items() if n.startswith(('chapter.','appendix.','section.69.'))}
(O/'pdf-page-range.json').write_text(json.dumps({'pdf':str(pdf),'sha256':hashlib.sha256(pdf.read_bytes()).hexdigest(),'pages':len(r.pages),'audit_physical':[first,stop-1],'audit_printed':[1372,1400],'labels':labels,'navigation':nav},indent=2)+'\n')
# Independent actual tool extractions. Full original main remains read-only.
commands=[['qpdf','--check',str(pdf)],['pdftotext','-layout','-f',str(first),'-l',str(stop-1),str(pdf),str(O/'actual-audit-layout.txt')],['pdftotext','-raw','-f',str(first),'-l',str(stop-1),str(pdf),str(O/'actual-audit-raw.txt')],['pdftotext','-bbox-layout','-f',str(first),'-l',str(stop-1),str(pdf),str(O/'actual-audit-bbox.html')],['pdfinfo',str(pdf)]]
for i,c in enumerate(commands):
 x=subprocess.run(c,capture_output=True);(O/'streams'/f'pdf06-{i}.stdout').write_bytes(x.stdout);(O/'streams'/f'pdf06-{i}.stderr').write_bytes(x.stderr);(O/'streams'/f'pdf06-{i}.receipt.json').write_text(json.dumps({'argv':c,'returncode':x.returncode})+'\n');assert x.returncode==0
print('TEXTLINES',len((O/'actual-audit-layout.txt').read_text().splitlines()))
print('TOC pages',[i+1 for i,p in enumerate(r.pages[:20]) if 'CONTENTS' in p.extract_text().upper() or 'Contents' in p.extract_text()])
(O/'rasters').mkdir()
pages=list(range(2,19))+list(range(first,stop))+[19,20,21,22,566,567,570,595,596,600,1389,1419,1427,1520,1531,1562,1563,2310]
(O/'visual-plan.json').write_text(json.dumps({'resolution_dpi':125,'pages':sorted(set(pages)),'audit_all_body_pages':list(range(first,stop))},indent=2)+'\n')
for p in sorted(set(pages)):
 c=['pdftoppm','-f',str(p),'-l',str(p),'-scale-to', '1600','-singlefile','-png',str(pdf),str(O/'rasters'/f'page-{p:04d}')];x=subprocess.run(c,capture_output=True);(O/'streams'/f'render-{p}.stdout').write_bytes(x.stdout);(O/'streams'/f'render-{p}.stderr').write_bytes(x.stderr);(O/'streams'/f'render-{p}.receipt.json').write_text(json.dumps({'argv':c,'returncode':x.returncode})+'\n');assert x.returncode==0
print('RENDERED',len(set(pages)))
