from pathlib import Path
import json,hashlib,os,subprocess,re,collections,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'four-family-correction-integration-20261031';A=B/'four-family-actual-review-20261031';N=R/'report/data/four-family-correction-actual-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,z):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(z,indent=2)+'\n')
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
binding=json.loads((D/'actual-input-binding.json').read_text());app=json.loads((D/'composed-application.json').read_text());entry=json.loads((D/'entry.json').read_text());pagesinfo=json.loads((D/'affected-pages.json').read_text())
ck('actual PDF binding',h(R/'report/main.pdf')==h(D/'actual-report.pdf')==binding['actual_report_pdf_sha256']=='1d67a5b6b0de506409be04a117109cf8604227cd1e712034a918ee7fe259fa25')
for f,x in binding['source_inputs'].items():ck('input '+f,(R/f).stat().st_size==x['bytes'] and h(R/f)==x['sha256'])
ck('865 current inputs',len(binding['source_inputs'])==865)
for x in app['operations']:
 p=R/x['target'];raw=os.readlink(p).encode() if x['kind']=='symlink' else p.read_bytes();ck('postimage '+x['target'],len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256'])
ck('1578 guarded ops',len(app['operations'])==1578);ck('four literal symlinks',sum(x['kind']=='symlink' for x in app['operations'])==4)
changed=set(binding['changed_old_inputs']);ck('851old retain',set(entry['prior_source_inputs'])<=set(binding['source_inputs']) and len(entry['prior_source_inputs'])==851);ck('seven changed old',len(changed)==7)
for f,x in entry['prior_source_inputs'].items():
 if f not in changed:ck('prior unchanged '+f,h(R/f)==x['sha256'])
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];staged=set(q.decode() for q in subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).split(b'\0') if q)
for f,s in prot.items():ck('protected '+f,h(R/f)==s and f not in staged)
w=json.loads((N/'work-remaining.json').read_text());old=json.loads((R/w['parent_checkpoint']['path']).read_text());ck('parent checkpoint exact',h(R/w['parent_checkpoint']['path'])==w['parent_checkpoint']['sha256']);ck('ordered45families',len(w['families'])==45 and [x['family'] for x in w['families']]==[x['family'] for x in old['families']]);new={'DC03','DC04','DC06','DC07'}
ck('other41records',[x for x in w['families'] if x['family'] not in new]==[x for x in old['families'] if x['family'] not in new]);ck('seven unchanged accepted first admissions',len(w['accepted_first_admissions'])==7 and w['accepted_first_admissions']==old['accepted_first_admissions']);ck('42complete',sum(x['full_report_theory_packet'] for x in w['families'])==42);ck('remaining3',w['counts']['remaining_family_theory_source_packets']==3 and {x['family'] for x in w['families'] if not x['full_report_theory_packet']}=={'JC10','DC05','DC09'})
keys=['accepted_measured_OFF','separate_authorized_investigation_without_accepted_measurement','reviewed_family_without_accepted_measurement','family_theory_source_packet_not_completed_here']
for solver,vals in [('discopt',[4,0,38,3]),('scip',[3,0,39,3])]:
 c=collections.Counter(x['ports'][solver] for x in w['families']);ck('45slots '+solver,[c[k] for k in keys]==vals and [w['counts']['per_solver'][solver][k] for k in keys]==vals)
ck('slot partition',[w['counts'][k] for k in ['accepted_measured_ports','authorized_unmeasured_investigations','other_unmeasured_ports_in_reviewed_families','port_slots_in_remaining_families']]==[7,0,77,6]);ck('measured metadata exact',w['measured_metadata_unchanged']==old['measured_metadata_unchanged'])
for f in w['families']:
 if 'report_leaf' in f:ck('family source '+f['family'],h(R/f['report_leaf']['path'])==f['report_leaf']['sha256'])
bodyinfo={
'DC03':('report/data/dc03-dc06-evidence-20261031/normalization/DC03/body.tex','58fb05d5244dbb4658f4c7e3e9e818439c4a6f264f647d7e9e735e1412dee87a',42735,18,[],'report/chapters/dc03-final-evidence.tex'),
'DC06':('report/data/dc03-dc06-evidence-20261031/normalization/DC06/body.tex','c995466524746894b589bc11ed3fa9d09e39a780b7cb066fcaa6594308c086e7',44502,11,list(range(1,14)),'report/chapters/dc06-final-evidence.tex'),
'DC04':('report/data/dc04-feasible-affine-low-cycle-grids/normalization/body.tex','2d880f9efeede28082285b3ca2d58212c32309757a3513758b5e0fdc3699e47f',37827,14,[],'report/chapters/dc04-feasible-affine-low-cycle-grids.tex'),
'DC07':('report/data/dc07-certified-scenario-grouping-completion/normalization/body.tex','fce8e0639c8f0380d6028f48a49f2a1064b87219343e003fa0ec4f7b8c8cb2f4',46947,14,list(range(1,18)),'report/chapters/dc07-certified-scenario-grouping-completion.tex')}
namespace={}
for fam,(f,sha,n,nlabels,tags,wrapper) in bodyinfo.items():
 p=R/f;s=p.read_text();ck('exact body '+fam,p.stat().st_size==n and h(p)==sha);labs=re.findall(r'\\label\{([^}]+)\}',s);anchors=re.findall(r'\\hypertarget\{([^}]+)\}',s);ck('paired labels '+fam,len(labs)==nlabels and labs==anchors and len(labs)==len(set(labs)));ck('no internal refs '+fam,not re.findall(r'\\(?:ref|eqref|autoref|pageref)\{',s));actualtags=[int(x) for x in re.findall(r'\\tag\{([0-9]+)\}',s)];ck('manual tags '+fam,actualtags==tags);wr=(R/wrapper).read_text();ck('scoped body '+fam,wr.count('\\begingroup')==1 and wr.count('\\endgroup')==1 and wr.count('\\input{')==1);namespace[fam]={'labels':labs,'tags':tags,'wrapper':wrapper,'body':f,'bytes':n,'sha256':sha}
# All old tracked changed report prose plus new wrapper/adoption source is retained for direct reading.
changedfiles=[x['target'] for x in app['operations'] if x['before_sha256'] is not None and (x['target'].endswith('.tex') or x['target']=='report/README.md')]
with (A/'changed-source.diff').open('wb') as out:subprocess.run(['git','-C',str(R),'diff','--',*changedfiles],stdout=out,check=True)
with (A/'new-wrappers-and-adoption.tex').open('wb') as out:
 for f in [x[-1] for x in bodyinfo.values()]+['report/chapters/evidence/root-four-family-correction-adoption-20261031.tex']:
  out.write(('% FILE '+f+'\n').encode());out.write((R/f).read_bytes());out.write(b'\n')
log=(D/'actual-report.log').read_text();crit=[s for s in log.splitlines() if any(x in s for x in ['Overfull','undefined','multiply defined','destination with the same identifier','Missing character'])];ck('critical diagnostics clear',not crit)
selected=list(pagesinfo['four_family_review_pages'])+[1432];ck('selected original110',len(pagesinfo['four_family_review_pages'])==110);ck('new41covered',set(range(1297,1338))<=set(selected));dump(A/'selection.json',{'selected_physical_pages':selected,'count':len(selected),'required110':pagesinfo['four_family_review_pages'],'additional_boundary_page':1432,'new_math_pages':list(range(1297,1338)),'whole_report_review':False})
text=(D/'main.txt').read_text();pp=text.split('\f');pp=pp[:-1] if not pp[-1].strip() else pp;ck('1930textpages',len(pp)==1930)
(A/'texts').mkdir(exist_ok=True)
for i in selected:(A/'texts'/f'{i:04d}.txt').write_text(pp[i-1])
for group in [('toc',list(range(1,17))),('context',list(range(72,77))+list(range(81,85))+list(range(91,95))),('status',list(range(449,487))),('dc03',list(range(1297,1307))),('dc06',list(range(1307,1317))),('dc04',list(range(1317,1327))),('dc07',list(range(1327,1338))),('boundaries',[1296,1338,1432])]:
 name,ids=group;(A/(name+'-text.txt')).write_text('\n'.join(f'PHYSICAL PAGE {i}\n'+pp[i-1] for i in ids))
dump(A/'namespace.json',namespace);dump(A/'checks.json',{'checks':checks,'count':len(checks),'status':'PASS_METADATA_STATIC','critical_diagnostics':crit});dump(A/'entry-binding.json',{'PDF_sha256':h(D/'actual-report.pdf'),'input_binding_sha256':h(D/'actual-input-binding.json'),'composed_application_sha256':h(D/'composed-application.json'),'task_sha256':h(B/'four-family-correction-actual-review-tasks-20261031/families-TASK.md'),'source_inputs':binding['source_inputs'],'protected':prot})
print('PASS',len(checks),'selected',len(selected))
