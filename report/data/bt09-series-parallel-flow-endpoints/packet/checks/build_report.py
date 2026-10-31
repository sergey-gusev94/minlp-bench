"""Render the new packet's authored text into one standalone LaTeX document."""
from pathlib import Path
import re,json,hashlib
p=Path(__file__).resolve().parents[1]
def escape(s):
 return ''.join({'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','%':r'\%','_':r'\_','^':r'\textasciicircum{}','~':r'\textasciitilde{}','²':r'\textsuperscript{2}','³':r'\textsuperscript{3}','≥':r'$\ge$','≤':r'$\le$'}.get(c,c) for c in s)
def inline(s):
 parts=re.split(r'(`[^`]*`|\*\*[^*]*\*\*)',s)
 out=[]
 for x in parts:
  if x.startswith('`'):out.append(r'\nolinkurl{'+x[1:-1]+'}')
  elif x.startswith('**'):out.append(r'\textbf{'+escape(x[2:-2])+'}')
  else:out.append(escape(x))
 return ''.join(out)
def convert(text):
 lines=text.splitlines();out=[];i=0
 while i<len(lines):
  s=lines[i]
  if s.startswith('    '):
   block=[]
   while i<len(lines) and (lines[i].startswith('    ') or not lines[i].strip()):
    block.append(lines[i][4:] if lines[i].startswith('    ') else '');i+=1
   # listings avoids TeX interpretation of exact formulas/pseudocode.
   out.append('\\begin{lstlisting}\n'+'\n'.join(block).rstrip()+'\n\\end{lstlisting}\n');continue
  if s.startswith('|'):
   rows=[]
   while i<len(lines) and lines[i].startswith('|'):
    cells=[x.strip() for x in lines[i].strip('|').split('|')]
    if not all(re.fullmatch('[-: ]+',c) for c in cells):rows.append(cells)
    i+=1
   head=rows[0]
   out.append(r'\begin{description}[style=nextline,leftmargin=1.3em]')
   for row in rows[1:]:
    out.append(r'\item['+inline(row[0])+'] '+inline('; '.join(h+': '+v for h,v in zip(head[1:],row[1:]))))
   out.append(r'\end{description}');continue
  if s.startswith('# '):out.append(r'\section*{'+inline(s[2:])+'}')
  elif s.startswith('## '):out.append(r'\subsection*{'+inline(s[3:])+'}')
  else:out.append(inline(s))
  i+=1
 return '\n'.join(out)
files=['development.md','discopt-disposition.md','scip-disposition.md','improvement-dispositions.md']
header=r'''\documentclass[10pt]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{lmodern,geometry,enumitem,listings,hyperref,xurl}
\geometry{margin=0.85in}
\hypersetup{hidelinks}
\lstset{basicstyle=\ttfamily\small,breaklines=true,columns=fullflexible,keepspaces=true}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\emergencystretch=3em
\title{BT09: exact ordinary-flow endpoint queries}
\author{Private theory and source-cost packet}
\date{2026-10-30}
\begin{document}
\maketitle
'''
body='\n\\clearpage\n'.join(convert((p/f).read_text()) for f in files)
(p/'report-ready.tex').write_text(header+body+'\n\\end{document}\n')
(p/'render/report-text-inputs.json').write_text(json.dumps([{'file':f,'sha256':hashlib.sha256((p/f).read_bytes()).hexdigest()} for f in files],indent=2)+'\n')
print('Wrote standalone report-ready.tex from',len(files),'complete authored files')
