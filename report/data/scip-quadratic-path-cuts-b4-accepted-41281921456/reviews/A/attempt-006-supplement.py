from pathlib import Path
import json,hashlib,csv,io,re,datetime,os,subprocess
O=Path(__file__).parent;S=O.parent/'DATA-intake-quadratic-path-cuts';F=O.parent.parent;D=O/'attempt-006-supplement';D.mkdir(exist_ok=False)
checks={};details={}
def h(b):return hashlib.sha256(b).hexdigest()
def read(p):return json.loads(p.read_bytes())
def put(n,j):
 with (D/n).open('x') as f:json.dump(j,f,indent=2);f.write('\n')
raw=(S/'attempt-006-safe-extraction/benchmark/results.jsonl').read_bytes();records=list(map(json.loads,raw.splitlines()));R={(r['name'],r['arm']):r for r in records};P=[json.loads(x) for x in (O/'attempt-003-independent/all-pairs.jsonl').read_bytes().splitlines()];by={p['name']:p for p in P}
views=read(O/'attempt-003-independent/views.json');q=read(O/'attempt-003-independent/quality.json')
def lex(s):return json.loads(s,parse_float=lambda s:{'raw_float_token':s})
lexemes=[{'line':i,'object_with_float_lexemes':lex(l)} for i,l in enumerate(raw.splitlines(),1)]
checks['every_float_lexeme']=lexemes==[json.loads(l) for l in (S/'attempt-010-supplement/raw-float-lexemes.jsonl').read_bytes().splitlines()]
can=read(S/'attempt-010-supplement/canaries.json');errors=[]
for c in can:
 p=by[c['name']]
 for a in ('BASE','CAND'):
  original=R[c['name'],a.lower()];embedded=c['arms'][a]
  if any(embedded.get(k)!=v for k,v in original.items()) or embedded['output_tail_present']!=('output_tail' in original):errors.append((c['name'],a))
 if c['tail_exact_equal']!=(R[c['name'],'base'].get('output_tail')==R[c['name'],'cand'].get('output_tail')):errors.append((c['name'],'tail equality'))
checks['every_canary_original']=not errors and {c['name'] for c in can}=={p['name'] for p in P if p['BASE_class'] in ('wrong','error') or p['CAND_class'] in ('wrong','error') or p['BASE']['killed'] or p['CAND']['killed']}
put('canary-check.json',{'count':len(can),'errors':errors,'raw_tails':{a:{r['name']:r['output_tail'] for r in records if r['arm']==a and 'output_tail' in r} for a in ('base','cand')}})
# Reconcile human-readable direction lists against every independently derived quality context.
text=(S/'attempt-010-supplement/quality-directions.md').read_text();direction_checks={}
for key,v in q.items():
 part=text.split('## '+key+'\n',1)[1].split('\n## ',1)[0]
 direction_checks[key]=all(', '.join(v[label+'_adverse_names'])+'.' in part and json.dumps(v[label+'_change']) in part and json.dumps(v[label+'_availability']) in part for label in ('incumbent','bound')) and ', '.join(v['adverse_union'])+'.' in part
checks['all_readable_quality_directions']=all(direction_checks.values());details['direction_checks']=direction_checks
# All old population index rows, not only the expanded successor tables.
for group in ('full','cohort','complement'):
 pp=[p for p in P if group=='full' or p['cohort']==(group=='cohort')]
 expected=['|'+p['name']+'|'+p['BASE_class']+'/'+p['CAND_class']+'|'+str(p['BASE']['wall'])+'/'+str(p['CAND']['wall'])+'|'+str(p['BASE']['nodes'])+'/'+str(p['CAND']['nodes'])+'|'+p['incumbent_change']+'|'+p['bound_change']+'|' for p in pp]
 checks[group+'_old_index_rows']=expected==(S/'attempt-009-calculation/tables'/f'{group}-endpoints.md').read_text().splitlines()[2:]
# Actual endpoint clocks retain available denominators and null CPU, never fill absent values.
clock={}
for group in ('full','cohort','complement'):
 ns=[p['name'] for p in P if group=='full' or p['cohort']==(group=='cohort')];clock[group]={}
 for a in ('base','cand'):
  clock[group][a]={}
  for field in ('wall','solver_time','cpu'):
   vv=[R[n,a][field] for n in ns if field in R[n,a] and R[n,a][field] is not None];clock[group][a][field]={'available':len(vv),'null':sum(R[n,a].get(field) is None and field in R[n,a] for n in ns),'absent':sum(field not in R[n,a] for n in ns),'mean':sum(vv)/len(vv) if vv else None,'sum':sum(vv) if vv else None}
put('uncapped-clocks.json',clock)
# Original report's complete non-instance numerical content, independently selected from raw ordering.
report=(S/'attempt-006-safe-extraction/benchmark/report.md').read_text();expected=[];full=views['full/raw']
for cl,counts in full['classes'].items():expected.append(f'| {cl} | {counts[0]} | {counts[1]} |')
for p in P:
 if 'wrong' in (p['BASE_class'],p['CAND_class']):
  pieces=[p['name']]+[f"{p[a+'_class']}: {p[a]['status']}, obj {p[a]['objective']}, bound {p[a]['bound']}" for a in ('BASE','CAND')]+[p['reference']['primalbound']+' / '+p['reference']['dualbound']];expected.append('| '+' | '.join(pieces)+' |')
common=full['common_finished'];ranked=sorted(common,key=lambda n:(R[n,'cand']['wall']+1)/(R[n,'base']['wall']+1))
for label,ns,test in [('speedups',ranked[:8],lambda x:x<.9),('slowdowns',ranked[::-1][:8],lambda x:x>1.1)]:
 ss=[f"{n} ({R[n,'base']['wall']:.1f} → {R[n,'cand']['wall']:.1f} s)" for n in ns if test((R[n,'cand']['wall']+1)/(R[n,'base']['wall']+1))];expected.append('- Largest '+label+': '+(', '.join(ss) or 'none'))
m=full['common_finished_time'];expected.append(f"- Finished by both ({len(common)}): {m['BASE_SGM']:.2f} s → {m['CAND_SGM']:.2f} s, ratio **{m['SGM_ratio']:.3f}**")
v=q['full/paired-limit']
expected.append(f"{v['n']} instances, {v['with_reference_primal']} of them with a reference feasible value.")
for field,label in [('final_gap','Mean final gap'),('primal_reference_gap','Mean primal gap to reference'),('dual_reference_primal_gap','Mean dual gap to reference')]:expected.append(f"| {label} | {v[field]['base']['mean']:.4f} | {v[field]['cand']['mean']:.4f} |")
checks['original_report_remaining_numerics']=all(l in report.splitlines() for l in expected);details['report_expected']=expected
# Validate reference pin and all exact actual self freeze bindings without editing historical flags.
reference=S/'attempt-008-custody/self-archive-members/inputs/instancedata.csv';pin=S/'attempt-014-completeness/pinned-minlplib.sha256'
env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
g=subprocess.run(['git','--no-optional-locks','-C','/home/sgusev/repo/minlp-bench','show','255831890a6a446257916e8f9e2df039976a9456:data/minlplib.sha256'],env=env,capture_output=True)
checks['reference_pin']=g.returncode==0 and g.stdout==pin.read_bytes() and h(reference.read_bytes()) in pin.read_text()
freeze=read(S/'attempt-015-finalization/accepted-self-authority/ROOT-freeze-authority.json');accepted=[]
for _,v in freeze['evidence'].items():
 p=Path('/home/sgusev/worktrees/minlp-campaign-report')/v['path'];accepted.append({'path':str(p),'expected':v['sha256'],'actual':h(p.read_bytes())})
for v in freeze['data_reviews']:
 p=Path('/home/sgusev/worktrees/minlp-campaign-report')/v['path'];accepted.append({'path':str(p),'expected':v['sha256'],'actual':h(p.read_bytes())})
checks['actual_freeze_reuse']=freeze['baseline_frozen'] and all(x['actual']==x['expected'] for x in accepted) and h((S/'attempt-008-custody/self/actual-frozen-receipt.json').read_bytes())=='05f5b452a5f33cb6ee781991a3a63f03d562634a9bd0ab0dd185881967d1b681'
details['freeze_bindings']=accepted
run=read(S/'attempt-006-safe-extraction/benchmark/run.json');request=read(S/'attempt-015-finalization/publication/dispatch-request.json');root=read(S/'attempt-008-custody/authority/quadratic-path-cuts.json');jobs=read(S/'attempt-003-jobs/body');cat=read(S/'attempt-002-artifact-catalog/body')
checks['profile']=all(run[k]==v for k,v in {'solver':'scip','set':'full','time_limit':60.,'memory_mb':16000,'workers':24,'cpus':None,'shift':1.,'bench_commit':'255831890a6a446257916e8f9e2df039976a9456','results_recipe':'ec76801e5129'}.items()) and run['arms']['base']['sha']=='b4a481d944097755c652877421d4d40ba043f3fa' and run['arms']['base']['opts']=={} and run['arms']['cand']['sha']=='15e2f70100d06a7789e16d08263f157efb90b3d9' and run['arms']['cand']['opts']=={'separating/pathcuts/enabled':'TRUE'}
checks['request_harness_root_job_catalog']=request['ref']=='bench/measurement-25583189' and request['inputs']['candidate']==run['arms']['cand']['sha'] and root['id']==41281921456 and root['head_sha']==run['bench_commit'] and root['status']=='completed' and root['conclusion']=='success' and jobs['jobs'][0]['run_id']==41281921456 and cat['artifacts'][0]['workflow_run']['id']==41281921456
details['chronology']={'ROOT_run':{k:root[k] for k in ('id','head_sha','run_attempt','created_at','updated_at','run_started_at')},'jobs':jobs,'catalog':cat,'host_naive':{k:run[k] for k in ('started','finished')},'timestamp_policy':'No host timezone/fold conversion. API job/artifact and step UTC clocks remain distinct; wall is monotonic duration.'}
# Sealed recovery inventory must equal all original archive members.
rr=read(O/'attempt-005-provenance/recovery-members.json');inv=read(S/'attempt-015-finalization/RECOVERY-INVENTORY.json');members={r['name']:{'bytes':r['bytes'],'sha256':r['sha256']} for r in rr['members']}
checks['recovery_inventory']=members==inv
# Current PDF readback, links and all numeric table rows, separate from author render/inspection claims.
fresh=(O/'attempt-002-pdf/chapter.txt').read_bytes();checks['fresh_PDF_text_exact']=fresh==(S/'attempt-013-report-build/chapter.txt').read_bytes();checks['PDF_pages']=fresh.count(b'\x0c')==10
tex=(S/'attempt-013-report-build/report-ready.tex').read_text();links=re.findall(r'\\href\{([^}]+)\}',tex);details['links']=[{'target':p,'resolved':str((S/'attempt-013-report-build'/p).resolve()),'exists':(S/'attempt-013-report-build'/p).exists()} for p in links];checks['all_links_exist']=all(x['exists'] for x in details['links'])
expected_rows=[]
for group in ('full','cohort','complement'):
 for mode,fields in [('raw',['BASE_mean','CAND_mean','BASE_SGM','CAND_SGM','SGM_ratio']),('originalCSV',['BASE_SGM','CAND_SGM','SGM_ratio'])]:
  v=views[group+'/'+mode]['all_charged'];expected_rows.append(group+' & '+' & '.join(format(v[k],'.6f') for k in fields)+r'\\')
 v=views[group+'/raw']['common_finished_time'];expected_rows.append(group+' & '+str(v['n'])+' & '+' & '.join(format(v[k],'.6f') for k in ('BASE_mean','CAND_mean','BASE_SGM','CAND_SGM','SGM_ratio'))+r'\\')
 for context in ('all','paired-limit','neither-finished'):
  v=q[group+'/'+context];expected_rows.append(group+'/'+context+' & '+str(v['n'])+' & '+' & '.join('/'.join(str(v[label+'_change'][k]) for k in ('better','worse','same','missing')) for label in ('incumbent','bound'))+r'\\')
 for field,label in [('final_gap','final'),('primal_reference_gap','primal/ref-primal'),('dual_reference_primal_gap','dual/ref-primal'),('supplemental_dual_reference_dual_gap','dual/ref-dual (supp.)')]:
  v=q[group+'/paired-limit'][field];expected_rows.append(group+' & '+label+' & '+str(v['base']['n'])+' & '+format(v['base']['mean'],'.6f')+' & '+format(v['cand']['mean'],'.6f')+r'\\')
checks['every_displayed_time_quality_gap_table_row']=all(x in tex for x in expected_rows);details['table_expected']=expected_rows
details['build_log_flags']=[l for l in (S/'attempt-013-report-build/chapter.log').read_text().splitlines() if any(k in l for k in ('Overfull','Underfull','Warning','undefined'))]
checks['no_overflow_or_undefined']=not any('Overfull' in l or 'undefined' in l for l in details['build_log_flags'])
put('checks.json',{'checks':checks,'false_checks':[k for k,v in checks.items() if not v],'details':details,'UTC':datetime.datetime.now(datetime.timezone.utc).isoformat()})
print(json.dumps({'checks':checks,'false_checks':[k for k,v in checks.items() if not v],'build_log_flags':details['build_log_flags']},indent=2))
