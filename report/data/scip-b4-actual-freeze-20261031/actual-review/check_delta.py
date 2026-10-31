"""Fresh administrative read-only checks for the actual freeze/report delta."""
import pathlib,json,hashlib,csv,io,tarfile,subprocess,datetime,email.utils,re,sys
sys.dont_write_bytecode=True
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030');S=B/'baseline-resume-20261031';P=R/'report/data/scip-b4-actual-freeze-20261031';O=P/'actual-review'
h=lambda b:hashlib.sha256(b).hexdigest();j=lambda p:json.loads(p.read_bytes());checks=[]
def ck(value,name):
 if not value:raise AssertionError(name)
 checks.append(name)
def bind(ref):
 p=pathlib.Path(ref['path']);p=p if p.is_absolute() else R/p;ck(h(p.read_bytes())==ref['sha256'],'bound '+str(p));return p
manifest=P/'actual-review-inputs.json';initial=manifest.read_bytes();inputs=j(manifest)
ck(h((S/'scip-freeze-publish-queue-20261031/TASK.md').read_bytes())=='380ec39e8195dfd02b10c53c880e8a58fe80bff7bd7002c74a1b6744c6a36f9d','task authority')
for p,d in inputs['files'].items():ck(h((R/p).read_bytes())==d['sha256'] and (R/p).stat().st_size==d['bytes'],'actual input '+p)
mp=j(P/'preliminary-input-map.json');bind(mp['review_input_manifest']);frame=j(bind(mp['review_input_manifest']));snap=mp['changed_input_snapshots']
for p,d in frame['files'].items():
 q=bind(snap[p]['snapshot']) if p in snap else R/p;ck(h(q.read_bytes())==d['sha256'],'prior complete DATA input reproducible '+p)
ck(h((P/'preliminary-inputs/report/main.pdf').read_bytes())=='c2cf7fd3205eba2496ca5d0e6b7a1d0e53a6209bd46b0ea84bc250538c332e97','prior PDF exact')
protected=j(B/'preserved-worktree.json')['files'];staged=set(subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only']).decode().splitlines())
for p,sha in protected.items():ck(h((R/p).read_bytes())==sha and p not in staged,'protected exact unstaged '+p)
adopt=j(P/'ROOT-adoption-decision.json');ck(h((P/'ROOT-adoption-decision.json').read_bytes())=='25417fb7d8e7e2a20808fcc388c348175a68dc6b0db39dadadd873a53e9cf6dd','exact independent ROOT decision')
ck(adopt['actual_freeze_authorized'] and adopt['DATA_accepted'] and adopt['own_BASE_origin_accepted'] and adopt['self_started_after_move'],'ROOT actual release authorizations')
receipt=j(P/'actual-frozen-receipt.json');auth=j(P/'ROOT-freeze-authority.json');identity={k:receipt[k] for k in ['solver','commit','annotated_tag','self_run','profile']}
ck(identity==adopt['identity']==auth['identity'],'shared exact identity/profile')
ck(receipt['evidence']==auth['evidence']==adopt['evidence'],'seven exact evidence frame')
ck(set(receipt['evidence'])=={'run.json','summary.json','instances.csv','report.md','results.jsonl','own-base.json','self-noise.json'},'seven evidence roles')
for ref in receipt['evidence'].values():bind(ref)
ck(receipt['ROOT_authority_sha256']==h((P/'ROOT-freeze-authority.json').read_bytes()),'freeze binds current ROOT envelope')
ck(auth['data_reviews']==adopt['official_DATA_reviews'],'original two official DATA receipts reused')
reviewers=[]
for ref in auth['data_reviews']:
 d=j(bind(ref));ck(d['identity']==identity and d['evidence']==receipt['evidence'] and d['complete'] and d['verdict']=='PASS' and d['scope']=='complete-official-DATA','genuine complete DATA receipt matches identity');reviewers.append(d['reviewer_id'])
ck(len(set(reviewers))==2,'two distinct DATA reviewer identities')
move=j(bind(receipt['moved_receipt']));ck(receipt['moved_receipt']==auth['moved_receipt'],'exact original moved receipt')
parse=lambda s:datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
ck(parse(move['recorded_UTC'])<parse(adopt['accepted_UTC'])<=parse(auth['accepted_UTC'])<=parse(receipt['recorded_UTC']),'actual ROOT/freeze chronology')
ck(auth['chronology']==adopt['chronology'] and parse(auth['chronology']['self_workflow_started_UTC'])>parse(auth['chronology']['move_recorded_UTC']),'real self-after-move attestation without host conversion')
remote=receipt['remote_after'];ck(remote['refs/tags/baseline']==identity['annotated_tag'] and remote['refs/tags/baseline^{}']==remote['refs/heads/baseline/corrected-20261031']==identity['commit'],'actual current refs')
oldledger=(P/'preliminary-inputs/report/decisions.csv').read_bytes();ledger=(R/'report/decisions.csv').read_bytes();oldrows=list(csv.DictReader(io.StringIO(oldledger.decode())));rows=list(csv.DictReader(io.StringIO(ledger.decode())));ck(len(oldrows)==81 and len(rows)==82 and ledger.startswith(oldledger),'byte-exact81 ledger prefix plus exactly one row')
last=rows[-1];ck(last['baseline']=='' and last['runs']=='41243606306' and last['commit']==identity['commit'] and last['outcome']=='frozen' and last['kind']=='baseline','actual empty-baseline frozen row81')
old_desc=j(P/'preliminary-inputs/report/data/source-history/baseline-events.json');desc=j(R/'report/data/source-history/baseline-events.json');ck(len(desc['events'])==2 and desc['events'][0]==old_desc['events'][0],'descriptor appends one event')
ck(desc['events'][1]['ledger_index']==81 and desc['events'][1]['ledger_sha256']==h(json.dumps(last,sort_keys=True,separators=(',',':'),allow_nan=False).encode()),'canonical final row hash/index')
for role in ['receipt','authority']:bind(desc['events'][1][role])
oldtool=(P/'preliminary-inputs/report/tools/source_history.py').read_bytes();tool=(R/'report/tools/source_history.py').read_bytes();pin=h((R/'report/data/source-history/baseline-events.json').read_bytes());ck(h(oldtool)=='1765dfbae707bf4cedbfbea38500038f03cf8a9cd08dd2a1ed9627ab4cd0d36c' and tool==oldtool.replace(b'7127b92a60f1a498a4032f6c95b47c489a0baf68ec89fc0d25ed6e04dd437c0d',pin.encode()),'accepted tooling changes only independent pin literal')
sys.path.insert(0,str(R/'report/tools'));import source_history
c=source_history.load_history(R/'report');ck((len(c['matrix']),len(c['ledger']),len(c['current_decisions']),c['baseline_events'])==(69,82,51,2) and c['baseline_context']['scip']['frozen'] is True,'current production metadata69/82/51/2 frozen=true')
# Archive byte verification, not execution or scientific recomputation.
arc=tarfile.open(P/'publication-dispatch-evidence.tar.gz');arcfiles={m.name.removeprefix('release/'):arc.extractfile(m).read() for m in arc.getmembers() if m.isfile()};aman=j(P/'publication-dispatch-archive-manifest.json')['files'];ck(set(arcfiles)==set(aman),'release archive exact member set')
for name,data in arcfiles.items():ck(h(data)==aman[name]['sha256'] and len(data)==aman[name]['bytes'],'archive member '+name)
queue=j(P/'six-publication-dispatch-receipts.json');ck([q['feature'] for q in queue]==['boolean-lowreach','grid-counts','binary-aliases','integer-quadratic','integer-energy','reflection-rescue'],'priority publication/dispatch order')
ck(len({q['run_id'] for q in queue})==6,'six unique workflow run IDs')
qoriginal=j(S/'more-preparations-actual-integration/prospective-priority-queue.json')['rows'];retention=j(P/'old-source-remote-retention.json');details=[]
for q in queue:
 f=q['feature'];plan=json.loads(arcfiles[f+'-plan.json']);old=next(x for x in qoriginal if x['feature']==f);ck(q['published_head']==old['local_prepared_head']==plan['local_prepared_head'],'exact allowed final head '+f)
 ck(plan['original_cohort_count']==old['original_cohort_count'] and plan['option']==old['option'] and plan['default'] is False,'unchanged cohort/option/default '+f)
 bind(plan['ready_binding'])
 for ref in plan['SOURCE_passes']:
  sr=j(bind(ref));ck(q['published_head'] in json.dumps(sr),'existing final SOURCE evidence at exact head '+f)
 for ref in plan['verified_ready_evidence']:bind(ref)
 ck(q['request']==old['prospective_request']==json.loads(arcfiles[f+'-request.json']),'exact qualified workflow request '+f)
 ck(q['request']['ref']=='bench/measurement-25583189' and q['request']['inputs']['fresh_base'] is False and q['request']['inputs']['base_opts']=='' and q['request']['inputs']['cpus']=='','approved pinned runner/options '+f)
 response=arcfiles[f+'-response.http'].decode();ck(response.splitlines()[0].endswith('204 No Content'),'accepted HTTP204 '+f)
 run=json.loads(arcfiles[f+'-run-readback.json']);ck(str(run['id'])==q['run_id'] and run['event']=='workflow_dispatch' and run['head_sha']=='255831890a6a446257916e8f9e2df039976a9456' and run['head_branch']=='bench/measurement-25583189','distinct exact runner identity '+f)
 ds=re.search(r'^Date: (.+)$',response,re.M|re.I);date=email.utils.parsedate_to_datetime(ds.group(1));ck(abs((parse(run['created_at'])-date).total_seconds())<=5,'HTTP date/request/run correlation '+f)
 n=q['PR'].split('/')[-1];before=json.loads(arcfiles[f'pr-{n}-before.json']);after=json.loads(arcfiles[f'pr-{n}-published.json']);ck(before['head']['sha']==plan['old_remote_head'] and before['base']['ref']=='baseline/corrected-20261028','remote immutable old head/base '+f)
 ck(after['head']['sha']==q['published_head'] and after['base']['sha']==identity['commit'] and after['base']['ref']=='baseline/corrected-20261031' and not after['merged'] and after['state']=='open','published remote head/base/unmerged '+f)
 ck(after['body'].rstrip('\n')==arcfiles[f+'-body.md'].decode().rstrip('\n') and 'UNMEASURED' in after['body'] and before['body'] in after['body'],'exact updated PR body preserves historical body '+f)
 ck(retention[f] and all(x.startswith(plan['old_remote_head']+'\t') for x in retention[f]),'old head retained remotely '+f)
 ck(h(arcfiles[f+'-published.diff'])==plan['source_diff_sha256'],'final b4 diff binding '+f)
 details.append({'feature':f,'head':q['published_head'],'cohort':plan['original_cohort_count'],'SOURCE':plan['SOURCE_passes'],'run':q['run_id'],'HTTP':204})
# Ready-string references for Boolean are already in accepted preparation custody;
# bind the small current contract files explicitly without testing the solver.
bo=S/'scip-boolean-preparation';boolean_contracts={}
for name in ['source-binding.json','declaration-and-inputs.json','test-summary.json','build-candidate-binding.json','build-baseline-binding.json','native-probe-binding.json','accepted-external-dependencies.json','MANIFEST.json']:
 p=bo/name;boolean_contracts[name]={'path':str(p),'sha256':h(p.read_bytes())}
for name in ['source-binding.json','test-summary.json','build-candidate-binding.json']:ck(queue[0]['published_head'] in json.dumps(j(bo/name)),'existing qualified Boolean current-head contract '+name)
ck('Ran 23 tests' in (P/'freeze-tests.log').read_text() and (P/'freeze-tests.log').read_text().rstrip().endswith('OK'),'reuse completed23 current freeze tests')
ck(h((R/'report/main.pdf').read_bytes())==j(P/'main-build-validation.json')['PDF_sha256'],'actual final PDF build binding')
ck(manifest.read_bytes()==initial,'input manifest unchanged through independent check')
for p,d in inputs['files'].items():ck(h((R/p).read_bytes())==d['sha256'],'postcheck actual input '+p)
result={'status':'PASS','scope':'Actual freeze/report/publication metadata delta only; no new SOURCE/DATA vote','checks':len(checks),'actual_review_input_sha256':h(initial),'actual_PDF_sha256':h((R/'report/main.pdf').read_bytes()),'prior_DATA_inputs_reproducible':len(frame['files']),'protected476_exact_unstaged':len(protected),'normalization':{'matrix':len(c['matrix']),'ledger':len(c['ledger']),'current_recommendations':len(c['current_decisions']),'baseline_events':c['baseline_events'],'context':c['baseline_context']},'baseline_descriptor_pin':pin,'release_archive_members':len(arcfiles),'six_releases':details,'existing_Boolean_local_contract_bindings':boolean_contracts,'failed_checks':[]}
(O/'metadata-checks.json').write_text(json.dumps(result,indent=2)+'\n');(O/'checks.json').write_text(json.dumps(checks,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ['six_releases','existing_Boolean_local_contract_bindings']},indent=2))
