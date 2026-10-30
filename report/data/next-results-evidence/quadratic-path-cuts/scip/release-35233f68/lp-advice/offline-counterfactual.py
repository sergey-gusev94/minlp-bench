"""Read exact-hex native LP snapshot; compare copies in independent HiGHS.
No live SCIP cut injection. Native and offline objectives are cross-checked.
"""
from pathlib import Path
from fractions import Fraction as F
import highspy,numpy as np,json,hashlib,math,time
P=Path(__file__).resolve().parent;BASE=P.parent
snap=P/'nvs24-point10.tsv';exp=BASE/'math-advice/nvs24_export.results.json'
cols={};rows={};entries={};best={};meta=None;bestcheck=None
for l in snap.read_text().splitlines():
 t=l.split('\t')
 if t[0]=='META':meta=t[1:]
 elif t[0]=='COL':cols[int(t[1])]={'id':int(t[2]),'name':t[3],'obj':float.fromhex(t[4]),'lb':float.fromhex(t[5]),'ub':float.fromhex(t[6]),'x':float.fromhex(t[7])}
 elif t[0]=='ROW':rows[int(t[1])]={'name':t[2],'lhs':float.fromhex(t[3]),'rhs':float.fromhex(t[4]),'constant':float.fromhex(t[5]),'nLPNonz':int(t[6])};entries[int(t[1])]=[]
 elif t[0]=='ENTRY':
  r,c=int(t[1]),int(t[2]);assert c>=0,'unsupported_nonLP_entry';entries[r].append((c,float.fromhex(t[3])))
 elif t[0]=='BESTSOURCE':best[int(t[1])]=float.fromhex(t[3])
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
export=json.loads(exp.read_text());id_to_c={v['id']:i for i,v in cols.items()};ci=np.array([id_to_c[r['column']] for r in export['row']],dtype=np.int32);cv=np.array([float.fromhex(r['exported_hex']) for r in export['row']],dtype=float);rhs=float.fromhex(export['rhs_export_hex'])
x=np.array([cols[i]['x'] for i in range(nc)]);c=np.array(lp.col_cost_);assert len(set(ci))==len(ci)
def residual(xx,added=False):
 rowvals=[sum(v*xx[j] for j,v in entries[r]) for r in range(nr)];viol=[max(0.,lp.row_lower_[r]-rowvals[r],rowvals[r]-lp.row_upper_[r]) for r in range(nr)]
 bound=max(max(0.,lp.col_lower_[i]-xx[i],xx[i]-lp.col_upper_[i]) for i in range(nc))
 return {'max_row_abs_violation':max(viol),'max_bound_abs_violation':bound,'added_row_lhs_minus_rhs':float(cv@xx[ci]-rhs) if added else None}
def configure():
 h=highspy.Highs()
 for k,v in {'output_flag':False,'threads':1,'solver':'simplex','presolve':'off','parallel':'off','random_seed':0,'time_limit':5.0,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9}.items():assert h.setOptionValue(k,v)==highspy.HighsStatus.kOk
 assert h.passModel(lp)==highspy.HighsStatus.kOk
 return h
def solve(h,added=False):
 start=time.monotonic();ret=h.run();elapsed=time.monotonic()-start;info=h.getInfo();sol=h.getSolution();xx=np.array(sol.col_value)
 return {'return':str(ret),'status':str(h.getModelStatus()),'objective':h.getObjectiveValue(),'simplex_iteration_count':info.simplex_iteration_count,'elapsed_s':elapsed,'row_residuals':residual(xx,added),'source_means':{str(i):float(xx[id_to_c[i]]) for i in [11,12,20]},'source_squares':{str(i):float(xx[id_to_c[i]]) for i in [23,24,73]}}
trials=[]
for k in range(3):
 h=configure();baseline=solve(h);h.addRow(rhs,highspy.kHighsInf,len(ci),ci,cv);warm=solve(h,True)
 h2=configure();h2.addRow(rhs,highspy.kHighsInf,len(ci),ci,cv);cold=solve(h2,True)
 trials.append({'baseline':baseline,'row_added_warm':warm,'row_added_cold':cold,'objective_delta_warm':warm['objective']-baseline['objective'],'objective_delta_cold':cold['objective']-baseline['objective']})
# Exact directed-export graph evaluation of the native incumbent's source means.
physical={11:F(best[11]),12:F(best[12]),20:F(best[20])};column_graph={11:physical[11],12:physical[12],23:physical[11]**2,24:physical[12]**2,73:physical[20]**2,75:physical[11]*physical[12],64:physical[11]*physical[20]};graph_margin=sum(F(float.fromhex(r['exported_hex']))*column_graph[r['column']] for r in export['row'])-F(rhs)
hash=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
result={'scope':'OFFLINE_LP_COUNTERFACTUAL_ONLY; row never installed in live SCIP; no native activation or speed claim','source_sha256':hash(Path(__file__)),'snapshot_sha256':hash(snap),'export_receipt_sha256':hash(exp),'highs_version':highspy.Highs().version(),'options':{'threads':1,'solver':'simplex','presolve':'off','parallel':'off','random_seed':0,'time_limit':5.0,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9},'snapshot_metadata':{'visit':int(meta[0]),'columns':nc,'rows':nr,'native_LP_obj':float.fromhex(meta[3]),'native_LP_column_obj':float.fromhex(meta[4]),'native_loose_obj':float.fromhex(meta[5]),'pending_cuts':int(meta[7]),'separation_round':int(meta[8]),'LP_iterations':int(meta[9]),'cuts_applied':int(meta[10])},'native_snapshot_objective_dot_c':float(c@x),'native_snapshot_residuals':residual(x,True),'native_snapshot_row_exact_margin':str(sum(F(v)*F(xi) for v,xi in zip(cv,x[ci]))-F(rhs)),'trials':trials,'native_incumbent_check':bestcheck,'native_incumbent_sources':best,'native_incumbent_row_graph_margin_exact':str(graph_margin),'native_incumbent_row_graph_margin_float':float(graph_margin),'limitations':['Snapshot is a finite root LP; copied LP does not run propagation, cut selection, aging or later solver callbacks.','Independent HiGHS numerics may differ from SoPlex and are cross-checked against captured objective and residuals.','Offline simplex iteration counts are mechanism diagnostics only, not SCIP work or speed measurements.','SCIP original-solution check is its floating feasibility contract, not an exact original-model feasibility proof.']}
(P/'offline-counterfactual.results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'metadata':result['snapshot_metadata'],'native_row_margin':float(F(result['native_snapshot_row_exact_margin'])),'trials':trials,'incumbent':bestcheck,'incumbent_graph_margin':float(graph_margin)},indent=2))
