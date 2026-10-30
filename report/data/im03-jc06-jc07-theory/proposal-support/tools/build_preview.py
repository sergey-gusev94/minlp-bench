#!/usr/bin/env python3
"""Compile only this proposal's standalone components; never apply to report."""
import hashlib,json,pathlib,re,subprocess
OUT=pathlib.Path(__file__).resolve().parents[1]
assert OUT==pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im03-jc06-jc07-proposal'), 'Run only from the original owned proposal directory; no shared-path writes are permitted.'
RUN=OUT/'preview/build-r3'
assert not RUN.exists(),'Keep prior failures/builds. Use a new owned run directory if rebuilding.'
RUN.mkdir(parents=True)
(RUN/'chapters').mkdir()
source=r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{2em}
\title{IM03, JC06 and later JC07: isolated report proposal}
\author{Proposal author check; actual ROOT integration pending}
\date{2026-10-30}
\begin{document}
\pagenumbering{alph}
\maketitle
\pagenumbering{roman}
\setcounter{tocdepth}{1}
\tableofcontents
\clearpage
\pagenumbering{arabic}
\include{chapters/concave-resource-projections}
\include{chapters/low-resource-rank-products}
\chapter{Budget-star support: later acquisition diagnostic}
\input{chapters/late-jc07-diagonal-acquisition}
\end{document}
'''
stand=OUT/'preview/standalone.tex';stand.write_text(source)
(RUN/'standalone-source.tex').write_text(source)
commands=[]
for i in range(1,4):
 cmd=['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-output-directory',str(RUN),str(stand)]
 p=subprocess.run(cmd,cwd=OUT/'proposed/report',stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 (RUN/f'pass-{i}.log').write_bytes(p.stdout);commands.append(dict(command=cmd,cwd=str(OUT/'proposed/report'),exit=p.returncode))
 if p.returncode:
  (RUN/'commands.json').write_text(json.dumps(commands,indent=2)+'\n');raise SystemExit(p.returncode)
log=(RUN/'standalone.log').read_text();pdf=RUN/'standalone.pdf'
for cmd,target in [(['pdfinfo',str(pdf)],'pdfinfo.txt'),(['pdftotext','-layout',str(pdf),'-'],'readback.txt')]:
 p=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(RUN/target).write_bytes(p.stdout);commands.append(dict(command=cmd,exit=p.returncode));assert p.returncode==0
info=(RUN/'pdfinfo.txt').read_text();pages=int(re.search(r'^Pages:\s+(\d+)',info,re.M).group(1))
p=subprocess.run(['pdftoppm','-scale-to','1200','-png',str(pdf),str(RUN/'page')],stdout=subprocess.PIPE,stderr=subprocess.STDOUT);(RUN/'render.log').write_bytes(p.stdout);commands.append(dict(command=['pdftoppm','-scale-to','1200','-png',str(pdf),str(RUN/'page')],exit=p.returncode));assert p.returncode==0
warnings=[x for x in log.splitlines() if re.search(r'undefined|Overfull|multiply defined|destination with the same identifier',x,re.I)]
receipt=dict(status='PASS' if not warnings else 'FINDINGS',role='Proposal-author standalone build only; no independent review or actual report integration',pages=pages,pdf_sha256=hashlib.sha256(pdf.read_bytes()).hexdigest(),undefined_overfull_or_duplicate_warnings=warnings,passes=3,text_readback_extracted=True,visual_readback='pending author inspection',commands=commands)
(RUN/'build-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');(RUN/'commands.json').write_text(json.dumps(commands,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
assert not warnings
