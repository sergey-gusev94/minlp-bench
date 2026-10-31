"""Ordinary local document rendering only; no archived imports."""
from pathlib import Path
import subprocess,re
P=Path(__file__).resolve().parents[1]
def run(name,args):
    z=subprocess.run(args,capture_output=True,cwd=P)
    (P/'logs'/f'{name}.stdout').write_bytes(z.stdout)
    (P/'logs'/f'{name}.stderr').write_bytes(z.stderr)
    if z.returncode:raise RuntimeError((name,z.returncode))
run('pandoc',['pandoc','development.md','--standalone','--from','markdown+tex_math_dollars','--to','latex','-V','geometry:margin=22mm','-V','fontsize=10pt','-V','colorlinks=true','--include-in-header=render/header.tex','--output=report-ready.tex'])
p=P/'report-ready.tex';s=p.read_text()
s=re.sub(r'\\texttt\{([^{}]*)\}',lambda m:m[0] if ' ' in m[1] else r'\nolinkurl{'+m[1].replace(r'\_','_')+'}',s)
p.write_text(s)
for i in (1,2):run(f'latex-pass{i}',['pdflatex','-interaction=nonstopmode','-halt-on-error','-output-directory=render','report-ready.tex'])
run('pdftotext',['pdftotext','-layout','render/report-ready.pdf','render/report-ready.txt'])
run('pdfinfo',['pdfinfo','render/report-ready.pdf'])
run('pdftoppm',['pdftoppm','-jpeg','-r','85','render/report-ready.pdf','render/page'])
