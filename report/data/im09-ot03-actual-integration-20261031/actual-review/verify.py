from pathlib import Path
import hashlib,json,subprocess,re,collections,shutil,datetime,concurrent.futures
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'im09-ot03-integration-20261031';A=B/'im09-ot03-actual-review-20261031';P=B/'report-im09-ot03-proposal-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(name,v):checks.append({'check':name,'pass':bool(v)});assert v,name
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged={x.decode() for x in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if x}
for f,x in prot.items():ck('protected entry '+f,h(R/f)==x and f not in staged)
dump(A/'protected-entry.json',{'count':len(prot),'exact_UNSTAGED':True,'time':datetime.datetime.now(datetime.timezone.utc).isoformat()})
ck('frozen actual PDF',h(D/'actual-report.pdf')=='4ce95eebbdd77c227e61c9e7e301475bb669e425a52db153be0c34958d3cb282'==h(R/'report/main.pdf'))
bind=json.loads((D/'actual-input-binding.json').read_text());ck('846 actual inputs',len(bind['source_inputs'])==846)
for f,x in bind['source_inputs'].items():ck('actual input '+f,h(R/f)==x['sha256'] and (R/f).stat().st_size==x['bytes'])
app=json.loads((D/'composed-application.json').read_text());ck('4296postimages',len(app['operations'])==4296)
for x in app['operations']:ck('composed '+x['target'],h(R/x['target'])==x['sha256'] and (R/x['target']).stat().st_size==x['bytes'])
old=json.loads((D/'entry.json').read_text())['old_source_inputs'];ck('839prior inputs retained',len(old)==839 and set(old)<=set(bind['source_inputs']));changed=[f for f,x in old.items() if h(R/f)!=x['sha256']];ck('7intentional prior edits',len(changed)==7 and set(changed)==set(bind['changed_old_inputs']));ck('832same',sum(h(R/f)==x['sha256'] for f,x in old.items())==832)
ck('exact MD display bound','report/data/ot03-regional-augmented-lagrangian-floors/packet/source-cost.md' in bind['source_inputs'])
v=json.loads((R/'report/data/im09-ot03-actual-integration-20261031/work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text());ck('parent hash',h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256']);ck('45ordered',[x['family'] for x in v['families']]==[x['family'] for x in parent['families']] and len(v['families'])==45);ck('other43same',[x for x in v['families'] if x['family'] not in ['IM09','OT03']]==[x for x in parent['families'] if x['family'] not in ['IM09','OT03']]);ck('sevenadmissionssame',v['accepted_first_admissions']==parent['accepted_first_admissions'] and len(v['accepted_first_admissions'])==7)
ck('36complete9remaining',sum(x['full_report_theory_packet'] for x in v['families'])==36 and v['counts']['remaining_family_theory_source_packets']==9)
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,want in [('discopt',[4,0,32,9]),('scip',[3,0,33,9])]:
 c=collections.Counter(x['ports'][solver] for x in v['families']);ck('45slot partition '+solver,[c[k] for k in keys]==want and [v['counts']['per_solver'][solver][k] for k in keys]==want)
ck('90partition',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,65,18]);ck('old measured metadata exact',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for x in v['families']:
 if 'report_leaf' in x:ck('source leaf '+x['family'],h(R/x['report_leaf']['path'])==x['report_leaf']['sha256'])
for family,stem,sha in [('IM09','im09-affine-norm-cycle-shortcut','84f8213b5df8dee7b5f8b7a970d3e98939f98cddf414e85fde6297acde0601a3'),('OT03','ot03-regional-augmented-lagrangian-floors','ac33b165299df69c1eab4dff386b27cd9280bf5818f9534627d55d76dced423b')]:
 root=R/'report/data'/stem;body=(root/'normalization/body.tex').read_bytes();ck('exact scientific body '+family,hashlib.sha256(body).hexdigest()==sha)
 standalone=(root/'packet/report-ready.tex').read_bytes();begin=standalone.index(b'\\maketitle')+len(b'\\maketitle');end=standalone.rindex(b'\\end{document}');ck('standalone inverse '+family,standalone[begin:end]==body)
 ck('no body refs '+family,not re.search(rb'\\(?:ref|eqref|autoref|hyperref)\b',body))
 manifest=root/'packet'/('MANIFEST.json' if family=='IM09' else 'manifest.json');m=json.loads(manifest.read_text());ck('manifest object '+family,isinstance(m,dict));items=m['files'];items=items.items() if isinstance(items,dict) else ((x['path'],x) for x in items)
 for f,x in items:ck('packet '+family+' '+f,h(root/'packet'/f)==x['sha256'] and (root/'packet'/f).stat().st_size==x['bytes'])
# The private proposal and scoped authority remain unchanged. No stored verifier runs.
ck('proposal seal',h(P/'SEAL.json')=='5267f59bae760eea80254283d0e0fa0a135e99fa25274369ff69a8b7b744aaee');ps=json.loads((P/'SEAL.json').read_text());ck('proposal manifest',h(P/'MANIFEST.json')==ps['manifest_sha256'])
for x in json.loads((P/'MANIFEST.json').read_text())['files']:ck('proposal '+x['path'],h(P/x['path'])==x['sha256'] and (P/x['path']).stat().st_size==x['bytes'])
log=(D/'actual-report.log').read_text();critical=[x for x in log.splitlines() if any(t in x for t in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical report diagnostics',not critical)
subprocess.run(['pdftotext','-layout',str(D/'actual-report.pdf'),str(A/'fresh-full-text.txt')],check=True);ck('fresh actual text exact',h(A/'fresh-full-text.txt')==h(D/'main.txt'))
pages=(A/'fresh-full-text.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages;ck('1773pages',len(pages)==1773)
selected=json.loads((D/'affected-pages.json').read_text())['physical_pages_one_based'];ck('72selected23new',len(selected)==72 and set(range(1252,1275))<=set(selected));(A/'text').mkdir(exist_ok=True);(A/'renders').mkdir(exist_ok=True)
for i in selected:(A/'text'/f'page-{i:04d}.txt').write_text(pages[i-1])
subprocess.run(['pdfinfo','-dests',str(D/'actual-report.pdf')],stdout=(A/'destinations.txt').open('wb'),stderr=(A/'destinations.stderr').open('wb'),check=True)
def render(i):
 scale='1400' if 1252<=i<=1275 else '1100';cmd=['pdftoppm','-f',str(i),'-l',str(i),'-scale-to',scale,'-singlefile','-png',str(D/'actual-report.pdf'),str(A/'renders'/f'page-{i:04d}')]
 result=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True);return {'page':i,'scale':int(scale),'sha256':h(A/'renders'/f'page-{i:04d}.png'),'stderr':result.stderr.decode()}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:renders=list(pool.map(render,selected))
dump(A/'renders.json',renders);dump(A/'checks.json',{'checks':checks,'total':len(checks),'all_pass':True,'critical_diagnostics':critical});dump(A/'binding.json',{'PDF_sha256':h(D/'actual-report.pdf'),'sources':bind['source_inputs'],'controls':{f:{'bytes':(D/f).stat().st_size,'sha256':h(D/f)} for f in ['composed-application.json','entry.json','actual-input-binding.json','integration-checks.json','affected-pages.json']},'proposal_seal_sha256':h(P/'SEAL.json')});print(json.dumps({'checks':len(checks),'renders':len(renders),'all_pass':True}))
