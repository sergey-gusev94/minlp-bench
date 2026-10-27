#!/usr/bin/env python3
"""Saved CSV/calculator/root-metric reconciliation; no raw or source replay."""
import argparse,csv,hashlib,json,math
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--report',type=Path,required=True);p.add_argument('--analysis',type=Path,required=True);p.add_argument('--focus-analysis',type=Path,required=True);p.add_argument('--campaign',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args()
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def close(x,y):assert math.isclose(x,y,rel_tol=0,abs_tol=2e-12),(x,y)
D=a.report/'data/discopt-functional-repair/40571357218';calc=read(a.analysis);focus=read(a.focus_analysis);root=a.campaign/'functional-repair';r=read(root/'decision-root-metrics-prejudgment.json');f=read(root/'decision-focus-metrics-prejudgment.json')
assert calc['arms']['cand']['sha']==r['candidate']=='6bdece656942eb755e4657dfc6ae60424de5ac58';assert calc['arms']['base']['sha']=='8740242d1688072bd9b444cc106a5b2370ccad86';assert calc['arms']['cand']['opts']=={'DISCOPT_FUNCTIONAL_REPAIR':'1'} and calc['arms']['base']['opts']=={}
meta=read(D/'run.json');assert (meta['solver'],meta['set'],meta['time_limit'],meta['workers'])==('discopt','full',60,48)
for gen,ind in [(calc,r),(focus,f)]:
 for g,k in [('full','full'),('affected','affected')]:
  close(gen[g]['sgm_ratio'],ind[k]['full_ratio']['ratio']);close(gen[g]['both_finished_sgm_ratio'],ind[k]['common_ratio']['ratio']);assert gen[g]['instances']==ind[k]['n']
 close(gen['self_comparison']['sgm_ratio'],ind['noise_full']['ratio']);close(gen['self_comparison_affected']['sgm_ratio'],ind['noise_affected']['ratio'])
rows=list(csv.DictReader((D/'instances.csv').open()));old={x['instance']:x for x in csv.DictReader((a.report/'data/discopt-baseline/40441271447/instances.csv').open())};assert len(rows)==len(old)==1609
basekeys=[k for k in rows[0] if k.startswith('base_')];assert len(basekeys)==7
for row in rows:
 for k in basekeys+['ref_primal','ref_dual']:assert row[k]==old[row['instance']][k],(row['instance'],k)
assert calc['full']['gained']==calc['full']['lost']==calc['full']['borderline_flips']==[]
assert [x['instance'] for x in calc['full']['large_slowdowns']]==['waterno2_02']
quality=read(root/'decision-quality.json')['paired_limits'];assert calc['full_limit_comparison_from_summary']=={k:v for k,v in quality['full'].items() if k!='changed_rows'}
affected=set((a.report/'data/discopt-functional-repair/declaration/affected.txt').read_text().split());focused=set((root/'pure-integer-focus.txt').read_text().split());assert len(affected)==647 and len(focused)==112 and focused<=affected
inputs=[D/'instances.csv',D/'run.json',a.report/'tools/analyze_run.py',a.analysis,a.focus_analysis,root/'decision-root-metrics-prejudgment.json',root/'decision-focus-metrics-prejudgment.json',root/'decision-quality.json']
out={'scope':'Saved-report calculator reconciliation against independent immutable root CSV metrics, stored base fields and assigned quality summary. No independent formula, raw classification, source/solver or suite replay.','run':'40571357218','pass':True,'base_csv_fields_equal':1609*7,'reference_fields_equal':1609*2,'full':{'ratio':calc['full']['sgm_ratio'],'common_ratio':calc['full']['both_finished_sgm_ratio'],'finished':calc['full']['finished'],'class_flips':[],'severe':['waterno2_02']},'affected':{'n':647,'ratio':calc['affected']['sgm_ratio'],'common_ratio':calc['affected']['both_finished_sgm_ratio'],'noise_ratio':calc['self_comparison_affected']['sgm_ratio']},'focus':{'n':112,'ratio':focus['affected']['sgm_ratio'],'common_ratio':focus['affected']['both_finished_sgm_ratio'],'noise_ratio':focus['self_comparison_affected']['sgm_ratio']},'paired_limits':calc['full_limit_comparison_from_summary'],'inputs_sha256':{str(p):sha(p) for p in inputs}}
a.out.write_text(json.dumps(out,indent=2)+'\n');print('PASS: calculator/root full/647/112 metrics,1609 frozen base rows/references and quality counts agree; no raw replay.')
