"""Bounded independent offline LP counterfactuals for selected native JC02 rows.
Live SCIP performs observation only. All row additions/reoptimization are HiGHS copies.
"""
from pathlib import Path
from fractions import Fraction as F
import importlib.util,highspy,numpy as np,json,hashlib,math,time,csv
P=Path(__file__).resolve().parent;BASE=P.parent.parent;MATH=BASE/'math-advice'
sp=importlib.util.spec_from_file_location('scan_fresh',MATH/'scan_fresh.py');sf=importlib.util.module_from_spec(sp)
import sys
sys.path.insert(0,str(MATH));sp.loader.exec_module(sf)
hash=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
scans={r['name']:r for r in json.loads((MATH/'scan_delayed.results.json').read_text())['results']}
selections=[]
for name in ['nvs17','nvs19']:
 c=scans[name]['best'];selections.append({'label':name+'-strongest-post-pending0-uniform','name':name,'point':c['point'],'path':c['path'],'mask':c['mask'],'scales':c['scale'],'reason':'strongest reported post-pending0 uniform/fan candidate; no closure-screen exclusion'})
c=scans['nvs24']['best_necessary_screen'];selections.append({'label':'nvs24-exact-generic31','name':'nvs24','point':10,'path':c['path'],'mask':c['mask'],'scales':c['scale'],'reason':'strongest reported exact-generic31 certificate after exact necessary screens'})
for scales in [[7,8,2,2,0],[17,20,6,5,0]]:selections.append({'label':'nvs24-simple-'+','.join(map(str,scales)),'name':'nvs24','point':10,'path':c['path'],'mask':c['mask'],'scales':list(map(str,scales)),'reason':'explicit requested simple rational scale candidate'})
c=scans['nvs24']['best'];selections.append({'label':'nvs24-strongest-uniform','name':'nvs24','point':10,'path':c['path'],'mask':c['mask'],'scales':c['scale'],'reason':'additional strongest overall post-pending0 uniform candidate on same saved LP'})
(P/'counterfactual-selection.json').write_text(json.dumps({'source_receipt_sha256':hash(MATH/'scan_delayed.results.json'),'selection_before_offline_outcomes':selections},indent=2)+'\n')

def snapshot(name,visit):
 file=P/(name+'-point'+str(visit)+'.tsv');cols={};rows={};entries={};best={};meta=None;bestcheck=None
 for l in file.read_text().splitlines():
  t=l.split('\t')
  if t[0]=='META':meta=t[1:]
  elif t[0]=='COL':cols[int(t[1])]={'id':int(t[2]),'name':t[3],'obj':float.fromhex(t[4]),'lb':float.fromhex(t[5]),'ub':float.fromhex(t[6]),'x':float.fromhex(t[7])}
  elif t[0]=='ROW':rows[int(t[1])]={'name':t[2],'lhs':float.fromhex(t[3]),'rhs':float.fromhex(t[4]),'constant':float.fromhex(t[5]),'nLPNonz':int(t[6])};entries[int(t[1])]=[]
  elif t[0]=='ENTRY':
   r,c=int(t[1]),int(t[2]);assert c>=0,'unsupported_nonLP_entry';entries[r].append((c,float.fromhex(t[3])))
  elif t[0]=='BESTSOURCE':best[int(t[1])]=F(float.fromhex(t[3]))
  elif t[0]=='BEST':bestcheck={'SCIPcheckSolOrig_feasible':bool(int(t[1])),'original_obj':float.fromhex(t[2])}
 assert all(len(entries[r])==rows[r]['nLPNonz'] for r in rows)
 inf=float.fromhex(meta[6]);nc,nr=len(cols),len(rows)
 def limit(x):return highspy.kHighsInf if x>=inf else -highspy.kHighsInf if x<=-inf else x
 lp=highspy.HighsLp();lp.num_col_=nc;lp.num_row_=nr;lp.col_cost_=[cols[i]['obj'] for i in range(nc)];lp.col_lower_=[limit(cols[i]['lb']) for i in range(nc)];lp.col_upper_=[limit(cols[i]['ub']) for i in range(nc)];lp.row_lower_=[limit(rows[i]['lhs'])-rows[i]['constant'] for i in range(nr)];lp.row_upper_=[limit(rows[i]['rhs'])-rows[i]['constant'] for i in range(nr)];lp.a_matrix_.format_=highspy.MatrixFormat.kRowwise
 start=[0];idx=[];val=[]
 for r in range(nr):
  for c,v in entries[r]:idx.append(c);val.append(v)
  start.append(len(idx))
 lp.a_matrix_.start_=start;lp.a_matrix_.index_=idx;lp.a_matrix_.value_=val
 return {'file':file,'cols':cols,'entries':entries,'best':best,'bestcheck':bestcheck,'lp':lp,'meta':{'visit':int(meta[0]),'columns':nc,'rows':nr,'native_LP_obj':float.fromhex(meta[3]),'native_LP_column_obj':float.fromhex(meta[4]),'native_loose_obj':float.fromhex(meta[5]),'pending_cuts':int(meta[7]),'separation_round':int(meta[8]),'LP_iterations':int(meta[9]),'cuts_applied':int(meta[10])}}

def export(sel,point,best):
 ids=sel['path'];mask=sel['mask'];a,x,g,y,z=map(F,sel['scales']);r=[a,x,y,z];linear=[2*g*a,-2*g*x,-2*g*y,2*g*z];cross=[-2*a*x,2*x*y,-2*y*z]
 A=[];B=[];bounds={};values={};roles={};co={};graph={};constant=g*g
 def add(col,v,L,U,val,role,atom):
  if not v:return
  co[col]=co.get(col,F(0))+v
  if col in bounds and (bounds[col]!=(L,U) or graph[col]!=atom):raise ValueError('aliased_column_ranges_or_graph')
  bounds[col]=(L,U);values[col]=val;graph[col]=atom;roles.setdefault(col,[]).append(role)
 for i,v in enumerate(ids):
  _,typ,l,u,m=point['vs'][v];w=u-l;assert w>0 and max(abs(l),abs(u))<10**20;c=(mask>>i)&1;t=1-2*c;A.append(F(c)-t*l/w);B.append(F(t)/w);constant+=r[i]**2*A[i]**2+linear[i]*A[i]
 for i in range(3):constant+=cross[i]*A[i]*A[i+1]
 for i,v in enumerate(ids):
  _,typ,l,u,m=point['vs'][v];vv=2*r[i]**2*A[i]*B[i]+linear[i]*B[i]
  if i:vv+=cross[i-1]*A[i-1]*B[i]
  if i<3:vv+=cross[i]*B[i]*A[i+1]
  if typ==0:vv+=r[i]**2*B[i]**2
  elif r[i]:
   q,pos,neg,val=point['sq'][v];assert q>=0 and pos>0
   add(q,r[i]**2*B[i]**2,F(0) if l<=0<=u else min(l*l,u*u),max(l*l,u*u),val,'square:'+str(v),best[v]**2)
  add(v,vv,l,u,m,'mean:'+str(v),best[v])
 for i in range(3):
  if not cross[i]:continue
  v,w=ids[i:i+2];q,pos,neg,val=point['ed'][tuple(sorted((v,w)))];assert q>=0 and pos>0 and neg>0;l,u=point['vs'][v][2:4];L,U=point['vs'][w][2:4];pr=[l*L,l*U,u*L,u*U];add(q,cross[i]*B[i]*B[i+1],min(pr),max(pr),val,'product:'+str((v,w)),best[v]*best[w])
 co={k:v for k,v in co.items() if v};factor=F(1)/max(map(abs,co.values()));co={k:v*factor for k,v in co.items()};rhs=-constant*factor
 exp={k:F(float(v)) for k,v in co.items()};reserve=sum(min((exp[k]-v)*bounds[k][0],(exp[k]-v)*bounds[k][1]) for k,v in co.items());target=rhs+reserve;b=float(target)
 if F(b)>target:b=math.nextafter(b,-math.inf)
 margin=sum(exp[k]*values[k] for k in co)-F(b);atom_margin=sum(exp[k]*graph[k] for k in co)-F(b);recession=all(exp[k]>=0 for k in co if any(v.startswith('square:') for v in roles[k]));assert recession
 return {'selection':sel,'factor':str(factor),'rhs_exact':str(rhs),'reserve':str(reserve),'rhs_export_hex':b.hex(),'native_query_margin_exact':str(margin),'native_query_margin':float(margin),'native_incumbent_graph_margin_exact':str(atom_margin),'native_incumbent_graph_margin':float(atom_margin),'direct_square_recession_signs_nonnegative':recession,'coefficient_ratio':max(abs(float(v)) for v in exp.values())/min(abs(float(v)) for v in exp.values()),'terms':[{'column':k,'roles':roles[k],'exact':str(v),'exported_hex':float(exp[k]).hex(),'graph_bounds':list(map(str,bounds[k]))} for k,v in co.items()]}

opts={'output_flag':False,'threads':1,'solver':'simplex','presolve':'off','parallel':'off','random_seed':0,'time_limit':5.0,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}
def configure(lp):
 h=highspy.Highs()
 for k,v in opts.items():assert h.setOptionValue(k,v)==highspy.HighsStatus.kOk
 assert h.passModel(lp)==highspy.HighsStatus.kOk
 return h

def rowarrays(row,cols):
 ids={v['id']:i for i,v in cols.items()};return np.array([ids[r['column']] for r in row['terms']],dtype=np.int32),np.array([float.fromhex(r['exported_hex']) for r in row['terms']]),float.fromhex(row['rhs_export_hex'])
def solve(h,snap,added):
 start=time.monotonic();ret=h.run();elapsed=time.monotonic()-start;info=h.getInfo();xx=np.array(h.getSolution().col_value);lp=snap['lp'];cols=snap['cols'];nr=lp.num_row_;nc=lp.num_col_;rowvals=[sum(v*xx[j] for j,v in snap['entries'][r]) for r in range(nr)];viol=[max(0.,lp.row_lower_[r]-rowvals[r],rowvals[r]-lp.row_upper_[r]) for r in range(nr)];bound=max(max(0.,lp.col_lower_[i]-xx[i],xx[i]-lp.col_upper_[i]) for i in range(nc));margins=[]
 for row in added:
  ci,cv,b=rowarrays(row,cols);margins.append(float(cv@xx[ci]-b))
 return {'status':str(h.getModelStatus()),'return':str(ret),'objective':h.getObjectiveValue(),'simplex_iterations':info.simplex_iteration_count,'elapsed_s':elapsed,'max_row_abs_violation':max(viol),'max_bound_abs_violation':bound,'added_row_margins':margins,'column_values_hex':[float(v).hex() for v in xx]}
def add(h,row,cols):
 ci,cv,b=rowarrays(row,cols);assert h.addRow(b,highspy.kHighsInf,len(ci),ci,cv)==highspy.HighsStatus.kOk

def run():
 allout=[]
 with Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').open() as f:metadata={r['name']:r for r in csv.DictReader(f,delimiter=';')}
 for name,visit in [('nvs17',3),('nvs19',3),('nvs24',10)]:
  snap=snapshot(name,visit);lp=snap['lp'];point=next(p for p in sf.points(P/(name+'-snapshot.log')) if p['number']==visit);prior=next(p for p in sf.points(BASE/'delayed'/(name+'.log')) if p['number']==visit);assert point==prior,'source_query_not_reproduced'
  rs=[export(s,point,snap['best']) for s in selections if s['name']==name];out={'name':name,'snapshot_sha256':hash(snap['file']),'native_metadata':snap['meta'],'original_query_exactly_reproduced':True,'native_incumbent':snap['bestcheck'],'native_incumbent_sources':{str(k):str(v) for k,v in snap['best'].items()},'metadata_reference':{'primalbound':metadata[name]['primalbound'],'dualbound':metadata[name]['dualbound'],'source':'pinned local instancedata.csv; no reference point available'},'rows':rs,'individual':[]}
  for row in rs:
   trials=[]
   for repeat in range(3):
    h=configure(lp);base=solve(h,snap,[]);add(h,row,snap['cols']);warm=solve(h,snap,[row]);coldh=configure(lp);add(coldh,row,snap['cols']);cold=solve(coldh,snap,[row]);trials.append({'baseline':base,'warm':warm,'cold':cold,'warm_objective_delta':warm['objective']-base['objective'],'cold_objective_delta':cold['objective']-base['objective']})
   out['individual'].append({'label':row['selection']['label'],'trials':trials});print(name,row['selection']['label'],'native margin',row['native_query_margin'],'warm/cold objdelta',trials[0]['warm_objective_delta'],trials[0]['cold_objective_delta'],'statuses',trials[0]['warm']['status'],trials[0]['cold']['status'],flush=True)
  if len(rs)>1:
   h=configure(lp);base=solve(h,snap,[])
   for row in rs:add(h,row,snap['cols'])
   warm=solve(h,snap,rs);coldh=configure(lp)
   for row in rs:add(coldh,row,snap['cols'])
   cold=solve(coldh,snap,rs);out['combined']={'baseline':base,'warm':warm,'cold':cold,'warm_objective_delta':warm['objective']-base['objective'],'cold_objective_delta':cold['objective']-base['objective']};print(name,'COMBINED','warm/cold objdelta',out['combined']['warm_objective_delta'],out['combined']['cold_objective_delta'],flush=True)
  allout.append(out)
 result={'scope':'OFFLINE_LP_COUNTERFACTUAL_ONLY; no live SCIP row injection; no default activation or speed claim','source_sha256':hash(Path(__file__)),'selection_sha256':hash(P/'counterfactual-selection.json'),'export_implementation_contract':'exact dyadic finite source normalization, exact affine expansion/coalescing, directed graph-box reserve/RHS, direct physical nonnegative square recession signs; no production lifetime/export-API qualification','highs_version':highspy.Highs().version(),'options':opts,'reference_metadata_sha256':hash(Path('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv')),'results':allout,'limitations':['Independent HiGHS solver/basis differs from native SoPlex; compare finite numerical objectives and full saved primal residuals, not exact objective equality.','Offline copies do not run propagation, nonlinear enforcement, cut selection/aging or subsequent callbacks; zero LP bound gain cannot rule out later search/work benefits.','SCIPcheckSolOrig is SCIP floating feasibility contract; row graph margin is exact for stored incumbent source values.','Finite selected LPs/rows cannot prove family absence or no benefit on other queries.','Elapsed time and pivots are offline mechanism diagnostics, not SCIP speed evidence.']}
 (P/'offline-rows.results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':run()
