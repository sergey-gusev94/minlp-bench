import pathlib,json,re,subprocess,hashlib,csv,io
from pypdf import PdfReader
O=pathlib.Path.cwd();P=O.parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=P/'final-main-build-07';cur=PdfReader(R/'report/main.pdf');old=PdfReader(B/'historical-pre-audit-main.pdf')
# Explicitly classify GoToR, without interpreting its remote numeric page as an internal object.
counts={};bad=[];remote=[];oldlocal=[];currentlocal=[]
for label,pdf in [('old',old),('current',cur)]:
 ci=cr=0
 for i,p in enumerate(pdf.pages,1):
  for ref in p.get('/Annots',[]):
   a=ref.get_object();act=a.get('/A',{});kind=act.get('/S');dest=a.get('/Dest',act.get('/D'))
   if kind=='/GoToR':
    cr+=1
    if label=='current':remote.append({'page':i,'file':str(act.get('/F')),'destination':str(dest)})
   elif dest is not None:
    ci+=1
    if isinstance(dest,str):valid=dest in pdf.named_destinations
    else:valid=bool(dest) and any(dest[0]==p2.indirect_reference for p2 in pdf.pages)
    if not valid:bad.append([label,i,str(dest)])
   if kind=='/URI' and ':' not in str(act.get('/URI','')):
    u=str(act.get('/URI'));target=R/'report'/u
    if not target.exists():(oldlocal if label=='old' else currentlocal).append({'page':i,'URI':u})
 counts[label]={'internal':ci,'remote_GoToR':cr}
assert not bad
assert [u['URI'] for u in oldlocal]==[u['URI'] for u in currentlocal]
for name,pdf in [('old',B/'historical-pre-audit-main.pdf'),('current',R/'report/main.pdf')]:
 c=['pdftotext','-layout',str(pdf),str(O/f'{name}-complete-layout.txt')];r=subprocess.run(c,capture_output=True);(O/'streams'/f'delta21-{name}.stdout').write_bytes(r.stdout);(O/'streams'/f'delta21-{name}.stderr').write_bytes(r.stderr);(O/'streams'/f'delta21-{name}.receipt.json').write_text(json.dumps({'argv':c,'returncode':r.returncode})+'\n');assert r.returncode==0
op=(O/'old-complete-layout.txt').read_text().split('\f');np=(O/'current-complete-layout.txt').read_text().split('\f')
def body(s):return re.sub(r'\s+',' ',re.sub(r'\n\s*\d+\s*\Z','',s)).strip()
changed=[]
for oldp in range(18,2281):
 newp=oldp+(1 if oldp<1389 else 30)
 a=body(op[oldp-1]);b=body(np[newp-1])
 if a!=b:changed.append({'old':oldp,'new':newp,'first_diff':next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b))),'old_chars':len(a),'new_chars':len(b)})
(O/'navigation-final-classification.json').write_text(json.dumps({'counts':counts,'invalid_internal':bad,'remote':remote,'old_missing_URI':oldlocal,'current_missing_URI':currentlocal,'new_missing_URI':[],'paragraph_anchor':'table.37.8 remains prior-page anchored; historical scope unwaived','complete_page_delta':changed},indent=2)+'\n')
print('NAV',counts,'REMOTE',len(remote),'NEW INTERNAL INVALID',bad,'URI inherited',len(currentlocal));print('BODY DELTA PAGES',len(changed),[x['new'] for x in changed])
for n in ['report/data/source-history/revisions.json','report/data/source-history/baseline-events.json']:
 j=json.loads((R/n).read_text());print('CURRENT JSON',n,list(j)[:20] if isinstance(j,dict) else ['list',len(j)])
print('MATRIX PATH CANDIDATES',[str(p.relative_to(R)) for p in (R/'report').glob('*matrix*')])
# Extra current context pages and every changed reference page before audit; downstream changed chapter numbering handled as shifted reused scope.
extra=[95,96,97,98,561,562,563,564,565,597,598,599]
extra+= [x['new'] for x in changed if x['new']<1390 and x['new'] not in [19,20,21,22,566,567,570,595,596,600]]
extra=sorted(set(extra));(O/'additional-visual-plan.json').write_text(json.dumps(extra)+'\n')
for p in extra:
 target=O/'rasters'/f'page-{p:04d}-extra'
 c=['pdftoppm','-f',str(p),'-l',str(p),'-scale-to','1700','-singlefile','-png',str(R/'report/main.pdf'),str(target)];r=subprocess.run(c,capture_output=True);(O/'streams'/f'render-extra-{p}.stdout').write_bytes(r.stdout);(O/'streams'/f'render-extra-{p}.stderr').write_bytes(r.stderr);(O/'streams'/f'render-extra-{p}.receipt.json').write_text(json.dumps({'argv':c,'returncode':r.returncode})+'\n');assert r.returncode==0
print('EXTRA',extra)
