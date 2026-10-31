"""Bounded literal fingerprints and facility authentication, not an admission oracle."""
from pathlib import Path
from fractions import Fraction as Q
import collections
import hashlib
import json
import subprocess

ROOT=Path(__file__).resolve().parent

def decode(v):
    if isinstance(v,dict) and set(v)=={'binary64_hex'}:
        return Q(float.fromhex(v['binary64_hex']))
    if isinstance(v,list):
        return [decode(x) for x in v]
    return v

def main():
    d=json.loads((ROOT/'source-census.json').read_text())
    findings=[]
    for c in d['census']:
        name=c['name']
        if not c['status'].startswith('parsed'):
            findings.append(dict(name=name,disposition='LIMITED: header/hash only; no structural rejection'))
            continue
        p=json.loads((ROOT/'inputs/parsed'/(name+'.json')).read_text())
        types=p['variable_types']
        slack=c['positive_fixed_physical_pair_candidates']
        caps=c['positive_equal_coefficient_pair_rows']
        # Candidate rows of the exact two-product minor spelling, only a diagnostic.
        minors=[]
        nonquadratic=0
        for r in p['rows']:
            f=r['quadratic_form']
            if f is None:
                nonquadratic+=1
                continue
            qi,qj,qd,ci,cd,const=decode(f)
            if len(qi)==2 and qd[0]==-qd[1] and qd[0]!=0 and not ci and const==decode(r['info'][2]) and r['info'][1]=='==':
                minors.append(r['index'])
        uniform=[]
        for r in p['rows']:
            f=r['quadratic_form']
            if f is None:
                continue
            qi,qj,qd,ci,cd,const=decode(f)
            if not qi and len(ci)>=7 and all(x==cd[0] and x!=0 for x in cd):
                rhs=(decode(r['info'][2])-const)/cd[0]
                sense=r['info'][1]
                if cd[0]<0 and sense!='==':
                    sense='>=' if sense=='<=' else '<='
                uniform.append(dict(row=r['index'],rhs=rhs,sense=sense,columns=ci))
        band_leads=[]
        for h in {Q(s['positive_total']) for s in slack}:
            for width in {Q(s['positive_total']) for s in caps if s['sense']=='<='}:
                lower=[r['row'] for r in uniform if r['rhs']==h+2*width and r['sense'] in ['>=','==']]
                upper=[r['row'] for r in uniform if r['rhs']==h+3*width and r['sense'] in ['<=','==']]
                if lower and upper:
                    band_leads.append(dict(H=str(h),d=str(width),lower=lower,upper=upper))
        findings.append(dict(name=name,n_vars=p['n_vars'],n_constraints=p['n_constraints'],
           fixed_pair_rows=len(slack),pair_bound_rows=len(caps),
           fixed_pairs_on_binary_columns=sum(all(types[i]=='binary' for i in s['columns']) for s in slack),
           direct_minor_rows=minors,direct_large_uniform_band_leads=band_leads,
           unextracted_quadratic_rows=nonquadratic,
           disposition='NO AUTHENTICATED MAP: fingerprints only; no algebraic elimination or inferred-moment mapping'))
    # Compare all Rust compilation sources/lockfiles in the approved installed source snapshot.
    repo='/home/sgusev/repo/discopt-dev'
    rev='8740242d1688072bd9b444cc106a5b2370ccad86'
    installed=Path('/home/sgusev/build-scip/minlp-campaign-20261027/discopt-baseline/src')
    files=subprocess.check_output(['git','-C',repo,'ls-tree','-r','--name-only',rev],text=True).splitlines()
    checked=[]; mismatches=[]
    for rel in files:
        if (rel.startswith('crates/') and (rel.endswith('.rs') or rel.endswith('Cargo.toml'))) or rel in ['Cargo.toml','Cargo.lock']:
            b=subprocess.check_output(['git','-C',repo,'show',rev+':'+rel])
            match=(installed/rel).read_bytes()==b
            checked.append(dict(path=rel,sha256=hashlib.sha256(b).hexdigest(),installed_snapshot_match=match))
            if not match:mismatches.append(rel)
    assert not mismatches
    out=dict(status='PASS',source_count=len(findings),
             detailed_count=sum(c['status'].startswith('parsed') for c in d['census']),
             native_source_authentication=dict(frozen_commit=rev,checked_compilation_sources=len(checked),
                                               mismatches=mismatches,files=checked,
                                               limit='Existing approved facility, not a fresh reproducible-build proof.'),
             findings=findings, admitted=0,
             limitations='Fingerprint failure is not a proof against equivalent formulations, inferred sums, subblocks, larger omitted sources, or the other 1520 official names. No actual LP point/efficacy/cost claim.')
    (ROOT/'source-findings.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',detailed=out['detailed_count'],limited=15,
                         source_authentication_files=len(checked),
                         models_with_direct_minor_rows=[r['name'] for r in findings if r.get('direct_minor_rows')],
                         models_with_explicit_band_leads=[r['name'] for r in findings if r.get('direct_large_uniform_band_leads')],
                         admitted=0),indent=2))

if __name__=='__main__':main()
