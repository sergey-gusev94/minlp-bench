from pathlib import Path
import json,hashlib,csv,re,os,subprocess,concurrent.futures,datetime,decimal
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';O=B/'scip-correction-actual-review-20261031';P=R/'report/data/scip-allocation-correction-41167673425';E=R/'report/chapters/evidence/scip-correction-41167673425'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
ck('task',h(B/'four-family-correction-actual-review-tasks-20261031/scip-TASK.md')=='1a396a4270bc263653d442d3ca86c9458760dba51e24691d19ae4f1ec4e221f5')
ck('frozen PDF',h(D/'actual-report.pdf')=='1d67a5b6b0de506409be04a117109cf8604227cd1e712034a918ee7fe259fa25')
bind=json.loads((D/'actual-input-binding.json').read_text());ck('865 inputs',len(bind['source_inputs'])==865)
for n,x in bind['source_inputs'].items():
 p=D/'postimages'/n if (D/'postimages'/n).is_file() else R/n;ck('old bound input '+n,h(p)==x['sha256'] and p.stat().st_size==x['bytes'])
app=json.loads((D/'composed-application.json').read_text())
for x in app['operations']:
 p=D/x['source'];raw=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();ck('postimage '+x['target'],hashlib.sha256(raw).hexdigest()==x['sha256'] and len(raw)==x['bytes'])
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,x in prot.items():ck('protected '+n,h(R/n)==x and n not in staged)
# The official decision and baseline authority are still absent.
w=json.loads((R/'report/data/four-family-correction-actual-integration-20261031/work-remaining.json').read_text());ck('42/3 counts',w['counts']['completed_report_theory_packets']==42 and w['counts']['remaining_family_theory_source_packets']==3)
ck('both holds',w['both_feature_comparison_holds_retained'])
raw=[json.loads(x) for x in (P/'41167673425/results.jsonl').read_text().splitlines() if x.strip()];rr={(x['name'],x['arm']):x for x in raw};rows=list(csv.DictReader((P/'41167673425/instances.csv').open()));ck('1609 paired 3218 raw',len(rows)==1609 and len(rr)==3218)
lines=(E/'all-pairs.tex').read_text().splitlines();parsed=[];supp=[]
for i,line in enumerate(lines):
 if not line.startswith('\\texttt{\\seqsplit{'):continue
 name,rest=line[len('\\texttt{\\seqsplit{'):].split('}} & ',1);name=name.replace('\\_','_');cells=re.split(r'\s*&\s*',re.split(r'\\\\',rest,1)[0].strip());ck('8 primary fields '+name,len(cells)==8);parsed.append((name,cells,i))
ck('exact table population',len(parsed)==1609 and [x[0] for x in parsed]==[x['instance'] for x in rows])
pages=(D/'main.txt').read_text().split('\f');chapter='\n'.join(pages[1337:1431]);compact=lambda s:re.sub(r'\s+','',s.replace('–','--').replace('−','-').replace('\x01',''))
flat=compact((O/'chapter-raw.txt').read_text());joins=[];quality=[]
for row,(name,cells,i) in zip(rows,parsed):
 expected=[row[k] if row[k] else '--' for k in ['base_class','base_time','base_gap','base_nodes','cand_class','cand_time','cand_gap','cand_nodes']];ck('CSV primary fields '+name,cells==expected)
 needle=compact(name+''.join(cells));ck('rendered primary fields '+name,needle in flat);joins.append({'instance':name,'fields':cells,'rendered_exact':True})
 for arm,pre in [('base','base'),('cand','cand')]:
  r=rr[name,arm];ck('raw nodes '+name+'/'+arm,str(r.get('nodes'))==row[pre+'_nodes'] if r.get('nodes') is not None else row[pre+'_nodes']=='');ck('raw status '+name+'/'+arm,(r.get('status') or '')==row[pre+'_status'])
 if row['base_class']=='limit':
  a=lines[i+1];b=lines[i+2];ck('two supplemental rows '+name,a.startswith('\\multicolumn') and b.startswith('\\multicolumn'))
  def content(s):
   text=s.split('}}{',1)[1].rsplit('} \\\\',1)[0].replace('\\_','_');return re.sub(r'\\texttt\{\\seqsplit\{([^{}]*)\}\}',r'\1',text)
  aa=content(a);bb=content(b);ck('rendered supplement values '+name,compact(aa) in flat and compact(bb) in flat)
  ref=row['ref_primal'];ck('supplement reference '+name,('reference '+ref+';') in aa)
  for pre,tag in [('base','B'),('cand','C')]:
   mm=re.search(tag+r': incumbent ([^,; ]+), bound ([^; ]+)',aa);ck('supplement scalar structure '+name+'/'+pre,mm is not None)
   for field,text in zip(['objective','bound'],mm.groups()):
    value=row[pre+'_'+field]
    if not value:ck('supplement missing '+name+'/'+pre+'/'+field,text=='--')
    else:
     source=decimal.Decimal(value);display=decimal.Decimal(text);ck('supplement9digit value '+name+'/'+pre+'/'+field,abs(source-display)<=max(abs(source)*decimal.Decimal('5.1e-9'),decimal.Decimal('5.1e-20')))
  quality.append({'instance':name,'first_line':aa,'second_line':bb,'rendered_exact':True})
ck('800 quality rows',len(quality)==800);ck('757 finite references',sum(bool(r['ref_primal']) for r in rows if r['base_class']=='limit')==757)
log=(D/'actual-report.log').read_text();critical=[x for x in log.splitlines() if any(t in x for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical diagnostics',not critical)
sel=sorted(set(json.loads((D/'affected-pages.json').read_text())['SCIP_DATA_affected_pages'])|{79});ck('164 selected pages',len(sel)==164 and set(range(1338,1433))<=set(sel));(O/'selected-text').mkdir();
for page in sel:
 text=pages[page-1];q=O/'selected-text'/f'page-{page:04d}.txt';q.write_text(text);ck('selected frozen text '+str(page),text==(D/'actual-readback'/q.name).read_text() if (D/'actual-readback'/q.name).exists() else page==79)
dump(O/'primary-field-joins.json',joins);dump(O/'supplement-field-joins.json',quality);dump(O/'audit-results.json',{'status':'PASS','checks':checks,'checks_count':len(checks),'primary_rows':1609,'quality_rows':800,'finite_references':757,'frozen_binding_sha256':h(D/'actual-input-binding.json'),'PDF_sha256':h(D/'actual-report.pdf'),'protected_exact_UNSTAGED':476,'official_DATA_vote':False})
# Render only selected contiguous intervals. No saved render program is used.
rd=O/'renders';rd.mkdir();groups=[]
for p in sel:
 if not groups or p!=groups[-1][-1]+1:groups.append([p])
 else:groups[-1].append(p)
def render(g):
 cmd=['pdftoppm','-f',str(g[0]),'-l',str(g[-1]),'-scale-to','1300','-png',str(D/'actual-report.pdf'),str(rd/'page')]
 with (O/f'render-{g[0]}-{g[-1]}.log').open('wb') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 return {'first':g[0],'last':g[-1],'command':cmd}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:renders=list(pool.map(render,groups))
plates=O/'plates';plates.mkdir();coverage=[]
for i in range(0,len(sel),4):
 group=sel[i:i+4];target=plates/f'plate-{i//4+1:02d}.png';cmd=['montage','-font','DejaVu-Sans','-pointsize','20']
 for p in group:cmd+=['-label','Physical '+str(p),str(rd/f'page-{p:04d}.png')]
 cmd+=['-tile','2x2','-geometry','+8+8','-background','white',str(target)]
 with (O/f'plate-{i//4+1:02d}.log').open('wb') as f:subprocess.run(cmd,stdout=f,stderr=subprocess.STDOUT,check=True)
 coverage.append({'plate':str(target.relative_to(O)),'pages':group,'personally_viewed':False})
dump(O/'render-record.json',{'commands':renders,'coverage':coverage,'selected_pages':sel,'complete_selected_render':True,'all_selected_personally_viewed':False})
print(json.dumps({'metadata_checks':len(checks),'rows':1609,'quality':800,'selected':len(sel),'plates':len(coverage)}))
