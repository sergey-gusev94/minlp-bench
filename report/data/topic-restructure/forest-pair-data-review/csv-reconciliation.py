#!/usr/bin/env python3
"""Independent CSV-label/time arithmetic for the forest pair; no raw classifier."""
import csv,hashlib,json,math
from collections import Counter
from fractions import Fraction
from pathlib import Path
E=Path('/home/sgusev/work/minlp-campaign/topic-restructure/next-data-22');C=Path('/home/sgusev/work/minlp-campaign/binary-count-forest')
ROOTS={'discopt':'32da7a9bb8e782cf1f08c30475e3ad3df6675842c916e1464d2b6661fa3864f1','scip':'2c0f72ab688ccf16c070d84bcfe03417af08cdc6000fc449e30623928768616c'}
FIN={'solved','unverified'};hashes={}
def rd(p):
 b=p.read_bytes();hashes[str(p)]=hashlib.sha256(b).hexdigest();return b
def js(p):return json.loads(rd(p))
def csvrows(p):
 rows=list(csv.DictReader(rd(p).decode().splitlines()));assert len({r['instance'] for r in rows})==len(rows);return {r['instance']:r for r in rows}
def mean(rows,arm):return math.expm1(math.fsum(math.log1p(float(r[arm+'_time']) if r[arm+'_class'] in FIN else 60.0) for r in rows)/len(rows))
def view(rows):
 rows=list(rows);common=[r for r in rows if r['base_class'] in FIN and r['cand_class'] in FIN];base=mean(rows,'base');cand=mean(rows,'cand');bc=mean(common,'base');cc=mean(common,'cand')
 gain=[r['instance'] for r in rows if r['base_class'] not in FIN and r['cand_class'] in FIN];loss=[r['instance'] for r in rows if r['base_class'] in FIN and r['cand_class'] not in FIN]
 borderline=[r['instance'] for r in rows if r['instance'] in gain+loss and any(r[a+'_class'] in FIN and Fraction(r[a+'_time'])>55 for a in ['base','cand'])]
 severe=[r['instance'] for r in rows if Fraction(r['cand_time'])>2*Fraction(r['base_time']) and Fraction(r['cand_time'])-Fraction(r['base_time'])>5]
 return {'n':len(rows),'classes':{a:dict(Counter(r[a+'_class'] for r in rows)) for a in ['base','cand']},'finished':{a:sum(r[a+'_class'] in FIN for r in rows) for a in ['base','cand']},'sgm':{'base':base,'cand':cand},'ratio':cand/base,'common_n':len(common),'common_sgm':{'base':bc,'cand':cc},'common_ratio':cc/bc,'gained':sorted(gain),'lost':sorted(loss),'borderline':sorted(borderline),'actual_csv_severe_all_classes':sorted(severe)}
def close(a,b):assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-12),(a,b)
results={}
for sol in ['discopt','scip']:
 rootpath=C/sol/'decision-root-independent.json';root=js(rootpath);assert hashes[str(rootpath)]==ROOTS[sol]
 a=js(E/('generated-'+sol)/'analysis.json');d=Path(a['run_directory']);rows=csvrows(d/'instances.csv');noise=csvrows(Path(a['self_comparison_directory'])/'instances.csv');cohort=set(rd(Path(a['affected_declaration'])).decode().splitlines());assert cohort=={'st_miqp1','st_test1','st_test5','st_test6'}
 assert len(rows)==len(noise)==1609 and set(rows)==set(noise)
 basefields=[k for k in next(iter(rows.values())) if k.startswith('base_')];assert len(basefields)==7
 differences=[(n,k) for n,r in rows.items() for k in basefields if r[k]!=noise[n][k]];assert differences==[]
 assert all(r[k]==noise[n][k] for n,r in rows.items() for k in ['ref_primal','ref_dual'])
 views={'full':view(rows.values()),'affected':view(rows[n] for n in sorted(cohort)),'noise_full':view(noise.values()),'noise_affected':view(noise[n] for n in sorted(cohort))}
 for key in ['full','affected']:
  v=views[key];g=a[key];r=root[key];assert v['n']==g['instances']==r['n'] and v['finished']==g['finished']
  for arm in ['base','cand']:
   for cl,count in g['counts'][arm].items():assert count==v['classes'][arm].get(cl,0)==r['counts'][arm].get(cl,0)
  close(v['sgm']['base'],g['sgm']['base']);close(v['sgm']['cand'],g['sgm']['cand']);close(v['ratio'],g['sgm_ratio']);close(v['ratio'],r['full_ratio']['ratio']);assert v['common_n']==g['both_finished']==r['common_ratio']['n'];close(v['common_ratio'],g['both_finished_sgm_ratio']);close(v['common_ratio'],r['common_ratio']['ratio'])
  assert v['gained']==sorted(g['gained']) and v['lost']==sorted(g['lost']) and v['borderline']==sorted(g['borderline_flips']);assert v['actual_csv_severe_all_classes']==[z['instance'] for z in g['large_slowdowns']]==[]
 for key,ak in [('noise_full','self_comparison'),('noise_affected','self_comparison_affected')]:close(views[key]['ratio'],a[ak]['sgm_ratio']);close(views[key]['ratio'],root[key]['ratio'])
 run=js(d/'run.json');assert run['set']=='full' and run['time_limit']==60 and run['workers']==48 and run['arms']==a['arms'] and run['arms']['base']['opts']=={}
 assert run['arms']['cand']['sha']==root['candidate'];assert root['accepted_recommendation']=='off' and root['numerical_default']==('on' if sol=='discopt' else 'off')
 assert a['full_limit_comparison_from_summary']=={k:root['paired_limit_quality'][k] for k in a['full_limit_comparison_from_summary']}
 assert root['individual_affected_rows']==[rows[n] for n in sorted(cohort)]
 results[sol]={'run':root['run'],'candidate':root['candidate'],'root_sha256':ROOTS[sol],'accepted_recommendation':'off','numerical_default':root['numerical_default'],'base_csv_fields_compared':1609*len(basefields),'base_csv_differences':differences,'reference_fields_identical':True,'cohort':sorted(cohort),'views':views,'individual_rows':[rows[n] for n in sorted(cohort)]}
out={'status':'PASS','scope':'Independent stdlib saved-CSV class-label/time arithmetic and root/generated reconciliation only. Labels are trusted from assigned raw audits; no raw JSONL, source, harness imports, solver/test or callback review. Paired quality summary is compared as existing saved data, not reclassified.','solvers':results,'input_sha256':hashes};(E/'csv-reconciliation.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS: both1609 saved CSVs/full4cohorts/original noise/root means/classes/paired summaries;11263basefields per solver unchanged. No raw replay.')
