from pathlib import Path
import hashlib,json,re,subprocess,unicodedata
D=Path(__file__).parent;B=D.parent;O=D/'postimages';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,j):p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});dump('verification/packaging.json',checks);assert v,n
for f,name in [('BT11','laminar-derivative-screening'),('DC02','ordered-scalar-guard-network')]:
 root=B/'theory'/name;data=O/'report/data'/(f.lower()+'-'+name)/'packet';body=O/'report/chapters/evidence'/('bt11-dc02-'+f.lower()+'-body.tex')
 orig=(root/'report-ready.tex').read_bytes()
 ck(f+' exact inverse normalization',(D/'normalization/bt11-prefix.bin').read_bytes()+body.read_bytes()+(D/'normalization/bt11-suffix.bin').read_bytes()==orig if f=='BT11' else body.read_bytes()==orig)
 ck(f+' all original bytes copied',all(h(p)==h(data/p.relative_to(root)) for p in root.rglob('*') if p.is_file()))
 ck(f+' component exact body',body.read_bytes()==(D/'component/chapters/evidence'/body.name).read_bytes())
 ck(f+' component exact wrapper',(O/'report/chapters'/('bt11-dc02-'+f.lower()+'.tex')).read_bytes()==(D/'component/chapters'/('bt11-dc02-'+f.lower()+'.tex')).read_bytes())
 # Re-render prose with the ordinary document converter and compare the full fragment,
 # not a selected-token screen; no scientific program is run.
 names=['development.md','discopt-source-cost.md','scip-source-cost.md'] if f=='BT11' else ['development.md']
 source='\n\n'.join((root/n).read_text().strip() for n in names)+'\n'
 converted=subprocess.check_output(['pandoc','--from='+('markdown-raw_html-smart' if f=='BT11' else 'markdown'),'--to=latex','--wrap=auto'],input=source.encode())
 (D/'verification'/('independent-'+f.lower()+'.tex')).write_bytes(converted)
 def norm(b):return re.sub(rb'\s+',b'',b)
 ck(f+' complete development/cost conversion exact modulo whitespace',norm(converted)==norm(body.read_bytes()))
 if f=='DC02':ck('DC02 complete map included',r'\VerbatimInput' in (O/'report/chapters/bt11-dc02-dc02.tex').read_text() and h(root/'model-map.md')==h(data/'model-map.md'))
root=B/'theory/laminar-derivative-screening';pins=root/'inputs/notes/research-20261026-bound-tightening/directions/laminar-derivative-screening/sources.sha256'
for l in pins.read_text().splitlines():
 if not l:continue
 dig,n=l.split(None,1);ck('BT11 original source pin '+n,h(root/'inputs/notes'/n)==dig)
old=(D/'preimages/report/main.tex').read_bytes();needle=b'\\include{chapters/dc10-passive-mixed-port-gas}\n';ck('main exact sole two includes insertion',(O/'report/main.tex').read_bytes()==old.replace(needle,needle+b'\\include{chapters/bt11-dc02-bt11}\n\\include{chapters/bt11-dc02-dc02}\n'))
ck('actual preamble exact',(D/'component/component.tex').read_bytes().split(b'\\begin{document}')[0]==old.split(b'\\begin{document}')[0])
log=(D/'component/component.log').read_text();bad=[s for s in log.splitlines() if re.search(r'Overfull|Underfull|Missing character|undefined|multiply defined|LaTeX Warning|Package .*Warning|^!',s,re.I)];dump('verification/diagnostics.json',{'critical_or_layout_diagnostics':bad,'component_only':True});ck('clean final component diagnostics',not bad)
print('PASS',len(checks),'packaging checks')
