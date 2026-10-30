import pathlib,json,csv,math,subprocess,re,collections,decimal,sys
O=pathlib.Path(__file__).resolve().parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');P=R/'report/data/pending-book-r2'
def load(p):return json.loads(pathlib.Path(p).read_text())
def save(n,v):(O/n).write_text(json.dumps(v,indent=2)+'\n')
rows=list(csv.DictReader(open(O.parent/'download/bench-41010901828/instances.csv')));csvs={r['instance']:r for r in rows};raw=[json.loads(l) for l in (O.parent/'download/bench-41010901828/results.jsonl').read_text().splitlines()];rr={(q['name'],q['arm']):q for q in raw};qs=load(O/'quality-all.json');pq=load(P/'derived/paired-limits.json');qm={q['name']:q for q in qs};assert len(pq)==len(qs)==1000
for p in pq:
 q=qm[p['name']];assert p['sense']==q['sense'] and p['csv']==csvs[p['name']]
 for a in ['base','cand']:assert p[a]==rr[p['name'],a]
 assert p['incumbent_change']==q['incumbent_change'] and p['bound_change']==q['bound_change'] and p['material_adverse']==q['adverse_scalar']
 for k in ['final','primal','dual']:assert (p['gaps'][k] if p['gaps'][k] is not None else [None,None])==q[k+'_gaps'] and (k in p['exact_gap_increase'])==q[k+'_worse_exact']
 for pk,qk in [('incumbent_lost','lost_incumbent'),('incumbent_gained','gained_incumbent'),('bound_lost','lost_bound'),('bound_gained','gained_bound')]:assert p[pk]==q[qk]
# Raw and exact-decimal CSV predicate boundaries, all classes.
thresholds=[];over5=[]
for r in rows:
 n=r['instance'];b,c=rr[n,'base'],rr[n,'cand'];bt,ct=decimal.Decimal(r['base_time']),decimal.Decimal(r['cand_time']);
 rp=[c['wall']>2*b['wall'],c['wall']-b['wall']>5,b['wall']>60,c['wall']>60];cp=[ct>2*bt,ct-bt>5,bt>60,ct>60]
 if rp!=cp:thresholds.append(dict(name=n,raw=rp,csv=cp))
 if rp[1]:over5.append({'name':n,'base':b,'cand':c,'delta':c['wall']-b['wall']})
assert not thresholds and len(over5)==61
save('wall-increases-over5.json',over5)
# Published adverse/loss longtables reconstructed from independently identified names.
for name,ns in [('adverse',sorted(q['name'] for q in qs if q['adverse_scalar'])),('losses',[q['name'] for q in load(O/'losses-and-slowdowns.json')['losses']])]:
 text=(P/'tables'/f'{name}.tex').read_text();expected=[]
 fmt=lambda x:'--' if x is None else f'{x:.12g}'
 for n in ns:
  for a,label in [('base','B'),('cand','C')]:
   r=rr[n,a];fmt=(lambda x:'--' if x is None else str(x)) if name=='losses' else (lambda x:'--' if x is None else f'{x:.12g}');gap=float(csvs[n][a+'_gap']) if csvs[n][a+'_gap'] else None
   values=[('\\path{'+n+'}') if a=='base' else '',label,f'{r["wall"]:.6f}',fmt(r['objective']),fmt(r['bound'])]
   if name=='adverse':values += ['--' if gap is None else f'{gap:.6f}',str(r['nodes']) if r['nodes'] is not None else '--']
   else:values += [str(r['nodes']) if r['nodes'] is not None else '--',csvs[n][a+'_class']]
   line=' & '.join(values)+'\\\\';assert line in text,(name,n,line)
# Reconstruct calculator tables from the authenticated published report-only tool.
module={'__name__':'published_report_calculator','__file__':str(R/'report/tools/analyze_run.py')};exec(compile((R/'report/tools/analyze_run.py').read_text(),str(R/'report/tools/analyze_run.py'),'exec'),module)
for sub,label,aff in [('full','book-star-r2','affected.txt'),('leads','discopt-book-star-r2-prospective-source-leads','raw-source-leads.txt')]:
 names=(pathlib.Path('/home/sgusev/work/minlp-theory-speed-20261030/book-star-cuts/discopt/release-87540072')/aff).read_text().splitlines();a=load(P/f'calculator-{sub}/analysis.json')
 views=[('Full',a['full'])]
 if sub=='leads':views.append(('Affected',a['affected']))
 views.append(('Self-comparison',a['self_comparison']))
 if sub=='leads':views.append(('Self affected',a['self_comparison_affected']))
 generated={'summary.tex':module['summary_table'](views,label),'affected.tex':module['affected_table']([csvs[n] for n in sorted(names)],label)}
 out=O/f'calculator-replay-{sub}';out.mkdir(exist_ok=True)
 for f,text in generated.items():(out/f).write_text(text);assert text==(P/f'calculator-{sub}'/f).read_text()
# Raw cost and paired available timing components.
fin=lambda n,a:csvs[n][a+'_class'] in ['solved','unverified'];both=[n for n in csvs if fin(n,'base') and fin(n,'cand')];paired=[n for n in csvs if all(all(k in rr[n,a] for k in ['load_time','solver_time']) for a in ['base','cand'])]
cost={}
for title,ns in [('common_finished',both),('paired_timings',paired)]:
 x={'n':len(ns),'wall_delta':sum(rr[n,'cand']['wall']-rr[n,'base']['wall'] for n in ns)}
 for k in ['load_time','solver_time']:x[k+'_delta']=sum(rr[n,'cand'][k]-rr[n,'base'][k] for n in ns)
 x['residual_delta']=x['wall_delta']-x['load_time_delta']-x['solver_time_delta'];cost[title]=x
cost['solver_over60']={a:sum(q.get('solver_time',-1)>60 for q in raw if q['arm']==a) for a in ['base','cand']};save('cost-paired.json',cost)
# Complete rendered PDF text: physical pages, chapter boundaries, row-name coverage.
pages=(O/'published-pdf.txt').read_text().split('\f');assert len(pages)-1==1028
start=next(i for i,p in enumerate(pages) if 'Chapter 49' in p and 'Pending Discopt' in p)
end=next(i for i in range(start+1,len(pages)) if re.search(r'^Appendix A',pages[i],re.M));section='\n'.join(pages[start:end]);(O/'R2-pdf-readback.txt').write_text(section)
clock='\n'.join(pages[487:490]);(O/'clock-pdf-readback.txt').write_text(clock)
missing=[n for n in csvs if n not in section];assert not missing,missing
assert all(n in section for n in qm if qm[n]['adverse_scalar'])
for needle in ['1.040548431','1.136299617','296','345','1.285032348','760.15864745947']:
 assert needle in re.sub(r'\s+',' ',section),needle
save('PDF-readback.json',dict(physical_pages=1028,R2_first_page=start+1,R2_last_page=end,clock_physical_pages=[488,489,490],all1609_names_present=True,all296_material_adverse_names_present=True,all_complete_actual_tables_verified=True,chapter_text_path=str(O/'R2-pdf-readback.txt')))
save('report-reproduction.json',dict(paired_quality_rows_verified=1000,raw_CSV_predicate_disagreements=thresholds,wall_increases_over5=len(over5),adverse_table_rows=296,calculator_tables_byte_equal=True,cost=cost))
print('PASS quality rows, tables, predicates, costs, PDF; R2 physical pages',start+1,end)
