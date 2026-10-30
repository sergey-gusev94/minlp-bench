"""Output-local qualification investigation. No solver/report source edits or dispatch.
Every external command is bounded and recorded. No sealed program is rerun.
"""
from pathlib import Path
from fractions import Fraction as F
import ast, hashlib, json, math, os, subprocess, time, sys
P = Path(__file__).resolve().parent
ROOT = P.parents[1]
D = ROOT / 'diagnostics/ot02-root-cap'
T = ROOT / 'theory/nuclear-root-bounds'
REPO = Path('/home/sgusev/repo/scip-dev')
BASE = 'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(name, value):
    (P/name).write_text(json.dumps(value, indent=2, sort_keys=True)+'\n')
receipts = json.loads((P/'commands.json').read_text()) if (P/'commands.json').exists() else []
def run(argv, label, timeout=90, cwd=P):
    start=time.monotonic()
    try:
        p=subprocess.run(list(map(str,argv)),cwd=cwd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
    except subprocess.TimeoutExpired as exc:
        (P/(label+'.partial.log')).write_bytes(exc.output or b'')
        receipts.append({'argv':list(map(str,argv)),'cwd':str(cwd),'exit_code':None,
          'outcome':'EXTERNAL_TIMEOUT','timeout_s':timeout,'wall_s':time.monotonic()-start,
          'log':label+'.partial.log','log_sha256':sha(P/(label+'.partial.log'))})
        save('commands.json',receipts)
        raise
    (P/(label+'.log')).write_bytes(p.stdout)
    receipts.append({'argv':list(map(str,argv)),'cwd':str(cwd),'exit_code':p.returncode,
                     'wall_s':time.monotonic()-start,'log':label+'.log','log_sha256':sha(P/(label+'.log'))})
    save('commands.json',receipts)
    if p.returncode: raise RuntimeError(label+' failed; log retained')
    return p.stdout.decode()

def authenticate():
    for path, expected in [
      (Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/combined-next-integration/root-integration.json'),'1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e'),
      (ROOT/'next-launch-briefs/released-two-pilots.json','6fe1e0bc4e8848ffd7cc0df40881f078da9a2b657829097c0618781fe8cadd8e')]:
        assert sha(path)==expected
    assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==BASE
    assert not subprocess.check_output(['git','status','--porcelain'],cwd=REPO)
    auth=json.loads((D/'authentication.json').read_text())['solvers']['scip']
    assert auth['commit']==BASE
    # Full inherited payload and reviews are preserved by content, including failed attempts.
    before={str(p):sha(p) for root in [D,T] for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts}
    save('upstream-before.json',before)
    for f,h in json.loads((D/'manifest.json').read_text())['files'].items(): assert sha(D/f)==h,f
    assert sha(D/'manifest.json')=='838b20fb904b5c9bc1c35d1f3eeae23daf302d9358ec678b3f9c84fae63e65b4'
    for f,h in json.loads((D/'authentication.json').read_text())['sealed_before'].items(): assert sha(T/f)==h,f
    for path,h in auth['objects'].items(): assert sha(path)==h,path
    assert sha(auth['binary']['path'])==auth['binary']['sha256']
    # Verify actual checkout bytes and prior immutable source copies against their Git blobs.
    blob_data={}
    for f, info in auth['authenticated_source'].items():
        data=subprocess.check_output(['git','show',BASE+':'+f],cwd=REPO)
        assert hashlib.sha256(data).hexdigest()==info['sha256'],f
        assert hashlib.sha256((REPO/f).read_bytes()).hexdigest()==info['sha256'],f
        blob_data[f]=info
    save('solver-source-manifest.json',blob_data)
    save('authentication.json',{'status':'PASS','baseline':BASE,'tree':auth['tree'],
      'git_src_files_checked':len(blob_data),'release_inputs_checked':len(auth['objects']),
      'binary':auth['binary'],'prior_files_bound':len(before),
      'limitations':'Reused authenticated release; no independent fresh build or full transitive runtime attestation.'})
    return auth

def fraction_hex(s):
    x=float.fromhex(s)
    if not math.isfinite(x): raise ValueError('nonfinite expression scalar')
    return F(x)

def reconstruct():
    raw=json.loads((D/'raw/scip-original.json').read_text())
    exported=json.loads((D/'certificates/scip-exact-model.json').read_text())
    # Independent exact polynomial evaluator; no diagnostic/checker imports.
    visited=0
    widths=[]
    def track(x):
        assert max(x.numerator.bit_length(),x.denominator.bit_length())<=4096
        widths.append(max(x.numerator.bit_length(),x.denominator.bit_length()))
        return x
    def plus(a,b,scale=F(1)):
        out=dict(a)
        for k,v in b.items():out[k]=track(out.get(k,F(0))+track(scale*v))
        assert len(out)<=20000
        return {k:v for k,v in out.items() if v}
    def times(a,b):
        assert len(a)*len(b)<=20000
        out={}
        for k,v in a.items():
            for l,w in b.items():
                key=tuple(sorted(k+l));assert len(key)<=2
                out[key]=track(out.get(key,F(0))+track(v*w))
        return {k:v for k,v in out.items() if v}
    def expand(e):
        nonlocal visited
        visited+=1;assert visited<20000
        kind=e['type']
        if kind=='var':return {(e['index'],):F(1)}
        if kind=='val':return {():fraction_hex(e['value'])}
        kids=e['children']
        if kind=='sum':
            out={():fraction_hex(e['constant'])}
            assert len(e['coefs'])==len(kids)
            for c,k in zip(e['coefs'],kids):out=plus(out,expand(k),fraction_hex(c))
            return out
        if kind=='prod':
            out={():fraction_hex(e['coef'])}
            for k in kids:out=times(out,expand(k))
            return out
        assert kind=='pow' and fraction_hex(e['exponent'])==2 and len(kids)==1
        a=expand(kids[0]);return times(a,a)
    infinity=fraction_hex(raw['infinity'])
    def bound(s):
        q=fraction_hex(s)
        if abs(q)>=infinity:return '-inf' if q<0 else 'inf'
        return q
    nonrepresentable=[]
    max_odd_mantissa=0
    for r,e in zip(raw['rows'],exported['rows'],strict=True):
        if 'linear' in r:
            poly={}
            for j,v in r['linear']:poly=plus(poly,{(j,):fraction_hex(v)})
        else:poly=expand(r['expr'])
        const=poly.pop((),F(0));poly={k:v for k,v in poly.items() if v}
        lo,hi=bound(r['lb']),bound(r['ub'])
        if isinstance(lo,F):lo-=const
        if isinstance(hi,F):hi-=const
        assert str(lo)==e['lb'] and str(hi)==e['ub'] and r['id']==e['id']
        assert poly=={ast.literal_eval(k):F(v) for k,v in e['p'].items()}
        for term,v in poly.items():
            odd=abs(v.numerator)
            while odd and odd%2==0:odd//=2
            max_odd_mantissa=max(max_odd_mantissa,odd.bit_length())
            if F(float(v))!=v:
                nonrepresentable.append({'row':r['id'],'term':term,'exact':str(v),
                  'nearest_binary64':float(v).hex(),'rounded_error':str(F(float(v))-v)})
    assert len(raw['rows'])==len(exported['rows'])
    for r,e in zip(raw['vars'],exported['vars'],strict=True):
        assert str(bound(r['lb']))==e['lb'] and str(bound(r['ub']))==e['ub']
        assert e['binary']==(r['type'] in [0,1] and bound(r['lb'])==0 and bound(r['ub'])==1)
    obj={str((i,)):str(fraction_hex(v['obj'])) for i,v in enumerate(raw['vars']) if fraction_hex(v['obj'])}
    assert raw['sense']==1 and fraction_hex(raw['offset'])==0 and obj==exported['objective']
    cert=json.loads((D/'certificates/scip.json').read_text())
    m=cert['source_map'];N=m['N'];K=F(m['K']);V={int(i):F(v) for i,v in m['V'].items()};c={int(i):F(v) for i,v in m['c'].items()}
    G={ast.literal_eval(ij):F(v) for ij,v in m['G'].items()}
    # This reuses the previously reviewed map, whose exact raw/canonical bytes match above.
    # It does not qualify a new source recognizer or consumer.
    rowcap=K*max(sum(v for (i,j),v in G.items() if i==k) for k in range(N))
    A={j:sum(V[i]*K*v for (i,k),v in G.items() if k==j) for j in range(N)}
    rest=F(1);automatic=F(0);cap_widths=[]
    for j in sorted(range(N),key=lambda j:A[j]/V[j],reverse=True):
        take=min(c[j],rest/V[j]);automatic+=A[j]*take;rest-=V[j]*take
        cap_widths.extend([max(z.numerator.bit_length(),z.denominator.bit_length()) for z in [take,automatic,rest,A[j]]])
        if rest==0:break
    assert rest==0 and str(rowcap)==cert['caps']['rowsum'] and str(automatic)==cert['caps']['automatic_normalization']
    cap=min(rowcap,automatic);up=float(cap)
    if F(up)<cap:up=math.nextafter(up,math.inf)
    assert F(up)>=cap and F(math.nextafter(up,-math.inf))<cap
    assert K==F(float.fromhex('0x1.3333333333333p+0')) and K!=F(6,5)
    save('source-audit.json',{'status':'PASS','authority':'independent offline exact reconstruction of retained SCIP capture; no new live source acquisition',
      'raw_sha256':sha(D/'raw/scip-original.json'),'exact_export_sha256':sha(D/'certificates/scip-exact-model.json'),
      'source_map_sha256':sha(D/'certificates/scip.json'),'input_nl_sha256':sha(T/'inputs/nl/nuclearva.nl'),
      'variables':len(raw['vars']),'rows':len(raw['rows']),'expression_nodes':visited,
      'max_arithmetic_bits_in_reconstruction':max(widths),'max_odd_source_mantissa_bits':max_odd_mantissa,
      'nonrepresentable_coefficients':len(nonrepresentable),'coefficient_witnesses':nonrepresentable[:6],
      'K_stored':str(K),'K_decimal_6_over_5':str(F(6,5)),'K_difference':str(K-F(6,5)),
      'row_sum_cap':str(rowcap),'automatic_cap':str(automatic),'selected_automatic_only_cap':str(cap),
      'outward_binary64':up.hex(),'objective_floor':(-up).hex(),
      'max_automatic_replay_reduced_bits':max(cap_widths),
      'fixed_signed_64bit_rational_candidate':'refuses if either reduced numerator or denominator exceeds 63 magnitude bits; no native implementation tested',
      'fixed_64bit_would_refuse':max(cap_widths)>63,
      'native_tightening':False,'speed_established':False})

def facility(auth):
    old=json.loads((D/'raw/link-receipt.json').read_text())
    cc=old[0]['argv']; compiler=cc[0]
    # Reuse only the exact original compile flags and authenticated original baseline objects.
    compile_cmd=cc[:cc.index('-c')]+['-c',str(P/'facility_probe.c'),'-o',str(P/'facility_probe.o')]
    run(compile_cmd,'facility-compile')
    oldlink=old[1]['argv'];target=oldlink.index('-o')
    run([oldlink[0],str(P/'facility_probe.o')]+oldlink[2:target]+['-o',str(P/'facility_probe')],'facility-link')
    result=json.loads(run([P/'facility_probe'],'facility-run'))
    assert result['SCIP_WITH_BOOST']==0 and result['rational_get_real']=='0x0p+0' and result['rational_sign']==0
    assert result['rounding_mode_restored']
    save('facility.json',{'status':'REUSE_CANDIDATE_REJECTED','observation':result,
      'probe_binary_sha256':sha(P/'facility_probe'),
      'meaning':'Exact-backend-disabled rational wrapper cannot certify source identities. This is an unsupported-facility observation, not a new default-solver correctness bug.',
      'interval_meaning':'An enclosure containing zero is not an equality proof. Existing directed intervals remain a possible cap validator after an independent exact source proof.',
      'not_proved':'No impossibility of a small checked fixed-width source representation or private use of already installed Boost has been established.'})

def controls(auth):
    settings=P/'baseline.set'
    settings.write_text('lp/threads = 1\nparallel/maxnthreads = 1\nlimits/nodes = 1\nlimits/time = 1e20\n')
    rows=[]
    for name in json.loads((P/'policy.json').read_text())['new_local_control_inputs']:
        nl=T/'inputs/nl'/f'{name}.nl'
        for repeat in range(3):
            label=f'baseline-{name}-{repeat+1}'
            log=run([auth['binary']['path'],'-s',settings,'-c',f'read {nl}','-c','optimize','-c','display statistics','-c','quit'],label,timeout=90)
            # Freeze the observable result lines, excluding variable wall/clock statistics.
            selected=[line.strip() for line in log.splitlines() if any(line.startswith(prefix) for prefix in [
              'SCIP Status','Solving Nodes','Primal Bound','Dual Bound','Gap'])]
            assert selected and 'node limit reached' in log and 'time limit reached' not in log
            # Full LP statistics lines contain time as well, so retain raw and separately parse iterations.
            lines=log.splitlines(); lp=False; lprows=[]
            for line in lines:
                if line.startswith('LP                 :'):lp=True;continue
                if lp:
                    if not line.startswith('  '):break
                    # LP table columns are Time, Calls, Iterations, AvgIter, ...; ignore only Time.
                    if ':' in line:
                        labelpart,values=line.split(':',1);cols=values.split()
                        if len(cols)>=3:lprows.append([labelpart.strip(),cols[1],cols[2]])
            assert lprows, 'LP parser did not find rows'
            rows.append({'input':name,'input_sha256':sha(nl),'repeat':repeat+1,'observable':selected,'lp_calls_iterations':lprows,'log':label+'.log'})
        last=rows[-3:];assert all((x['observable'],x['lp_calls_iterations'])==(last[0]['observable'],last[0]['lp_calls_iterations']) for x in last)
    save('baseline-controls.json',{'status':'PASS_BASELINE_ONLY','runs':rows,
      'candidate_OFF_qualified':False,'reason':'No candidate implementation exists; repeated unchanged baseline does not qualify feature OFF.',
      'speed_evidence':False})

def main():
    auth=authenticate();reconstruct();facility(auth);controls(auth)
    before=json.loads((P/'upstream-before.json').read_text())
    assert all(sha(path)==h for path,h in before.items())
    save('upstream-preservation.json',{'status':'PASS','files':len(before),'before_manifest_sha256':sha(P/'upstream-before.json'),'all_bytes_unchanged':True})
def reconcile_existing():
    # Recover successful observations from preserved native logs, without rerunning any command.
    rows=[]
    for repeat in range(1,4):
        filename=f'baseline-nuclearva-{repeat}.log'
        log=(P/filename).read_text()
        selected=[line.strip() for line in log.splitlines() if any(line.startswith(prefix) for prefix in [
              'SCIP Status','Solving Nodes','Primal Bound','Dual Bound','Gap'])]
        lp=False;lprows=[]
        for line in log.splitlines():
            if line.startswith('LP                 :'):lp=True;continue
            if lp:
                if not line.startswith('  '):break
                if ':' in line:
                    label,values=line.split(':',1);cols=values.split()
                    if len(cols)>=3:lprows.append([label.strip(),cols[1],cols[2]])
        assert selected and lprows and 'node limit reached' in log and 'time limit reached' not in log
        rows.append({'input':'nuclearva','input_sha256':sha(T/'inputs/nl/nuclearva.nl'),
          'repeat':repeat,'observable':selected,'lp_calls_iterations':lprows,'log':filename})
    assert all((x['observable'],x['lp_calls_iterations'])==(rows[0]['observable'],rows[0]['lp_calls_iterations']) for x in rows)
    save('baseline-controls.json',{'status':'PARTIAL_BASELINE_ONLY','runs':rows,
      'incomplete':[{'input':'nuclear14a','repeat':1,'outcome':'EXTERNAL_TIMEOUT','timeout_s':90,
        'result_available':False,'partial_stdout_preserved':False,
        'reason':'Uncaught TimeoutExpired in v1; exact argv and exception retained, partial stdout unavailable. No repeat after failure.'}],
      'candidate_OFF_qualified':False,'speed_evidence':False,
      'reason':'nuclearva repeats agree; nuclear14a baseline control incomplete; no candidate exists.'})
    before=json.loads((P/'upstream-before.json').read_text())
    assert all(sha(path)==h for path,h in before.items())
    save('upstream-preservation.json',{'status':'PASS','files':len(before),
      'before_manifest_sha256':sha(P/'upstream-before.json'),'all_bytes_unchanged':True})
if __name__=='__main__':
    if '--reconcile-existing' in sys.argv:reconcile_existing()
    else:
        if (P/'authentication.json').exists():
            raise SystemExit('Capture-time command already attempted; do not overwrite evidence. Use check_evidence.py for review.')
        main()
