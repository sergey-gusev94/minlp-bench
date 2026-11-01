from pathlib import Path
import json,hashlib,collections,re,csv,math
A=Path(__file__).parent;O=A.parent;I=O/'attempt-008-custody';C=O/'attempt-009-calculation';S=O.parents[2];F=O.parents[1];W=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report/report');inputs={}
def read(p):
 p=Path(p);b=p.read_bytes();inputs[str(p)]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)};return b
def save(n,x):
 with (A/n).open('x') as f:json.dump(x,f,indent=2);f.write('\n')
source=read(W/'quadratic-path-cuts/scip/release-35233f68/census.py');(A/'original-census.py.data').write_bytes(source)
j=json.loads(read(I/'census.json'));leads=[r['name'] for r in j['instances'] if r['raw_square_count']>=4 or r['bounds_ignored_example_path']];original=read(I/'prospective.txt');reconstructed=''.join(n+'\n' for n in leads).encode();expected='eec531a6cc5e783f4cbe8c5f06347928ed0e1919a4d628b3aa1b7e3b160a5e14'
checks={'cohort_original_canonicalization':original==reconstructed and hashlib.sha256(reconstructed).hexdigest()==expected,'count':len(leads),'initial_failed_assumptions_retained':'attempt-009-calculation/checks.json (census is full1609; original writer emits selected leads with final LF)','original_canonicalization':'census.py lines 65-67: selected names in original full order, name + LF for each lead; actual bytes coincide with retained prospective.txt, not assumed from recorded digest.'};save('cohort-correction.json',checks)
# Verify full author and adverse manifests against genuine retained file paths.
manifest_results=[];dependency_mapping={}
for p in [S/'parallel-topics-20261031/quadratic-path-cuts/local/manifest.json',W/'quadratic-path-cuts/scip/release-35233f68/final-investigation-manifest.json']:
 m=json.loads(read(p));items=m['files'];bad=[];missing=[]
 for n,v in items.items():
  q=Path(n) if Path(n).is_absolute() else p.parent/n;expected=v['sha256'] if isinstance(v,dict) else v
  if not q.exists():missing.append(str(q));continue
  data=read(q);actual=hashlib.sha256(data).hexdigest();dependency_mapping[str(q)]={'sha256':actual,'bytes':len(data),'expected':expected}
  if actual!=expected:bad.append(str(q))
 manifest_results.append({'manifest':str(p),'count':len(items),'mismatches':bad,'missing':missing})
save('manifest-reconciliation.json',manifest_results)
# ROOT release binds exact two reused source reviews and ordinary-build checksum inventory.
release=json.loads(read(F/'ROOT-two-more-SCIP-release.json'));rec=next(r for r in release['records'] if r['feature']=='quadratic-path-cuts');authority=[]
for review in rec['SOURCE_reviews_reused']:
 for key,shakey in [('review','review_sha256'),('receipt','receipt_sha256'),('full_review_json','review_json_sha256')]:
  p=Path(review[key]);b=read(p);authority.append({'path':str(p),'equal':hashlib.sha256(b).hexdigest()==review[shakey]})
p=Path(rec['ordinary_manifest']['path']);b=read(p);authority.append({'path':str(p),'equal':hashlib.sha256(b).hexdigest()==rec['ordinary_manifest']['sha256']})
bad=[];count=0
for line in b.decode().splitlines():
 if not line:continue
 digest,n=line.split(None,1);n=n.lstrip('*');q=Path(n) if Path(n).is_absolute() else p.parent/n
 if not q.is_file():bad.append({'path':str(q),'missing':True});continue
 data=read(q);count+=1
 if hashlib.sha256(data).hexdigest()!=digest:bad.append({'path':str(q),'hash_mismatch':True})
save('authority-checks.json',{'ROOT_release_bindings':authority,'ordinary_checksum_files':count,'ordinary_failures':bad})
# All raw numeric tokens retained independently, strict object key and schema readers.
raw=read(O/'attempt-006-safe-extraction/benchmark/results.jsonl');duplicate_keys=[];tokens=[]
def hook(items):
 keys=[k for k,v in items]
 if len(keys)!=len(set(keys)):duplicate_keys.append(keys)
 return dict(items)
for number,line in enumerate(raw.splitlines(),1):
 obj=json.loads(line,object_pairs_hook=hook,parse_float=lambda s: {'raw_float_token':s})
 tokens.append({'line':number,'object_with_float_lexemes':obj})
with (A/'raw-float-lexemes.jsonl').open('x') as f:
 for x in tokens:f.write(json.dumps(x,sort_keys=True)+'\n')
pp=[json.loads(l) for l in read(C/'tables/all-pairs.jsonl').splitlines()];exceptions=[p for p in pp if p['BASE_class'] in ['wrong','error'] or p['CAND_class'] in ['wrong','error'] or p['BASE']['killed'] or p['CAND']['killed']];canaries=[]
for p in exceptions:
 x={'name':p['name'],'cohort':p['cohort'],'BASE_class':p['BASE_class'],'CAND_class':p['CAND_class'],'arms':{}}
 for a in ['BASE','CAND']:
  r=p[a];tail=r.get('output_tail');kind='absent' if tail is None else 'unsupported_reader_tanh' if 'tanh' in tail.lower() else 'LP_error' if 'error in LP solver' in tail else 'reader_or_processing_error' if 'ERROR' in tail or 'error' in tail else 'watchdog_incomplete_tail' if r['killed'] else 'other_tail'
  x['arms'][a]={**r,'tail_kind':kind,'output_tail_present':'output_tail' in r}
 # Normalize ONLY the exact owning run/work path for a separately labeled comparison; originals stay exact.
 b=p['BASE'].get('output_tail');c=p['CAND'].get('output_tail');norm=lambda t:None if t is None else re.sub(r'/runs/\d+-scip-full/work/([^/]+)\.(base|cand)/','/runs/<RUN>/work/\\1.<ARM>/',t)
 x['tail_exact_equal']=b==c;x['tail_equal_after_labeled_run_path_normalization']=norm(b)==norm(c);canaries.append(x)
save('canaries.json',canaries)
qual=json.loads(read(C/'quality.json'));views=json.loads(read(C/'views.json'));counts={g:{'positive_wall_changes':sum(p['wall_delta']>0 for p in pp if g=='full' or p['cohort']==(g=='cohort')),'wall_cost_over5s':sum(p['wall_delta']>5 for p in pp if g=='full' or p['cohort']==(g=='cohort')),'severe_both_ratio2_delta5':sum(p['wall_delta']>5 and p['wall_ratio'] is not None and p['wall_ratio']>2 for p in pp if g=='full' or p['cohort']==(g=='cohort'))} for g in ['full','cohort','complement']}
# No false ON inference due to view iteration order: evaluate complete protocol after all groups exist.
numerical={}
for v in ['raw','originalCSV']:
 full=views['full/'+v];cohort=views['cohort/'+v];net=len(full['gained'])-len(full['lost']);ratio=full['all_charged']['SGM_ratio'];cr=cohort['all_charged']['SGM_ratio']
 numerical[v]={'net_finishes':net,'full_SGM_ratio':ratio,'cohort_SGM_ratio':cr,'ON_numeric_predicate':(net>0 and ratio<=1.01) or (net>=0 and (ratio<=.98 or cr<=.98) and ratio<=1.01),'accuracy_gate_issued':False,'advice':'PRELIMINARY OFF'}
save('supplement-checks.json',{'duplicate_JSON_keys':duplicate_keys,'cohort_corrected':checks['cohort_original_canonicalization'],'source_manifests_rehash':all(not x['mismatches'] and not x['missing'] for x in manifest_results),'ROOT_bindings_rehash':all(x['equal'] for x in authority),'ordinary_checksum_inventory_rehash':not bad,'cost_counts':counts,'numerical_protocol':numerical,'all_pair_quality_denominators':{k:v['n'] for k,v in qual.items()},'all_remaining_original_calculator_checks_true':all(v for k,v in json.loads(read(C/'checks.json'))['checks'].items() if k not in ['cohort_census_order','cohort_recorded_canonicalization']),'remaining_identity_accuracy_defects':[],'unaccepted':True})
# Tables with adverse availability directions and gaps remain complete, plus a readable named index.
with (A/'quality-directions.md').open('x') as f:
 for k,q in qual.items():
  f.write('\n## '+k+'\n\nPopulation '+str(q['n'])+'.\n\n')
  for field in ['incumbent','bound']:
   f.write(field+': '+json.dumps(q[field+'_change'])+'; availability '+json.dumps(q[field+'_availability'])+'.\n\nAdverse names: '+', '.join(q[field+'_adverse_names'])+'.\n\n')
  f.write('Adverse overlap: '+', '.join(q['adverse_overlap'])+'. Union: '+', '.join(q['adverse_union'])+'.\n')
save('DEPENDENCY-MAPPING.json',dependency_mapping);save('INPUT-MANIFEST.json',inputs)
print(json.dumps(json.loads((A/'supplement-checks.json').read_text()),indent=2))
