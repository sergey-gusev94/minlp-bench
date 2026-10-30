from common import *
import os,re
n=1
while (P/'build'/f'attempt-{n}').exists():n+=1
out=P/'build'/f'attempt-{n}';out.mkdir(parents=True)
env=dict(os.environ);env['TEXINPUTS']=str(P/'standalone-context/report')+'//:'+env.get('TEXINPUTS','')
commands=[]
for i in range(1,4):
 cmd=['pdflatex','-interaction=nonstopmode','-halt-on-error','-file-line-error','-recorder','-output-directory',str(out),str(P/'report-component.tex')]
 r=subprocess.run(cmd,cwd=P/'proposed/report',env=env,capture_output=True);write(out/f'pass-{i}.stdout',r.stdout+r.stderr);commands.append({'argv':cmd,'cwd':str(P/'proposed/report'),'TEXINPUTS':env['TEXINPUTS'],'returncode':r.returncode})
 jw(out/'commands.json',commands)
 if r.returncode:print(json.dumps({'status':'FAILED_PRESERVED','attempt':n,'pass':i,'tail':(r.stdout+r.stderr).decode()[-3000:]}));raise SystemExit(r.returncode)
write(P/'component.pdf',(out/'report-component.pdf').read_bytes())
for cmd in [['pdftotext','-layout',str(P/'component.pdf'),str(P/'component.txt')],['pdftotext','-bbox-layout',str(P/'component.pdf'),str(P/'component-bbox.html')]]:subprocess.run(cmd,check=True)
info=subprocess.check_output(['pdfinfo',str(P/'component.pdf')],text=True);write(out/'pdfinfo.txt',info)
inputs={}
for line in (out/'report-component.fls').read_text().splitlines():
 if not line.startswith('INPUT '):continue
 f=Path(line[6:]);f=f if f.is_absolute() else P/'proposed/report'/f;f=f.resolve()
 if not f.is_file():continue
 inputs[str(f)]={**ident(f),'kind':'build-auxiliary' if f.is_relative_to(P/'build') else 'proposal-source' if f.is_relative_to(P) else 'TeX-runtime-resource'}
log=(out/'report-component.log').read_text();warnings=[line for line in log.splitlines() if 'Warning:' in line];over=[line for line in log.splitlines() if 'Overfull' in line];undefined=bool(re.search('undefined references|Undefined control|multiply defined|multiply-defined',log,re.I))
jw(P/'build-inputs.json',{'attempt':n,'commands':commands,'engine':subprocess.check_output(['pdflatex','--version'],text=True),'inputs':inputs,'warnings':warnings,'overfull':over,'undefined_or_multiply_defined':undefined,'standalone_context_limit':'Only unchanged historical external development-status label uses an explicit bracketed placeholder; no shared report source/build claimed.'})
print(json.dumps({'status':'BUILT','attempt':n,'PDF':ident(P/'component.pdf'),'pages':re.search(r'^Pages:\s*(\d+)',info,re.M)[1],'warnings':warnings[:15],'overfull':over[:15],'overfull_count':len(over),'undefined':undefined}))
