from pathlib import Path
import json,csv,collections,hashlib
from decimal import Decimal,localcontext
O=Path(__file__).parent;P=Path('/home/sgusev/worktrees/minlp-campaign-report/report/data/scip-allocation-correction-41167673425');I=P/'intake'
def load(p):return json.loads(p.read_text())
def save(n,v):
 with (O/n).open('x') as f:json.dump(v,f,indent=2);f.write('\n')
q=load(O/'quality-all800.json');wrong=load(O/'wrong-arithmetic.json');pairs=load(O/'pairs.json');bounds=load(O/'v3-all-clock-boundary-identities.json');tails=load(O/'tails-and-diagnostics.json')
raw=[json.loads(l) for l in (P/'41167673425/results.jsonl').read_text().splitlines()];old=[json.loads(l) for l in (I/'inputs/AB5-self/results.jsonl').read_text().splitlines()];oldb={r['name']:r for r in old if r['arm']=='base'};oldc={r['name']:r for r in old if r['arm']=='cand'};br={(r['name'],r['arm']):r for r in raw};keys=['status','objective','bound','nodes','rc','killed'];checks=[]
for e in load(O/'exceptions.json'):
 if e['class'] in ['error','wrong']:
  for hist,record in [('AB5 ownBASE',oldb[e['name']]),('AB5 oldselfCAND',oldc[e['name']])]:checks.append({'name':e['name']+':'+e['arm']+':'+hist,'pass':all(e['raw'][k]==record[k] for k in keys)})
bound_availability_changes=[v['name'] for v in q if (v['normalized']['base']['bound'] is None)!=(v['normalized']['cand']['bound'] is None)]
checks.append({'name':'no bound availability changes','pass':not bound_availability_changes})
exact=[]
with localcontext() as ctx:
 ctx.prec=70
 for line in (P/'41167673425/results.jsonl').read_text().splitlines():
  r=json.loads(line,parse_float=Decimal)
  if r['arm']!='cand' or r['name'] not in {w['name'] for w in wrong}:continue
  w=next(w for w in wrong if w['name']==r['name']);pb=Decimal(str(w['primal']));db=Decimal(str(w['dual']));obj=r['objective'];bnd=r['bound'];tp=Decimal('0.000001')+Decimal('.0001')*max(Decimal(1),abs(pb));td=Decimal('0.000001')+Decimal('.0001')*max(Decimal(1),abs(db))
  exact.append({'name':r['name'],'bound_primal_margin_decimal':str(bnd-pb-tp),'dual_objective_margin_decimal':str(db-obj-td),'same_four_positive_flags':(bnd-pb>tp) if r['name']=='emfl050_5_5' else (db-obj>td)})
checks.append({'name':'decimal wrong flag boundary arithmetic','pass':all(x['same_four_positive_flags'] for x in exact)})
# Record exact frozen input bytes not in the initial PDF input list.
extra=[P/'intake/inputs/reference-history/bound-audit/audit-report.md',P/'intake/inputs/reference-history/bound-audit/logs/cert_socp_emfl050_5_5.json']
save('supplement-inputs.json',{str(p):{'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size} for p in extra})
save('decimal-wrong-boundaries.json',exact);save('supplement-checks.json',checks)
result={'wrong_and_error_historical_nonclock_checks':len(checks)-2,'checks':len(checks),'failures':[x for x in checks if not x['pass']],'quality_senses':dict(collections.Counter(v['sense'] for v in q)),'no_reference_identities':[v['name'] for v in q if v['reference_primal_original'] is None],'incumbent_gain':[v['name'] for v in q if v['normalized']['base']['objective'] is None and v['normalized']['cand']['objective'] is not None],'incumbent_loss':[v['name'] for v in q if v['normalized']['base']['objective'] is not None and v['normalized']['cand']['objective'] is None],'bound_availability_changes':bound_availability_changes,'process_distribution':{a:dict(collections.Counter(str((r['rc'],r['killed'])) for r in raw if r['arm']==a)) for a in ['base','cand']},'tail_missing_difference':[t['name']+':'+t['arm'] for t in tails if not t['old_base_tail_available']],'tails_without_matching_diagnostics':[t['name']+':'+t['arm'] for t in tails if not t['diagnostics']]}
save('supplement-result.json',result)
def fmt(v):return '--' if v is None else format(v,'.17g')
lines=['All identities and arithmetic below come from fresh review calculations. Values retain 17 significant digits where available. The JSON files retain complete original parsed scalar precision and all missing identities. These descriptive outcomes do not identify a cause or constitute independent repeated samples.','', 'Timing observations and boundaries:','', '| Instance | BASE raw wall | CAND raw wall | Added seconds | Shifted ratio |','|---|---:|---:|---:|---:|']
selected=set(sum([bounds['finished_raw'][k] for k in ['above1.1','after55','above2x']],[])+bounds['all_raw']['above5s']+bounds['all_raw']['below0.9'])
for p in pairs:
 if p['name'] in selected:lines.append('| '+ ' | '.join([p['name']]+[fmt(p[k]) for k in ['base_wall','cand_wall','delta','shifted_ratio']])+' |')
lines+=['','Unshifted >2x has six raw pairs and zero rounded-CSV pairs; none costs >5s. The four >55s finishes remain finished in both arms. The single all-class shifted ratio below0.9 is supplychainr1_053050, a limit pair; it is excluded from finished-solve speed rankings. Complete rankings and threshold distances for every raw and rounded pair are in v3-all-clock-rankings.json and v3-all-clock-margins.json.','', 'Every wrong flag:','', '| Instance | Objective/bound | Ref primal | Ref dual | Positive violation after tolerance |','|---|---:|---:|---:|---:|']
for w in wrong:lines.append('| '+ ' | '.join([w['name'],fmt(w['base']['objective']),fmt(w['primal']),fmt(w['dual']),fmt(w['bound_primal_violation_margin'] if w['name']=='emfl050_5_5' else w['dual_objective_violation_margin'])])+' |')
lines+=['','All wrong/error/kill arms, process fields, full available tails and raw line joins are in exceptions.json.','', '| Error identity | BASE rc | CAND rc | Retained meaning |','|---|---:|---:|---|']
for n in sorted({e['name'] for e in load(O/'exceptions.json') if e['class']=='error'}):
 meaning='unsupported tanh' if n.endswith('_tanh') else 'unsupported vararg expression' if n=='fuzzy' else 'LP numerical failure -6; node688 / LP2021' if n=='batchs201210m' else 'LP numerical failure -6; node1616 / LP8016'
 lines.append(f"| {n} | {br[n,'base']['rc']} | {br[n,'cand']['rc']} | {meaning} |")
lines+=['','| Hard-kill identity | BASE killed/status/wall | CAND killed/status/wall |','|---|---|---|']
for n in sorted({r['name'] for r in raw if r['killed']}):
 b=br[n,'base'];c=br[n,'cand'];lines.append(f"| {n} | {b['killed']} / {b['status']} / {fmt(b['wall'])} | {c['killed']} / {c['status']} / {fmt(c['wall'])} |")
for kind in ['incumbent_change','bound_change']:
 for cat in ['better','worse']:
  vs=[v for v in q if v[kind]==cat];field='objective' if kind=='incumbent_change' else 'bound';lines+=['',f'Every {kind} / {cat} ({len(vs)}):','', '| Instance | Sense | BASE original scalar | CAND original scalar | Absolute normalized delta minus tolerance |','|---|---|---:|---:|---:|']
  for v in vs:
   margin=v['tolerance_margins'][field];lines.append('| '+' | '.join([v['name'],v['sense'] or '(blank; harness +1)',fmt(v['original']['base'][field]),fmt(v['original']['cand'][field]),fmt(margin['absolute_delta_minus_tolerance']) if margin else 'availability change'])+' |')
lines+=['','All 616 same and166 both-missing incumbent identities, and534 same and60 both-missing bound identities, are retained with arithmetic in v3-quality-identities-all.json. All800 final-gap contributions and all757 paired primal/dual-reference contributions remain in quality-all800.json, including cases with gaps of0 or1 and no feasible point.','', 'Missing-reference identities (43, excluded from reference means only): '+', '.join(result['no_reference_identities'])+'.','', 'No finite-bound availability changes occur. Three constraint-system rows (camcns, gancns, korcns) retain blank reference objective senses; the frozen harness applies +1 to every sense other than max. Other quality rows have657min and140max senses. Missing references remain blank, while missing objectives/bounds and gap contributions print dashes. shiporig retains its exact large bound integer rather than reducing it to nine significant digits; it equals the raw scalar and retains its final gap of1.']
with (O/'arithmetic-and-adverse-tables.md').open('x') as f:f.write('\n'.join(lines)+'\n')
print(json.dumps(result,indent=2))
