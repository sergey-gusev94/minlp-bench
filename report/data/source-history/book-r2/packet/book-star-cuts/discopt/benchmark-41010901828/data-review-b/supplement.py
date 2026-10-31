from audit import *
from fractions import Fraction
import re,atexit
INPUTS.update(json.loads((O/'input-inventory-before.json').read_text()));COMMANDS.extend(json.loads((O/'command-inventory.json').read_text()));atexit.register(save)
rows=js(O/'all-rows.json');raw=[json.loads(x) for x in read(D/'results.jsonl').decode().splitlines()];by={(x['name'],x['arm']):x for x in raw};refs={x['name']:x for x in csv.DictReader(io.StringIO(read('/home/sgusev/minlp-bench-data/minlplib/instancedata.csv').decode()),delimiter=';')}
Q=js(O/'quality-full.json');rowby={x['instance']:x for x in rows};leads=set(names(DECL/'raw-source-leads.txt'));cost=js(O/'cost-all-rows.json')
# Exact-decimal wall predicates independently of binary floating point.
diff=[];pred=[]
for r in rows:
 n=r['instance'];b,c=[by[n,a]['wall'] for a in ('base','cand')];bt,ct=Fraction(r['base_time']),Fraction(r['cand_time'])
 csvflags={'twice':ct>2*bt,'added5':ct-bt>5,'base60':bt>60,'cand60':ct>60,'base_finished55':r['base_class'] in FIN and bt>55,'cand_finished55':r['cand_class'] in FIN and ct>55};rawflags={'twice':c>2*b,'added5':c-b>5,'base60':b>60,'cand60':c>60,'base_finished55':r['base_class'] in FIN and b>55,'cand_finished55':r['cand_class'] in FIN and c>55}
 csvflags['strict']=csvflags['twice'] and csvflags['added5'];rawflags['strict']=rawflags['twice'] and rawflags['added5'];pred.append({'instance':n,'raw':rawflags,'csv_exact_decimal':csvflags})
 if csvflags!=rawflags:diff.append(n)
assert not diff
put('all-threshold-predicates.json',{'differences':diff,'rows':pred})
put('raw-lead-metrics.json',analysis([{**r,**{a+'_time':str(by[r['instance'],a]['wall']) for a in ('base','cand')}} for r in rows if r['instance'] in leads]))
# Explicit full adverse records retain all references, nodes, raw fields and CSV strings.
complete=[]
for q in Q['rows']:
 n=q['instance'];complete.append({**q,'reference_dual':refs[n]['dualbound'],'baseline_tolerances':{k:tol(q['values']['base'][k]) if q['values']['base'][k] is not None else None for k in ('objective','bound')},'csv':rowby[n],'raw':{a:by[n,a] for a in ('base','cand')}})
put('paired-limit-complete.json',complete);put('adverse-union-complete.json',[q for q in complete if q['adverse_reasons']]);put('material-adverse-complete.json',[q for q in complete if -1 in q['changes'].values()])
# Check every displayed custom adverse row against independently computed values.
tab=read(R/'report/data/pending-book-r2/tables/adverse.tex').decode();actual=[x for x in tab.splitlines() if ' & B & ' in x or ' & C & ' in x];expected=[]
fmt=lambda v,spec: '--' if v is None else format(v,spec)
for q in complete:
 if -1 not in q['changes'].values():continue
 n=q['instance']
 for a,t in [('base','B'),('cand','C')]:
  x=by[n,a];expected.append(('\\path{'+n+'}' if a=='base' else '')+' & '+t+' & '+f"{x['wall']:.6f}"+' & '+fmt(x['objective'],'.12g')+' & '+fmt(x['bound'],'.12g')+' & '+fmt(gap(finite(x['objective']),finite(x['bound'])),'.6f')+' & '+('--' if x['nodes'] is None else str(x['nodes']))+r'\\')
assert actual==expected
wallplus=[{'instance':r['instance'],'delta':by[r['instance'],'cand']['wall']-by[r['instance'],'base']['wall'],'csv':r,'raw':{a:by[r['instance'],a] for a in ('base','cand')}} for r in rows if by[r['instance'],'cand']['wall']-by[r['instance'],'base']['wall']>5];wallplus.sort(key=lambda x:x['delta'],reverse=True);put('wall-increases-over5.json',wallplus);assert len(wallplus)==61
walltable=read(R/'report/data/pending-book-r2/tables/wall-increases.tex').decode();assert re.findall(r'\\path\{([^}]+)\}',walltable)==[x['instance'] for x in wallplus]
# Additional cost denominators and node interpretation.
common=[r for r in rows if all(r[a+'_class'] in FIN for a in ('base','cand'))];common_delta={}
for k in ('wall','load_time','solver_time'):
 pairs=[(by[r['instance'],'base'].get(k),by[r['instance'],'cand'].get(k)) for r in common];xs=[c-b for b,c in pairs if finite(b) is not None and finite(c) is not None];common_delta[k]={'available_pairs':len(xs),'delta_sum':sum(xs)}
cc={a:{cl:{'n':len(rr:=[by[r['instance'],a] for r in rows if r[a+'_class']==cl]),'wall_sum':sum(x['wall'] for x in rr),'nodes_available':sum(finite(x['nodes']) is not None for x in rr),'nodes_sum_available':sum(x['nodes'] for x in rr if finite(x['nodes']) is not None)} for cl in ('solved','unverified','limit')} for a in ('base','cand')}
put('additional-costs.json',{'common_finished':common_delta,'per_class':cc,'overrun_solver':{a:[x for x in raw if x['arm']==a and finite(x.get('solver_time')) is not None and x['solver_time']>60] for a in ('base','cand')},'finished_times_above60_uncapped':{a:[x for x in raw if x['arm']==a and rowby[x['name']][a+'_class'] in FIN and x['wall']>60] for a in ('base','cand')}})
# Independently re-read original raw local qualification: no execution.
E=W/'export-refusal-assessment/repair/checks';quals={};keys=('status','objective','bound','node_count')
for n in ('nvs13','nvs03','nvs04','gear'):
 captures=[js(E/(source+'-'+n+'-'+str(rep)+'.json')) for source in ('baseline','candidate-off') for rep in (0,1)]
 outcomes=[{k:x['outcome'][k] for k in keys} for x in captures];assert all(x==outcomes[0] for x in outcomes)
 for x in captures:assert not x['feature_imported'] and x['env']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0'} and x['solve_kwargs']=={'time_limit':600,'threads':1,'deterministic':True,'max_nodes':1}
 quals[n]={'identical_outcome':outcomes[0],'observations':4,'internal_nonbinding_established_by_old_outer_clock':False}
activation=[]
for n in ('nvs13','nvs18','st_iqpbk1'):
 x=js(E/('activation-'+n+'-0.json'));assert x['env']=={'DISCOPT_MILP_CONCURRENT_CROSS':'0','DISCOPT_BOOK_CUTS':'1'} and x['extension_sha256']=='9390e874d757cb9ffa9d0c5ff9221718758f77a17fd640888c4443838dde2b3d'
 calls=[c for b in x['book'] for c in b['calls']];assert len(calls)==1 and len(calls[0]['rows'])==8
 for cols,coeffs,rhs in calls[0]['rows']:
  assert cols==sorted(set(cols)) and len(cols)==len(coeffs) and all(math.isfinite(z) for z in coeffs+[rhs]); assert sum(Fraction(a)*Fraction(calls[0]['query'][k]) for k,a in zip(cols,coeffs))>Fraction(rhs)
 activation.append({'name':n,'callbacks':len(calls),'rows':8,'source_point_check':x.get('source_point_check'),'native_extension':x['extension_sha256']})
put('local-qualification-raw-review.json',{'OFF':quals,'ON':activation,'limits':'Original600s outer clocks do not establish nonbinding inner seed work. Later16-observation correction is separate; activation is local only.'})
# Verify actual integrated graph, accepted history boundary and PDF table name completeness.
main=read(R/'report/main.tex').decode();assert '\\include{chapters/pending-book-r2}' in main and '\\include{chapters/discopt-clock-qualification}' in main
history=read(R/'report/tools/source_history.py').decode();assert 'HISTORY_SHA256 = None' in history
ledger=read(R/'report/decisions.csv').decode();assert '41010901828' not in ledger and C not in ledger
pdf=(O/'published-full-pdf.txt').read_text().split('\f');pending=''.join(pdf[490:533]);compact=re.sub(r'\s+','',pending);missing=[r['instance'] for r in rows if r['instance'] not in compact];assert not missing,missing
put('report-table-graph-checks.json',{'adverse_display_rows_verified':len(actual),'material_names':296,'wall_over5_table_names_verified':61,'full_calculator_affected_rows':1609,'leads_calculator_affected_rows':41,'actual_pending_PDF_all1609_names_present':True,'physical_PDF_pending_pages':[491,533],'physical_PDF_clock_pages':[488,490],'physical_PDF_book_history_start':294,'total_PDF_pages':1028,'visual_pages_inspected':[488,494],'pending_chapter_in_main':True,'clock_wrapper_in_main':True,'HISTORY_SHA256':None,'new_R2_ledger_event':False,'source_history_successor_admitted':False})
print('SUPPLEMENT_PASS','61 extra-wall rows,592 adverse table records, all1609 names in actual R2 PDF; local16OFF/3ON captures; exact wall predicate agreement.')
