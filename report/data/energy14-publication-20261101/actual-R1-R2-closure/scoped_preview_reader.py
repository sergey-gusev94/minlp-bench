from readers import *
import re,shutil
main=read(R/'report/main.tex').decode()
preamble=main.split('\\begin{document}')[0]
actual_wrapper=P/'energy14-corrected-report-preview-01/wrapper.tex'
assert read(actual_wrapper).decode().split('\\begin{document}')[0]==preamble
old_scope=read(OLD/'scoped-preview/scope.tex').decode().split('\\begin{document}')[0]
assert old_scope.rstrip()==preamble.rstrip()
base=O/'bridge-preview';base.mkdir()
tex=base/'bridge.tex'
tex.write_text(preamble+'\\begin{document}\n\\input{data/energy14-corrected-publication-20261101/current-conclusion-status}\n\\end{document}\n')
previous=None
for n in [1,2]:
    d=base/('pass-%02d'%n);d.mkdir()
    transported={}
    if previous:
        for ext in ['aux','out','toc']:
            f=previous/('bridge.'+ext)
            if f.exists():
                target=d/f.name
                target.write_bytes(f.read_bytes());transported[f.name]=info(target)
    put(str(d.relative_to(O)/'initial-state.json'),transported)
    run('bridge-pdflatex-pass-%02d'%n,['pdflatex','-no-shell-escape','-recorder','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory='+str(d),str(tex)],R/'report')
    previous=d
pdf=previous/'bridge.pdf'
run('bridge-qpdf',['qpdf','--check',pdf],R/'report')
run('bridge-pdfinfo',['pdfinfo',pdf],R/'report')
run('bridge-text',['pdftotext','-layout',pdf,str(base/'bridge.txt')],R/'report')
run('bridge-raster',['pdftoppm','-r','110','-png',pdf,str(base/'page')],R/'report')
log=read(previous/'bridge.log').decode()
warning_lines=[s for s in log.splitlines() if re.search(r'Warning|Overfull|Underfull|Undefined control|Error',s)]
put('bridge-preview-result.json',dict(pdf=str(pdf),pdf_info=info(pdf),exact_actual_and_original_preamble=True,passes=2,scope='Only corrected active bridge; no original fifteen-page scientific import or inspection',warnings=warning_lines,source=info(tex)))
print(json.dumps(dict(pdf=str(pdf),warnings=warning_lines)))
