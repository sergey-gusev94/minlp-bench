"""Reviewer A exact checks. Writes only within reviews/a; invokes no solvers."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter, defaultdict
import hashlib, json, re, subprocess, zipfile

HERE = Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/discopt-im02/reviews/a')
D = Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/onehot-transport-monge')
def need(p, msg):
    if not p:
        raise ValueError(msg)
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out = {}
manifest = json.loads((D/'content-manifest.json').read_text())
out['manifest_sha256'] = sha(D/'content-manifest.json')
need(out['manifest_sha256'] == '53d129ed4a2e28d328864b51a52faa5875c41a39c48c77ceeb20f8476d59b248', 'manifest identity')
paths = [r['path'] for r in manifest['files']]
need(len(paths) == len(set(paths)) == 188, '188 unique files')
for row in manifest['files']:
    p = D/row['path']
    need(sha(p) == row['sha256'] and p.stat().st_size == row['bytes'], 'content '+str(p))
actual = {str(p.relative_to(D)) for p in D.rglob('*') if p.is_file() and p.relative_to(D).parts[0] != 'reviews' and p.name not in ('seal.json', 'content-manifest.json') and '__pycache__' not in p.parts}
need(set(paths) == actual, 'complete manifest closure')
out['manifest_files_verified'] = len(paths)
out['authored_sha256'] = {p:sha(D/p) for p in paths if p in ('README.md','development.md','report.tex','standalone.tex','commands.md','disposition.json') or p.startswith('programs/')}
for name in ('source','owner','r183','primary'):
    sub = json.loads((D/(name+'-manifest.json')).read_text())
    records = sub['files'] if isinstance(sub,dict) else sub
    for row in records:
        need(sha(D/row['path']) == row['sha256'], name+' submanifest')
        if 'commit' in row:
            b = subprocess.check_output(['git','-C',row['origin'],'show',row['commit']+':'+row['git_path']])
            need(hashlib.sha256(b).hexdigest() == row['sha256'], 'frozen Git object')
    out[name+'_submanifest_files_verified'] = len(records)

# Complete independent fixture parser. Only this fixture's actual NL grammar.
lines = [x.partition('#')[0].strip() for x in (D/'inputs/corpus/crossdock_15x7/crossdock_15x7.nl').read_text().splitlines()]
need(len(lines[:10]) == 10 and lines[0].startswith('g3 '), 'NL text header')
n,m,no,nrange,neq = map(int,lines[1].split()); need((n,m,no,nrange,neq)==(210,44,1,0,30),'NL dimensions')
need(lines[2]=='0 1' and list(map(int,lines[6].split()))==[0,0,0,0,210], 'affine rows/discrete header')
need(all(int(v)==0 for v in lines[9].split()), 'no common expressions')
pos=10
def get():
    global pos
    r=lines[pos];pos+=1;return r
def add(a,b):
    z=dict(a)
    for k,v in b.items():z[k]=z.get(k,F(0))+v
    return {k:v for k,v in z.items() if v}
# Multiplication must parse each operand exactly once (regardless of support).
def parse_expr():
    a=get()
    if a.startswith('n'):return {():F(float(a[1:]))} if F(float(a[1:])) else {}
    if a.startswith('v'):
        i=int(a[1:]);need(0<=i<n,'NL variable index');return {(i,):F(1)}
    if a=='o2':
        left,right=parse_expr(),parse_expr();z={}
        for x,u in left.items():
            for y,v in right.items():
                k=tuple(sorted(x+y));need(len(k)<=2,'degree');z[k]=z.get(k,F(0))+u*v
        return {k:v for k,v in z.items() if v}
    if a=='o54':
        z={}
        for _ in range(int(get())):z=add(z,parse_expr())
        return z
    raise ValueError('unsupported NL expression '+a)
need(get()=='b','domains record')
domains=[get().split() for _ in range(n)]
need(all(v==['0','0','1'] for v in domains),'complete [0,1] domains')
need(get()=='r','rows record')
bounds=[get().split() for _ in range(m)]
need(bounds==[['4','1']]*30+[['1','302']]*14,'all 44 row bounds')
rows=[]
for i in range(m):
    need(get()=='C'+str(i),'row record');need(parse_expr()=={},'zero nonlinear row')
    rows.append({():-F(bounds[i][1])})
need(get()=='O0 0','min objective');obj=parse_expr()
need(get()=='k209','Jacobian offsets');offsets=[int(get()) for _ in range(n-1)]
for i in range(m):
    rowhead=get().split();need(rowhead==['J'+str(i), '7' if i<30 else '15'],'Jacobian row size')
    for _ in range(int(rowhead[1])):
        j,v=get().split();j=int(j);need((j,) not in rows[i] and 0<=j<n,'Jacobian unique index');rows[i][(j,)]=F(float(v))
need(get()=='G0 210','gradient record')
for i in range(n):need(get().split()==[str(i),'0'],'zero complete gradient')
need(pos==len(lines),'all NL records consumed')
counts=[sum((j,) in r for r in rows) for j in range(n)]
need(offsets==[sum(counts[:j]) for j in range(1,n)],'Jacobian column offsets')
raw=json.loads((D/'inputs/corpus/crossdock_15x7/source.json').read_text())
need(dict((tuple(k),F(v)) for k,v in raw['objective'])==obj,'whole raw objective matches source')
need(raw['domains']==[['integer','0','1']]*n,'stored domains')
for i,r in enumerate(raw['rows']):
    need(r['sense']==('==' if i<30 else '<='),'stored sense')
    need(dict((tuple(k),F(v)) for k,v in r['polynomial'])==rows[i],'whole raw row')
need(raw['sense']=='minimize' and raw['names']==['ordinal_'+str(i) for i in range(n)],'source ordinal contract')
groups=[tuple(sorted(k[0] for k,v in r.items() if k)) for r in rows[:30]]
need(groups==[tuple(range(7*g,7*g+7)) for g in range(30)],'all groups')
blocks=defaultdict(dict)
for k,v in obj.items():
    need(len(k)==2 and k[0]//7!=k[1]//7,'no objective residual')
    i,j=k;blocks[i//7,j//7][i%7,j%7]=v
need(len(obj)==2793 and len(blocks)==57,'objective dimensions')
weights={}
for gh,B in blocks.items():
    f=B[0,0]/8;need(f>0 and f.denominator==1 and len(B)==49,'positive full block')
    need(all(B[i,j]==f*(8+abs(i-j)) for i in range(7) for j in range(7)), 'line block identity')
    weights[gh]=int(f)
floor=sum(min(B.values()) for B in blocks.values());need(floor==12992,'floor')
def val(poly,x):
    z=F(0)
    for k,c in poly.items():
        for i in k:c*=x[i]
        z+=c
    return z
uniform=[F(1,7)]*n; residuals=[val(r,uniform) for r in rows]
need(residuals==[F(0)]*30+[F(-70)]*14,'all uniform rows')
need(sum(sum(B[i,i] for i in range(7))/7 for B in blocks.values())==floor,'diagonal coupling attains')
point=json.loads((D/'results/math-checks.json').read_text())['crossdock']['original_binary_feasible_point']
need(len(point)==n and set(point)<={0,1},'binary domains')
need(all(val(r,point)==0 if i<30 else val(r,point)<=0 for i,r in enumerate(rows)),'all witness rows')
need(val(obj,point)==16739,'whole binary objective')
need(sum(len(r)-1 for r in rows)==420,'original row nonzeros')
out['independent_raw_NL_certificate']={'n':n,'rows':m,'objective_terms':len(obj),'blocks':len(blocks),'floor':str(floor),'uniform_residuals':list(map(str,residuals)),'binary_witness_value':str(val(obj,point)),'all_records_consumed':True}
out['independent_costs']={'full_columns':57*36,'full_rows':57*13,'full_total_nnz':420+57*(6*7+6*7+38),'hypograph_columns':57*6,'hypograph_rows':57*12,'hypograph_total_nnz':420+57*sum(2*(6-k)+2 for k in range(6)),'shared_tail_columns':342+180,'shared_tail_rows':684+180,'shared_tail_total_nnz':420+57*6*4+30*(2+5*3)}

census=json.loads((D/'results/census.json').read_text());records=census['records']
need([r['name'] for r in records]==(D/'inputs/harness/sets/full.txt').read_text().splitlines(),'all ordered official names')
need(Counter(r['status'] for r in records)==Counter(census['counts']),'census status counts')
out['census_counts']=census['counts'];out['census_refusal_counts']=dict(Counter(r.get('reason') for r in records if r['status']=='limited_or_refused'))
out['changed_sources']={r['name']:{form:data for form,data in r.get('forms',{}).items() if data.get('status')=='applied'} for r in records if any(d.get('status')=='applied' for d in r.get('forms',{}).values())}
archive=Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip');need(sha(archive)==census['archive_sha256'],'archive hash')
with zipfile.ZipFile(archive) as z:
    for r in records:
        if r['status']=='static_source':
            b=z.read(r['archive_member']);need(hashlib.sha256(b).hexdigest()==r['nl_sha256'] and b==(D/'inputs/corpus'/r['name']/(r['name']+'.nl')).read_bytes(),'captured archive member')
out['archive_members_verified']=35

# Integer-only stronger candidate: zero excess forces a constant label on each
# connected interaction component. A component too heavy for one label must
# incur at least the smallest positive edge cost in that component.
adj=defaultdict(set)
for g,h in blocks:adj[g].add(h);adj[h].add(g)
remaining=set(range(30));components=[]
while remaining:
    todo=[min(remaining)];component=set()
    while todo:
        g=todo.pop()
        if g in component:continue
        component.add(g);todo.extend(adj[g]-component)
    remaining-=component;components.append(sorted(component))
out['alternative_components']=components
out['alternative_min_edge_weight']=min(weights.values())
out['alternative_side_total_load']=[str(sum(rows[30+7*half].get((7*g,),F(0)) for g in range(15*half,15*(half+1)))) for half in (0,1)]
if len(components)==1 and any(F(v)>302 for v in out['alternative_side_total_load']):
    out['stronger_integer_floor']=str(floor+min(weights.values()))
    out['stronger_integer_floor_scope']='Original binary source only; connected graph and capacity prohibit zero excess. Not the fractional transport LP value.'

# External baseline facility identities are checked read-only, never executed.
facility=json.loads((D/'results/discopt-facility.json').read_text())
for r in facility:need(sha(r['path'])==r['sha256'],'Discopt facility bytes')
baseline=json.loads((D/'results/baseline-observer.json').read_text())
need(sha(baseline['binary'])==baseline['binary_sha256'] and sha(baseline['snapshot_receipt'])==baseline['snapshot_receipt_sha256'],'AB5 facility identity')
receipt=json.loads(Path(baseline['snapshot_receipt']).read_text());need(receipt['core_source']==baseline['scip_source'] and receipt['modes']['release']['baseline_binary_sha256']==baseline['binary_sha256'],'AB5 receipt binding')
out['external_facility_hashes_verified']=True
# Independent authentication of the FINAL supplied integer-floor certificate.
cert=json.loads((D/'results/math-checks.json').read_text())['integer_floor_certificate']
capacity_weights=[]
for half in range(2):
    expected_weights=None
    for label in range(7):
        r=rows[30+7*half+label]
        expected={(7*g+label,):r[(7*g+label,)] for g in range(15*half,15*(half+1))}
        need(r=={():F(-302),**expected}, 'exact capacity pattern without extra terms')
        w=tuple(expected[k] for k in sorted(expected))
        need(all(v>0 for v in w) and (expected_weights is None or w==expected_weights),'label-independent positive capacity weights')
        expected_weights=w
    capacity_weights.append(sum(expected_weights))
need(capacity_weights==[1624,1624], 'capacity totals')
tree=cert['tree_edges'];need(len(tree)==29,'29 edges')
adj_tree=defaultdict(set);seen_edges=set();tree_weights=[]
for g,h,f in tree:
    key=tuple(sorted((g,h)))
    need(key in weights and F(f)==weights[key] and key not in seen_edges, 'exact source edge identity/weight')
    seen_edges.add(key);adj_tree[g].add(h);adj_tree[h].add(g);tree_weights.append(F(f))
visited=set();pending=[0]
while pending:
    g=pending.pop()
    if g in visited:continue
    visited.add(g);pending.extend(adj_tree[g]-visited)
need(visited==set(range(30)) and min(tree_weights)==20,'independent DFS connectivity and bottleneck')
occupied=max(-(-v//302) for v in capacity_weights)
need(occupied==6 and floor+20*(occupied-1)==13092,'integer floor derivation')
need(cert['minimum_occupied_labels']==6 and cert['span_lower']==5 and cert['tree_bottleneck']=='20' and cert['integer_floor']=='13092','recorded integer certificate')
out['final_integer_floor_independently_verified']={'floor':13092,'base_LP_value':12992,'minimum_occupied_labels':int(occupied),'span_lower':5,'tree_edges':tree,'tree_bottleneck':20,'connectivity_check':'independent DFS on supplied29 edges','scope':'original binary feasible set only'}
initial=json.loads((D/'reviews/initial-content/content-manifest.json').read_text())
need(sha(D/'reviews/initial-content/content-manifest.json')=='da552ef0c923a188867241f17377def45b61d12219686d9c3dc5f250f30e0295','initial content preserved')
old={r['path']:r['sha256'] for r in initial['files']}
out['files_changed_since_initial_review']=[r['path'] for r in manifest['files'] if old.get(r['path'])!=r['sha256']]

(HERE/'final-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
