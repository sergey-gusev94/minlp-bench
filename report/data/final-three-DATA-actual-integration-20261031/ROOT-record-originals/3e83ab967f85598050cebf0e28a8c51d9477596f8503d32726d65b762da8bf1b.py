from pathlib import Path
import subprocess,json,sys,os
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-final-three-jc10-dc05-dc09-proposal-20261031');P=O/'render'/sys.argv[1]
def run(argv,name):
 result=subprocess.run(argv,cwd=P,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env={**os.environ,'TEXMFVAR':str(O/'render/texmf-var'),'TEXMFCONFIG':str(O/'render/texmf-config')})
 (P/(name+'.stdout')).write_bytes(result.stdout);(P/(name+'.stderr')).write_bytes(result.stderr)
 (P/(name+'.command.json')).write_text(json.dumps({'argv':argv,'cwd':str(P),'returncode':result.returncode},indent=2)+'\n')
 assert result.returncode==0,(name,result.returncode)
for i in [1,2]:run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','component.tex'],'latex-pass'+str(i))
run(['pdfinfo','component.pdf'],'pdfinfo')
run(['pdftotext','-layout','component.pdf','component-layout.txt'],'pdftotext-layout')
run(['pdftotext','component.pdf','component-text.txt'],'pdftotext')
run(['pdftoppm','-scale-to','1250','-png','component.pdf','page'],'pages')
print(P)
