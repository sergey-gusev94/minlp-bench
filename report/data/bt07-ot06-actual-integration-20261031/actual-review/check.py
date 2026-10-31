from pathlib import Path
import collections,concurrent.futures,hashlib,json,subprocess,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt07-ot06-integration-20261031';P=B/'report-bt07-ot06-proposal-20261031';A=B/'bt07-ot06-actual-review-20261031';N=R/'report/data/bt07-ot06-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(k,v):checks.append({'check':k,'pass':bool(v)});assert v,k
def members(base,m):
 x=m['files'];x=[dict(v,path=k) for k,v in x.items()] if isinstance(x,dict) else x
 for q in x:
  p=base/q['path'];ck('member '+str(p),p.stat().st_size==q['bytes'] and h(p)==q['sha256'])
 return len(x)
prot=load(B/'preserved-worktree.json')['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for f,x in prot.items():ck('protected '+f,h(R/f)==x and f not in staged)
app=load(D/'composed-application.json');binding=load(D/'actual-input-binding.json');entry=load(D/'entry.json')
ck('PDF exact',h(D/'actual-report.pdf')==h(R/'report/main.pdf')==binding['actual_report_pdf_sha256']=='027ce31493e0a3b5edfcf4df4cd7d2a391faeccce8e6721d442cd805502642c4')
for op in app['operations']:
 ck('postimage '+op['target'],(R/op['target']).stat().st_size==op['bytes'] and h(R/op['target'])==op['sha256'])
 if op['before_sha256']:
  old=subprocess.check_output(['git','-C',str(R),'show','5ede77e8a2be6f6df97e00109628b0e11da4b613:'+op['target']]);ck('preimage '+op['target'],hashlib.sha256(old).hexdigest()==op['before_sha256'])
for f,x in binding['source_inputs'].items():ck('actual source '+f,(R/f).stat().st_size==x['bytes'] and h(R/f)==x['sha256'])
old=entry['old_source_inputs'];same=[f for f,x in old.items() if h(R/f)==x['sha256']];ck('old834 retained827same7changed',len(old)==834 and set(old)<=set(binding['source_inputs']) and len(same)==827 and len(binding['changed_old_inputs'])==7)
ck('includes prior Verbatim input','report/data/dc02-ordered-scalar-guard-network/packet/model-map.md' in binding['source_inputs'])
ck('composed exact binding',h(D/'composed-application.json')==binding['composed_application_sha256'])
seal=load(P/'SEAL.json');ck('proposal seal',h(P/'output-manifest.json')==seal['output_manifest_sha256']);members(P,load(P/'output-manifest.json'))
ck('proposal app exact',h(P/'application-manifest.json')==app['original_application_sha256']);ck('old465 proposal operations',len(load(P/'application-manifest.json')['operations'])==465)
for name in ['input-custody','preparation-custody']:
 base=R/'report/data/bt07-ot06-proposal-20261031'/name;m=load(base/'manifest.json')
 for q in m['entries']:
  if q['kind']=='file':p=(base/q['object']).resolve();ck('custody '+name+'/'+q['root']+'/'+q['path'],p.stat().st_size==q['bytes'] and h(p)==q['sha256'])
authorities=[]
for stem,sealname,manifestname in [('immutable-exact-forest-responses','seal.json','manifest.json'),('potential-flow-uncertainty-extrema','SEAL.json','MANIFEST.json')]:
 base=B/'theory'/stem;s=load(base/sealname);ck('packet manifest '+stem,h(base/manifestname)==s['manifest_sha256']);members(base,load(base/manifestname));ck('core manifest '+stem,h(base/'content-manifest.json')==s['content_manifest_sha256']);members(base,load(base/'content-manifest.json'))
 if 'reviews' in s:
  for x in s['reviews']:
   ck('BT07 review '+x['reviewer'],h(base/x['review_path'])==x['review_sha256'] and h(base/x['binding_path'])==x['binding_sha256'] and x['content_manifest_sha256']==s['content_manifest_sha256']);authorities.append(x)
 else:
  for who in ['A','B']:
   q=base/'reviews'/who/'final-review.json';ck('OT06 review '+who,h(q)==s['review_'+who+'_sha256']);authorities.append({'reviewer':who,'receipt_sha256':h(q),'review_sha256':h(base/'reviews'/who/'final-review.md'),'core_sha256':s['content_manifest_sha256']})
for stem,sha,n in [('bt07','1b728906e3d34b520e154331406e8d535d8da07da0f524841b34e168f59a16fe',15),('ot06','d61ba918b6b4bd3801949f70648b1735957b989c045f91a5f7f88dc513e4b1d3',13)]:
 p=R/'report/chapters/evidence'/('bt07-ot06-'+stem+'-body.tex');s=p.read_text();ck('body '+stem,h(p)==sha);ck('labels '+stem,s.count('\\label{')==n and s.count('\\hypertarget{')==n)
 ck('no body refs '+stem,not any(x in s for x in ['\\ref{','\\hyperref[','\\autoref{','\\pageref{']))
pre=B/'bt07-ot06-root-preflight-20261031/independent';ss=load(pre/'SEAL.json');ck('preflight seal',h(pre/'output-manifest.json')==ss['output_manifest_sha256'] and h(pre/'receipt.json')==ss['receipt_sha256']);members(pre,load(pre/'output-manifest.json'))
w=load(N/'work-remaining.json');parent=load(R/w['parent_checkpoint']['path']);ck('parent SHA',h(R/w['parent_checkpoint']['path'])==w['parent_checkpoint']['sha256'])
ck('45 IDs/order',len(w['families'])==45 and [q['family'] for q in w['families']]==[q['family'] for q in parent['families']]);ck('other43same',[q for q in w['families'] if q['family'] not in ['BT07','OT06']]==[q for q in parent['families'] if q['family'] not in ['BT07','OT06']]);ck('seven accepted same',len(w['accepted_first_admissions'])==7 and w['accepted_first_admissions']==parent['accepted_first_admissions']);ck('34complete11remaining',sum(q['full_report_theory_packet'] for q in w['families'])==34 and w['counts']['remaining_family_theory_source_packets']==11)
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,expected in [('discopt',[4,0,30,11]),('scip',[3,0,31,11])]:
 c=collections.Counter(q['ports'][solver] for q in w['families']);ck('partition '+solver,[c[k] for k in keys]==expected)
ck('counts90',[w['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,61,22]);ck('measured same',w['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for q in w['families']:
 if 'report_leaf' in q:ck('leaf '+q['family'],h(R/q['report_leaf']['path'])==q['report_leaf']['sha256'])
critical=[s for s in (D/'actual-report.log').read_text().splitlines() if any(k in s for k in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical diagnostics',not critical)
subprocess.run(['pdftotext','-layout',str(D/'actual-report.pdf'),str(A/'fresh-pdf-text.txt')],check=True);ck('fresh text exact',(A/'fresh-pdf-text.txt').read_bytes()==(D/'main.txt').read_bytes())
pages=(A/'fresh-pdf-text.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages;ck('1750pages',len(pages)==1750)
selected=load(D/'affected-pages.json')['physical_pages_one_based'];(A/'texts').mkdir(exist_ok=True);(A/'pages').mkdir(exist_ok=True)
for i in selected:(A/'texts'/f'{i:04d}.txt').write_text(pages[i-1])
def render(i):
 out=A/'pages'/f'{i:04d}';res=subprocess.run(['pdftoppm','-f',str(i),'-l',str(i),'-singlefile','-scale-to','1200','-png',str(D/'actual-report.pdf'),str(out)],stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True);(A/'pages'/f'{i:04d}.stderr').write_bytes(res.stderr);return i
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rendered=list(pool.map(render,selected))
dump(A/'reused-authorities.json',authorities);dump(A/'checks.json',{'status':'PASS','checks':checks,'total':len(checks),'saved_program_execution':False});dump(A/'source-PDF-binding.json',{'PDF':{'sha256':h(D/'actual-report.pdf'),'bytes':(D/'actual-report.pdf').stat().st_size,'pages':len(pages)},'frozen_controls':{f:{'bytes':(D/f).stat().st_size,'sha256':h(D/f)} for f in ['composed-application.json','entry.json','actual-input-binding.json','integration-checks.json','affected-pages.json']},'actual_inputs':binding['source_inputs'],'rendered_pages':rendered});print(json.dumps({'status':'PASS_METADATA_AND_RENDER','checks':len(checks),'rendered_pages':len(rendered)}))
