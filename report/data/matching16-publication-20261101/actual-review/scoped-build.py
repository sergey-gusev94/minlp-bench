from readlib import *
from pypdf import PdfReader
import re
for passno in [1,2]:
 out=D/f'scoped-pass-{passno:02}';out.mkdir();(out/'topics').mkdir();seed=[]
 if passno==2:
  prev=D/'scoped-pass-01'
  for p in prev.rglob('*'):
   if p.is_file() and p.suffix in ['.aux','.out','.toc']:
    rel=p.relative_to(prev);dst=out/rel;dst.parent.mkdir(parents=True,exist_ok=True);b=read(p)
    with dst.open('xb') as f:f.write(b)
    seed.append({'path':str(dst),'source':str(p),'sha256':sha(b),'bytes':len(b)})
 save(f'scoped-pass-{passno:02}/initial-state.json',{'scoped_source_sha256':sha(read(D/'scoped.tex')),'seeded_aux':seed,'current_actual_source_state':js(D/'source-graph.json')['paths'],'preamble_sha256':'6078049362aee2e28621ddeb57a258598228a2dbfc44418537e14781ffce8bb0'})
 q=run(f'scoped-latex-{passno:02}',['pdflatex','-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-recorder',f'-output-directory={out}',D/'scoped.tex'],R/'report');assert q.returncode==0,q.stderr
 fls=read(out/'scoped.fls').decode();outputs=[x[7:] for x in fls.splitlines() if x.startswith('OUTPUT ')]
 for val in outputs:
  p=Path(val);p=p if p.is_absolute() else R/'report'/p;assert p.resolve().is_relative_to(D),(passno,val)
 read(out/'scoped.pdf');log=read(out/'scoped.log').decode();save(f'scoped-pass-{passno:02}/build-checks.json',{'output_paths':outputs,'warnings':[l for l in log.splitlines() if 'Warning' in l or 'Overfull' in l or 'Underfull' in l],'input_paths':[l[6:] for l in fls.splitlines() if l.startswith('INPUT ')]})
pdf=D/'scoped-pass-02/scoped.pdf'
for name,args in [('scoped-text',['pdftotext','-layout',pdf,D/'scoped.txt']),('scoped-qpdf',['qpdf','--check',pdf])]:
 q=run(name,args,R/'report');assert q.returncode==0
r=PdfReader(pdf);pages=[]
for i,p in enumerate(r.pages):
 text=p.extract_text();pages.append({'physical_page':i+1,'text_prefix':text[:160],'advice':'Later status, 1 November 2026.' in text,'bridge':'Current status of the retained campaign conclusion' in text,'table':'Measured isolated recommendations' in text,'end_matching_topic':'Joint evidence and decision' in text,'original_first':'PRIVATE PRELIMINARY' in text})
save('scoped-page-index.json',{'pages':len(r.pages),'outline':str(r.outline),'named_destinations':{k:r.get_destination_page_number(v)+1 for k,v in r.named_destinations.items()},'page_index':pages})
print(json.dumps({'pages':len(r.pages),'interesting_pages':[p for p in pages if p['bridge'] or p['table'] or p['advice'] or p['end_matching_topic'] or p['original_first']]}))
