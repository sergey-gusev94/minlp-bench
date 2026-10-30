"""Build and read back the local report fragment, without solver execution."""
from pathlib import Path
import json,subprocess
O=Path(__file__).resolve().parent
T=O/'build';T.mkdir(exist_ok=True)
(T/'standalone.tex').write_text(r'''\documentclass[11pt]{report}
\usepackage[margin=25mm]{geometry}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{xurl}
\usepackage{hyperref}
\begin{document}
\input{../report-ready.tex}
\end{document}
''')
commands=[]
for repeat in [1,2]:
    argv=['pdflatex','-interaction=nonstopmode','-halt-on-error','standalone.tex']
    p=subprocess.run(argv,cwd=T,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    (T/f'build-{repeat}.stdout').write_text(p.stdout)
    commands.append({'argv':argv,'cwd':str(T),'returncode':p.returncode})
    if p.returncode:raise RuntimeError('LaTeX build failed; log retained')
argv=['pdftotext','-layout','standalone.pdf','readback.txt']
p=subprocess.run(argv,cwd=T,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
commands.append({'argv':argv,'cwd':str(T),'returncode':p.returncode})
assert p.returncode==0,p.stderr
text=(T/'readback.txt').read_text()
for phrase in ['Correction to Discopt native OFF','16 predeclared','649713916.3887653',
    '2.992963176977355','168 internal errors','600-second','BT12','90d0dd45']:
    assert phrase in text,phrase
log=(T/'standalone.log').read_text()
bad=[line for line in log.splitlines() if any(x in line for x in ['Overfull','LaTeX Warning','undefined','multiply defined'])]
assert not bad,bad
out={'status':'PASS','commands':commands,'pages':text.count('\f'),
    'final_warning_lines':bad,'text_readback_checks':'PASS','actual_shared_report_checked':False}
(T/'verification.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
