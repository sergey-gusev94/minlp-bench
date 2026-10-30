"""Independent direct fan-versus-export arithmetic check for the scout lead."""
from fractions import Fraction as F
from pathlib import Path
import itertools,json,hashlib,random
from scan_fresh import points
P=Path(__file__).resolve().parent.parent;O=Path(__file__).resolve().parent
D=json.loads((O/'nvs24_export.results.json').read_text());p=next(p for p in points(P/'delayed/nvs24.log') if p['number']==10)
ids=D['path'];sc=list(map(F,D['scales']));factor=F(D['exact_scaling_factor']);rhs=F(D['rhs_exact']);rhsout=F(float.fromhex(D['rhs_export_hex']))
co={r['column']:F(r['exact']) for r in D['row']};coout={r['column']:F(float.fromhex(r['exported_hex'])) for r in D['row']}
coordinates=list(itertools.product([F(0),F(1,2),F(1)],repeat=4));rng=random.Random(35233)
coordinates += [tuple(F(rng.randrange(1025),1024) for _ in range(4)) for _ in range(128)]
for z in coordinates:
    vals={v:p['vs'][v][2]+t*(p['vs'][v][3]-p['vs'][v][2]) for v,t in zip(ids,z)}
    for v in ids:
        if p['vs'][v][1]!=0:vals[p['sq'][v][0]]=vals[v]**2
    for v,w in zip(ids,ids[1:]):vals[p['ed'][tuple(sorted((v,w)))][0]]=vals[v]*vals[w]
    ell=[1-t if D['mask']>>i&1 else t for i,t in enumerate(z)];a,b,g,d,e=[sc[0]*ell[0],sc[1]*ell[1],sc[2],sc[3]*ell[2],sc[4]*ell[3]]
    fan=a*a+b*b+g*g+d*d+e*e-2*a*b-2*b*g-2*g*d-2*d*e+2*a*g+2*b*d+2*g*e
    assert sum(c*vals[k] for k,c in co.items())-rhs==factor*fan
    assert fan>=0
    assert sum(c*vals[k] for k,c in coout.items())>=rhsout
out={'scope':'DIAGNOSTIC_ARITHMETIC_TEST_NOT_PRODUCTION_REGRESSION','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'export_result_sha256':hashlib.sha256((O/'nvs24_export.results.json').read_bytes()).hexdigest(),'fixtures':len(coordinates),'exact_affine_equality':'PASS','fan_nonnegative':'PASS','directed_export_atom_validity':'PASS'}
(O/'check_nvs24_export.results.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
