from pathlib import Path
import collections,hashlib,json,re,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt11-dc02-integration-20261031';O=B/'bt11-dc02-actual-review-20261031';N=R/'report/data/bt11-dc02-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
pdf=D/'actual-report.pdf';ck('frozenPDF',h(pdf)=='3bc76515288b2ea022cf3919f86076717d290cd1550cc2f7389009457621e1dd'==h(R/'report/main.pdf'))
app=json.loads((D/'composed-application.json').read_text());binding=json.loads((D/'actual-input-binding.json').read_text());entry=json.loads((D/'entry.json').read_text());scope=json.loads((D/'affected-pages.json').read_text())
for name in ['composed-application.json','actual-input-binding.json','affected-pages.json','integration-checks.json','entry.json']:shutil.copy2(D/name,O/('ROOT-'+name))
ck('application bind',h(D/'composed-application.json')==binding['composed_application_sha256'])
for x in app['operations']:ck('postimage '+x['target'],h(R/x['target'])==x['sha256'] and (R/x['target']).stat().st_size==x['bytes'])
for n,x in binding['source_inputs'].items():ck('actual source '+n,h(R/n)==x['sha256'] and (R/n).stat().st_size==x['bytes'])
old=entry['old_source_inputs'];changed=set(binding['changed_old_inputs']);ck('oldinput classification',len(old)==828 and len(changed)==8 and binding['unchanged_old_inputs']==820)
for n,x in old.items():
    if n not in changed:ck('unchanged prior '+n,h(R/n)==x['sha256'])
ck('Verbatim in actual readset','report/data/dc02-ordered-scalar-guard-network/packet/model-map.md' in binding['source_inputs'])
expected={'BT11':('bt11-dc02-bt11-body.tex','5dda13d59d73667a014e9788624c3f83134c32dd9f390df66f3712f7f2051c0d',13),'DC02':('bt11-dc02-dc02-body.tex','f67c32d1689fd3df0ded89bdd253be92936addc632d8c45ccd91f09776eac183',10)}
for family,(name,sha,count) in expected.items():
    f=R/'report/chapters/evidence'/name;s=f.read_text();ck(family+' scientific unchanged',h(f)==sha);ck(family+' labels',len(re.findall(r'\\label\{',s))==count);ck(family+' targets',len(re.findall(r'\\hypertarget\{',s))==count)
    w=(R/'report/chapters'/('bt11-dc02-'+family.lower()+'.tex')).read_text();ck(family+' scoped depth',r'\begingroup' in w and r'\csname c@secnumdepth\endcsname=0\relax' in w and r'\setcounter{secnumdepth}' not in w);ck(family+' explicitdefer',r'\textbf{DEFERRED}' in w and 'ready\\_for\\_code=false' in w)
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text());ck('current30 parent',v['parent_checkpoint']['path']=='report/data/correction-dc10-actual-integration-20261031/work-remaining.json' and h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'])
ck('same45IDs',len(v['families'])==45 and [x['family'] for x in v['families']]==[x['family'] for x in parent['families']]);ck('other43same',[x for x in v['families'] if x['family'] not in ['BT11','DC02']]==[x for x in parent['families'] if x['family'] not in ['BT11','DC02']]);ck('32complete',sum(x['full_report_theory_packet'] for x in v['families'])==32);ck('accepted7same',v['accepted_first_admissions']==parent['accepted_first_admissions'] and len(v['accepted_first_admissions'])==7)
categories=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for s,want in [('discopt',[4,0,28,13]),('scip',[3,0,29,13])]:
    c=collections.Counter(x['ports'][s] for x in v['families']);ck('derived all ports '+s,[c[x] for x in categories]==want and list(v['counts']['per_solver'][s].values())==want)
ck('7+0+57+26',list(v['counts'][x] for x in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families'])==[7,0,57,26]);ck('measurementmetaunchanged',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for row in v['families']:
    if 'report_leaf' in row:ck('leaf '+row['family'],h(R/row['report_leaf']['path'])==row['report_leaf']['sha256'])
for name in ['README.md','chapters/features.tex','chapters/development-status.tex','chapters/evidence/current-work-remaining.tex','chapters/evidence/root-bt11-dc02-adoption-20261031.tex']:
    s=(R/'report'/name).read_text();ck('current32wording '+name,'32' in s and '13' in s)
log=(R/'report/main.log').read_text();ck('no critical current diagnostic',not any(x in log for x in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character']))
proc=subprocess.run(['pdftotext','-layout',str(pdf),str(O/'fresh-full-text.txt')],capture_output=True,text=True);(O/'pdftotext.stderr').write_text(proc.stderr);ck('fresh PDFtext',proc.returncode==0)
pages=(O/'fresh-full-text.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages;ck('1728pages',len(pages)==1728)
(O/'pages').mkdir(exist_ok=True);selected=scope['physical_pages_one_based'];ck('42pages',len(selected)==42 and set(range(1211,1230))<=set(selected))
for n in selected:
    t=pages[n-1];(O/'pages'/f'page-{n:04d}.txt').write_text(t);ck('textbind '+str(n),t==(D/'actual-readback'/f'page-{n:04d}.txt').read_text())
proc=subprocess.run(['pdfinfo','-dests',str(pdf)],capture_output=True,text=True);(O/'destinations.txt').write_text(proc.stdout);(O/'pdfinfo.stderr').write_text(proc.stderr);ck('pdfdestinations',proc.returncode==0)
for family,(_,_,count) in expected.items():ck('actual '+family+' destinations',len([s for s in proc.stdout.splitlines() if '"'+family+':' in s])==count)
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,sha in json.loads((B/'preserved-worktree.json').read_text())['files'].items():ck('protected '+n,h(R/n)==sha and n not in staged)
dump('checks.json',checks);dump('audit-summary.json',{'status':'PASS_METADATA','checks':len(checks),'source_inputs':len(binding['source_inputs']),'exact_postimages':len(app['operations']),'selected_pages':selected,'actual_PDF_sha256':h(pdf),'actual_input_binding_sha256':h(D/'actual-input-binding.json'),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json'),'protected_exact_UNSTAGED':476})
print(json.dumps({'status':'PASS_METADATA','checks':len(checks),'selected_pages':len(selected)}))
