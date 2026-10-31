"""Fresh PDF typesetting contact sheets only; no scientific execution."""
from pathlib import Path
O=Path(__file__).resolve().parent;B=O/'build';N=80
s=[r'\documentclass[a3paper]{article}',r'\usepackage[margin=5mm]{geometry}',r'\usepackage{graphicx}',r'\pagestyle{empty}',r'\begin{document}',r'\setlength{\parindent}{0pt}']
for i in range(1,N+1,4):
 for j in [i,i+2]:
  s.append('\\noindent'+''.join(r'\includegraphics[page='+str(p)+r',width=.49\textwidth,height=.48\textheight,keepaspectratio]{component.pdf}' for p in range(j,min(j+2,N+1)))+r'\par')
 if i+3<N:s.append(r'\newpage')
s.append(r'\end{document}');(B/'contacts.tex').write_text('\n'.join(s)+'\n')
