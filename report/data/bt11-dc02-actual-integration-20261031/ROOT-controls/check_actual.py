from pathlib import Path
import collections,hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt11-dc02-integration-20261031';N=R/'report/data/bt11-dc02-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
app=json.loads((D/'composed-application.json').read_text());allowed={x['target'] for x in app['operations']}
for x in app['operations']:ck('postimage '+x['target'],h(R/x['target'])==x['sha256'] and (R/x['target']).stat().st_size==x['bytes'])
pro=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for n,v in pro.items():ck('protected '+n,h(R/n)==v and n not in staged)
changed=set(subprocess.check_output(['git','-C',str(R),'diff','--name-only','-z']).decode().split('\0'))-{''};ck('only approved tracked changes',changed<=allowed|set(pro)|{'report/main.pdf'})
old=json.loads((D/'entry.json').read_text())['old_source_inputs'];unchanged=[];intentional=[]
for n,x in old.items():
    if n in allowed and h(R/n)!=x['sha256']:intentional.append(n)
    else:ck('old source unchanged '+n,h(R/n)==x['sha256']);unchanged.append(n)
current={}
for line in (R/'report/main.fls').read_text().splitlines():
    if line.startswith('INPUT '):
        p=Path(line[6:]);p=p if p.is_absolute() else R/'report'/p;p=p.resolve()
        if p.is_relative_to(R) and p.is_file() and p.suffix in ['.tex','.md','.csv','.json','.sty','.cls']:current[str(p.relative_to(R))]={'bytes':p.stat().st_size,'sha256':h(p)}
ck('all old source inputs retained',set(old)<=set(current))
v=json.loads((N/'work-remaining.json').read_text());parent=json.loads((R/v['parent_checkpoint']['path']).read_text());ck('current30family parent',v['parent_checkpoint']['path']=='report/data/correction-dc10-actual-integration-20261031/work-remaining.json' and h(R/v['parent_checkpoint']['path'])==v['parent_checkpoint']['sha256'])
ck('ordered45sameIDs',[x['family'] for x in v['families']]==[x['family'] for x in parent['families']] and len(v['families'])==45)
ck('other43family values same',[x for x in v['families'] if x['family'] not in ['BT11','DC02']]==[x for x in parent['families'] if x['family'] not in ['BT11','DC02']])
ck('32complete13remaining',sum(x['full_report_theory_packet'] for x in v['families'])==32 and v['counts']['remaining_family_theory_source_packets']==13)
ck('7acceptedunchanged',len(v['accepted_first_admissions'])==7 and v['accepted_first_admissions']==parent['accepted_first_admissions'])
categories=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for s,expected in [('discopt',[4,0,28,13]),('scip',[3,0,29,13])]:
    c=collections.Counter(x['ports'][s] for x in v['families']);ck('all family port categories '+s,[c[k] for k in categories]==expected and list(v['counts']['per_solver'][s].values())==expected)
ck('counts partition90',[v['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,57,26])
ck('measurement metadata same',v['measured_metadata_unchanged']==parent['measured_metadata_unchanged'])
for row in v['families']:
    if 'report_leaf' in row:ck('source leaf '+row['family'],h(R/row['report_leaf']['path'])==row['report_leaf']['sha256'])
for n,expected in [('bt11-dc02-bt11-body.tex','5dda13d59d73667a014e9788624c3f83134c32dd9f390df66f3712f7f2051c0d'),('bt11-dc02-dc02-body.tex','f67c32d1689fd3df0ded89bdd253be92936addc632d8c45ccd91f09776eac183')]:ck('unchanged scientific body '+n,h(R/'report/chapters/evidence'/n)==expected)
ck('Verbatim model map is actual source input','report/data/dc02-ordered-scalar-guard-network/packet/model-map.md' in current)
log=(R/'report/main.log').read_text();critical=[x for x in log.splitlines() if any(s in x for s in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('no critical layout reference glyph diagnostics',not critical)
pages=(D/'main.txt').read_text().split('\f');pages=pages[:-1] if not pages[-1].strip() else pages;ck('1728pages',len(pages)==1728)
selected=sorted(set([1,2,11,12,70,71,72,77,78,79,86,87,88]+list(range(457,464))+list(range(1209,1231))))
texts=D/'actual-readback';texts.mkdir(exist_ok=True)
for i in selected:(texts/f'page-{i:04d}.txt').write_text(pages[i-1])
dump(D/'affected-pages.json',{'physical_pages_one_based':selected,'count':len(selected),'all_new_BT11':list(range(1211,1221)),'all_new_DC02':list(range(1221,1230)),'other_scope':'updated metadata/adoption/status/counts, previous DC10 wrapper and adjacent boundaries, TOC','whole_report_review':False})
for src,dst in [('main.pdf','actual-report.pdf'),('main.log','actual-report.log'),('main.fls','actual-report.fls')]:shutil.copy2(R/'report'/src,D/dst)
dump(D/'actual-input-binding.json',{'actual_report_pdf_sha256':h(R/'report/main.pdf'),'source_inputs':current,'old_inputs':len(old),'unchanged_old_inputs':len(unchanged),'changed_old_inputs':intentional,'new_inputs':sorted(set(current)-set(old)),'composed_application_sha256':h(D/'composed-application.json'),'work_remaining_sha256':h(N/'work-remaining.json'),'scientific_Verbatim_input_included':True})
dump(D/'integration-checks.json',{'status':'PASS_ACTUAL_BUILD_METADATA','checks':checks,'total':len(checks),'critical_diagnostics':critical,'old_underfull_and_foreign_over_warnings':'Existing diagnostics retained; no globally clean-log claim.','selected_actual_pages':selected,'actual_PDF_sha256':h(R/'report/main.pdf'),'actual_report_reviewed':False,'both_feature_holds_remain':True})
print(json.dumps({'checks':len(checks),'selected_pages':len(selected),'project_inputs':len(current),'unchanged_old_inputs':len(unchanged),'PDF_sha256':h(R/'report/main.pdf')}))
