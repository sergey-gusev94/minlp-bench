"""Independent stdlib review. No author imports and no native code execution."""
from fractions import Fraction as F
import pathlib,json,hashlib,subprocess,math
B=pathlib.Path(__file__).resolve().parents[2]
O=pathlib.Path(__file__).resolve().parent

def ref(p):
 p=pathlib.Path(p);b=p.read_bytes();return {'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def owners(k):
 n=k['n_orig'];ncols=k['n_cols'];seen=set();sq={};edge={}
 assert 0<=n<=ncols
 lengths={len(k[x]) for x in ['term_kind','term_i','term_j','term_out','term_p','term_coeff','term_cst']};assert len(lengths)==1
 for t,i,j,o,p,a,b in zip(*(k[x] for x in ['term_kind','term_i','term_j','term_out','term_p','term_coeff','term_cst'])):
  assert n<=o<ncols and o not in seen;seen.add(o)
  if t==1 and p==2:
   assert 0<=i<n and i not in sq;sq[i]=o
  elif t==0:
   assert 0<=i<n and 0<=j<n and i!=j;edge[o]=(i,j)
  else:raise AssertionError(('unsupported observed descriptor',t))
 for z,w in enumerate(k['blf_w']):
  assert n<=w<ncols and w not in seen;seen.add(w)
  ab=[]
  for side in ['a','b']:
   ptr=k[f'blf_{side}_ptr'];l,r=ptr[z:z+2]
   assert r==l+1
   assert k[f'blf_{side}_coeffs'][l:r]==[1.0] and k[f'blf_{side}_const'][z]==0
   i=k[f'blf_{side}_cols'][l];assert 0<=i<n;ab.append(i)
  assert ab[0]!=ab[1];edge[w]=tuple(ab)
 assert all(i in sq and j in sq for i,j in edge.values())
 return sq,edge

def csc(o):
 m,n=o['m'],o['n'];cp,ri,va=o['col_ptr'],o['row_idx'],o['vals']
 assert len(cp)==n+1 and cp[0]==0 and cp[-1]==len(ri)==len(va)
 assert all(0<=r<m for r in ri) and all(a<=b for a,b in zip(cp,cp[1:]))
 assert len(o['x'])==n and len(o['dual'])==m
 assert len(o['end_col_status'])==n and len(o['end_basic_vars'])==m
 assert len(set(o['end_basic_vars']))==m and all(0<=j<n for j in o['end_basic_vars'])
 assert {j for j,t in enumerate(o['end_col_status']) if t==1}==set(o['end_basic_vars'])
 assert len(o['b'])==m and len(o['c'])==len(o['l'])==len(o['u'])==n
 rows=[{} for _ in range(m)]
 for j in range(n):
  for p in range(cp[j],cp[j+1]):
   r=ri[p];assert j not in rows[r];rows[r][j]=va[p]
 ns=o['source_n_cols'];assert n==ns+m
 for r in range(m):assert rows[r].get(ns+r)==1.0 and all(j<ns or j==ns+r for j in rows[r])
 cuts=o['cut_rows']
 for r,(cols,coefs,rhs) in zip(range(m-len(cuts),m),cuts):
  expected={j:a for j,a in zip(cols,coefs) if a}
  actual={j:a for j,a in rows[r].items() if j<ns and a}
  assert actual==expected and o['b'][r]==rhs
 return rows

def cert(c,old,k):
 i,j,ci,vi,vj,cols,vals,rhs=c;sq,edges=owners(k)
 assert abs(ci)<=2**26 and abs(vi)<=2**16 and abs(vj)<=2**16 and (vi or vj)
 assert i in sq
 expectcols=[i,sq[i]];numer=[-2*ci*vi,-vi*vi]
 if j is not None:
  assert j in sq
  p=cols[-1];assert edges[p] in [(i,j),(j,i)]
  expectcols +=[j,sq[j],p];numer +=[-2*ci*vj,-vj*vj,-2*vi*vj]
 assert cols==expectcols and len(set(cols))==len(cols)
 assert [F(v) for v in vals]==[F(n,2**32) for n in numer]
 assert F(rhs)==F(ci*ci,2**32)
 assert all(F(vals[t])<=0 for t in [1]+([3] if j is not None else []))
 lhs=sum(F(v)*F(old['x'][col]) for col,v in zip(cols,vals))
 margin=lhs-F(rhs)
 assert margin>F(1,10**9)*(1+abs(F(rhs))),margin
 # Every coefficient is exact, so the directed coefficient reserve is zero.
 return {'columns':cols,'gap':str(margin),'reserve':'0','rhs':str(F(rhs))}

result={'native_calls':0,'author_programs_imported':False,'observations':{},'certificates':{}}
for path in sorted(B.glob('nvs*.json')):
 if path.name.endswith(('-partial.json','-process.json','-failed.json')):continue
 x=json.loads(path.read_text());
 if 'calls' not in x:continue
 assert x['input']['sha256']=={'nvs13':'4bacacf1b5d32221113e7172084f79c85c1e959f9b424f7745ae0a00f68f4219','nvs18':'c20f360457925f92e7a4d97908a999008384b4324f62f567ed78637dbcbfb2a8'}[path.name.split('-')[0]]
 assert x['options']=={'threads':1,'deterministic':True,'max_nodes':1,'time_limit':600.0}
 assert len(x['calls'])==1
 call=x['calls'][0];k=call['spec_and_options'];sq,edges=owners(k)
 assert all('/discopt-baseline/venv/' in p for name,p in x['modules'].items() if name!='discopt._rust')
 assert x['modules']['discopt._rust']==x['extension']['path']
 assert ref(x['extension']['path'])=={key:x['extension'][key] for key in ['sha256','bytes']}
 obs=call['observations']
 result['observations'][path.name]={'observations':len(obs),'squares':len(sq),'edges':len(edges),'root_result':call['result']}
 if 'source_n_cols' not in obs[0]:continue
 for o in obs:csc(o)
 if x['mode']=='probe':
  assert len(obs)==2
  before,after=obs;assert before['source_lo']==after['source_lo'] and before['source_hi']==after['source_hi']
  assert before['source_descriptors']==after['source_descriptors']
  assert before['checkpoint']=='actual_post_oa_before_probe' and after['checkpoint']=='actual_after_probe'
  stages=after['probe_stages'];assert stages[2]==len(after['probe_certificates'])<=8 and stages[3]<=stages[2]
  result['certificates'][path.name]=[cert(c,before,k) for c in after['probe_certificates']]
  paid_lp,paid_p=after['probe_paid_work']
  assert after['checkpoint_lp_solves']-before['checkpoint_lp_solves']==paid_lp
  assert after['checkpoint_pivots']-before['checkpoint_pivots']==paid_p
  if after['probe_disposition']=='committed_decided':
   assert after['bound']>=before['bound'] and after['n']==before['n']+stages[3]
   assert len(after['cut_rows'])==len(before['cut_rows'])+stages[3]
   assert after['actual_start_col_status']==before['end_col_status']+[1]*stages[3]
   assert after['actual_start_basic_vars']==before['end_basic_vars']+list(range(before['n'],before['n']+stages[3]))
# Re-check the source-preservation record without relying on author's checker.
custody=json.loads((B/'custody-before.json').read_text())
protected=custody['protected'];assert len(protected)==476
status=subprocess.check_output(['git','-C',custody['protected_root'],'status','--porcelain=v1','--untracked-files=all'],text=True)
status={s[3:]:s[:2] for s in status.splitlines()}
for path,record in protected.items():
 assert ref(pathlib.Path(custody['protected_root'])/path)=={k:record[k] for k in ['sha256','bytes']}
 assert status[path]==record['status'] and status[path] in [' M','??']
result['protected_originals_exact_unstaged']=len(protected)
manifest=B/'review-target.json'
if manifest.exists():
 m=json.loads(manifest.read_text())
 for path,r in m['files'].items():assert ref(B/path)==r,path
 result['target']=ref(manifest);result['target_files_verified']=len(m['files'])
(O/'check-results.json').write_text(json.dumps(result,indent=2)+'\n')
print('independent evidence checks pass',len(result['observations']),'observations',sum(map(len,result['certificates'].values())),'certificates')
