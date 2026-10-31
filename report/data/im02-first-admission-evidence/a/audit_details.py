import pathlib,json,csv,subprocess,gzip,hashlib,re,math,collections
from fractions import Fraction as Q
O=pathlib.Path(__file__).resolve().parent;W=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');B=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871');T=pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge');P=B.parent
D=W/'report/data/discopt-onehot-transport-floor/41036228871'; audit={x['name']:x for x in json.loads((O/'independent-all1609.json').read_text())};rows={r['instance']:r for r in csv.DictReader((O/'frozen/instances.csv').open())};pros=set((O/'frozen/prospective103.txt').read_text().splitlines());out={}
def sha(b):return hashlib.sha256(b).hexdigest()
def readcsv(p):return list(csv.DictReader(p.open()))
def cell(x):return '' if x is None else str(x)
def git(d):
 b=subprocess.check_output(['git','-C',d['repository'],'show',d['commit']+':'+d['path']]); assert len(b)==d['bytes'] and sha(b)==d['sha256']; assert subprocess.check_output(['git','-C',d['repository'],'rev-parse',d['commit']+':'+d['path']],text=True).strip()==d['git_blob'];return b
refs=json.loads((D/'provenance/measured-source-references.json').read_text())
for d in refs['source_objects']:git(d)
calc=refs['supported_calculator']; assert sha(subprocess.check_output(['git','-C','/home/sgusev/repo/minlp-bench','cat-file','blob','0cfc89fb02c43cf3e1cce9de8c8267222bd5ab43']))=='cf8266b584391db61dbbc8fa6b8d56a3f175ea3cf5da69c2418ffda23089028c'
deps=json.loads(gzip.decompress((D/'provenance/published-dependencies.json.gz').read_bytes())); cache={};omissions=[]
for e in deps['entries']:
 if e['action']=='omit':omissions.append(e);continue
 d=e['reference'];key=(d['repository'],d['commit'],d['path']);b=cache.setdefault(key,None)
 if b is None:b=git(d);cache[key]=b
 assert sha(b)==d['sha256']
 decoded=gzip.decompress(b) if e['encoding']=='gzip' else b
 orig=e['original_entry']; assert sha(decoded)==orig.get('source_sha256',orig.get('sha256')),(key,'decoded original mismatch')
out['transitive_dependencies']={'entries':len(deps['entries']),'unique_references_replayed':len(cache),'original_groups':dict(collections.Counter(e['group'] for e in deps['entries'])),'explicit_omissions':len(omissions)}
mapping=json.loads((D/'provenance/copy-omission-manifest.json').read_text())
for e in mapping['files']:
 if e['action']=='immutable-git-reference':b=git(e['reference'])
 else:
  b=(W/e['destination']).read_bytes()
  if 'payload_sha256' in e:assert sha(b)==e['payload_sha256']
 b=gzip.decompress(b) if e['encoding']=='gzip' else b
 assert sha(b)==e['sha256'] and b==pathlib.Path(e.get('path',e.get('source'))).read_bytes(),(e['relative_path'],e['action'],e.get('encoding'),sha(b),e['sha256'])
out['preparation_reconstruction_entries']=len(mapping['files'])
tm=json.loads((T/'content-manifest.json').read_text());assert (T/'content-manifest.json').read_bytes()==(B/'intake/theory/content-manifest.json').read_bytes()
for e in tm['files']:b=(T/e['path']).read_bytes();assert len(b)==e['bytes'] and sha(b)==e['sha256']
out['original_theory_payloads']=len(tm['files'])
# Check every row and value against the independent raw join, including preserved warning tails.
er=readcsv(D/'tables/full1609-exact-observations.csv');assert len(er)==1609
for r in er:
 n=r['instance'];a=audit[n]
 for k,v in rows[n].items():assert r[k]==v,(n,k)
 for arm in ('base','cand'):
  for k in ['wall','load_time','solver_time','killed','rc','cpu','milp_concurrent_cross','discopt_version','output_tail']:
   assert r[arm+'_'+k+'_raw']==cell(a[arm].get(k)),(n,arm,k)
 assert r['objsense']==a['reference_sense'] and r['prospective103']==str(n in pros)
for r in readcsv(B/'analysis/prospective103-rows.csv'):assert r==rows[r['instance']] and r['instance'] in pros
ql=readcsv(B/'analysis/paired-limit-quality-all.csv');qd=readcsv(B/'analysis/paired-limit-quality-directional.csv');assert len(ql)==1000 and len(qd)==239
for r in ql:
 a=audit[r['instance']];assert a['classes']==['limit','limit']; assert r['incumbent_change']==a['incumbent'].replace('missing_both','missing');assert r['bound_change']==a['bound'].replace('missing_both','missing')
 for arm in ('base','cand'):
  for k in ['objective','bound','nodes','gap']:assert r[arm+'_'+k]==rows[r['instance']][arm+'_'+k]
assert {r['instance'] for r in qd}=={n for n,a in audit.items() if a['classes']==['limit','limit'] and any(a[k] in ['better','worse'] for k in ['incumbent','bound'])}
out['data_checks']={'all_exact_observation_rows':len(er),'paired_limit_rows':len(ql),'directional_rows':len(qd),'any_incumbent_bound_adverse':sum(any(audit[r['instance']][k]=='worse' for k in ['incumbent','bound']) for r in ql)}
census=json.loads((B/'intake/theory/census.json').read_text());leads={r['name'] for r in census['records'] if r['status']=='static_source'}|{'crossdock_15x8'}
leadrows=readcsv(B/'analysis/all-source-leadcases.csv');assert len(leads)==36 and {r['instance'] for r in leadrows}==leads
for r in leadrows:
 for k,v in rows[r['instance']].items():assert r[k]==v
assert set(r['name'] for r in census['records'] if r['status']!='header_outside_scope')==pros
out['static_leads']=36;out['prospective_predeclared_names']=103
# Verify exact two-arm printed value tables, not just the accompanying CSV.
def texcell(s):
 s=re.sub(r'\\(?:seqsplit|path)\{([^{}]*)\}',r'\1',s.strip()); return '' if s=='--' else s
def texrows(p):
 n=None;res=[]
 for line in p.read_text().splitlines():
  if line.startswith('\\path{') or line.startswith(' & cand &'):
   cells=[texcell(x) for x in re.sub(r'\s*\\\\\*?$', '',line).split('&')]
   if cells[0]:n=cells[0]
   res.append((n,cells[1:]))
 return res
tx=texrows(D/'tables/full1609-exact-values.tex');assert len(tx)==3218
for n,c in tx:
 arm,sense,pb,db,obj,bd=c;rr=rows[n];
 assert sense==audit[n]['reference_sense'];assert obj==rr[arm+'_objective'] and bd==rr[arm+'_bound']
 for x,k in [(pb,'ref_primal'),(db,'ref_dual')]:assert x==rr[k] or (x=='' and rr[k].lower() in ('inf','-inf','nan',''))
txq=texrows(D/'tables/paired-limit-directional-exact.tex');assert len(txq)==478
for n,c in txq:
 arm,sense,inc,bd,obj,bnd,gap=c;rr=rows[n];assert obj==rr[arm+'_objective'] and bnd==rr[arm+'_bound'] and gap==rr[arm+'_gap']
 if arm=='base':assert inc==audit[n]['incumbent'].replace('missing_both','missing') and bd==audit[n]['bound'].replace('missing_both','missing')
out['printed_exact_arm_rows']=len(tx);out['printed_directional_arm_rows']=len(txq)
# Recompute the exact floor from saved source coefficients without importing solver/checker code.
s=json.loads((P/'results/loaded-source.json').read_text());assert s['domains']==[['integer','0','1']]*210 and s['sense']=='minimize'
obj={tuple(k):Q(v) for k,v in s['objective']}; groups=[tuple(k for k,v in a) for sense,a,rhs in s['rows'] if sense=='==' and Q(rhs)==1 and all(Q(v)==1 for k,v in a)];assert len(groups)==30 and sorted(i for g in groups for i in g)==list(range(210))
owner={i:(g,k) for g,G in enumerate(groups) for k,i in enumerate(G)};blocks=collections.defaultdict(dict)
for (i,j),v in obj.items():
 g,a=owner[i];h,b=owner[j];assert g!=h
 if g>h:g,h,a,b=h,g,b,a
 blocks[g,h][a,b]=v
base=Q(0);edges=[]
for (g,h),table in blocks.items():
 assert len(table)==49;mini=min(table.values());w=table[0,1]-mini;assert w>0 and all(table[a,b]==mini+w*abs(a-b) for a in range(7) for b in range(7));base+=mini;edges.append((w,g,h))
assert base==12992 and len(edges)==57
# Independent connectivity threshold, without the production spanning-tree proposer.
bottleneck=None
for w in sorted(set(w for w,g,h in edges),reverse=True):
 reached={0}
 while True:
  nxt=reached|{v for ew,u,v in edges if ew>=w and u in reached}|{u for ew,u,v in edges if ew>=w and v in reached}
  if nxt==reached:break
  reached=nxt
 if len(reached)==30:bottleneck=w;break
assert bottleneck==20
families=collections.defaultdict(dict)
for sense,terms,rhs in s['rows']:
 if sense=='==':continue
 assert sense=='<='; labels={owner[i][1] for i,v in terms};assert len(labels)==1 and Q(rhs)==302
 weights=tuple(sorted((owner[i][0],Q(v)) for i,v in terms));families[weights][next(iter(labels))]=Q(rhs)
for weights,caps in families.items():assert set(caps)==set(range(7)) and sum(v for g,v in weights)==1624 and math.ceil(Q(1624,302))==6
assert len(families)==2
out['independent_exact_floor']={'block_floor':str(base),'bottleneck':str(bottleneck),'capacity_families':2,'occupied_labels':6,'span':5,'integer_floor':str(base+bottleneck*5),'lower_only':True}
# Audit all eight saved OFF observations and all actual clocks; do not execute the native route.
controls=[]
for case in ['continuous','nvs13']:
 vals=[]
 for arm in ['baseline','off']:
  for rep in [1,2]:
   p=P/f'results/nonbinding-{case}-{arm}-{rep}.json';d=json.loads(p.read_text());assert not d['feature_imported'] and d['settings']['time_limit']==1e9
   assert all(h['actual_deadline']>h['perf_counter'] for h in d['actual_internal_horizons'])
   assert all(t['entered']+t['seconds']<t['deadline'] and t['nonbinding_deadline'] for t in d['actual_seed_completion'])
   assert all(t['seconds']<t['max_wall_time'] for t in d['actual_nlp_calls'])
   assert len(d['actual_nlp_calls'])==(18 if case=='continuous' else 33)
   vals.append({k:d['result'][k] for k in ['status','objective','bound','node_count','root_bound','algorithm_route']});controls.append({'path':str(p),'sha256':sha(p.read_bytes()),'elapsed':d['elapsed']})
 assert vals==[vals[0]]*4
ext=json.loads((P/'build.json').read_text())['native_extension'];assert sha(pathlib.Path(ext['resolved']).read_bytes())==ext['sha256']
out['eight_native_OFF_receipts_checked']=controls;out['native_artifact_hash_rechecked']=ext
pages=(O/'component-readback.txt').read_text().split('\f');assert len([p for p in pages if p.strip()])==79
whole=(O/'published-readback.txt').read_text().split('\f');assert len([p for p in whole if p.strip()])==1148
assert sha((O/'published-readback.txt').read_bytes())=='0b0d62625dbf159e98a8d61e3ed25d91249ab0b3ae86a5d2170bb83c19ad3560'
compact=re.sub(r'\s','',(O/'component-readback.txt').read_text());assert all(n in compact for n in rows)
out['readback']={'component_pages':79,'published_pages':1148,'all_1609_names_in_component_text':True,'published_text_matches_frozen_readback':True,'component_first_last_nonempty':all(p.strip() for p in pages[:79])}
(O/'detail-verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='eight_native_OFF_receipts_checked'},indent=2))
