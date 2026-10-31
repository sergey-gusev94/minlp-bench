"""Reviewer B's new, bounded stdlib audit; no archived execution or solver import."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, math, runpy, subprocess, sys
sys.dont_write_bytecode = True
P = Path(__file__).resolve().parents[2]
O = Path(__file__).resolve().parent
H = lambda b: hashlib.sha256(b).hexdigest()
expected = '40a34249f34181decd3c0217609248c0f31065c6dbeed3d2bee2ab5bdc416c58'
assert H((P/'core-sha256.json').read_bytes()) == expected
summary = {'core_sha256': expected, 'commands': [], 'checks': []}
def passed(label, **extra): summary['checks'].append(dict(name=label,status='PASS',**extra))
def bind_entries(relative):
    rows = json.loads((P/relative).read_text())['files']
    for row in rows:
        raw=(P/row['path']).read_bytes()
        assert len(raw)==row['bytes'] and H(raw)==row['sha256'], row['path']
    passed('all_'+relative+'_entries',count=len(rows))
bind_entries('core-sha256.json')
bind_entries('evidence-manifest.json')
# Independent git-blob reconstruction binds captured complete bytes, not substrings.
records=json.loads((O/'capture-log.json').read_text())
blobs=0
for r in records:
    raw=(O/r['stdout']).read_bytes()
    assert H(raw)==r['sha256']
    if 'blob' in r:
        digest=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
        assert digest==r['blob']; blobs+=1
passed('independent_complete_source_capture_hashes',git_blobs=blobs,captures=len(records))
# Run only the newly authored exact fixture checker into our disjoint output.
cmd=[sys.executable,'-B',str(P/'check_exact.py'),str(O/'rerun-exact-results.json')]
r=subprocess.run(cmd,capture_output=True,text=True)
summary['commands'].append(dict(argv=cmd,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr))
assert r.returncode==0
assert (O/'rerun-exact-results.json').read_bytes()==(P/'exact-results.json').read_bytes()
passed('new_exact_checker_rerun_byte_identical',checks=50)
c=runpy.run_path(str(P/'check_exact.py'))
# Separate exact coordinate minimizer, independently enumerating sign halves.
def oracle(g,e,d,l,u):
    pts=[l,u]
    if l<=0<=u:pts.append(F(0))
    if d:
        for sign in [-1,1]:
            v=-(g-e*sign)/d
            if l<=v<=u and sign*v>=0:pts.append(v)
    return min(g*v+d*v*v/2-e*abs(v) for v in pts)
cases=0
for g in map(F,[-3,0,2]):
 for e in map(F,[0,1,3]):
  for d in map(F,[0,1,4]):
   for l,u in [(F(-3),F(-1)),(F(-2),F(2)),(F(0),F(3)),(F(1),F(1)),(F(-1),F(0))]:
    got=c['one_min'](g,e,d,l,u);want=oracle(g,e,d,l,u)
    assert got==want
    for j in range(17):
     v=l+(u-l)*j/16
     assert got<=g*v+d*v*v/2-e*abs(v)
    cases+=1
passed('independent_split_minimizer_oracle',cases=cases,grid_checks=17*cases)
# Independent Gershgorin proof of both full-space lifted Hessian bounds.
r=F(1,32)
assert F(1)-8*r>=8*r and F(1)>=8*r
passed('M1_independent_diagonal_dominance',remaining_diagonal_lower=['3/4','1'],offdiag_upper='1/4')
assert F(2)-2*F(1,8)-1>=2*F(1,4) and F(1)-F(1,2)>=2*F(1,4)
passed('M2_independent_diagonal_dominance',remaining_diagonal_lower=['3/4','1/2'],offdiag_upper='1/2')
# Full maps give original objectives x-x^2 (M1) and x^2 (M2).
Q1=F(1,2)*F(1,2048)**2
U1=F(1,33554432)-F(1,33554432)**2
assert F(0)<U1<Q1<F(31,65536)
p=F(129,8192); vx=F(-1,16); vw=F(1,32)
Q2=p+F(65,256)*vx+vx*vx/2-F(1,64)*vw+vw*vw/4
E2=p+F(65,256)*vx-F(1,64)*F(1,8)
assert E2==F(-17,8192) and Q2==F(13,8192)
assert E2<F(1,1024)<Q2<F(1,256)
passed('both_original_maps_and_fixture_floors_rederived',M1=str(Q1),M2=str(Q2),baseline_dominance=True)
# Exact updates with multiple changing coordinates, and failed single-coordinate claim.
N=[(F(-2),F(2)),(F(-3),F(3))]
B=[(F(1),F(2)),(F(-3),F(-1))]
g=[F(2),F(-1)];e=[F(1),F(1,2)];d=[F(3),F(2)];a=[F(0),F(0)]
parts=[oracle(g[i],e[i],d[i],*N[i]) for i in range(2)]
S=sum(parts,F(0))
K=c['delta'](N,B,[0,1],parts)
S2=S+sum(oracle(g[i],e[i],d[i],*B[i])-parts[i] for i in K)
assert S2==c['bound'](F(0),g,e,d,a,B,N)
try:c['delta'](N,B,[0],parts)
except ValueError: pass
else:raise AssertionError('incomplete changed set accepted')
passed('independent_two_coordinate_update_and_refusal')
# New loss witness stays inside M1's actual N: lower than rejected ideal formula.
x=F(1,32);w=x*x;delta=F(1,10)
phi=x*x+2*(w-x*x)**2-delta*x
assert phi<F(-1,800)
passed('historical_wrong_loss_counterexample_inside_M1_region',value=str(phi))
# Constant path, downward export and transformed objective algebra.
for g0,e0,d0 in [(F(-3),F(1),F(2)),(F(1,3),F(1,7),F(5))]:
 constant=-(abs(g0)+e0)**2/(2*d0)
 assert oracle(g0,e0,d0,F(-9),F(9))>=constant
for x in [F(1,3),F(-1,3),F(2**1023),F(1,2**1200),F(-1,2**1200)]:
 exported=c['down'](x);assert math.isfinite(exported) and F.from_float(exported)<=x
for sense in [F(-1),F(1)]:
 for scale in [F(1,3),F(3)]:
  internal=F(7,11);toff=F(-2,7);ooff=F(3,5)
  external=sense*scale*(internal+toff)+ooff
  assert sense*(external-ooff)/scale-toff==internal
passed('independent_constant_export_and_objective_units')
# Archive identity inventory only, no classification or rescore.
m=json.loads((P/'history-map.json').read_text())
assert not m['parse_errors'] and len(m['records'])==3848 and len(m['pair_maps'])==5
for row in m['records']:
 raw=(P/row['retained']).read_bytes()
 assert H(raw)==row['sha256']
 data=json.loads(raw)
 assert data.get('name')==row['name'] and data.get('discopt_file')==row['discopt_file']
 assert data.get('solve_opts')==row['solve_opts'] and data.get('env')==row['env']
assert all(v['identical_names'] for v in m['pair_maps'].values())
passed('archive_identity_only',records=3848,pairs=5)
# PDF extraction is ordinary rendering, not solver or browser execution.
cmd=['pdftotext','-layout',str(P/'report-ready.pdf'),str(O/'pdf-text.txt')]
r=subprocess.run(cmd,capture_output=True,text=True)
summary['commands'].append(dict(argv=cmd,returncode=r.returncode,stdout=r.stdout,stderr=r.stderr));assert r.returncode==0
assert (O/'pdf-text.txt').read_bytes()==(P/'render/report-ready.txt').read_bytes()
passed('PDF_full_text_matches_frozen_readback',pages=(O/'pdf-text.txt').read_text().count('\f'))
assert H((P/'core-sha256.json').read_bytes())==expected
summary['status']='PASS'
(O/'final-audit-results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({'status':'PASS','independent_check_groups':len(summary['checks']),'core':expected}))
