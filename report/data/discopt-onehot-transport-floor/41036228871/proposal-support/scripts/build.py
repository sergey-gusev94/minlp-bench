#!/usr/bin/env python3
import hashlib,json,pathlib,subprocess,sys
root=pathlib.Path(__file__).resolve().parents[1]
n=1
while (root/'build'/f'attempt-{n}').exists():n+=1
out=root/'build'/f'attempt-{n}';out.mkdir(parents=True)
commands=[]
for p in range(1,3):
 cmd=['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory',str(out),str(root/'report-component.tex')]
 r=subprocess.run(cmd,cwd=root/'proposed/report',capture_output=True)
 (out/f'pass-{p}.stdout').write_bytes(r.stdout+r.stderr);commands.append({'argv':cmd,'cwd':str(root/'proposed/report'),'returncode':r.returncode})
 if r.returncode:
  (out/'commands.json').write_text(json.dumps(commands,indent=2)+'\n');print(json.dumps({'status':'FAILED_PRESERVED','attempt':n,'pass':p,'log':str(out/f'pass-{p}.stdout')}));sys.exit(r.returncode)
(root/'component.pdf').write_bytes((out/'report-component.pdf').read_bytes())
subprocess.run(['pdftotext','-layout',str(root/'component.pdf'),str(root/'component.txt')],check=True)
info=subprocess.check_output(['pdfinfo',str(root/'component.pdf')],text=True);(out/'pdfinfo.txt').write_text(info)
# Recorded inputs: exact report input closure, plus every TeX runtime resource actually read.
inputs={}
for line in (out/'report-component.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 p=pathlib.Path(line[6:]);p=p if p.is_absolute() else root/'proposed/report'/p
 p=p.resolve()
 if p.is_file():
  b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'kind':'proposal-source' if p.is_relative_to(root) and not p.is_relative_to(root/'build') else 'build-auxiliary' if p.is_relative_to(root/'build') else 'TeX-runtime-resource'}
(root/'build-inputs.json').write_text(json.dumps({'attempt':n,'inputs':inputs,'commands':commands,'engine_version':subprocess.check_output(['pdflatex','--version'],text=True)},indent=2,sort_keys=True)+'\n')
(out/'commands.json').write_text(json.dumps(commands,indent=2)+'\n')
print(json.dumps({'status':'BUILT','attempt':n,'pdf_sha256':hashlib.sha256((root/'component.pdf').read_bytes()).hexdigest(),'pdf_bytes':(root/'component.pdf').stat().st_size,'recorded_inputs':len(inputs),'pages':next(x.split(':',1)[1].strip() for x in info.splitlines() if x.startswith('Pages:'))}))
