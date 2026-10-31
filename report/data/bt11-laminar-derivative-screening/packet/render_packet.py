"""Deterministic local document rendering only."""
from pathlib import Path
import subprocess,json,hashlib
P=Path(__file__).resolve().parent
header=P/'render/header.tex'
header.write_text(r'''\DeclareUnicodeCharacter{2212}{\ensuremath{-}}
\sloppy
\emergencystretch=5em
\usepackage{fvextra}
\RecustomVerbatimEnvironment{verbatim}{Verbatim}{breaklines=true,fontsize=\small}
''')
cmd=['pandoc','development.md','discopt-source-cost.md','scip-source-cost.md','--standalone','-f','markdown-raw_html-smart','-V','geometry:margin=0.75in','-V','fontsize=10pt','-V','colorlinks=true','-V','title:BT11: Bounded laminar derivative screening','-V','date:2026-10-31','--include-in-header=render/header.tex','-o','report-ready.tex']
r=subprocess.run(cmd,cwd=P,capture_output=True,text=True);(P/'logs/pandoc.txt').write_text(r.stdout+r.stderr);r.check_returncode()
for i in [1,2]:
 r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory=render','report-ready.tex'],cwd=P,capture_output=True,text=True)
 (P/f'logs/latex-{i}.txt').write_text(r.stdout+r.stderr);r.check_returncode()
subprocess.run(['pdftotext','-layout','render/report-ready.pdf','render/report-ready.txt'],cwd=P,check=True)
subprocess.run(['pdftoppm','-scale-to','1400','-png','render/report-ready.pdf','render/page'],cwd=P,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('PDF rendered; text and every page image retained')
