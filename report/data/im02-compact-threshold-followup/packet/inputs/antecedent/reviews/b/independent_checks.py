"""Reviewer B: read-only frozen evidence and independent exact fixture checks.

This program imports no native modules, calls no optimization solver, and writes
only this review directory. The small NL decoder deliberately accepts only the
complete grammar actually present in the selected fixture.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import product
import hashlib, json, re, subprocess, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXPECTED = sys.argv[1] if len(sys.argv)>1 else 'da552ef0c923a188867241f17377def45b61d12219686d9c3dc5f250f30e0295'
DESTINATION = HERE/(sys.argv[2] if len(sys.argv)>2 else 'independent-results.json')
def check(p, msg):
    if not p:
        raise ValueError(msg)
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
out = {}
check(sha(ROOT/'content-manifest.json') == EXPECTED, 'manifest identity')
manifest = json.loads((ROOT/'content-manifest.json').read_text())
for entry in manifest['files']:
    p = ROOT/entry['path']
    check(p.stat().st_size == entry['bytes'] and sha(p) == entry['sha256'], entry['path'])
listed = {r['path'] for r in manifest['files']}
actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob('*') if p.is_file()
          and p.relative_to(ROOT).parts[0] != 'reviews'
          and p.name not in ('content-manifest.json', 'seal.json') and '__pycache__' not in p.parts}
check(listed == actual, 'manifest complete closure')
out['manifest'] = {'sha256': EXPECTED, 'files': len(listed), 'all_hashes_and_sizes_match': True, 'closure_match': True}

source_manifest = json.loads((ROOT/'source-manifest.json').read_text())
frozen = []
for rec in source_manifest['files']:
    check(sha(ROOT/rec['path']) == rec['sha256'], 'source submanifest')
    if 'commit' in rec:
        solver = rec['path'].split('/')[2]
        b = subprocess.check_output(['git', '-C', '/home/sgusev/repo/'+solver+'-dev', 'show', rec['commit']+':'+rec['git_path']])
        check(hashlib.sha256(b).hexdigest() == rec['sha256'], 'frozen Git source identity')
        frozen.append(rec['path'])
out['frozen_git_source_files'] = frozen
facility = json.loads((ROOT/'results/discopt-facility.json').read_text())
for r in facility:
    check(sha(r['path']) == r['sha256'], 'installed/snapshot source file identity')
observer = json.loads((ROOT/'results/discopt-observer.json').read_text())
for r in observer['modules'].values():
    check(sha(r['path']) == r['sha256'], 'Discopt observed module hash')
baseline = json.loads((ROOT/'results/baseline-observer.json').read_text())
check(sha(baseline['binary']) == baseline['binary_sha256'], 'SCIP binary identity')
check(sha(baseline['snapshot_receipt']) == baseline['snapshot_receipt_sha256'], 'SCIP receipt identity')
check(sha(ROOT/'results/baseline-observer.set') == baseline['settings_sha256'], 'SCIP setting identity')
out['native_evidence_identity'] = {'facility_source_files':len(facility), 'Discopt_modules':len(observer['modules']), 'SCIP_binary_receipt_settings':True, 'native_calls':0}

fixture = ROOT/'inputs/corpus/crossdock_15x7'
raw = json.loads((fixture/'source.json').read_text())
lines = [s.partition('#')[0].strip() for s in (fixture/'crossdock_15x7.nl').read_text().splitlines()]
check(lines[0]=='g3 0 1 0' and list(map(int,lines[1].split())) == [210,44,1,0,30], 'NL header')
check(lines[2]=='0 1' and lines[3]=='0 0' and lines[4]=='0 210 0' and lines[5]=='0 0 0 1' and lines[6]=='0 0 0 0 210' and lines[7]=='420 210' and lines[9]=='0 0 0 0 0', 'NL semantics header')
pos=10
def take():
    global pos
    s=lines[pos]; pos+=1; return s
def scalar(s):
    return F(float(s))
def add(a,b):
    q=dict(a)
    for m,v in b.items(): q[m]=q.get(m,F(0))+v
    return {m:v for m,v in q.items() if v}
def expr():
    s=take()
    if s.startswith('n'): return {(): scalar(s[1:])} if scalar(s[1:]) else {}
    if s.startswith('v'):
        i=int(s[1:]);check(0<=i<210,'variable index');return {(i,):F(1)}
    if s=='o2':
        a,b=expr(),expr();q={}
        for m,v in a.items():
            for n,w in b.items():
                k=tuple(sorted(m+n));check(len(k)<=2,'quadratic degree');q[k]=q.get(k,F(0))+v*w
        return {m:v for m,v in q.items() if v}
    if s=='o54':
        k=int(take());q={}
        for _ in range(k):q=add(q,expr())
        return q
    raise ValueError('unsupported original record '+s)
check(take()=='b','bounds segment')
domains=[take() for _ in range(210)]
check(set(domains)=={'0 0 1'},'all original bounds')
check(take()=='r','row bounds segment'); rb=[take().split() for _ in range(44)]
rows=[]
for i in range(44):
    check(take()=='C'+str(i),'all constraint identities');q=expr();check(not q,'nonlinear row absent');rows.append(q)
check(take()=='O0 0','minimization objective');objective=expr()
check(take()=='k209','Jacobian column offsets');offsets=[int(take()) for _ in range(209)]
matrix=[]
for i in range(44):
    s=take().split();check(s[0]=='J'+str(i),'Jacobian row identity');terms=[]
    for _ in range(int(s[1])):
        a,b=take().split();terms.append((int(a),scalar(b)))
    check(len({i for i,v in terms})==len(terms),'duplicate Jacobian coordinates')
    rows[i]=add(rows[i],{(i,):v for i,v in terms});matrix.extend(terms)
    kind,bound=rb[i];check(kind in ('4','1'),'complete row sense')
    rows[i]=add(rows[i],{():-scalar(bound)})
check(take()=='G0 210','objective gradient')
for i in range(210):
    a,b=take().split();check(int(a)==i,'all gradient indices');objective=add(objective,{(i,):scalar(b)})
check(pos==len(lines),'complete NL consumption')
check(offsets==[sum(1 for i,v in matrix if i<k) for k in range(1,210)],'all Jacobian offsets')
canonical=lambda p:[[list(m),str(v)] for m,v in sorted(p.items()) if v]
check(canonical(objective)==raw['objective'],'complete raw objective')
check(raw['names']==['ordinal_'+str(i) for i in range(210)] and raw['domains']==[['integer','0','1']]*210 and raw['sense']=='minimize','JSON original domains/order')
for i,r in enumerate(rows):
    check(canonical(r)==raw['rows'][i]['polynomial'] and raw['rows'][i]['sense']==('==' if rb[i][0]=='4' else '<='),'complete original row')
check(len(objective)==2793 and all(len(m)==2 and m[0]!=m[1] for m in objective),'complete pair-only objective')

# Independent complete CIP parsing; its bounds, objective carrier, affine rows
# and every objective coefficient must exhaust the original serialization.
cip=(ROOT/'results/crossdock_15x7-original.cip').read_text().splitlines();vars=[];cr=[];co=None;carrier=0
for line in cip:
    if line.startswith('  [integer]'):
        s=re.fullmatch(r'  \[integer\] <i([0-9]+)>: obj=0, original bounds=\[0,1\]',line);check(s is not None,'CIP integer semantics');vars.append(int(s[1]))
    elif line.startswith('  [continuous]'):
        check(line=='  [continuous] <nlobjvar>: obj=1, original bounds=[-inf,+inf]','CIP carrier');carrier+=1
    elif line.startswith('  [linear]'):
        s=re.fullmatch(r'  \[linear\] <lc([0-9]+)>: (.*) (==|<=) ([0-9]+);',line);check(s is not None and int(s[1])==len(cr),'CIP row identity');body=s[2].replace(' ','');matches=list(re.finditer(r'\+?([0-9]*)<i([0-9]+)>\[I\]',body));check(''.join(m[0] for m in matches)==body,'complete CIP row text');q={():-F(s[4])}
        for m in matches:q=add(q,{(int(m[2]),):F(m[1] or 1)})
        cr.append((s[3],q))
    elif line.startswith('  [nonlinear]'):
        s=re.fullmatch(r'  \[nonlinear\] <objcons>: (.*)-<nlobjvar> <= 0;',line);check(s is not None and co is None,'CIP objective carrier relation');matches=list(re.finditer(r'\(([0-9]+)\*<i([0-9]+)>\)\*<i([0-9]+)>',s[1]));check('+'.join(m[0] for m in matches)==s[1],'complete CIP objective text');co={}
        for m in matches:co=add(co,{tuple(sorted((int(m[2]),int(m[3])))):F(m[1])})
    elif line.startswith('  ['):raise ValueError('unparsed native record')
check(vars==list(range(210)) and carrier==1 and '  Sense            : minimize' in cip,'CIP variable/objective envelope')
check(co==objective and cr==[(raw['rows'][i]['sense'],r) for i,r in enumerate(rows)],'complete CIP polynomial/domain/row identity')
out['complete_fixture']={'raw_NL_records_consumed':pos,'n':210,'rows':44,'row_nonzeros':len(matrix),'objective_terms':len(objective),'CIP_complete_match':True}

groups=[tuple(range(7*g,7*g+7)) for g in range(30)]
for g,I in enumerate(groups):check(rows[g]=={():F(-1),**{(i,):F(1) for i in I}} and rb[g][0]=='4','original disjoint one-of rows')
for h in range(2):
    for j in range(7):
        check(set(rows[30+7*h+j])=={()}|{(7*g+j,) for g in range(15*h,15*(h+1))},'all capacity supports')
        check(rows[30+7*h+j][()]==-302 and rb[30+7*h+j][0]=='1','all capacity bounds')
blocks=defaultdict(dict)
for (i,j),v in objective.items():blocks[i//7,j//7][i%7,j%7]=v
check(len(blocks)==57,'all blocks')
floor=F(0);q=0;t=0;adj=defaultdict(set);minimum_f=None
for (g,h),B in blocks.items():
    check(len(B)==49 and 0<=g<15<=h<30,'complete cross-group table')
    f=B[0,0]/8;check(f.denominator==1 and f>0,'positive integer f');minimum_f=f if minimum_f is None else min(f,minimum_f)
    check(all(B[a,b]==f*(8+abs(a-b)) for a,b in product(range(7),repeat=2)),'every original table entry')
    floor+=min(B.values());adj[g].add(h);adj[h].add(g)
    for i,j in product(range(6),repeat=2):
        d=B[i,j]+B[i+1,j+1]-B[i,j+1]-B[i+1,j]
        check(d==(-2*f if i==j else 0),'all curvature signs/values')
        if d:q+=1;t+=(6-i)+(6-j)
def ev(p,x):
    return sum(v*__import__('functools').reduce(lambda a,i:a*x[i],m,F(1)) for m,v in p.items())
uniform=[F(1,7)]*210;ur=[ev(p,uniform) for p in rows]
check(ur==[F(0)]*30+[F(-70)]*14,'all44 uniform residuals')
check(sum(sum(B[k,k]/7 for k in range(7)) for B in blocks.values())==floor==12992,'independent diagonal LP attainer')
saved=json.loads((ROOT/'results/math-checks.json').read_text());x=list(map(F,saved['crossdock']['original_binary_feasible_point']))
check(len(x)==210 and set(x)<={F(0),F(1)},'original binary domains')
br=[ev(p,x) for p in rows];check(br[:30]==[F(0)]*30 and all(v<=0 for v in br[30:]),'all44 binary rows')
check(ev(objective,x)==16739,'complete binary witness objective')
check(q==342 and t==2394,'curvature/tail count')
out['certificates_and_costs']={'LP_floor':str(floor),'binary_feasible_objective':'16739','binary_capacity_residuals':list(map(str,br[30:])), 'curvatures':q,'absolute_added_nonzeros':2*t+2*q,'hypograph_added_nonzeros':t+2*q,'source_row_nonzeros':420,'shared_tail_defining_nonzeros':30*(2+5*3),'shared_tail_total_nonzeros':4*q+30*(2+5*3)+420}
seen={0};todo=[0]
while todo:
    for j in adj[todo.pop()]-seen:seen.add(j);todo.append(j)
totals=[sum(rows[30+7*h][(7*g,)] for g in range(15*h,15*(h+1))) for h in range(2)]
needed=max((a+301)//302 for a in totals)
check(len(seen)==30 and minimum_f==11 and totals==[1624,1624] and needed==6,'integer strengthening premises')
out['optional_integer_connectivity_refinement']={'connected_groups':len(seen),'minimum_positive_edge_weight':str(minimum_f),'side_weight_totals':list(map(str,totals)),'minimum_occupied_labels':int(needed),'integer_floor':str(floor+(needed-1)*minimum_f),'scope':'integer-only span argument; not pair-transport LP optimum; no native consumer'}
if 'integer_floor_certificate' in saved:
    cert=saved['integer_floor_certificate'];parent=list(range(30))
    def find(i):
        while parent[i]!=i:i=parent[i]
        return i
    weights=[]
    for g,h,f in cert['tree_edges']:
        f=F(f);check((g,h) in blocks and blocks[g,h][0,0]/8==f,'tree edge original source weight')
        a,b=find(g),find(h);check(a!=b,'tree acyclic');parent[a]=b;weights.append(f)
    check(len(weights)==29 and len({find(i) for i in range(30)})==1 and min(weights)==20,'full connected source tree')
    for h in range(2):
        for g in range(15*h,15*(h+1)):
            check(all(rows[30+7*h+j][(7*g+j,)]==rows[30+7*h][(7*g,)]>0 for j in range(7)),'all capacity weights positive and label independent')
    check(floor+min(weights)*(needed-1)==13092,'stronger integer floor')
    out['independent_tree_certificate_replay']={'source_edges':len(weights),'connected':True,'acyclic':True,'bottleneck':'20','complete_capacity_pattern':True,'integer_floor':'13092','LP_floor_unchanged':'12992'}

census=json.loads((ROOT/'results/census.json').read_text());names=(ROOT/'inputs/harness/sets/full.txt').read_text().splitlines()
check([r['name'] for r in census['records']]==names and len(names)==1609,'complete prospective cohort names')
counts=Counter(r['status'] for r in census['records']);check(dict(counts)==census['counts'],'census stored counts')
changed=[]
for r in census['records']:
    if any(x.get('status')=='applied' for x in r.get('forms',{}).values()):changed.append(r['name'])
check(changed==['color_lab3_3x0','crossdock_15x7'],'all successful changed forms')
out['census_readback']={'counts':dict(counts),'changed':changed,'refusal_reasons':dict(Counter(r.get('reason') for r in census['records'] if r['status']=='limited_or_refused'))}

# Additional rectangular 3x4 tests: arbitrary affine boundaries, all64 negative/
# zero curvature patterns, denominator2 marginals, independent integral flows.
def compositions(a,n):
    if n==1:yield (a,);return
    for i in range(a+1):
        for tail in compositions(a-i,n-1):yield(i,*tail)
def flows(a,b):
    if len(a)==1:
        if sum(b)==a[0]:yield (b,)
        return
    for row in compositions(a[0],len(b)):
        if all(x<=y for x,y in zip(row,b)):
            for z in flows(a[1:],tuple(y-x for x,y in zip(row,b))):yield(row,*z)
cases=0
for ds in product((0,-1),repeat=6):
    D={(i,j):F(ds[3*i+j]) for i,j in product(range(2),range(3))}
    B=[[F(i*i-2*j+3)+sum(D[a,b] for a in range(i) for b in range(j)) for j in range(4)] for i in range(3)]
    for aa,bb in product(compositions(2,3),compositions(2,4)):
        X=[F(sum(aa[i+1:]),2) for i in range(2)];Y=[F(sum(bb[j+1:]),2) for j in range(3)]
        bound=B[0][0]+sum((B[i+1][0]-B[i][0])*X[i] for i in range(2))+sum((B[0][j+1]-B[0][j])*Y[j] for j in range(3))
        hypo=bound+sum(d*min(X[i],Y[j]) for (i,j),d in D.items())
        optimum=min(sum(B[i][j]*z[i][j] for i,j in product(range(3),range(4))) for z in flows(aa,bb))/2
        check(hypo==optimum,'independent3x4 Monge/full-flow optimum');cases+=1
out['additional_rectangular_Monge_cases']=cases

sys.path.insert(0,str(ROOT/'inputs/notes/solver_improvements/consolidated/features'))
from transport.hall import projection,admits
hall_cases=0
for mask in range(512):
    E={(i,j) for i,j in product(range(3),repeat=2) if mask>>(3*i+j)&1};P=projection(3,3,E)
    for a,b in product(compositions(2,3),repeat=2):
        exact=True
        for s in range(8):
            S=[i for i in range(3) if s>>i&1];N={j for i in S for j in range(3) if (i,j) not in E}
            if sum(a[i] for i in S)>sum(b[j] for j in N):exact=False;break
        check(admits(a,b,P)==exact,'independent all-subset3x3 Hall');hall_cases+=1
out['additional_Hall_all_subset_cases']=hall_cases
DESTINATION.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
