from pathlib import Path
import subprocess,re,json,hashlib
P=Path(__file__).resolve().parent
commands=[]
def run(args):
 commands.append(args)
 r=subprocess.run(args,cwd=P,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 if r.returncode:raise RuntimeError(r.stdout[-6000:])
 return r.stdout
checks=run(['python','-B','check.py']);source=run(['python','-B','source_check.py'])
run(['pandoc','-f','markdown+tex_math_dollars','-t','latex','development.md','-o','packet.tex'])
s=(P/'packet.tex').read_text()
def path(m):
 t=m[1]
 if '/' not in t and len(t)<40:return m[0]
 return r'\path|'+t.replace(r'\_', '_')+'|'
s=re.sub(r'\\texttt\{([^{}]*)\}',path,s)
(P/'packet.tex').write_text(s)
logs=[]
for _ in range(2):logs.append(run(['pdflatex','-interaction=nonstopmode','-halt-on-error','standalone.tex']))
(P/'build-output.txt').write_text('\n'.join(logs))
assert 'Overfull' not in logs[-1]
run(['pdftotext','-layout','standalone.pdf','pdf-readback.txt'])
info=run(['pdfinfo','standalone.pdf']);pages=int(re.search(r'Pages:\s+(\d+)',info)[1]);assert pages>=8
read=(P/'pdf-readback.txt').read_text();flat=' '.join(read.split())
for phrase in ['one-core submodular min-cut','containing','original','DEFER','UNKNOWN']:
 assert phrase.lower() in flat.lower(),phrase
h=lambda f:hashlib.sha256((P/f).read_bytes()).hexdigest()
validation=dict(status='PASS',commands=commands,checks_stdout=checks.strip(),source_stdout=source.strip(),pdf_pages=pages,pdf_readback_characters=len(read),no_overfull_boxes=True,hashes={f:h(f) for f in ['development.md','packet.tex','standalone.tex','standalone.pdf','pdf-readback.txt','source-inventory.json','check-results.json','source-check-results.json','source-map.md']},limitations='Targeted local research/PDF checks; no native solver runs/builds/imports, no CI or speed measurements. Source-check exact decimal model is not native dyadic identity.')
(P/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
print(json.dumps(dict(status=validation['status'],pdf_pages=pages,checks=json.loads((P/'check-results.json').read_text())['checks'],pdf_sha256=h('standalone.pdf'))))
