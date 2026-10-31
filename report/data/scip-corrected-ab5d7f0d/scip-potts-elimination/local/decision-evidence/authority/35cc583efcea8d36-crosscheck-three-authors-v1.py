from pathlib import Path
import hashlib,json
C=Path('/home/sgusev/work/minlp-campaign');sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
specs=[('integer-energy',40822143774,'integer-energy','8e05138a27d2eda40bd378093ce65e677ba37424fcafbb66ab57c7d0c0aa07ed','0791bf2d16020b4d3ae781ffa5c495d5ef642ef0f16966479bb38ad9c19460e1','5b482f0b65229e12ab4a0b75bb4166c679983456b95e67f71595e24edeb1b5f7'),('finite-fibers',40822498108,'finite-fibers','b8b82f6669d9875f32ccddd072f77233dec27d351d0812c331733557624bc7e9','ff80afae82657cd5f0ead3da42708fa0f3ea795ab0a9c8e07a8ed63b341fa59c','cc623702de553e44f0f97a444ac55ac0a3436d50c88bc23f5d21dc34affb4d0d'),('potts-elimination',40822506191,'potts','46760304e3480e79c79b9af22a0f890ffe68c61f15ce5a09b8b83dadf26feeea','e1a8084827f7e0068c6d98657aa7027487e2da81662be11f96087d354625a2e4','65954c89bb3d27fe07e2e47ba286b24bdb8c9e6049cc3ef08dd74223cc52fc44')]
for feature,runid,authorfolder,ah,mh,qh in specs:
 O=C/feature/'scip-corrected-ab5d7f0d'/('root-metrics-'+str(runid));A=C/authorfolder/'scip-corrected-ab5d7f0d/decision-investigation'/str(runid)/'author-audit/audit-data.json';M=O/'root-metrics-prejudgment-v1.json';Q=O/'root-paired-limit-quality-v1.json';assert sha(A)==ah and sha(M)==mh and sha(Q)==qh;a,m,q=[json.loads(p.read_text()) for p in [A,M,Q]];r=q['all_rows'];s={e['instance']:e for e in a['all_paired_limit_rows']};assert set(r)==set(s) and len(r)==m['full']['both_limit']
 maxdiff=0.;fields=['wall','status','objective','bound','nodes','rc','killed','cpu','raw_line','solver_time']
 for n,e in r.items():
  z=s[n];assert e['incumbent_change']==z['incumbent_change'] and e['bound_change']==z['bound_change'] and e['sense']==z['reference']['objsense'] and e['reference_primal']==z['reference']['primalbound'] and e['reference_dual']==z['reference']['dualbound'],n
  for i,arm in enumerate(['base','cand']):
   assert all(e['raw'][arm].get(k)==z[arm].get(k) for k in fields),n
   for k in ['final_gap','primal_gap','dual_gap']:
    x,y=e[k][arm],z[k][i] if z[k] is not None else None;assert (x is None)==(y is None),n
    if x is not None:diff=abs(x-y);maxdiff=max(maxdiff,diff);assert diff<1e-14,(n,k,x,y)
 for k in ['instances','with_reference','incumbents','incumbent_change','bound_change']:assert q['summary'][k]==a['paired_limit_summary'][k],k
 maxmean=0.
 for k in ['final_gap','primal_gap','dual_gap']:
  for x,y in zip(q['summary'][k],a['paired_limit_summary'][k]):maxmean=max(maxmean,abs(x-y));assert abs(x-y)<1e-14
 assert {e['instance'] for e in q['all_adverse_rows']}=={e['instance'] for e in a['all_adverse_rows']}
 f,b=m['full'],a['full_CSV_crosscheck'];assert f['counts']=={arm:{k:v[i] for k,v in b['classes'].items()} for i,arm in enumerate(['base','cand'])} and [f['finished'][arm] for arm in ['base','cand']]==b['finished'];assert abs(f['sgm_ratio']-b['ratio_csv'])<1e-14 and abs(f['both_finished_sgm_ratio']-b['common_ratio_csv'])<1e-14
 co,ac=m['original_cohort']['metrics'],a['original_cohort_CSV_crosscheck'];assert co['instances']==a['original_cohort']['count'] and abs(co['sgm_ratio']-ac['ratio_csv'])<1e-14 and abs(co['both_finished_sgm_ratio']-ac['common_ratio_csv'])<1e-14
 assert {e['instance'] for e in m['uncapped_all_class_raw_walls']['all_increases_over5s']}=={e['instance'] for e in a['all_actual_wall_increases_over5']}
 obj={'kind':'Additive ROOT-author exact scalar/direction and bounded gap/CSV reconciliation','feature':feature,'run_id':runid,'status':'PASS_NUMERICAL_CONSISTENCY_ONLY','input_hashes':{str(p):sha(p) for p in [A,M,Q,Path(__file__)]},'paired_rows':len(r),'all_scalar_reference_process_and_incumbent_bound_directions_exact':True,'all_adverse_names_exact':True,'adverse_count':len(q['all_adverse_rows']),'counts_and_availability_exact':True,'max_per_row_gap_difference':maxdiff,'max_summary_mean_difference':maxmean,'tolerance':1e-14,'full_common_cohort_CSV_ratios_within_tolerance':True,'all_uncapped_over5_cost_names_exact':True,'raw_process_individual_dispositions_and_final_DATA_are_separate':True,'recommendation':None,'actions':'Only separate reconciliation receipt; no source/solver/test/remote or source/performance judgment.'}
 p=O/'author-quality-crosscheck-v1.json'
 with p.open('x') as out:json.dump(obj,out,indent=2);out.write('\n')
 print(feature,sha(p),'paired',len(r),'maxgap',maxdiff,'maxmean',maxmean)
