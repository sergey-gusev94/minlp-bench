from pathlib import Path
import json,csv,math,hashlib,collections
O=Path(__file__).parent;V=O/'data-v6';R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=R/'report/data/scip-allocation-correction-41167673425'
def load(p):return json.loads(p.read_text())
def save(n,d):
    with (O/n).open('x') as f:json.dump(d,f,indent=2);f.write('\n')
def sgm(xs):return math.exp(math.fsum(math.log1p(x) for x in xs)/len(xs))-1
pairs=load(V/'all-pairs.json');quality=load(V/'all-limit-quality.json');members=load(V/'quality-memberships.json');metrics=load(V/'metrics.json')
rankings={}
for clock in ['raw','CSV']:
    rows=[]
    for r in pairs:
        b,c=[r[a]['wall'] if clock=='raw' else float(r['CSV'][a+'_time']) for a in ['base','cand']]
        rows.append({'name':r['name'],'finished':r['finished'],'BASE_wall':b,'CAND_wall':c,'delta':c-b,'ratio':c/b if b else None,'shifted_ratio':(c+1)/(b+1),'class_BASE':r['classes'][0],'class_CAND':r['classes'][1]})
    rankings[clock]={'all_delta_ascending':sorted(rows,key=lambda x:(x['delta'],x['name'])),'all_shifted_ascending':sorted(rows,key=lambda x:(x['shifted_ratio'],x['name'])),'finished_shifted_ascending':sorted([x for x in rows if x['finished']],key=lambda x:(x['shifted_ratio'],x['name']))}
save('both-clock-rankings.json',rankings)
gapchanges={}
for g in ['final_gap','primal_gap','dual_gap']:
    rows=[{'name':q['name'],'BASE':q['base'][g],'CAND':q['cand'][g],'delta':q['cand'][g]-q['base'][g]} for q in quality if q['base'][g] is not None]
    gapchanges[g]={side:sorted([x for x in rows if (x['delta']>0 if side=='worse' else x['delta']<0 if side=='better' else x['delta']==0)],key=lambda x:(-x['delta'],x['name'])) for side in ['better','worse','same']}
save('all-gap-changes.json',gapchanges)
adverse=[]
for q in quality:
    if any(q[k+'_change'] in ['better','worse'] for k in ['incumbent','bound']):adverse.append(q)
with (O/'all-quality-changes.csv').open('x',newline='') as f:
    fields=['name','sense','incumbent_change','bound_change','BASE_objective','CAND_objective','BASE_bound','CAND_bound','incumbent_tolerance_margin','bound_tolerance_margin','BASE_final_gap','CAND_final_gap','BASE_primal_gap','CAND_primal_gap','BASE_dual_gap','CAND_dual_gap']
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
    for q in adverse:
        out={k:q[k] for k in ['name','sense','incumbent_change','bound_change','incumbent_tolerance_margin','bound_tolerance_margin']}
        out.update({a.upper()+'_'+k:q[a][k] for a in ['base','cand'] for k in ['objective','bound','final_gap','primal_gap','dual_gap']});w.writerow(out)
fmt=lambda x:'missing' if x is None else format(x,'.17g')
md=['Every nontrivial incumbent and bound change is shown below. Counts use the frozen tolerance and original objective sense. Blank objective sense in the source is retained and uses the harness default minimization convention. Exact raw records, all 800 rows and tolerance margins are in data-v6/.','', '| Instance | Sense | Incumbent change | BASE incumbent | CAND incumbent | Bound change | BASE bound | CAND bound |','|---|---|---|---:|---:|---|---:|---:|']
for q in adverse:md.append('| {} | {} | {} | {} | {} | {} | {} | {} |'.format(q['name'],q['sense'] or '(blank; min default)',q['incumbent_change'],fmt(q['base']['objective']),fmt(q['cand']['objective']),q['bound_change'],fmt(q['base']['bound']),fmt(q['cand']['bound'])))
md+=['','Every identity in each scalar category, including ties and both missing, is in data-v6/quality-memberships.json. Every actual increase and decrease of all three gaps, including within-tolerance scalar ties, is in all-gap-changes.json. All uncapped wall increases/decreases and both-clock rankings are retained without selecting only threshold outliers.','']
with (O/'all-adverse-quality.md').open('x') as f:f.write('\n'.join(md))
# Supplementary old-source controls: metadata and rounded CSV lineage only.
controls=[];oldcsv=list(csv.DictReader((P/'intake/inputs/AB5-self/instances.csv').open()))
for suffix,runid in [('1','40817702688'),('2','40876751066')]:
    root=R/'report/data/scip-corrected-ab5d7f0d'/('scip-baseline-control-'+suffix)/runid
    run=load(root/'run.json'); rows=list(csv.DictReader((root/'instances.csv').open()))
    assert len(rows)==1609
    assert all(run['arms'][a]['sha']=='ab5d7f0d7f94588f9112b5a2800e53da1a855bcf' and run['arms'][a]['opts']=={} for a in ['base','cand'])
    assert run['base_reused_from']==load(P/'41167673425/run.json')['base_reused_from']
    assert all({k:v for k,v in row.items() if k=='instance' or k.startswith('base_')}=={k:v for k,v in old.items() if k=='instance' or k.startswith('base_')} for row,old in zip(rows,oldcsv))
    values={a:[float(r[a+'_time']) if r[a+'_class'] in ('solved','unverified') else 60.0 for r in rows] for a in ['base','cand']}
    paths=[root/n for n in ['run.json','instances.csv','summary.json','report.md']]
    controls.append({'run':runid,'source':'ab5d7f0d7f94588f9112b5a2800e53da1a855bcf','same_AB5_BASE_CSV_fields':True,'CSV_SGM_ratio':sgm(values['cand'])/sgm(values['base']),'input_hashes':{str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'scope':'old-source metadata/CSV descriptive lineage; raw control arms not reaudited and no old vote transferred'})
save('historical-control-lineage.json',controls)
counts={'quality_sense_counts':dict(collections.Counter(q['sense'] for q in quality)),'finite_reference_count':sum(q['in_reference_denominator'] for q in quality),'all_nontrivial_quality_identities':len(adverse),'gap_direction_counts':{g:{k:len(v) for k,v in d.items()} for g,d in gapchanges.items()},'finished_nearest_raw_0.9':rankings['raw']['finished_shifted_ascending'][0],'finished_nearest_raw_1.1_below':max((x for x in rankings['raw']['finished_shifted_ascending'] if x['shifted_ratio']<=1.1),key=lambda x:x['shifted_ratio'])}
save('additional-arithmetic.json',counts)
print(json.dumps(counts))
