from pathlib import Path
import subprocess,json,hashlib,datetime
A=Path(__file__).resolve().parent;O=A.parent
pre=(O/'attempt-002-input-audit/actual-current-preamble.tex').read_bytes()
(A/'preamble').mkdir();(A/'preamble/ot05-calibration.tex').open('xb').write((O/'attempt-005-advice-source/preamble/ot05-calibration.tex').read_bytes())
source=pre+b'\\begin{document}\n\\pagestyle{empty}\n\\includepdf[pages=-,pagecommand={},noautoscale=true]{../attempt-006-advice-build/advice-preview.pdf}\n\\includepdf[pages=-,pagecommand={},noautoscale=true]{../attempt-003-advice-source/original/chapter.pdf}\n\\end{document}\n'
(A/'component-preview.tex').open('xb').write(source)
commands=[['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','component-preview.tex'],['pdfinfo','-box','component-preview.pdf'],['pdftotext','-f','1','-l','2','-layout','component-preview.pdf','new-pages-only.txt']]
for k,c in enumerate(commands,1):
 (A/f'command-{k:02d}.json').open('x').write(json.dumps({'argv':c,'start_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat(),'cwd':str(A)},indent=2)+'\n')
 r=subprocess.run(c,cwd=A,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 (A/f'command-{k:02d}.stdout').open('xb').write(r.stdout);(A/f'command-{k:02d}.stderr').open('xb').write(r.stderr)
 (A/f'result-{k:02d}.json').open('x').write(json.dumps({'returncode':r.returncode,'end_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})+'\n');assert r.returncode==0
print((A/'command-02.stdout').read_text())
