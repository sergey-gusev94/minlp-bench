import pathlib,json,re,collections,itertools,math
from fractions import Fraction as F
O=pathlib.Path(__file__).parent;Q=O/'recovered';load=lambda p:json.loads(p.read_text());ff=lambda x:F.from_float(float.fromhex(x));kv=lambda s:dict(re.findall(r'(\w+)=([^\s()]+)',s));M=load(Q/'new/P/source-map.json');raw=(Q/'new/P/native/observer1/observer.txt').read_text().splitlines();vs={};values={};col={};rows=[];counts=collections.Counter()
for line in raw:
 if line.startswith('VAR '):d=kv(line);vs[int(d['id'])]=d
 if line.startswith('ACTIVE '):d=kv(line);values[int(d['id'])]=ff(d['value'])
 if line.startswith('COL '):d=kv(line);col[int(d['id'])]=d
 if line.startswith('ROW '):rows.append(line)
for i,d in col.items():assert values[i]==ff(d['primal'])
maxrow=F(0);maxbound=F(0)
for line in rows:
 d=kv(line);activity=ff(d['constant'])+sum(values[int(k)]*ff(v) for k,v in re.findall(r'(\d+):([^\s]+)',line));res=max(F(0),ff(d['lhs'])-activity,activity-ff(d['rhs']));maxrow=max(maxrow,res)
for i,d in col.items():maxbound=max(maxbound,F(0),ff(d['lb'])-values[i],values[i]-ff(d['ub']))
def expand(i,seen=None):
 if i in values:return values[i]
 d=vs[i];status=int(d['status'])
 if status==0:return expand(int(d['trans']))
 if status==3:return ff(d['lbglobal'])
 if status==4:return ff(d['constant'])+ff(d['scalar'])*expand(int(d['target']))
 if status==6:return ff(d['constant'])-expand(int(d['target']))
 if status==5:
  line=next(x for x in raw if x.startswith(f'VAR id={i} '));return ff(d['constant'])+sum(ff(v)*expand(int(k)) for k,v in re.findall(r'(\d+):([^\s]+)',line))
 raise ValueError((i,status))
for i in range(996):assert expand(i)==F(M['original_maps'][str(i)]['raw_history_evaluation'])
for root,tr in M['triples'].items():
 assert list(map(F,tr['scalar_box']))==[ff(vs[int(root)]['lborig']),ff(vs[int(root)]['uborig'])]
 for role,owner in zip(tr['roles'],tr['owners']):
  L,U=map(F,tr['boxes'][str(owner['column'])]);assert L<=ff(vs[role]['lborig'])<=ff(vs[role]['uborig'])<=U
# every policy center/refusal derives from actual inputs, not final polynomial alone
oldmaps={(x['checkpoint'],x['root']):x for x in load(Q/'old/JC04/source-map.json')['maps']}
for era in ['old','new']:
 for rec in load(Q/('old/JC04/results.json' if era=='old' else 'new/P/results.json')):
  tr=oldmaps[rec['checkpoint'],rec['root']] if era=='old' else M['triples'][str(rec['root'])];m,v,t=map(F,tr['stored_values'] if era=='old' else tr['query']);a,b=map(F,tr['physical_boxes'][0] if era=='old' else tr['scalar_box']);method=rec['method'];side=rec['side'];h,k,l=map(F,rec['matrix'])
  if method=='old':
   if h<0:u,w=F(1),F(0)
   elif l<0:u,w=F(0),F(1)
   elif h*l>=k*k:assert rec['status'].lower().startswith('psd');counts[era+'_PSD']+=1;continue
   elif h>0:u,w=-k/h,F(1)
   else:u,w=-(l+1)/(2*k),F(1)
   if rec.get('center') is not None and w:assert F(rec['center'])==-u/w
   assert h*u*u+2*k*u*w+l*w*w<0
  elif method=='fixed':assert F(rec['center'])==0
  elif method=='midpoint':assert F(rec['center'])==(a+b)/2
  elif method=='mean':assert F(rec['center'])==m
  else:
   assert method in ['float_opt','finite'];mf,vf,af,bf=map(float,[m,v,a,b]);ep=af if side=='A' else bf;hf=mf-af if side=='A' else bf-mf;kf=vf-af*mf if side=='A' else bf*mf-vf
   refuse=hf<=2**-40*max(1,abs(mf),abs(ep));assert refuse==('refus' in rec['status'].lower())
   if refuse:counts[era+'_finite_refusals']+=1;continue
   assert F(rec['center'])==F(kf/hf)
  counts[era+'_methods_checked']+=1
# all four controls have same endpoints and all LP count lines (time/rate omitted).
endpoint=[];LP=[]
for run in ['retry1','ordinary2','observer1','observer2']:
 txt=(Q/f'new/P/native/{run}/stdout.log').read_text();ls=txt.splitlines();ep=[x.strip() for x in ls if any(x.lstrip().startswith(k) for k in ['SCIP Status','Primal Bound','Dual Bound','Solving Nodes'])];endpoint.append(ep[:4])
 start=next(i for i,x in enumerate(ls) if re.match(r'^LP\s+:',x));part=ls[start:start+16];LP.append([re.sub(r'\s+',' ',x).strip() for x in part]);counts['controls']+=1
assert all(x==endpoint[0] for x in endpoint)
LPcounts=[]
for part in LP:
 z=[]
 for line in part[1:]:
  if ':' not in line:continue
  label,fields=line.split(':',1);v=fields.split()
  if label in ['primal LP','dual LP','lex dual LP','barrier LP','unstable resolves','diving/probing LP','strong branching','(at root node)','conflict analysis']:
   z.append([label,v[1],v[2],v[6] if len(v)>6 else None])
 LPcounts.append(z)
assert all(x==LPcounts[0] for x in LPcounts)
# Exact illustrative dual-price/slack identities and ray return; these supplement proofs.
for beta in map(F,[-7,-1,0,1,3,12]):
 V=[F(1),F(2)];A=[F(3),F(5)];c=[F(1),F(1)];
 for p0 in [F(0),F(1,4),F(1,2),F(1)]:
  p=[p0,(1-p0)/2];eta=[max(F(0),a-beta*v) for a,v in zip(A,V)];D=beta+sum(ci*e for ci,e in zip(c,eta));lhs=sum(ai*pi for ai,pi in zip(A,p));gap=sum(e*(ci-pi)+max(F(0),beta*v-ai)*pi for e,ci,pi,v,ai in zip(eta,c,p,V,A));assert D-lhs==gap>=0;counts['dual_price_fixtures']+=1
for scale in [F(1,8),F(1,2),F(2),F(16)]:
 for step in [F(1,3),F(2),F(10)]:assert (1/(step/scale))/scale==1/step;counts['ray_return_fixtures']+=1
out={'counts':dict(counts),'all_rows':len(rows),'all_columns':len(col),'raw_original_histories':996,'row_residual_max':str(maxrow),'bound_residual_max':str(maxbound),'endpoint_controls':endpoint,'LP_controls':LPcounts,'note':'LP statistics read and assessed from complete logs; endpoint and LP count equality are program-asserted here. No native execution.'};(O/'supplement.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
