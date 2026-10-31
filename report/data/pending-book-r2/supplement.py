from pathlib import Path
import json,csv,hashlib,zipfile,difflib
P=Path(__file__).resolve().parent;O=P/'derived';R=Path('/home/sgusev/worktrees/minlp-campaign-report');S=P/'inputs/git';H='255831890a6a446257916e8f9e2df039976a9456';OLD='172fd5139b7ad508a3a459cbb5027ff51644623a'
a=json.load(open(O/'analysis.json'));cs=json.load(open(O/'calculator-comparison.json'));q=json.load(open(O/'paired-limits.json'))
checks=[]
for label,key in [('full','full_csv'),('leads','leads_csv')]:
 c=cs[label]['calculator']['full' if label=='full' else 'affected'];d=a[key]
 for ck,dk in [('instances','n'),('both_finished','common_finished'),('sgm_ratio','ratio'),('both_finished_sgm_ratio','common_ratio'),('gained','gained'),('lost','lost')]:assert c[ck]==d[dk],(label,ck)
 for arm,i in [('base',0),('cand',1)]:
  assert c['finished'][arm]==d['finished'][i];assert c['sgm'][arm]==d['sgm'][i];assert c['both_finished_sgm'][arm]==d['common_sgm'][i]
 checks.append(label)
p=Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072');census=json.load(open(p/'structural-census.json'))
rows=census['rows'];assert len(rows)==1609
zpath=Path('/home/sgusev/minlp-bench-data/minlplib/minlplib_nl.zip');z=zipfile.ZipFile(zpath);members={Path(n).stem:n for n in z.namelist() if n.endswith('.nl')}
for r in rows:assert hashlib.sha256(z.read(members[r['name']])).hexdigest()==r['input_sha256']
losses=json.load(open(O/'losses.json'))['lost'];scouts={r['name']:r for r in rows}
(O/'loss-scouts.json').write_text(json.dumps({x['name']:scouts[x['name']] for x in losses},indent=2)+'\n')
# Historical recipe difference: preserve complete text diff, do not reconstruct remote dependency lock.
diffs={}
for f in ['solvers/discopt_worker.py','solvers/build_discopt.sh','solvers/toolchain.env','solvers/discopt-constraints.txt']:
 b=(S/H/f).read_text();old=(S/OLD/f)
 if old.exists():diffs[f]=''.join(difflib.unified_diff(old.read_text().splitlines(True),b.splitlines(True),fromfile=OLD+'/'+f,tofile=H+'/'+f))
# Others are immutable identical Git objects; only old worker/build objects were in preparation list.
(O/'historical-recipe-diff.json').write_text(json.dumps(diffs,indent=2)+'\n')
sets={k:{x['name'] for x in q if x[k]} for k in ['material_adverse','exact_gap_increase']}
threshold={'material_adverse':len(sets['material_adverse']),'exact_gap_increase':len(sets['exact_gap_increase']),'exact_only':sorted(sets['exact_gap_increase']-sets['material_adverse']),'material_only':sorted(sets['material_adverse']-sets['exact_gap_increase']),'intersection':len(sets['material_adverse']&sets['exact_gap_increase']),'gap_increase_counts':{k:sum(k in x['exact_gap_increase'] for x in q) for k in ['final','primal','dual']},'wall_CSV_raw_threshold_differences':json.load(open(O/'threshold-differences.json')),'interpretation':'Gap distances use tolerance against their second value (bound or reference) and exact post-tolerance float gap increases. Directional changes use baseline scalar tolerance and objective sense; sets need not nest.'}
raw_final={x['name'] for x in q if 'final' in x['exact_gap_increase']}
csv_final={x['name'] for x in q if float(x['csv']['cand_gap'])>float(x['csv']['base_gap'])}
threshold['raw_final_gap_increases']=len(raw_final)
threshold['serialized_CSV_final_gap_increases']=len(csv_final)
threshold['raw_final_only_vs_CSV']=sorted(raw_final-csv_final)
threshold['CSV_final_only_vs_raw']=sorted(csv_final-raw_final)
(O/'quality-threshold-differences.json').write_text(json.dumps(threshold,indent=2)+'\n')
receipt={'calculator_full_and_41_views_match':checks,'pinned_archive_inputs_verified':1609,'census_size_refusals':sum(bool(x.get('scan_refusal')) for x in rows),'census_errors':[x for x in rows if 'error' in x],'loss_scouts':'loss-scouts.json','historical_recipe_diff':'historical-recipe-diff.json','quality_threshold_scopes':threshold,'no_solver_source_import':True}
(O/'supplement-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt,indent=2))
