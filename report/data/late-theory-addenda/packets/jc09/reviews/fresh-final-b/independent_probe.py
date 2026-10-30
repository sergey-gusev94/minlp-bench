from fractions import Fraction as Q
from pathlib import Path
from itertools import product, permutations
import csv, hashlib, json, random, zipfile

ROOT=Path(__file__).resolve().parents[2]

def poly_constant(c):return {(0,)*6:Q(c)} if c else {}
def var(i):return {tuple(int(j==i) for j in range(6)):Q(1)}
def add(*terms):
    d={}
    for t in terms:
        for k,v in t.items():d[k]=d.get(k,Q(0))+v
    return {k:v for k,v in d.items() if v}
def mul(a,b):
    d={}
    for ka,va in a.items():
        for kb,vb in b.items():
            k=tuple(x+y for x,y in zip(ka,kb));d[k]=d.get(k,Q(0))+va*vb
    return {k:v for k,v in d.items() if v}
def smul(c,p):return {k:Q(c)*v for k,v in p.items() if c*v}
def dec(v):
    if isinstance(v,dict) and set(v)=={'binary64_hex'}:
        return Q(float.fromhex(v['binary64_hex']))
    if isinstance(v,list):return [dec(x) for x in v]
    return v

def main():
    F,K,d,fi,fj,fk=[var(i) for i in range(6)]
    FK=add(F,smul(-1,K))
    rhs=add(smul(16,mul(FK,FK)),smul(31,mul(d,d)),smul(-47,mul(d,FK)))
    for f,a,b in [(fi,128,16),(fj,24,15),(fk,15,15)]:
        rhs=add(rhs,mul(add(smul(a,FK),smul(-b,d)),f))
    E=add(smul(16,mul(K,K)),smul(47,mul(K,d)),smul(31,mul(d,d)))
    lhs=add(smul(16,mul(F,F)),smul(-1,mul(add(smul(32,K),smul(47,d)),F)),E)
    for f,a,b in [(fi,128,16),(fj,24,15),(fk,15,15)]:
        lhs=add(lhs,smul(a,mul(F,f)),smul(-1,mul(add(smul(a,K),smul(b,d)),f)))
    assert lhs==rhs
    # Independent abstract-role regression, including dense score ties.
    rng=random.Random(90093)
    for trial in range(1024):
        n=7; scores=[[rng.randrange(-2,3) for i in range(n)] for r in range(3)]
        top=[sorted(range(n),key=lambda i:(s[i],i))[:3] for s in scores]
        candidates=[(sum(scores[r][i] for r,i in enumerate(t)),t) for t in product(*top) if len(set(t))==3]
        brute=[(sum(scores[r][i] for r,i in enumerate(t)),t) for t in permutations(range(n),3)]
        assert min(candidates)==min(brute)
    # Independent source selection and full parsed-record consistency checks.
    src=json.loads((ROOT/'source-manifest.json').read_text())
    for x in src['files']:
        p=ROOT/x['copy']; b=p.read_bytes()
        assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256']
    full=(ROOT/'inputs/harness/sets/full.txt').read_text().splitlines()
    meta={r['name']:r for r in csv.DictReader(open(ROOT/'inputs/corpus/instancedata.csv'),delimiter=';')}
    selected=sorted(n for n in full if 'pool' in n.lower() or 'pool' in meta[n]['application'].lower())
    census=json.loads((ROOT/'source-census.json').read_text())
    findings=json.loads((ROOT/'source-findings.json').read_text())
    assert selected==[c['name'] for c in census['census']]
    assert selected==[f['name'] for f in findings['findings']]
    archive=zipfile.ZipFile('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip')
    members={Path(n).name:n for n in archive.namelist() if n.endswith('.nl')}
    parsed=limited=declined=0
    for c in census['census']:
        b=archive.read(members[c['name']+'.nl'])
        assert hashlib.sha256(b).hexdigest()==c['sha256'] and len(b)==c['bytes']
        if c['status'].startswith('limited'):
            limited+=1; assert len(b)>1000000
            continue
        parsed+=1; assert len(b)<=1000000
        p=json.loads((ROOT/'inputs/parsed'/(c['name']+'.json')).read_text())
        assert len(p['nodes'])==p['n_nodes'] and len(p['rows'])==p['n_constraints']
        assert len(p['variable_names'])==len(p['variable_types'])==len(p['bounds'])==p['n_vars']
        assert 0<=p['objective']['root']<p['n_nodes']
        assert all(0<=r['info'][0]<p['n_nodes'] for r in p['rows'])
        declined+=sum(r['quadratic_form'] is None for r in p['rows'])
        # Test stored positive pair leads against original captured row coefficients and senses.
        for lead in c['positive_fixed_physical_pair_candidates']+c['positive_equal_coefficient_pair_rows']:
            r=p['rows'][lead['row']];q=dec(r['quadratic_form']); qi,qj,qd,ci,cd,constant=q
            terms=[(i,v) for i,v in zip(ci,cd) if v]
            assert not qi and len(terms)==2 and terms[0][1]==terms[1][1]
            assert [i for i,v in terms]==lead['columns']
            a=terms[0][1];total=(dec(r['info'][2])-constant)/a
            assert total==Q(lead['positive_total'])>0
            sense=r['info'][1]
            if a<0 and sense!='==':sense='>=' if sense=='<=' else '<='
            assert sense==lead['sense']
    assert (len(selected),parsed,limited,declined)==(89,74,15,120)
    print(json.dumps(dict(status='PASS',uniform_native_expansion='exact polynomial identity',
         independent_abstract_role_queries=1024,source_records=len(src['files']),
         selected_archive_matches=89,complete_parsed_records=74,limited=15,
         declined_quadratic_rows=120,source_pair_normalization='all leads verified',
         no_native_solves=True),indent=2))

if __name__=='__main__':main()
