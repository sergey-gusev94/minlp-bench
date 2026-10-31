"""Deterministically render both complete expositions to a self-contained TeX fragment; no TeX execution."""
from pathlib import Path
import re
P=Path(__file__).resolve().parents[1]
SYMS={'Σ':r'\ensuremath{\sum}', 'Δ':r'\ensuremath{\Delta}', 'α':r'\ensuremath{\alpha}', 'β':r'\ensuremath{\beta}', 'τ':r'\ensuremath{\tau}', '≥':r'\ensuremath{\geq}', '≤':r'\ensuremath{\leq}', '∈':r'\ensuremath{\in}', '−':'-', '×':r'\ensuremath{\times}', '²':r'\ensuremath{^{2}}', '³':r'\ensuremath{^{3}}','→':r'\ensuremath{\to}', '↔':r'\ensuremath{\leftrightarrow}', '…':r'\ldots{}','∅':r'\ensuremath{\emptyset}', '±':r'\ensuremath{\pm}', '∞':r'\ensuremath{\infty}'}
ESC={'\\':r'\textbackslash{}','{':r'\{','}':r'\}','$':r'\$','&':r'\&','#':r'\#','%':r'\%','_':r'\_','^':r'\textasciicircum{}','~':r'\textasciitilde{}'}
def esc(s):return ''.join(SYMS.get(c,ESC.get(c,c)) for c in s)
def inline(s):
 parts=re.split('(`[^`]*`)',s);out=[]
 for a in parts:
  if a.startswith('`'):out.append(r'\texttt{'+esc(a[1:-1])+'}')
  else:out.append(esc(a).replace('**',''))
 return ''.join(out)
def render(text):
 lines=text.splitlines();out=[];i=0
 while i<len(lines):
  s=lines[i]
  if s.startswith('|'):
   table=[]
   while i<len(lines) and lines[i].startswith('|'):
    row=[a.strip() for a in lines[i].strip('|').split('|')]
    if not all(re.fullmatch('[-:]+',a) for a in row):table.append(row)
    i+=1
   n=len(table[0]);width=.92/n
   out.append(r'\begin{longtable}{'+''.join('p{'+str(width)+r'\linewidth}' for _ in range(n))+'}')
   for j,row in enumerate(table):out.append(' & '.join(inline(a) for a in row)+r'\\'+(r'\hline' if j==0 else ''))
   out.append(r'\end{longtable}');continue
  if s.startswith('## '):out.append(r'\subsection{'+inline(s[3:])+'}')
  elif s.startswith('# '):out.append(r'\section{'+inline(s[2:])+'}')
  elif s.startswith('    '):out.append(r'\begin{quote}\small\ttfamily '+inline(s.strip())+r'\end{quote}')
  else:out.append(inline(s))
  i+=1
 return '\n'.join(out)
s='% Complete theory/source-cost fragment, generated from both authored expositions. No build claimed.\n'+render((P/'development.md').read_text())+'\n\\clearpage\n'+render((P/'source-cost.md').read_text())+'\n'
unknown=sorted(set(c for c in s if ord(c)>127))
if unknown:raise ValueError('unmapped TeX unicode '+repr(unknown))
(P/'report.tex').write_text(s)
