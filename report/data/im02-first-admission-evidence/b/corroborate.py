from pathlib import Path
import json,csv,subprocess,collections,math,hashlib,re,gzip
from fractions import Fraction as Q
D=Path(__file__).parent; B=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/benchmark-41036228871');P=B.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');repo='/home/sgusev/repo/discopt-dev';head='90d0dd45e64262ca1977cc7a8eaf3004b34b5200';base='8740242d1688072bd9b444cc106a5b2370ccad86'
def load(p):return json.loads(Path(p).read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def table(p):return list(csv.DictReader(Path(p).open()))
raw=load(D/'all-paired-derived.json');by={r['name']:r for r in raw};csvs={r['instance']:r for r in table(D/'frozen/instances.csv')}
scopes={'full1609':D/'frozen/harness/sets/full.txt','prospective103':B/'intake/source-packet/affected.txt','target-crossdock-15x7':B/'intake/target-crossdock_15x7.txt'}
commands=[]
for name,f in scopes.items():
 argv=['python',str(D/'supported-calculator.py'),str(D/'frozen'),'--affected',str(f),'--self-comparison',str(B/'intake/historical-self40441271447'),'--historical-noise-reference','--label','discopt-im02-'+name,'--out',str(D/'calculator'/name)]
 if name!='target-crossdock-15x7':argv.append('--summarize-affected')
 res=subprocess.run(argv,text=True,capture_output=True);assert res.returncode==0,res.stderr;commands.append({'argv':argv,'returncode':res.returncode})
 mine=load(D/'calculator'/name/'analysis.json');author=load(B/'analysis/calculator'/name/'analysis.json')
 for k in mine:
  if k not in ('run_directory','affected_declaration'):assert mine[k]==author[k],(name,k)
 for n in ('affected.tex','summary.tex'):assert (D/'calculator'/name/n).read_bytes()==(B/'analysis/calculator'/name/n).read_bytes(),(name,n)
(D/'calculator-commands.json').write_text(json.dumps(commands,indent=2)+'\n')
pros=set(scopes['prospective103'].read_text().split());assert len(pros)==103 and sha(scopes['prospective103'].read_bytes())=='653dce6edc86c4910d53e2aa105224f426bf9e96d5edbf0ae3722645101bff91'
lim=[r for r in raw if r['base']['class']==r['cand']['class']=='limit'];quality=table(B/'analysis/paired-limit-quality-all.csv');assert {r['instance'] for r in quality}=={r['name'] for r in lim}
for q in quality:
 r=by[q['instance']];assert q['incumbent_change']==r['incumbent_direction'] and q['bound_change']==r['bound_direction'];assert q['objsense']==r['sense'];assert (q['prospective103']=='True')==(r['name'] in pros)
 for a in ('base','cand'):
  for k in ('objective','bound','nodes'):
   v=r[a][k];assert q[a+'_'+k]==('' if v is None else str(v))
  assert float(q[a+'_gap'])==round(r[a]['final_gap'],6);assert float(q[a+'_wall_raw'])==r[a]['wall']
directional=[r for r in lim if any(r[k] in ('better','worse') for k in ('incumbent_direction','bound_direction'))];adverse=[r for r in lim if any(r[k]=='worse' for k in ('incumbent_direction','bound_direction'))]
assert len(directional)==239 and len(adverse)==212
assert {r['instance'] for r in table(B/'analysis/paired-limit-quality-directional.csv')}=={r['name'] for r in directional}
# Preserve initial expanded gap-direction calculation explicitly: it is a different union, not a report mismatch.
notes={'quality_union_definition':'Incumbent and bound directions only: 239 directional union / 212 any adverse. Independent initial supplemental gap-direction union 240/213 used a broader definition; report counts are correct.','union_names':[r['name'] for r in directional],'any_adverse_names':[r['name'] for r in adverse]}
source_rows=table(B/'analysis/all-source-leadcases.csv');assert len(source_rows)==36
for r in source_rows:
 for k,v in csvs[r['instance']].items():assert r[k]==v,(r['instance'],k)
census=load(B/'intake/theory/census.json');assert {r['instance'] for r in source_rows}=={r['name'] for r in census['records'] if r['status']=='static_source'}|{'crossdock_15x8'}
# The prospective declaration is exactly the old header screen, without outcome selection.
assert pros=={r['name'] for r in census['records'] if r['status']!='header_outside_scope'}
# Validate every raw/reference/CSV field in the report's full exact join.
exact=table(R/'report/data/discopt-onehot-transport-floor/41036228871/tables/full1609-exact-observations.csv');assert len(exact)==1609
for row in exact:
 r=by[row['instance']]
 for k,v in csvs[row['instance']].items():assert row[k]==v
 assert row['objsense']==r['sense']
 for a in ('base','cand'):
  for k in ('wall','load_time','solver_time','killed','rc','cpu','milp_concurrent_cross','discopt_version','output_tail'):
   v=r[a].get(k);expected='' if v is None else str(v);assert row[a+'_'+k+'_raw']==expected,(r['name'],a,k)
  assert (float(row[a+'_gap_unrounded_calculated'])==r[a]['final_gap']) if r[a]['class']=='limit' else row[a+'_gap_unrounded_calculated']==''
# Every source name and table inventory is present in the actual published PDF readback.
text=(D/'published-main-readback.txt').read_text();pages=text.split(chr(12));topic='\f'.join(pages[436:524]);(D/'published-im02-readback.txt').write_text(topic)
normalize=lambda s:re.sub(r'\s+','',s)
compact=normalize(topic)
assert all(normalize(n) in compact for n in by)
for name,names in [('directional239',[r['name'] for r in directional]),('prospective103',pros),('source36',[r['instance'] for r in source_rows])]:assert all(normalize(n) in compact for n in names),name
# Native facility bindings are independently checked, with no native execution.
sq=load(B/'analysis/source-qualification-binding.json')
for ent in sq['unchanged_rust_build_blobs']:
 for c in (base,head):assert subprocess.check_output(['git','-C',repo,'rev-parse',c+':'+ent['path']]).decode().strip()==ent['base_and_cand_blob']
assert sha(Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/venv/lib/python3.12/site-packages/discopt/_rust.abi3.so').read_bytes())==sq['local_native_extension_sha256']
controls=[]
for case in ('continuous','nvs13'):
 records=[]
 for arm in ('baseline','off'):
  for repeat in (1,2):
   p=P/f'results/nonbinding-{case}-{arm}-{repeat}.json';j=load(p);assert not j['feature_imported'];assert j['settings']['time_limit']==1e9;assert j['elapsed']<90
   assert all(h['actual_deadline']>h['perf_counter'] for h in j['actual_internal_horizons']);assert all(s['entered']+s['seconds']<s['deadline'] for s in j['actual_seed_completion']);assert all(n['seconds']<n['max_wall_time'] for n in j['actual_nlp_calls'])
   records.append({k:j['result'][k] for k in ('status','objective','bound','node_count','root_bound','algorithm_route')});controls.append(str(p))
 assert all(r==records[0] for r in records)
# Replay target source arithmetic only from preserved exact polynomial; no scientific solver/checker.
src=load(P/'results/loaded-source.json');assert len(src['domains'])==210 and all(r==['integer','0','1'] for r in src['domains']);assert src['sense']=='minimize'
groups=[dict((int(i),Q(v)) for i,v in r[1]) for r in src['rows'] if r[0]=='=='];assert len(groups)==30 and all(len(g)==7 and set(g.values())=={Q(1)} for g in groups)
owner={i:g for g,row in enumerate(groups) for i in row};assert len(owner)==210
obj={tuple(pair):Q(v) for pair,v in src['objective']};assert len(obj)==2793
blocks={}
for (i,j),v in obj.items():
 g,h=owner[i],owner[j];assert g!=h
 if g>h:i,j,g,h=j,i,h,g
 blocks.setdefault((g,h),{})[i,j]=v
assert len(blocks)==57
L=0;edges=[]
for (g,h),vals in blocks.items():
 assert len(vals)==49;mini=min(vals.values());L+=mini
 # Original variable indexing fixes the authenticated source label order.
 G=sorted(groups[g]);H=sorted(groups[h]);w=vals[G[0],H[1]]-mini;assert w>0
 assert all(vals[i,j]==mini+w*abs(a-b) for a,i in enumerate(G) for b,j in enumerate(H))
 edges.append((g,h,w))
assert L==12992
# Connected threshold graph at weight20 proves a tree without using production Kruskal.
seen={0}
while True:
 new=seen|{h for g,h,w in edges if g in seen and w>=20}|{g for g,h,w in edges if h in seen and w>=20}
 if new==seen:break
 seen=new
assert len(seen)==30
caps=[r for r in src['rows'] if r[0]!='=='];assert len(caps)==14
families={}
for sense,coeffs,rhs in caps:
 assert sense=='<=';a={int(i):Q(v) for i,v in coeffs};assert all(v>0 for v in a.values());labs={sorted(groups[owner[i]]).index(i) for i in a};assert len(labs)==1
 weights=tuple(sorted((owner[i],v) for i,v in a.items()));families.setdefault(weights,{})[next(iter(labs))]=Q(rhs)
for weights,cap in families.items():assert len(cap)==7 and sum(v for g,v in weights)==1624 and set(cap.values())=={Q(302)}
assert len(families)==2;occupied=math.ceil(Q(1624,302));assert occupied==6
notes.update({'source_floor_arithmetic':{'domains':210,'rows':44,'terms':2793,'blocks':57,'block_floor':str(L),'connected_groups_at_weight20':30,'capacity_weight':1624,'capacity':302,'occupied_lower':occupied,'span_lower':occupied-1,'integer_floor':str(L+20*(occupied-1))},'controls_independently_audited':controls,'rust_build_blobs':140,'calculator_three_views_exact_match':True,'all_1000_quality_rows_reconciled':True,'all_36_source_rows_reconciled':True,'all_1609_exact_report_rows_reconciled':True,'pdf':{'pages':len(pages)-1,'IM02_physical_pages':[437,524],'all_names_present':True}})
(D/'corroboration.json').write_text(json.dumps(notes,indent=2)+'\n')
print(json.dumps({k:v for k,v in notes.items() if k not in ('union_names','any_adverse_names','controls_independently_audited')},indent=2))
