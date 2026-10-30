"""New pure offline checker of newly captured state. Never loads or calls a solver."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
import json,re,ast,math,time,hashlib,collections
R=Path(__file__).resolve().parent
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/theory/shared-scalar-graphs')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def hx(s):return F(float.fromhex(s))
def kv(tokens):return dict(t.split('=',1) for t in tokens if '=' in t)
def parse(i):
 orig={};active={};rows=[];meta=None
 for line in (R/f'scip-checkpoint-{i}.txt').read_text().splitlines():
  ts=line.split();k=ts[0]
  if k=='META':meta=kv(ts[1:])
  elif k=='ORIG':
   v=kv(ts[2:]);v['terms']={s.rsplit(':',1)[0]:hx(s.rsplit(':',1)[1]) for s in ts[2:] if ':' in s and '=' not in s};orig[ts[1]]=v
  elif k=='ACTIVE':active[ts[1]]=kv(ts[2:])
  elif k=='ROW':
   body=line[4:];name,body=body.split(' lhs=',1);ts=('lhs='+body).split();v=kv(ts);v['name']=name;v['terms']={s.rsplit(':',1)[0]:hx(s.rsplit(':',1)[1]) for s in ts if ':' in s and '=' not in s};rows.append(v)
 assert meta and len(rows)==int(meta['rows'])
 return meta,orig,active,rows

def negative(h,k,l):
 if h<0:return F(1),F(0)
 if l<0:return F(0),F(1)
 if h*l>=k*k:return None
 return (-k/h,F(1)) if h else (-(l+1)/(2*k),F(1))
def polynomial(side,endpoint,u,w):
 sq=[u*u,2*u*w,w*w];c=[F(0)]*4
 for i,x in enumerate(sq):
  for j,y in enumerate((-endpoint,F(1)) if side=='A' else (endpoint,-F(1))):c[i+j]+=x*y
 return c

def export(c,b,boxes):
 C={k:F(float(v)) for k,v in c.items()}
 assert all(math.isfinite(float(v)) for v in C.values())
 E=sum(max((C[k]-v)*boxes[k][0],(C[k]-v)*boxes[k][1]) for k,v in c.items())
 target=b+E;B=float(target)
 if F(B)<target:B=math.nextafter(B,math.inf)
 assert math.isfinite(B) and F(B)>=target
 return C,F(B),E

def efficacy_interval(violation,norm2):
 # Exact outward sqrt enclosure on a 1e-35 rational grid, avoiding Decimal/libm premises.
 scale=10**35;z=norm2*scale*scale;k=math.isqrt(z.numerator//z.denominator);lo=F(k,scale);hi=F(k+1,scale)
 assert lo*lo<=norm2<=hi*hi and lo>0
 return [str(min(violation/lo,violation/hi)),str(max(violation/lo,violation/hi))]

def run():
 start=time.perf_counter();old=json.loads((R/'original-packet-hashes.json').read_text());assert all(sha(P/p)==h for p,h in old.items())
 carriers=next(x['explicit_equality_pairs'] for x in json.loads((P/'evidence/original-carriers.json').read_text()) if x['name']=='waterno2_06');assert len(carriers)==78
 loaded={line.split()[1]:line for line in (R/'scip-loaded-expressions.txt').read_text().splitlines()}
 disc=json.loads((R/'discopt-loaded-source.json').read_text());assert disc==json.loads((P/'evidence/waterno2_06-source.json').read_text())
 records=[];points=[];source_time=time.perf_counter()
 for i in [0,1]:
  parse_start=time.perf_counter();mt,orig,active,rows=parse(i);cip=(R/f'scip-transformed-{i}.cip').read_text();parse_seconds=time.perf_counter()-parse_start;astart=time.perf_counter();count=collections.Counter();sqref=0;mapref=0
  # Baseline LP authority is all observed rows and bounds, not candidate rows or objective optimality.
  rowerrors=[]
  for row in rows:
   val=hx(row['constant'])+sum(v*hx(active[n]['value']) for n,v in row['terms'].items())
   err=max(F(0),hx(row['lhs'])-val,val-hx(row['rhs']));rowerrors.append((err,row['name']))
  berrors=[max(F(0),hx(a['lblocal'])-hx(a['value']),hx(a['value'])-hx(a['ublocal'])) for a in active.values()]
  baseline_audit_seconds=time.perf_counter()-astart;localizer_start=time.perf_counter()
  for root,pair in sorted(carriers.items(),key=lambda t:int(t[0])):
   names=['x'+root,'x'+str(pair['2']['carrier']),'x'+str(pair['3']['carrier'])]
   for degree in [2,3]:
    rowname='nlc'+str(pair[str(degree)]['row']);expected=f'EXPR {rowname} lhs=0x0p+0 rhs=0x0p+0 (sum constant=0x0p+0 coefs=0x1p+0,-0x1p+0, (pow {float(degree).hex().replace(".0000000000000","")} (var {names[0]})) (var {names[degree-1]}))'
    # Parse numeric tokens rather than relying on hexadecimal text formatting.
    pat=rf'EXPR {rowname} lhs=(\S+) rhs=(\S+) \(sum constant=(\S+) coefs=([^ ]+) \(pow (\S+) \(var {names[0]}\)\) \(var {names[degree-1]}\)\)'
    match=re.fullmatch(pat,loaded[rowname]);assert match,rowname
    assert [hx(match[j]) for j in [1,2,3]]==[0,0,0] and [hx(x) for x in match[4].strip(',').split(',')]==[1,-1] and hx(match[5])==degree
    # Original domain bytes agree between frozen readers, no guessed decimal box.
    domain=disc['domains'][int(names[degree-1][1:])];assert hx(orig[names[degree-1]]['lb'])==F(domain['lb']) and hx(orig[names[degree-1]]['ub'])==F(domain['ub'])
    # Both original equality rows still explicitly retained after presolve.
    assert f'<{rowname}>:' in cip and f'<t_{names[0]}>' in next(s for s in cip.splitlines() if f'<{rowname}>:' in s)
   a,b=hx(orig[names[0]]['lb']),hx(orig[names[0]]['ub']);assert a<b
   assert (a,b)==tuple(F(disc['domains'][int(root)][k]) for k in ['lb','ub'])
   vals=[hx(orig[n]['value']) for n in names];m,v,t=vals
   maps=[orig[n] for n in names]
   safe=all(int(z['mapret'])==1 and int(z['n'])==1 and int(z['required'])==1 and hx(z['constant'])==0 and len(z['terms'])==1 and next(iter(z['terms'].values()))==1 and next(iter(z['terms'])) in active for n,z in zip(names,maps))
   if safe:
    assert all(hx(active[next(iter(z['terms']))]['value'])==value for z,value in zip(maps,vals))
    # Explicit original-graph equality must survive with these exact active aliases.
    for degree in [2,3]:
     rowname='nlc'+str(pair[str(degree)]['row']);line=next(s for s in cip.splitlines() if f'<{rowname}>:' in s)
     assert all('<'+next(iter(maps[j]['terms']))+'>' in line for j in [0,degree-1])
   matrices={'A':(m-a,v-a*m,t-a*v),'B':(b-m,b*m-v,b*v-t)}
   for side,(h,k,l) in matrices.items():
    rec={'checkpoint':i,'root':root,'names':names,'loaded_box':[str(a),str(b)],'values':list(map(str,vals)),'side':side,'matrix':list(map(str,[h,k,l])),'determinant':str(h*l-k*k),'graph_authority':'Both original loaded unit graph equalities, retained after presolve. Necessary row only; no original feasible point/optimum.','native_map':'exact singleton unit aliases to active original columns' if safe else 'REFUSED nonidentity/unsupported map'}
    q=negative(h,k,l)
    if q is None:rec['status']='PSD_nonviolated';count[rec['status']]+=1;records.append(rec);continue
    u,w=q;c=polynomial(side,a if side=='A' else b,u,w);slack=c[0]+sum(ci*x for ci,x in zip(c[1:],vals));assert slack<0
    rec.update(direction=list(map(str,q)),polynomial=list(map(str,c)),exact_slack=str(slack),upward_square_epigraph_safe=c[2]>=0,upward_cube_epigraph_safe=c[3]>=0)
    if c[2]<0:rec['upward_square_substitution']='REFUSED: negative square coefficient in >= row; increasing arbitrary square slack destroys validity';sqref+=1
    if not safe:rec['status']='owner_refused_map';mapref+=1;count[rec['status']]+=1;records.append(rec);continue
    # No approximate aggregation: exact singleton unit alias is the full transport contract for this bounded consumer.
    coeff={}
    for z,ci in zip(maps,c[1:]):
     n=next(iter(z['terms']));coeff[n]=coeff.get(n,F(0))-ci
    coeff={n:ci for n,ci in coeff.items() if ci};rhs=c[0];scale=max(abs(z) for z in coeff.values());coeff={n:z/scale for n,z in coeff.items()};rhs/=scale
    boxes={}
    for original,z in zip(names,maps):
     n=next(iter(z['terms']));lo,hi=hx(orig[original]['lb']),hx(orig[original]['ub'])
     boxes[n]=(min(lo,boxes[n][0]),max(hi,boxes[n][1])) if n in boxes else (lo,hi)
    # Declared physical original boxes transported through exact aliases.
    # Do not trust a tighter presolved box or guess a box for epigraph slack.
    assert all(-10**19<lo<=hi<10**19 for lo,hi in boxes.values())
    C,B,E=export(coeff,rhs,boxes);violation=sum(z*hx(active[n]['value']) for n,z in C.items())-B;norm2=sum(z*z for z in C.values());eff=float(violation)/math.sqrt(float(norm2))
    rec.update(status='violated_certified_original_graph' if violation>0 else 'nonviolated_after_allowance',final_coefficients_hex={n:float(z).hex() for n,z in C.items()},final_rhs_hex=float(B).hex(),exact_compensation=str(E),final_exact_violation=str(violation),native_norm=mt['norm'],native_efficacy=eff,native_efficacy_exact_enclosure=efficacy_interval(violation,norm2),max_rational_bits=max(max(z.numerator.bit_length(),z.denominator.bit_length()) for z in [*c,*coeff.values(),rhs,E,B]),global_physical_original_box=True,active_aliases=[next(iter(z['terms'])) for z in maps])
    assert mt['norm']=='e';count[rec['status']]+=1;records.append(rec)
  points.append({'checkpoint':i,'meta':mt,'pair_count':len(carriers),'localizer_counts':dict(count),'negative_square_epigraph_substitution_refusals':sqref,'native_map_refusals':mapref,'baseline_row_count':len(rows),'scalar_rows':sum(any(row['name'].startswith(p) for p in ['underestimate','overestimate','initunderestimate','initoverestimate','initestimate']) for row in rows),'minor_rows':sum(row['name'].startswith('minor_') for row in rows),'rlt_rows':sum(row['name'].startswith('rlt_') for row in rows),'max_exact_stored_row_violation':str(max(rowerrors)[0]),'max_row_violation_name':max(rowerrors)[1],'max_exact_stored_bound_violation':str(max(berrors)),'state_parse_seconds':parse_seconds,'baseline_row_audit_seconds':baseline_audit_seconds,'source_checks_and_localizer_export_seconds':time.perf_counter()-localizer_start,'offline_point_seconds':time.perf_counter()-astart})
 out={'status':'PASS','records':records,'points':points,'seconds':time.perf_counter()-start,'source_parse_and_check_seconds':source_time-start,'scope':'All 78 pairs x both localizers x first two native complete-cut-price root states. Rational validity and final byte compensation, not exact LP optimality or solve-work gain. Efficacy is the native Euclidean formula in active columns, evaluated offline; exact enclosure controls arithmetic, no row object created.'}
 return out
if __name__=='__main__':
 out=run();(R/'offline-results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'points':out['points'],'seconds':out['seconds']},indent=2))
