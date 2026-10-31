"""Independent read-only JC04 diagnostic review; writes only adjacent results JSON.

No observer, frozen checker, solver binary, compiler or capture program is run.
The one replay imports the NEW pure checker with runpy and calls run(), not main.
"""
from pathlib import Path
from fractions import Fraction as Q
import ast
import collections
import copy
import hashlib
import itertools
import json
import math
import os
import re
import runpy
import shlex
import subprocess

HERE = Path(__file__).resolve().parent
R = HERE.parent.parent
P = R.parent.parent / 'theory/shared-scalar-graphs'
EXPECTED = '602f04060abf6a9a21bfc404d07a5168a03146fcf2f3b071b73cbb1716efae11'

def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def read(n):
    return json.loads((R / n).read_text())

def git(repo, *args):
    return subprocess.check_output(['git', '-C', '/home/sgusev/repo/' + repo + '-dev', *args])

def f(s):
    return Q(float.fromhex(s))

def fields(ts):
    return dict(t.split('=', 1) for t in ts if '=' in t)

def state(i):
    original, active, rows = {}, {}, []
    for line in (R / f'scip-checkpoint-{i}.txt').read_text().splitlines():
        ts = line.split()
        if ts[0] == 'META':
            meta = fields(ts[1:])
        elif ts[0] in ('ORIG', 'ACTIVE'):
            dst = original if ts[0] == 'ORIG' else active
            assert ts[1] not in dst
            d = fields(ts[2:])
            if ts[0] == 'ORIG':
                pairs = [t.rsplit(':', 1) for t in ts[2:] if '=' not in t]
                assert len({a for a,b in pairs}) == len(pairs) == int(d['n'])
                d['terms'] = {a: f(b) for a,b in pairs}
            dst[ts[1]] = d
        elif ts[0] == 'ROW':
            name, rest = line[4:].split(' lhs=', 1)
            ts = ('lhs=' + rest).split()
            d = fields(ts)
            pairs = [t.rsplit(':', 1) for t in ts if '=' not in t]
            assert len({a for a,b in pairs}) == len(pairs) == int(d['n'])
            d.update(name=name, terms={a: f(b) for a,b in pairs})
            rows.append(d)
    assert len(original) == 996 and len(rows) == int(meta['rows'])
    assert all(a in active for row in rows for a in row['terms'])
    assert sum(int(a['col']) for a in active.values()) == int(meta['cols'])
    return meta, original, active, rows

def verify_integrity():
    assert digest(R / 'content-manifest.json') == EXPECTED
    manifest = read('content-manifest.json')
    roundfix=R/'reviews/corrections/round-number'
    timefix=R/'reviews/corrections/authentication-time'
    replayfix=R/'reviews/corrections/replay-command'
    initial=json.loads((roundfix/'before-content-manifest.json').read_text())
    intermediate=json.loads((timefix/'before-content-manifest.json').read_text())
    corrected=json.loads((replayfix/'before-content-manifest.json').read_text())
    assert digest(roundfix/'before-content-manifest.json')=='9a0d1af0e0499be28263b98cabf989ff7d6f6188af0a7fa9da40319941189582'
    assert digest(timefix/'before-content-manifest.json')=='c1232301cc37fa877a0f2b47c38d713ff1b68170012d509441e7116f1267636e'
    assert digest(replayfix/'before-content-manifest.json')=='7e097d5441f9e2e644b65f564602ff7a86a53a2b417c8d9e9df6e2b65f7579c4'
    assert [n for n in initial['files'] if initial['files'][n]!=intermediate['files'][n]]==['report.md']
    assert [n for n in intermediate['files'] if intermediate['files'][n]!=corrected['files'][n]]==['report.md']
    assert [n for n in corrected['files'] if corrected['files'][n]!=manifest['files'][n]]==['README.md']
    before=(roundfix/'before-report.md').read_text()
    middle=(timefix/'before-report.md').read_text()
    final=(R/'report.md').read_text()
    assert middle==before.replace('through round 48','through round 47')
    assert final==middle.replace('about 0.41 s locally','about 0.49 s locally')
    readme=(R/'README.md').read_text()
    assert "runpy.run_path('check_offline.py')['run']()" in readme
    assert 'without running its result writer' in readme
    assert 'direct script entry point' in readme
    log=(R/'scip-observation.log').read_text()
    assert re.search(r'50485 \|.*\| 47 \|',log)
    assert re.search(r'64565 \|.*\| 48 \|',log)
    assert abs(read('authentication.json')['seconds']-0.49)<0.005
    assert len(manifest['files']) == 65 and manifest['ready_for_code'] is False
    for n,e in manifest['files'].items():
        assert digest(R/n) == e['sha256'] and (R/n).stat().st_size == e['bytes'], n
    actual = {str(p.relative_to(R)) for p in R.rglob('*') if p.is_file()
              and 'reviews' not in p.relative_to(R).parts
              and '__pycache__' not in p.relative_to(R).parts
              and p.name not in ('content-manifest.json', 'seal.json')}
    assert actual == set(manifest['files'])
    original = read('original-packet-hashes.json')
    assert {str(p.relative_to(P)) for p in P.rglob('*') if p.is_file()} == set(original)
    for n,h in original.items():
        assert digest(P/n) == h, n
    seal = json.loads((P/'seal.json').read_text())
    for n,h in seal['sealed_files_excluding_this_seal'].items():
        assert digest(P/n) == h, n
    for e in read('packet-read-inventory.json'):
        p=Path(e['path']); assert digest(p)==e['sha256'] and p.stat().st_size==e['bytes']
    for e in read('source-manifest.json'):
        repo_rev, path = e['origin'].split(':',1)
        repo,rev=repo_rev.split('@')
        data=git(repo, 'show', rev+':'+path)
        assert data==(R/e['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest()==e['sha256'] and len(data)==e['bytes']
    # Independently authenticate all facility inputs; do not execute authenticate.py.
    auth=read('authentication.json')
    for e in auth['discopt_python_files']:
        p=Path(e['path']); data=p.read_bytes()
        blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
        assert blob==e['git_blob'] and digest(p)==e['sha256']
    for e in auth['discopt_extensions']+auth['scip_release_inputs']+auth['external_libraries']:
        assert digest(Path(e['path']))==e['sha256'], e['path']
    receipt=Path(auth['scip_snapshot_receipt']['path'])
    assert digest(receipt)==auth['scip_snapshot_receipt']['sha256']
    snapshot=receipt.parent; nblobs=0
    for line in git('scip','ls-tree','-r','ab5d7f0d7f94588f9112b5a2800e53da1a855bcf').decode().splitlines():
        meta,path=line.split('\t'); mode,typ,obj=meta.split()
        if typ!='blob': continue
        p=snapshot/'source'/path
        data=os.readlink(p).encode() if mode=='120000' else p.read_bytes()
        assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==obj,path
        nblobs+=1
    assert nblobs==2928==auth['scip_snapshot_git_verified_blobs']
    assert len(auth['discopt_python_files'])==377 and len(auth['scip_release_inputs'])==439
    assert digest(Path(auth['nl']['path']))==auth['nl']['sha256']==digest(P/'inputs/nl/waterno2_06.nl')
    build=read('scip-build.json'); objects=[s for s in build['commands'][1] if s.endswith('.o')]
    assert len(objects)==435 and not any(s.endswith('/main.c.o') for s in objects)
    recorded={e['path'] for e in auth['scip_release_inputs']}
    assert all(s in recorded for s in objects if s!=str(R/'observe_scip.o'))
    assert digest(R/'observe_scip')==build['observer_sha256']
    header=read('generated-header.json')
    assert digest(Path(header['origin']))==header['sha256']==digest(Path(header['path']))
    assert digest(R/'scip-original.cip')==digest(P/'evidence/scip-original.cip')
    return {'manifest_sha256':EXPECTED,'payload_files':65,'original_packet_files':len(original),
            'scip_git_blobs':nblobs,'discopt_python_files':377,'release_inputs':439,
            'linked_baseline_objects':len(objects)-1,'all_hashes_pass':True}

def probe_certificates():
    saved=read('offline-results.json')
    checker=runpy.run_path(str(R/'check_offline.py'))
    replay=checker['run']()
    # Strip only timing observations before exact replay comparison.
    def stable(x):
        if isinstance(x,dict): return {k:stable(v) for k,v in x.items() if not k.endswith('seconds')}
        if isinstance(x,list): return list(map(stable,x))
        return x
    assert stable(saved)==stable(replay)
    canonical=json.loads((P/'evidence/waterno2_06-source.json').read_text())
    assert canonical==read('discopt-loaded-source.json')
    carriers=next(e['explicit_equality_pairs'] for e in json.loads((P/'evidence/original-carriers.json').read_text()) if e['name']=='waterno2_06')
    # Source matching is independently re-derived from complete canonical ASTs.
    discovered={}
    for row in canonical['rows']:
        body=ast.literal_eval(row['body'])
        if row['sense']!='==' or body[0]!='sum' or body[-1]!=0 or len(body[1])!=2: continue
        positive=[n for c,n in body[1] if c==1]
        negative=[n for c,n in body[1] if c==-1]
        if len(positive)!=1 or len(negative)!=1: continue
        p,v=positive[0],negative[0]
        if p[0]=='pow' and p[1][0]=='var' and p[2] in (2,3) and v[0]=='var':
            discovered.setdefault(str(p[1][1]),{})[str(int(p[2]))]={'row':row['source'],'carrier':v[1]}
    discovered={k:v for k,v in discovered.items() if set(v)=={'2','3'}}
    assert discovered==carriers and len(carriers)==78
    # A separate raw NL check bypasses the canonical AST and pair inventory.
    nl=(P/'inputs/nl/waterno2_06.nl').read_text().splitlines()
    bound_start=nl.index('b')+1; row_bound_start=nl.index('r')+1
    raw_rows=0
    for root,pair in carriers.items():
        for degree in (2,3):
            d=pair[str(degree)]; row=d['row']; carrier=d['carrier']
            j=nl.index('C'+str(row))
            assert nl[j+1:j+4]==['o5','v'+root,'n'+str(degree)]
            j=nl.index('J'+str(row)+' 2')
            assert nl[j+1:j+3]==[root+' 0',str(carrier)+' -1']
            assert nl[row_bound_start+row].split()==['4','0']
            for index in (int(root),carrier):
                tokens=nl[bound_start+index].split(); domain=canonical['domains'][index]
                assert tokens[0]=='0' and tuple(Q(float(x)) for x in tokens[1:])==(Q(domain['lb']),Q(domain['ub']))
            raw_rows+=1
    loaded=(R/'scip-loaded-expressions.txt').read_text().splitlines()
    loaded={s.split()[1]:s for s in loaded}
    points=[]; graphs=0; vertices=0; certificates=0; epigraph=0; active_alias_changes=set()
    for i in (0,1):
        meta,orig,active,rows=state(i)
        cip=(R/f'scip-transformed-{i}.cip').read_text().splitlines()
        rowerrors=[max(Q(0),f(r['lhs'])-f(r['constant'])-sum(v*f(active[k]['value']) for k,v in r['terms'].items()),f(r['constant'])+sum(v*f(active[k]['value']) for k,v in r['terms'].items())-f(r['rhs'])) for r in rows]
        bounderrors=[max(Q(0),f(r['lblocal'])-f(r['value']),f(r['value'])-f(r['ublocal'])) for r in active.values()]
        names_to_alias={}
        for root,pair in carriers.items():
            names=['x'+root,'x'+str(pair['2']['carrier']),'x'+str(pair['3']['carrier'])]
            for name in names:
                z=orig[name]; domain=canonical['domains'][int(name[1:])]
                assert (f(z['lb']),f(z['ub']))==(Q(domain['lb']),Q(domain['ub']))
                assert z['mapret']=='1' and z['n']=='1' and z['required']=='1'
                assert f(z['constant'])==0 and list(z['terms'].values())==[1]
                alias=next(iter(z['terms'])); names_to_alias[name]=alias
                assert alias in active and active[alias]['col']=='1'
                assert f(z['value'])==f(active[alias]['value'])
                if alias!='t_'+name: active_alias_changes.add((name,alias))
            for degree in (2,3):
                rowname='nlc'+str(pair[str(degree)]['row'])
                base,carrier=names_to_alias[names[0]],names_to_alias[names[degree-1]]
                line=next(s.strip() for s in cip if '<'+rowname+'>:' in s)
                head='[nonlinear] <'+rowname+'>: '
                assert line.startswith(head)
                expression=line[len(head):]
                assert expression in [f'(<{base}>)^{degree}-<{carrier}> == 0;',f'-<{carrier}>+(<{base}>)^{degree} == 0;'],line
                pattern=rf'EXPR {rowname} lhs=(\S+) rhs=(\S+) \(sum constant=(\S+) coefs=([^ ]+) \(pow (\S+) \(var {names[0]}\)\) \(var {names[degree-1]}\)\)'
                match=re.fullmatch(pattern,loaded[rowname]); assert match
                assert all(f(match[n])==0 for n in (1,2,3))
                assert [f(s) for s in match[4].strip(',').split(',')]==[1,-1]
                assert f(match[5])==degree
        rs=[r for r in saved['records'] if r['checkpoint']==i]
        assert len(rs)==156 and {(r['root'],r['side']) for r in rs}==set(itertools.product(carriers,['A','B']))
        counts=collections.Counter(); high=coordinate=0; best=None
        for r in rs:
            counts[r['status']]+=1
            a,b=map(Q,r['loaded_box']); m,v,t=map(Q,r['values'])
            matrix=(m-a,v-a*m,t-a*v) if r['side']=='A' else (b-m,b*m-v,b*v-t)
            h,k,l=matrix; assert list(map(Q,r['matrix']))==list(matrix) and Q(r['determinant'])==h*l-k*k
            psd=h>=0 and l>=0 and h*l>=k*k
            if r['status']=='PSD_nonviolated': assert psd; continue
            assert not psd
            u,w=map(Q,r['direction']); c=list(map(Q,r['polynomial']))
            assert h*u*u+2*k*u*w+l*w*w==c[0]+c[1]*m+c[2]*v+c[3]*t==Q(r['exact_slack'])<0
            factor=[-a,1] if r['side']=='A' else [b,-1]
            product=[Q(0)]*4
            for j,z in enumerate([u*u,2*u*w,w*w]):
                product[j]+=factor[0]*z; product[j+1]+=factor[1]*z
            assert c==product
            assert r['upward_square_epigraph_safe']==(c[2]>=0)
            assert r['upward_cube_epigraph_safe']==(c[3]>=0)
            if c[2]<0:
                x=(a+b)/2; base=c[0]+c[1]*x+c[2]*x*x+c[3]*x*x*x
                square=x*x+(base+1)/(-c[2])
                assert base>=0 and square>=x*x
                assert c[0]+c[1]*x+c[2]*square+c[3]*x*x*x==-1
                epigraph+=1
            names=r['names']; aliases=[names_to_alias[n] for n in names]
            assert aliases==r['active_aliases']
            exact={}
            for alias,ci in zip(aliases,c[1:]): exact[alias]=exact.get(alias,Q(0))-ci
            exact={n:z for n,z in exact.items() if z}; scale=max(map(abs,exact.values()))
            exact={n:z/scale for n,z in exact.items()}; rhs=c[0]/scale
            final={n:f(z) for n,z in r['final_coefficients_hex'].items()}; B=f(r['final_rhs_hex'])
            assert set(exact)==set(final) and max(map(abs,exact.values()))==1
            boxes={}
            for name,alias in zip(names,aliases):
                box=(f(orig[name]['lb']),f(orig[name]['ub']))
                if alias in boxes: box=(min(box[0],boxes[alias][0]),max(box[1],boxes[alias][1]))
                boxes[alias]=box
            errors=[]
            for xs in itertools.product(*(boxes[n] for n in exact)):
                err=sum((final[n]-exact[n])*x for n,x in zip(exact,xs)); errors.append(err); vertices+=1
            E=max(errors); assert E==Q(r['exact_compensation']) and B>=rhs+E
            assert Q(math.nextafter(float(B),-math.inf))<rhs+E
            violation=sum(z*f(active[n]['value']) for n,z in final.items())-B
            assert violation==Q(r['final_exact_violation'])
            assert (violation>0)==(r['status']=='violated_certified_original_graph')
            norm2=sum(z*z for z in final.values()); lo,hi=map(Q,r['native_efficacy_exact_enclosure'])
            assert norm2>=1 and lo<=hi
            # Exact squared comparison avoids importing either helper's sqrt logic.
            if violation>=0: assert lo>=0 and lo*lo*norm2<=violation*violation<=hi*hi*norm2
            else: assert hi<=0 and hi*hi*norm2<=violation*violation<=lo*lo*norm2
            eff=float(violation)/math.sqrt(float(norm2)); assert eff==r['native_efficacy']
            if lo>Q(1,10000):
                high+=1; coordinate+=int(u==0 or w==0)
            if best is None or eff>best['native_efficacy']: best=r
            # All returned physical rows tested on rational graph points; analytic
            # factorization above, not this finite sampling, proves all x.
            for j in range(17):
                x=a+(b-a)*Q(j,16); physical={}
                for alias,value in zip(aliases,[x,x*x,x*x*x]):
                    if alias in physical: assert physical[alias]==value
                    physical[alias]=value
                assert sum(exact[n]*physical[n] for n in exact)<=rhs
                # Declared graph boxes can truncate some endpoints by rounding;
                # only test exported row on points inside every actual source box.
                if all(lo<=physical[n]<=hi for n,(lo,hi) in boxes.items()):
                    assert sum(final[n]*physical[n] for n in final)<=B
                graphs+=1
            certificates+=1
        p=saved['points'][i]
        assert dict(counts)==p['localizer_counts']
        assert max(rowerrors)==Q(p['max_exact_stored_row_violation'])
        assert max(bounderrors)==Q(p['max_exact_stored_bound_violation'])
        points.append({'checkpoint':i,'tests':len(rs),'counts':dict(counts),'above_threshold_exact_lower_bound':high,'above_threshold_coordinate_directions':coordinate,'above_threshold_general_directions':high-coordinate,'max_efficacy':best['native_efficacy'],'max_efficacy_root':best['root'],'max_efficacy_side':best['side'],'max_stored_row_violation':float(max(rowerrors)),'max_stored_bound_violation':float(max(bounderrors))})
    assert [p['above_threshold_exact_lower_bound'] for p in points]==[25,37]
    assert points[1]['above_threshold_coordinate_directions']==23
    assert epigraph==43
    return {'new_checker_replay_matches_saved_except_timing':True,'points':points,'exact_export_certificates':certificates,'box_vertices':vertices,'rational_graph_fixture_points':graphs,'transformed_unit_alias_renamings':sorted(active_alias_changes),'source_pairs_independently_derived':78,'raw_nl_equality_rows_checked':raw_rows,'actual_negative_square_epigraph_counterexamples':epigraph},checker

def boundary_probes(checker):
    negative=checker['negative']; poly=checker['polynomial']; export=checker['export']
    matrices=[(-1,0,1),(1,0,-1),(0,1,0),(0,-1,7),(1,2,1),(0,0,0),(1,1,1)]
    for h,k,l in matrices:
        q=negative(Q(h),Q(k),Q(l)); psd=h>=0 and l>=0 and h*l>=k*k
        assert (q is None)==psd
        if q is not None:
            u,w=q; assert h*u*u+2*k*u*w+l*w*w<0
    # Extra exact export cases include signed/fixed boxes, subnormal conversion,
    # and nonzero rational coefficient errors; validate every box vertex.
    nvertices=0
    for i in range(1,41):
        cs={'a':Q(2*i-41,3*i+1),'b':Q(7-i,11*i+2),'c':Q(1,2**(1074+i))}
        boxes={'a':(Q(-i,7),Q(i+1,5)),'b':(Q(2,3),Q(2,3)),'c':(Q(-1),Q(3))}
        rhs=Q(i-20,37); C,B,E=export(cs,rhs,boxes)
        for xs in itertools.product(*(boxes[n] for n in cs)):
            assert sum((C[n]-cs[n])*x for n,x in zip(cs,xs))<=E<=B-rhs
            nvertices+=1
    # Counterexample confirms why a negative square coefficient cannot use an
    # arbitrary upward square epigraph, even when x is inside the interval.
    a,b=Q(0),Q(1); c=poly('A',a,Q(-1,2),Q(1))
    x=Q(1,2); assert c[2]<0 and sum(ci*z for ci,z in zip(c,[1,x,x*x,x*x*x]))==0
    assert sum(ci*z for ci,z in zip(c,[1,x,Q(10),x*x*x]))<0
    # Probe owner's fail-closed branch in memory. The pure run() global parse
    # function is replaced; sealed inputs and output files remain untouched.
    fun=checker['run']; globals_=fun.__globals__; original_parse=globals_['parse']; refusals=[]
    for kind in ['nonunit','constant','multiple']:
        def modified_parse(i,kind=kind):
            mt,orig,active,rows=original_parse(i)
            z=orig['x945']
            if kind=='nonunit': z['terms']={n:2*v for n,v in z['terms'].items()}
            elif kind=='constant': z['constant']='0x1p+0'
            else: z['terms']['t_x18']=Q(1);z['n']='2';z['required']='2'
            return mt,orig,active,rows
        globals_['parse']=modified_parse
        result=fun(); refused=[r for r in result['records'] if r['status']=='owner_refused_map']
        assert refused and all(r['root']=='21' for r in refused)
        refusals.append({'kind':kind,'refused_violated_localizers':len(refused)})
    globals_['parse']=original_parse
    return {'matrix_boundaries':len(matrices),'additional_export_cases':40,'additional_export_box_vertices':nvertices,'negative_square_epigraph_counterexample':True,'mutated_map_refusals':refusals}

def main():
    integrity=verify_integrity()
    cert,checker=probe_certificates()
    boundary=boundary_probes(checker)
    # Assert our replay and all in-memory mutations leave every payload byte intact.
    for name,e in read('content-manifest.json')['files'].items():
        assert digest(R/name)==e['sha256']
    out={'status':'PASS','scope':'Independent whole-diagnostic review probes, read-only solver/frozen packet access','integrity':integrity,'certificates':cert,'boundaries':boundary,'ready_for_code':False}
    (HERE/'probe-results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':
    main()
