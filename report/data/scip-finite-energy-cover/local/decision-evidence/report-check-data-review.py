#!/usr/bin/env python3
"""Review saved native finite-cover report event; no raw replay or solver work."""
import argparse,collections,csv,hashlib,io,json,re,subprocess
from pathlib import Path
ANCHOR='376af3a3bd7cc463087d4e3d26045ee691425308'
ROOT='7a25c30ae6d0826565870c49f7fc43f288de44e6c4b6b0a1005a2db504bd0656'
NOTE='76b030943c764060834b7b5f8689f30de69e9d08fc18361a9510964f154b5d64'
RECEIPT='1b1728e1ee9405e21d12d2303a212a329a009ded91110684da5731694978cdee'
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);p.add_argument('--output',type=Path,required=True);a=p.parse_args();w=a.repo.resolve();hashes={}
 def read(p):
  path=Path(p);path=path if path.is_absolute() else w/path;b=path.read_bytes();hashes[str(p)]=hashlib.sha256(b).hexdigest();return b
 def js(p):return json.loads(read(p))
 def old(p):return subprocess.check_output(['git','show',ANCHOR+':'+p],cwd=w)
 oldmatrix=json.loads(old('report/data/campaign-decisions/measured-decisions.json'));matrix=js('report/data/campaign-decisions/measured-decisions.json');assert len(oldmatrix)==20 and len(matrix)==21 and matrix[:-1]==oldmatrix
 oldledger=old('report/decisions.csv');ledger=read('report/decisions.csv');assert ledger.startswith(oldledger)
 priorrows=list(csv.DictReader(io.StringIO(oldledger.decode())));rows=list(csv.DictReader(io.StringIO(ledger.decode())));assert len(priorrows)==25 and len(rows)==26 and rows[:-1]==priorrows
 events=[r for r in rows if r['kind']=='feature'];latest={(r['solver'],r['name']):r for r in events};assert len(events)==22 and len(latest)==21
 assert collections.Counter(x['accepted_recommendation'] for x in matrix)=={'on':16,'off':5}
 for x in matrix:
  solver=x.get('solver',x['feature'].split('-',1)[0]);e=latest[(solver,x['feature'].removeprefix(solver+'-'))]
  assert e['outcome']==x['accepted_recommendation'] and e['commit']==x['candidate'] and e['baseline']==x['baseline'] and e['runs'].split()==x.get('runs',[x['run']])
  assert x['merged'] is False and x['branch_switch_default']==('simplex' if x['feature']=='discopt-highs-node-lp-v2' else 'off')
 x=matrix[-1];assert x['feature']=='scip-finite-energy-cover' and x['candidate']=='ca411b9e6de604987a26d475722998e64a11ca29' and x['run']=='40590313958'
 root=js(x['root_receipt']);assert hashes[x['root_receipt']]==x['root_receipt_sha256']==ROOT
 assert x['accepted_recommendation']==root['accepted_recommendation']=='off' and x['numerical_default']==root['numerical_default']=='off' and x['judgment_override'] is False
 assert x['runs']==[str(z) for z in root['used_runs']]==['40555497107','40590313958'] and x['used_run_roles']==root['used_run_roles']
 assert x['feature_runs']==['40590313958'] and x['diagnostic_runs']==['40555497107']
 analysis=js('report/features/generated/scip-finite-energy-cover/analysis.json');run=js(x['artifacts']+'/run.json')
 assert analysis['arms']==run['arms'] and run['set']=='full' and run['time_limit']==60 and run['workers']==48
 assert x['baseline']==run['arms']['base']['sha']=='a767087e2e1cc3908eb4fbb9581b2336a9a4529b' and run['arms']['base']['opts']=={}
 assert x['candidate_options']==run['arms']['cand']['opts']=={'presolving/finiteenergycover/enabled':'TRUE'}
 for k,v in [('full','full'),('affected','affected'),('self_comparison_full','self_comparison'),('self_comparison_affected','self_comparison_affected'),('limits','full_limit_comparison_from_summary')]:assert x[k]==analysis[v]
 for k in ['full','affected']:
  assert x[k]['instances']==root[k]['n'] and x[k]['sgm_ratio']==root[k]['full_ratio']['ratio'] and x[k]['both_finished_sgm_ratio']==root[k]['common_ratio']['ratio']
 assert x['full']['finished']=={'base':796,'cand':794} and x['full']['gained']==[] and set(x['full']['lost'])=={'crudeoil_lee2_09','crudeoil_lee3_05'} and set(x['full']['borderline_flips'])==set(x['full']['lost'])
 assert x['full']['large_slowdowns']==[] and x['affected']['instances']==2 and x['affected']['sgm_ratio']==1.0 and x['affected_aggregate_meaningful'] is False
 assert x['paired_limit_quality']==root['paired_limit_quality']
 assert x['limits']['incumbent_change']=={'better':5,'worse':3,'same':627,'missing':166} and x['limits']['bound_change']=={'better':66,'worse':97,'same':577,'missing':61}
 original=Path('/home/sgusev/work/minlp-campaign/finite-energy-cover/scip');note=read(str(original/'decision-investigation.md'));receipt=read(str(original/'decision-investigation-receipt.json'));assert hashes[str(original/'decision-investigation.md')]==NOTE and hashes[str(original/'decision-investigation-receipt.json')]==RECEIPT
 q=js(str(original/'decision-audit/raw-audit.json'));paired=q['paired_limit_instance_rows'];assert len(paired)==801 and q['all_raw_classifications_semantics_rounded_times_match_csv'] is True
 copied='report/data/scip-finite-energy-cover/local/decision-evidence/'
 for f in ['decision-investigation.md','decision-investigation-receipt.json','decision-audit/raw-audit.json']:
  assert read(copied+f)==read(str(original/f)),f
 csvdata={r['instance']:r for r in csv.DictReader(io.StringIO(read(x['artifacts']+'/instances.csv').decode()))}
 quality=read('report/features/generated/scip-finite-energy-cover/quality.tex').decode();tables=re.findall(r'\\begin\{longtable\}.*?\\end\{longtable\}',quality,re.S);assert len(tables)==2
 pattern=r'\\path\{([^}]+)\}(\$\^\\dagger\$)?\s*&\s*(min|max)\s*&\s*([^&]+)&\s*([^&]+)&\s*([^&]+)&\s*(.*?)\\\\'
 counts=[]
 def fmt(v):
  if v=='':return '--'
  try:return format(float(v),'.8g')
  except ValueError:return v
 for kind,table,n,key in [('incumbent',tables[0],3,'objective'),('bound',tables[1],97,'bound')]:
  want=[r for r in paired if r[kind+'_comparison']==-1];got=re.findall(pattern,table);assert len(want)==len(got)==n
  assert [r[0] for r in got]==[r['name'] for r in want] and len({r[0] for r in got})==n
  for z,d in zip(got,want):
   name,mark,sense,pr,du,base,cand=z;r=csvdata[name];assert sense==d['objsense'] and not mark
   assert [s.strip() for s in [pr,du,base,cand]]==[fmt(r[k]) for k in ['ref_primal','ref_dual','base_'+key,'cand_'+key]],(name,z,r)
  counts.append(n)
 assert counts==[3,97]
 reconciliation=js('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-21/calculator-reconciliation.json');assert reconciliation['root_receipt_sha256']==ROOT and reconciliation['base_csv_fields_compared']==11263 and reconciliation['baseline_differences']==0
 # Selected target CSV and saved prose only, no raw classification/aggregation.
 for n in ['ball_mk2_10','ball_mk2_30']:
  r=csvdata[n];assert r['base_class']==r['cand_class']=='solved' and r['base_time']==r['cand_time']=='0.03' and float(r['base_nodes'])==1 and float(r['cand_nodes'])==0
  assert all(float(r[k])==0 for k in ['base_objective','base_bound','cand_objective','cand_bound'])
 prov=read('report/provenance/scip-finite-energy-cover.tex').decode();cur=prov.split('\\subsection{Current measured assessment: 40590313958}',1)[1]
 assert ('\\texttt{off}' in cur or 'recommendation is off, agreeing with the numerical default' in cur) and 'features/generated/scip-finite-energy-cover/quality' in cur and 'features/generated/scip-finite-energy-cover/affected' in cur
 # Topic result and discussion filenames are bound if available; parent provides notification once ready.
 result=read('report/results/scip-finite-energy-cover.tex').decode()
 topic=read('report/topics/finite-energy-cover.tex').decode()
 discussion=read('report/topics/discussion/finite-energy-cover.tex').decode()
 assert 'Both implementations are now recommended off' in discussion and 'Discopt explicitly overrides its mechanical ON default' in discussion and 'SCIP agrees with its mechanical OFF default' in discussion
 assert r'Recommendation \texttt{off}, agreeing with the numerical default.' in result
 for name in ['ball_mk2_10','ball_mk2_30']:
  assert r'\path{'+name+'} & 0.03 & 1 & 0.03 & 0' in result
  for v in root['individual_target_raw_times'][name].values():assert format(v,'.12f') in result
 plain=' '.join(result.split());discplain=' '.join(discussion.split())
 for phrase in ['no meaningful timing gain','not server activation counters','setup and enabled copied-child work remain possible and unmeasured','no individual change is attributed']:
  assert phrase in plain.lower(),phrase
 assert 'Three worse incumbent outcomes include one disappearance, and 97 bounds weaken.' in discussion
 assert r'\input{results/scip-finite-energy-cover}' in topic and r'\input{topics/discussion/finite-energy-cover}' in topic
 implementation=read('report/features/scip-finite-energy-cover.tex').decode();oldimplementation=old('report/features/scip-finite-energy-cover.tex').decode()
 assert oldimplementation.replace('is now published in PR12; its first performance measurement is pending.','is published in PR12. The current measured result is recorded below.')==implementation

 # Record exact source data scope without rerunning any saved classification scripts.
 output={'status':'PASS','scope':'Current saved CSV/root/prose consistency only; assigned3218 raw audit reused without replay; no source/proof/tests/solves.','comparison_commit':ANCHOR,'prior_matrix_records_unchanged':20,'prior_ledger_rows_unchanged':25,'prior_ledger_exact_prefix_sha256':hashlib.sha256(oldledger).hexdigest(),'current_features':21,'current_on':16,'current_off':5,'feature_events':22,'new_feature':'scip-finite-energy-cover','root_sha256':ROOT,'candidate':x['candidate'],'feature_primary_run':x['run'],'used_runs':x['runs'],'accepted_recommendation':'off','numerical_default':'off','judgment_override':False,'all100_adverse_rows_and500_display_fields_match_saved_audit_labels_andCSV':True,'display_format':'.8g','no_target_timing_gain_nodes1to0_each':True,'all_adverse_incumbents':['ngone','parabol5_2_4','slay10h'],'paired_limits':801,'reference_cases':759,'adverse_incumbents':3,'weaker_bounds':97,'means':{'final_gap':x['limits']['final_gap'],'primal_gap':x['limits']['primal_gap'],'dual_gap':x['limits']['dual_gap']},'base_csv_identity_reconciliation_reused':11263,'full_sgm_ratio':x['full']['sgm_ratio'],'common_sgm_ratio':x['full']['both_finished_sgm_ratio'],'assigned_raw_note_sha256':NOTE,'assigned_raw_receipt_sha256':RECEIPT,'input_sha256':hashes}
 a.output.write_text(json.dumps(output,indent=2)+'\n');print('PASS:20 old records/25-row ledgerprefix unchanged;21current16ON5OFF/22events;nativecoverOFF/defaultOFF;all100adverse rows/500cells match saved labels+CSV.')
if __name__=='__main__':main()
