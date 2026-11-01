from pathlib import Path
import subprocess,json,hashlib,datetime
A=Path(__file__).resolve().parent;S=A.parent/'attempt-003-advice-source'
def ident(p):return {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
def write(n,v):
 with (A/n).open('x') as f:f.write(json.dumps(v,indent=2)+'\n')
for n in ['advice.tex','advice-preview.tex','actual-current-preamble.tex','preamble/ot05-calibration.tex']:
 p=A/n;p.parent.mkdir(parents=True,exist_ok=True);p.open('xb').write((S/n).read_bytes())
write('inputs.json',{n:ident(A/n) for n in ['advice.tex','advice-preview.tex','actual-current-preamble.tex','preamble/ot05-calibration.tex']})
cmds=[['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','advice-preview.tex'],['pdfinfo','-box','advice-preview.pdf'],['pdftotext','-layout','advice-preview.pdf','advice-preview.txt'],['pdftotext','-bbox','advice-preview.pdf','advice-preview-bbox.html'],['pdftoppm','-scale-to','1600','-png','advice-preview.pdf','page']]
for k,c in enumerate(cmds,1):
 t=datetime.datetime.now(datetime.timezone.utc).isoformat();write(f'command-{k:02d}.json',{'argv':c,'cwd':str(A),'start_UTC':t})
 r=subprocess.run(c,cwd=A,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 (A/f'command-{k:02d}.stdout').open('xb').write(r.stdout);(A/f'command-{k:02d}.stderr').open('xb').write(r.stderr)
 write(f'result-{k:02d}.json',{'returncode':r.returncode,'end_UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
 assert r.returncode==0,c
print((A/'command-02.stdout').read_text());print((A/'advice-preview.txt').read_text())
