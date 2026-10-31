from pathlib import Path
import datetime,hashlib,json,shutil,stat,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');A=B/'bt07-ot06-actual-review-20261031';R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'bt07-ot06-integration-20261031'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p):return json.loads(p.read_text())
def dump(p,z):p.write_text(json.dumps(z,indent=2)+'\n')
history=A/'history/prose-spacing-r1';history.mkdir(parents=True,exist_ok=False)
for name in ['review.md','receipt.json','output-manifest.json','SEAL.json','finalize.py']:shutil.copy2(A/name,history/name)
s=(A/'review.md').read_text()
changes={'page1232':'page 1232','page1243':'page 1243','page1252':'page 1252','SHA256027':'SHA256 027','All474':'All 474','and839':'and 839','All834':'All 834','remain:827':'remain: 827',"BT07's47":"BT07's 47",'SHA2561b':'SHA256 1b',"OT06's36":"OT06's 36",'SHA256d61':'SHA256 d61','and120':'and 120',"proposal's574":"proposal's 574",'and475-input/118-preparation':'and 475-input/118-preparation','same45':'same 45','other43':'other 43','has34':'has 34','and11':'and 11','partition7':'partition 7','OFF +0':'OFF + 0','qualified +61':'qualified + 61','reviewed +22':'reviewed + 22','is4/0':'is 4/0','SCIP3/0':'SCIP 3/0','Measured26topics/47assessments/13ON34OFF/69matrix80ledger':'Measured 26 topics, 47 assessments, 13 ON/34 OFF, 69 matrix records and 80 ledger rows',"BT11/DC02's32":"BT11/DC02's 32",'every30':'every 30','on1237':'on 1237','than1238':'than 1238','on1246':'on 1246','than1247':'than 1247','All3,698':'All 3,698','and74':'and 74','all476':'all 476'}
for a,b in changes.items():s=s.replace(a,b)
(A/'review.md').write_text(s)
p=A/'incidents.md';p.write_text(p.read_text()+'\nA first completed review candidate contained a few missing spaces in numeric prose. Only my review wording was polished; the original review, receipt, manifest, seal and finalizer remain in history/prose-spacing-r1. Scope, checks, findings and all frozen report/scientific bytes are unchanged.\n')
r=load(A/'receipt.json');r['review_md_sha256']=h(A/'review.md');r['created_UTC']=datetime.datetime.now(datetime.timezone.utc).isoformat();r['prior_review_candidate_preserved']='history/prose-spacing-r1';dump(A/'receipt.json',r)
bind=load(A/'source-PDF-binding.json');assert h(R/'report/main.pdf')==bind['PDF']['sha256']
for f,x in bind['frozen_controls'].items():assert h(D/f)==x['sha256']
for f,x in bind['actual_inputs'].items():assert h(R/f)==x['sha256']
staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only','-z']).decode().split('\0'))
for f,x in load(B/'preserved-worktree.json')['files'].items():assert h(R/f)==x and f not in staged
files={str(p.relative_to(A)):{'bytes':p.stat().st_size,'sha256':h(p),'mode':stat.S_IMODE(p.stat().st_mode),'mtime_ns':p.stat().st_mtime_ns} for p in sorted(A.rglob('*')) if p.is_file() and str(p.relative_to(A)) not in ['output-manifest.json','SEAL.json']}
dump(A/'output-manifest.json',{'schema':1,'scope':'Every retained review output including first prose candidate; two root terminal acyclic controls excluded.','files':files,'exact_controls_outside_manifest':['output-manifest.json','SEAL.json']})
dump(A/'SEAL.json',{'status':'SEALED_COMPLETE_AFFECTED_ACTUAL_REVIEW_PASS','manifest_sha256':h(A/'output-manifest.json'),'receipt_sha256':h(A/'receipt.json'),'members':len(files),'full_scope':True,'whole_report_review':False,'source_PDF_unchanged':True,'protected_exact_UNSTAGED':476,'no_new_native_SOURCE_DATA_or_release_vote':True})
for f,x in files.items():assert h(A/f)==x['sha256'] and (A/f).stat().st_size==x['bytes']
assert {str(p.relative_to(A)) for p in A.rglob('*') if p.is_file()}==set(files)|{'output-manifest.json','SEAL.json'}
print(json.dumps({'status':'PASS_FINAL','members':len(files),'receipt_sha256':h(A/'receipt.json'),'manifest_sha256':h(A/'output-manifest.json'),'seal_sha256':h(A/'SEAL.json'),'checks':3772,'all60pages_viewed':True}))
