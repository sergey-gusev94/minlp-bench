from pathlib import Path
import hashlib,json,subprocess,datetime
out=Path(__file__).parent
head='b8c685459b693ee67a720fa1a120145a91cde758';base='ef4ab0d18d430cbd432eee2e9b21202f4dbea30c'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(name,value):(out/name).write_text(json.dumps(value,indent=2,sort_keys=True)+'\n')
# Final readable destinations point to final receipts/maps; historical versions stay retained.
p=out/'implementation.md';p.write_text(p.read_text().replace('`source.diff`','`source-r4.diff`').replace('preservation-final.json','preservation-final-r4.json'))
research=Path('/home/sgusev/work/minlp-theory-speed-20261030/diagnostics/discopt-st-miqp3-owner-closure-20261031')
refs=['SEAL.json','report-ready.tex','source-plan.md','edge-ledger.json','cost-ledger.json','development.md','reviews/scoped-owner/review-r2.md','reviews/scoped-owner/receipt-r2.json']
write('input-bindings.json',{str(research/f):sha(research/f) for f in refs})
assert sha(research/'SEAL.json')=='1b1bcd49baa6c0661d7979693eaddfb25582dd36617e343841132da930fd96ec'
assert sha(out/'inputs/enclosing-deadline-RELEASE-r2.md')=='68402af708f4430f6edd035cd01ae64c887ad82a8a5c38a1f0c6066633fafc7b'
assert sha(out/'inputs/ROOT-release.json')=='1d6eb5c91fc2691cfeae3862e0529894ec343691b66fe0ef3a62312ef5755d16'
assert sha(out/'inputs/ROOT-isolation-override.json')=='4997c4b27a462e68bd29a1b75d3a694a58bb8ecc1b3a063a3b9421785659f17d'
reviews=[]
for name in ['one','two']:
 p=out/'reviews'/name/'receipt-r4.json';r=json.loads(p.read_text());assert r['head']==head and r['base']==base;assert r['verdict']=='SOURCE PASS' and r['unconditional'];assert not r.get('required_findings') and not r.get('conditions');reviews.append({'path':str(p.relative_to(out)),'sha256':sha(p),'reviewer':r['reviewer'],'verdict':r['verdict']})
remote=json.loads((out/'remote-publication-r4.json').read_text());assert remote['headRefOid']==head and remote['baseRefOid']==base and remote['state']=='OPEN' and remote['mergedAt'] is None;assert remote['body']==(out/'pr-body.md').read_text()
runtime=json.loads((out/'runtime-map-r4.json').read_text());assert runtime['head']==head and len(runtime['source'])==9
pres=json.loads((out/'preservation-final-r4.json').read_text());assert pres['protected']=={'count':476,'exact':True,'unstaged':True};assert pres['implementation_branch_head']==head
# Large artifacts stay private and are bound through this content inventory.
heavy=['venv','cargo-target','runtime','base-runtime','wheels-base','wheels-final','wheels-r3','wheels-r4']
inventory={}
for dirname in heavy:
 for p in sorted((out/dirname).rglob('*')):
  if p.is_symlink():inventory[str(p.relative_to(out))]={'symlink':str(p.readlink())}
  elif p.is_file():inventory[str(p.relative_to(out))]={'bytes':p.stat().st_size,'sha256':sha(p)}
write('heavy-artifact-inventory.json',{'private':True,'portability':'Linux x86_64; dependency/build caches not independently portable','files':inventory})
# No self-reference: manifest -> payload; ready -> manifest; SEAL -> ready.
exclude={'manifest.json','ready.json','SEAL.json'}
files={}
for p in sorted(out.rglob('*')):
 if not p.is_file() or p.relative_to(out).parts[0] in heavy or p.parent==out and p.name in exclude:continue
 files[str(p.relative_to(out))]={'bytes':p.stat().st_size,'sha256':sha(p)}
write('manifest.json',{'schema':'enclosing-deadline-payload/v1','head':head,'excludes':['manifest.json','ready.json','SEAL.json'],'heavy_artifacts_bound_by':'heavy-artifact-inventory.json','files':files})
write('ready.json',{'schema':'enclosing-deadline-ready/v1','source_ready':True,'report_ready_component':True,'status':'SOURCE_READY_UNMERGED','base':base,'head':head,'branch':'fix/miqp-enclosing-deadline-20261031-r2','PR':remote['url'],'PR_open':True,'PR_merged':False,'PR_base_branch':'fix/certified-affine-source-r2','remote_checks_snapshot':remote['statusCheckRollup'],'two_unconditional_complete_changed_source_reviews':reviews,'final_focused_tests':{'passed':145,'skipped':2,'new_deadline_cases':27,'log':'wheel-tests-r4.log'},'other_controls':{'existing_recovery':8,'focused_smoke':2,'fresh_native_guards':2},'preservation':'preservation-final-r4.json','manifest_sha256':sha(out/'manifest.json'),'runtime_map_sha256':sha(out/'runtime-map-r4.json'),'Model_MIQP_suspended':True,'both_feature_holds_remain':True,'activation_qualified':False,'performance_qualified':False,'DATA_qualified':False,'combined_sibling_qualified':False,'ROOT_acceptance':False,'all_reviewers_and_native_test_processes_complete':True,'no_watch_or_merge':True,'limitations':['soft deadlines cannot preempt opaque backends or setup','Linux x86_64 module/binding qualification only','six legacy Model-route failures reproduce at exact base; full smoke/adversarial corpus gates not run under release prohibition','source readiness does not restore an inactive route or establish completion/speed']})
write('SEAL.json',{'schema':'enclosing-deadline-seal/v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'head':head,'manifest_sha256':sha(out/'manifest.json'),'ready_sha256':sha(out/'ready.json'),'acyclic_order':['payload and heavy inventory','manifest.json','ready.json','SEAL.json']})
# Independent final readback of both levels and every small payload hash.
m=json.loads((out/'manifest.json').read_text());assert all(sha(out/name)==value['sha256'] for name,value in m['files'].items());seal=json.loads((out/'SEAL.json').read_text());assert seal['ready_sha256']==sha(out/'ready.json');assert json.loads((out/'ready.json').read_text())['manifest_sha256']==sha(out/'manifest.json')
print(json.dumps({'head':head,'PR':remote['url'],'payload_files':len(files),'heavy_files':len(inventory),'ready_sha256':sha(out/'ready.json'),'seal_sha256':sha(out/'SEAL.json'),'verified':True}))
