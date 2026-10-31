"""Ordinary private document tools only; complete required-future JC01 owner."""
from pathlib import Path
import hashlib, json, os, re, shutil, subprocess
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C=O.parent/'report-jc01-code-proposal-41125218340';V=O/'validation';V.mkdir(exist_ok=True)
def info(p):
 b=p.read_bytes();return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
owner='report/chapters/jc01-cardinality-anchors.tex';post=O/'proposed'/owner;post.parent.mkdir(parents=True,exist_ok=True);post.write_bytes((O/'support/required-future-owner-preimage.tex').read_bytes()+(O/'owner-append.tex').read_bytes())
fixture=V/'document';fixture.mkdir(exist_ok=True)
files={'chapters/jc01-cardinality-anchors.tex':post}
queue=[post]
while queue:
 p=queue.pop()
 for stem in re.findall(r'\\(?:input|include)\{([^}]+)\}',p.read_text()):
  rel=stem+'.tex'
  if rel in files:continue
  choices=[O/'proposed/report'/rel,C/'proposed/report'/rel,R/'report'/rel]
  src=next(q for q in choices if q.is_file());files[rel]=src;queue.append(src)
files['data/discopt-jc01-qualified-41125218340/local-commands.txt']=C/'proposed/report/data/discopt-jc01-qualified-41125218340/local-commands.txt'
for rel,src in files.items():
 dst=fixture/rel;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(src.read_bytes())
main=(R/'report/main.tex').read_text().split('\\begin{document}')[0]
# Preserve the actual report preamble; add only support removed with standalone preambles.
main+=r'''
\usepackage{calc}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\begin{document}
\input{chapters/jc01-cardinality-anchors}
\end{document}
'''
(fixture/'chapter.tex').write_text(main)
p=fixture/'preamble/ot05-calibration.tex';p.parent.mkdir(exist_ok=True);p.write_bytes((R/'report/preamble/ot05-calibration.tex').read_bytes())
env={**os.environ,'TEXINPUTS':str(fixture)+':','TEXMFOUTPUT':str(fixture)}
for i in (1,2):
 r=subprocess.run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-recorder','chapter.tex'],cwd=fixture,env=env,capture_output=True)
 (V/f'build-{i}.stdout').write_bytes(r.stdout);(V/f'build-{i}.stderr').write_bytes(r.stderr);assert r.returncode==0,r.stdout.decode()[-3000:]
subprocess.run(['pdftotext','-layout',str(fixture/'chapter.pdf'),str(V/'readback.txt')],check=True)
subprocess.run(['pdftoppm','-scale-to','1500','-png',str(fixture/'chapter.pdf'),str(V/'page')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
log=(fixture/'chapter.log').read_text();text=(V/'readback.txt').read_text();pages=len(text.split('\f'))-1
inputs=[]
for line in (fixture/'chapter.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 q=Path(line[6:]);q=q if q.is_absolute() else fixture/q;q=q.resolve()
 if q.is_relative_to(O) and q.is_file() and q.suffix not in ('.aux','.out'):inputs.append({'path':q.relative_to(O).as_posix(),**info(q)})
assert all('/home/sgusev/worktrees/' not in s for s in (fixture/'chapter.fls').read_text().splitlines() if s.startswith('INPUT '))
write(V/'document-receipt.json',{'pages':pages,'PDF':info(fixture/'chapter.pdf'),'text':info(V/'readback.txt'),'overfull':len(re.findall('Overfull',log)),'missing_or_undefined':len(re.findall(r'undefined|Missing character|not found|multiply defined',log,re.I)),'project_inputs':list({x['path']:x for x in inputs}.values()),'exact_full_future_owner_used':info(fixture/'chapters/jc01-cardinality-anchors.tex')==info(post),'actual_report_gate':False,'shared_report_inputs_used_directly':False,'body_bytes_changed':False})
print(json.dumps({'pages':pages,'overfull':len(re.findall('Overfull',log)),'missing_or_undefined':len(re.findall(r'undefined|Missing character|not found|multiply defined',log,re.I))}))
