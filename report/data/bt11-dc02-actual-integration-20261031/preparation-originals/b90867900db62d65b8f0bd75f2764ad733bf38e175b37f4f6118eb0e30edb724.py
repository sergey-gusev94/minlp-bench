from pathlib import Path
import json,hashlib,os,subprocess,stat,ast
D=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=D/'postimages';B=D.parent

def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,j):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(j,indent=2)+'\n')
def git(*args):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*args])
checks=[]
def ck(n,v):checks.append({'check':n,'pass':bool(v)});assert v,n
absent=['report/chapters/bt11-dc02-bt11.tex','report/chapters/bt11-dc02-dc02.tex','report/chapters/evidence/bt11-dc02-bt11-body.tex','report/chapters/evidence/bt11-dc02-dc02-body.tex','report/data/bt11-laminar-derivative-screening','report/data/dc02-ordered-scalar-guard-network','report/data/bt11-dc02-proposal-support']
for n in absent:ck('absent destination '+n,not os.path.lexists(R/n))
operations=[]
for p in sorted(O.rglob('*')):
 if p.is_dir():continue
 ck('regular application source '+str(p.relative_to(O)),p.is_file()and not p.is_symlink());n=str(p.relative_to(O))
 ck('bounded application scope '+n,n=='report/main.tex' or any(n==x or n.startswith(x+'/')for x in absent))
 operations.append({'target':n,'source':str(p.relative_to(D)),'bytes':p.stat().st_size,'sha256':h(p),'mode':stat.S_IMODE(p.stat().st_mode),'before':{'sha256':h(D/'preimages/report/main.tex'),'bytes':(D/'preimages/report/main.tex').stat().st_size}if n=='report/main.tex'else None})
dump(D/'application-manifest.json',{'schema':1,'applied':False,'ROOT_only':True,'source_HEAD':'2f11576658e1530b344c488e4b1d0f5e78abfb66','guard_source':'guards/before.json','guard_sha256':h(D/'guards/before.json'),'absent_roots':absent,'operations':operations,'new_directories':sorted(str(p.relative_to(O))for p in O.rglob('*')if p.is_dir()and not(R/p.relative_to(O)).exists()),'global_metadata_or_PDF_operations':False})
for p in D.glob('*.py'):ast.parse(p.read_text());ck('fresh code syntax '+p.name,True)
# Fresh guarded dry check runs only our new packaging/application guard, never a packet program.
r=subprocess.run(['python3',str(D/'apply.py'),'--check-only'],capture_output=True,text=True);(D/'application-check.log').write_text(r.stdout+r.stderr);ck('guarded application dry check',r.returncode==0)
g=json.loads((D/'guards/before.json').read_text());after={'HEAD':git('rev-parse','HEAD').decode().strip(),'index_sha256':h(Path(g['index_path'])),'status_hex':git('status','--porcelain=v1','-z','--untracked-files=all').hex()}
ck('HEAD unchanged',after['HEAD']==g['HEAD']);ck('index bytes unchanged',after['index_sha256']==g['index_sha256']);ck('status bytes unchanged',after['status_hex']==g['status_hex']);ck('index remains empty',git('diff','--cached','--name-only','-z')==b'')
for n,v in g['protected'].items():ck('protected exact unstaged '+n,h(R/n)==v)
for n,v in g['authorities'].items():ck('authority unchanged '+n,h(R/n)==v)
after.update(protected_exact_UNSTAGED=476,authorities_unchanged=True,index_status_unchanged=True);dump(D/'guards/after.json',after)
old=json.loads((D/'context/work-remaining.json').read_text());new=json.loads((D/'planning/UNAPPLIED-work-remaining.json').read_text());ck('same45order',[f['family']for f in old['families']]==[f['family']for f in new['families']]);ck('other43exact',sum(a==b for a,b in zip(old['families'],new['families']))==43);ck('seven accepted exact',old['accepted_first_admissions']==new['accepted_first_admissions']and len(new['accepted_first_admissions'])==7)
ck('checkpoint fields unchanged',old['parent_checkpoint']==new['parent_checkpoint']and old['current_accepted_input_binding']==new['current_accepted_input_binding'])
ck('planning absent from application',not any('/planning/'in x['source']for x in operations))
ck('conditional32of45',sum(f['full_report_theory_packet']for f in new['families'])==32 and len(new['families'])==45)
ck('custody roundtrip passed',json.loads((D/'custody-v2/roundtrip.json').read_text())['status']=='PASS')
for dirname,tail in [('custody',''),('custody-v2','final-custody')]:
 for p in (D/dirname).iterdir():
  if p.is_file():ck('application custody exact '+dirname+'/'+p.name,h(p)==h(O/'report/data/bt11-dc02-proposal-support'/tail/p.name))
ck('full visual readback19',json.loads((D/'component/readback.json').read_text())['all_pages_personally_viewed']==list(range(1,20)))
ck('PDF readback exact',json.loads((D/'component/readback.json').read_text())['pdf_sha256']==h(D/'component/component.pdf'))
ck('packaging checks all pass',all(x['pass']for x in json.loads((D/'verification/packaging.json').read_text())))
ck('intake checks all pass',all(x['pass']for x in json.loads((D/'intake/checks.json').read_text())))
# Fresh snapshot revalidation of every packet file, without running its integrity scripts.
for fam,name in [('BT11','laminar-derivative-screening'),('DC02','ordered-scalar-guard-network')]:
 root=B/'theory'/name;rows=json.loads((D/('intake/'+fam+'-physical.json')).read_text())
 ck(fam+' complete original set unchanged',{str(p.relative_to(root))for p in root.rglob('*')if p.is_file()}=={r['path']for r in rows})
 for x in rows:ck(fam+' original unchanged '+x['path'],h(root/x['path'])==x['sha256'])
result={'status':'PASS','checks':checks,'total':len(checks),'application_operations':len(operations),'protected_exact_UNSTAGED':476,'index_status_unchanged':True,'private_only':True,'actual_report_integration_reviewed':False,'report_integration_pending':True,'no_code_source_data_native_release':True,'application_manifest_sha256':h(D/'application-manifest.json'),'custody_roundtrip_sha256':h(D/'custody-v2/roundtrip.json'),'PDF_sha256':h(D/'component/component.pdf')};dump(D/'final-verification.json',result)
# Outer graph: content manifest -> seal -> ready. None hashes itself or a successor.
exclude={'outer-manifest.json','seal.json','ready.json'};members=[]
for p in sorted(D.rglob('*')):
 if p.is_file()and str(p.relative_to(D))not in exclude:members.append({'path':str(p.relative_to(D)),'bytes':p.stat().st_size,'sha256':h(p)})
dump(D/'outer-manifest.json',{'schema':1,'scope':'Full physical private proposal, including custody, fresh recovered snapshot, final controls and all failures; only the three acyclic outer controls excluded.','excluded_controls':sorted(exclude),'files':members})
for x in members:ck('outer final exact '+x['path'],h(D/x['path'])==x['sha256'])
dump(D/'seal.json',{'status':'SEALED_PRIVATE_HANDOFF','outer_manifest_sha256':h(D/'outer-manifest.json'),'application_manifest_sha256':h(D/'application-manifest.json'),'final_verification_sha256':h(D/'final-verification.json'),'files':len(members),'actual_report_integration_reviewed':False,'report_integration_pending':True,'both_solvers_each_family':'DEFERRED','ready_for_code':False,'native_speed_established':False,'no_code_source_data_native_release':True})
dump(D/'ready.json',{'status':'SEALED_PRIVATE_HANDOFF','ready_for_root_inspection':True,'actual_report_integration_reviewed':False,'report_integration_pending':True,'applied':False,'seal_sha256':h(D/'seal.json'),'outer_manifest_sha256':h(D/'outer-manifest.json'),'application_manifest_sha256':h(D/'application-manifest.json'),'component_PDF_sha256':h(D/'component/component.pdf'),'protected_exact_UNSTAGED':476,'index_status_unchanged':True,'both_solvers_each_family':'DEFERRED','ready_for_code':False,'native_speed_established':False,'no_code_source_data_native_release':True})
print(json.dumps({'status':'SEALED_PRIVATE_HANDOFF','ready_for_root_inspection':True,'application_operations':len(operations),'outer_files':len(members),'seal_sha256':h(D/'seal.json'),'ready_sha256':h(D/'ready.json')}))
