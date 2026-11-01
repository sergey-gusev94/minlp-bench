from reader import *
try:
 d=O/'bridge-and-tables-preview'
 q=run('scoped-bridge-tables-build',['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory',str(d),str(d/'scoped.tex')],R/'report');assert q.returncode==0
 q=run('scoped-bridge-tables-info',['pdfinfo',str(d/'scoped.pdf')]);assert q.returncode==0
 q=run('scoped-bridge-tables-text',['pdftotext','-layout',str(d/'scoped.pdf'),'-']);assert q.returncode==0
 q=run('scoped-bridge-tables-render',['pdftoppm','-scale-to','1400','-png',str(d/'scoped.pdf'),str(d/'page')]);assert q.returncode==0
 read(R/'report/data/twelfth-publication-20261101/current-conclusion-status.tex');read(R/'report/features/generated/decision-impact.tex');read(R/'report/features/generated/decision-impact-final.tex');read(R/'report/preamble/ot05-calibration.tex')
 put('scoped-layout-note.json',{'purpose':'Local bridge and two table layout inspection only. No whole main build or final-main certification.','partial_context':'Undefined historical source-label references are expected in this small wrapper; exact actual active-label locations are verified independently in source-results.','source':str(d/'scoped.tex')})
except Exception as e:put('scoped-layout-01-failure.json',{'error':str(e),'traceback':traceback.format_exc()});raise
finally:finish('scoped-layout-01')
