from pathlib import Path
import json,hashlib,subprocess,concurrent.futures,os
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'final-three-DATA-integration-20261031';A=B/'final-three-DATA-actual-review-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
ck('task hash',h(A/'task.original.md')=='d7f49dc1eac9da5a2b7bde52e71682606087e49b76440cba33ff790118de1194')
ck('parentHEAD',subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD'],text=True).strip()=='da4bda3c1621c1fbb9724018f53f392b81df1712')
ck('PDF exact',h(D/'actual-report.pdf')==h(R/'report/main.pdf')=='7bc3130488990276ba25eb14a2e3ddc6fd99d35a3c64aecdc027ee5780978629')
app=json.loads((D/'composed-application.json').read_text());binding=json.loads((D/'actual-input-binding.json').read_text());entry=json.loads((D/'entry.json').read_text());z=json.loads((D/'affected-pages.json').read_text());pages=z['physical_pages_one_based'];ck('selected115',len(pages)==115 and len(set(pages))==115);ck('new28pages',z['new_math_pages']==list(range(1434,1462)))
for x in app['operations']:
 p=R/x['target'];b=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();ck('postimage '+x['target'],len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'])
for f,x in binding['source_inputs'].items():ck('input '+f,(R/f).stat().st_size==x['bytes'] and h(R/f)==x['sha256'])
old=entry['prior_source_inputs'];ck('prior865',len(old)==865);ck('alloldretained',set(old)<=set(binding['source_inputs']));changed={f for f,x in old.items() if h(R/f)!=x['sha256']};ck('8intentional old changes',changed==set(binding['changed_old_inputs']) and len(changed)==8);ck('872current7new',len(binding['source_inputs'])==872 and len(set(binding['source_inputs'])-set(old))==7)
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
for f,x in prot.items():ck('protected '+f,h(R/f)==x and f not in staged)
sourcepaths=sorted({x['target'] for x in app['operations'] if x['target'].startswith('report/chapters/') or x['target'] in ['report/main.tex','report/README.md']})
with (A/'changed-tracked.diff').open('wb') as out:subprocess.run(['git','-C',str(R),'diff','--',*sourcepaths],stdout=out,check=True)
dump(A/'entry-binding.json',{'HEAD':'da4bda3c1621c1fbb9724018f53f392b81df1712','PDF_sha256':h(D/'actual-report.pdf'),'input_binding_sha256':h(D/'actual-input-binding.json'),'application_sha256':h(D/'composed-application.json'),'source_inputs':binding['source_inputs'],'postimages':app['operations'],'protected_binding_sha256':h(B/'preserved-worktree.json')})
dump(A/'initial-checks.json',{'checks':checks,'total':len(checks),'status':'PASS'})
# Fresh ordinary PDF extraction; whole extraction is retained but only selected pages are reviewed.
subprocess.run(['pdftotext','-layout',str(D/'actual-report.pdf'),str(A/'actual-layout.txt')],check=True)
actual=(A/'actual-layout.txt').read_text().split('\f');actual=actual[:-1] if not actual[-1].strip() else actual;ck('1960pages',len(actual)==1960)
texts=A/'selected-text';texts.mkdir()
for p in pages:(texts/f'page-{p:04d}.txt').write_text(actual[p-1])
for name,ns in [('new-jc10',list(range(1434,1442))),('new-dc05',list(range(1442,1452))),('new-dc09',list(range(1452,1462)))]:
 (A/(name+'.txt')).write_text('\n'.join(f'\nPHYSICAL PAGE {p}\n'+actual[p-1] for p in ns))
oldpages=[p for p in pages if p not in z['new_math_pages']]
for k in range(0,len(oldpages),20):
 (A/f'context-{k//20+1:02d}.txt').write_text('\n'.join(f'\nPHYSICAL PAGE {p}\n'+actual[p-1] for p in oldpages[k:k+20]))
imgs=A/'pages';plates=A/'plates';imgs.mkdir();plates.mkdir()
def render(p):
 prefix=imgs/f'page-{p:04d}';subprocess.run(['pdftoppm','-f',str(p),'-singlefile','-scale-to','1100','-png',str(D/'actual-report.pdf'),str(prefix)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE);return prefix.with_suffix('.png')
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:list(ex.map(render,pages))
plateindex=[]
for k in range(0,len(pages),4):
 group=pages[k:k+4];target=plates/f'plate-{k//4+1:02d}.png';args=['montage','-font','DejaVu-Sans','-pointsize','18','-background','white']
 for p in group:args+=['-label',f'Physical {p}',str(imgs/f'page-{p:04d}.png')]
 args+=['-tile','2x2','-geometry','1100x1100+8+16',str(target)];subprocess.run(args,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE);plateindex.append({'plate':str(target.relative_to(A)),'physical_pages':group,'sha256':h(target)})
dump(A/'render-index.json',{'plates':plateindex,'personal_views_not_yet_claimed':True,'selected_pages':pages,'new_math_pages':z['new_math_pages']})
print('INITIAL_PASS',len(checks),'selected',len(pages),'plates',len(plateindex))
