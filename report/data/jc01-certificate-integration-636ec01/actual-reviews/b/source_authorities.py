import pathlib,json,hashlib,gzip,subprocess,re,math
from fractions import Fraction as F
R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');O=pathlib.Path(__file__).parent;P=R/'report/data/jc01-cardinality-anchors/packet';t=json.loads((P.parent/'transport.json').read_text());payload={}
for e in t['files']:
 b=(R/e['published_path']).read_bytes();payload[e['original_path']]=gzip.decompress(b) if e['transport']=='gzip' else b
entries=json.loads(payload['input-manifest.json']);ok=[];missing=[]
for e in entries:
 a=e.get('authority');f=e.get('file')
 if not a or not f:missing.append(e);continue
 if '@' in a:
  repo,revpath=a.rsplit('@',1);rev,path=revpath.split(':',1);res=subprocess.run(['git','-C',repo,'show',rev+':'+path],capture_output=True)
  if res.returncode:assert f not in payload;missing.append(e);continue
  b=res.stdout
 else:b=pathlib.Path(a).read_bytes()
 assert hashlib.sha256(b).hexdigest()==e['sha256'] and len(b)==e['bytes'] and b==payload[f],f;ok.append(f)
# GMS is read as literal source with explicit unexpanded include boundary.
s=payload['inputs/stockcycle.gms'].decode();eq={int(k):re.sub(r'\s','',v) for k,v in re.findall(r'e(\d+)\.\.(.*?);',s,re.S)};assert set(eq)==set(range(1,99));Ds=[3,6,9,12,18,36,52,78,156]
coeff=re.findall(r'(\d+(?:\.\d+)?)/x(\d+)',eq[1]);assert len(coeff)==48 and [int(i) for c,i in coeff]==list(range(1,49));assert eq[1]=='-('+'+'.join(c+'/x'+i for c,i in coeff)+')+objvar=E=0';assert eq[2]=='+'.join('x'+str(i) for i in range(1,49))+'=L=300'
for r in range(48):
 bs=['b'+str(49+9*r+k) for k in range(9)];assert eq[r+3]=='-x'+str(r+1)+'+'+'+'.join(str(d)+'*'+b for d,b in zip(Ds,bs))+'=E=0';assert eq[r+51]=='+'.join(bs)+'=E=1';assert f'x{r+1}.lo = 3; x{r+1}.up = 156;' in s
assert list(map(int,re.findall(r'b(\d+)',re.search(r'Binary Variables(.*?);',s,re.S)[1])))==list(range(49,481));assert 'gams.u1' in s
loss=F(0);inexact=0
for c,i in coeff:
 errs=[]
 for d in Ds:
  q=F(float(c))/d;x=float(q)
  if F(x)>q:x=math.nextafter(x,-math.inf)
  assert F(x)<=q;errs.append(q-F(x));inexact+=F(x)!=q
 loss+=max(errs)
assert loss==F(7276171,351280770934898688) and inexact==306
# Both threshold-price artifacts are verified independently as well as preferred455.
C=R/'report/data/jc01-exact-resource-certificate/packet';model=json.loads((C/'source-model.json').read_text());thresholds={}
for mode,cs in [('literal_decimal',[F(c) for c,i in coeff]),('conditional_binary64_coefficients',[F(float(c)) for c,i in coeff])]:
 for suffix in ['minimal-certificate','integer-price-certificate']:
  cert=json.loads((C/f'{mode}-{suffix}.json').read_text());scale=cert['common_scale'];lam=F(cert['lambda']);assert F(cert['scaled_lambda'],scale)==lam;mins=[F(x,scale) for x in cert['scaled_reduced_minima']]
  assert all(m<=c/d+lam*d for c,m in zip(cs,mins) for d in Ds);assert sum(mins)-lam*300==sum(c/x for c,x in zip(cs,cert['point'][:48]))==F(cert['objective']);thresholds[mode+'/'+suffix]=str(lam)
 for r,g in enumerate(model['groups']):assert list(map(int,g['lengths']))==Ds and g['length_variable']==r and g['selectors']==list(range(48+9*r,57+9*r)) and F(g['cost'])==F(coeff[r][0])
out={'available_authorities_verified':len(ok),'unavailable_preserved':missing,'GMS_all_98_literal_equations_checked':True,'GMS_external_include_executed':False,'conditional_dyadic_downward_loss':str(loss),'inexact_coefficients':inexact,'all_four_certificate_prices':thresholds,'no_native_execution':True};(O/'source-authorities.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
