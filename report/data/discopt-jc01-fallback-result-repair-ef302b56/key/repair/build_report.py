from pathlib import Path
import re,subprocess
O=Path(__file__).parent
text=(O/'report.md').read_text()
def escape(s):
 return ''.join({'\\':r'\textbackslash{}','_':r'\_','%':r'\%','&':r'\&','#':r'\#','$':r'\$','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in s)
paragraphs=[]
for paragraph in text.strip().split('\n\n'):
 parts=re.split(r'([A-Za-z0-9_./:=<>-]{32,})',paragraph)
 paragraphs.append(''.join(r'\texttt{\seqsplit{'+escape(p)+'}}' if i%2 else escape(p) for i,p in enumerate(parts)))
(O/'report-ready.tex').write_text('\\section{JC01 fallback result repair}\n\n' + r'\[ h_r\le c_r/D_{rk}+\lambda D_{rk},\quad \lambda\ge0,\quad \sum_rD_{rk_r}\le B \implies \sum_rc_r/D_{rk_r}\ge\sum_rh_r-\lambda B. \]' + '\n\n'+'\n\n'.join(paragraphs)+'\n')
(O/'standalone.tex').write_text(r'\documentclass{article}\usepackage[margin=22mm]{geometry}\usepackage{amsmath}\usepackage{seqsplit}\usepackage[T1]{fontenc}\usepackage{lmodern}\begin{document}\input{report-ready.tex}\end{document}'+'\n')
with (O/'latex-build.log').open('w') as out:r=subprocess.run(['pdflatex','-interaction=nonstopmode','-halt-on-error','standalone.tex'],cwd=O,stdout=out,stderr=subprocess.STDOUT)
assert r.returncode==0
subprocess.run(['pdftotext','standalone.pdf','report-readback.txt'],cwd=O,check=True)
print('compiled')
