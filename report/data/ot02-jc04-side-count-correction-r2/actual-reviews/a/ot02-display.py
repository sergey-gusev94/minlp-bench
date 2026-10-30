import pathlib,json,csv,re,math,collections
O=pathlib.Path(__file__).parent;R=pathlib.Path('/home/sgusev/worktrees/minlp-campaign-report');D=R/'report/data/ot02-results-41097288193-b883/evidence/intake';tex=(R/'report/chapters/evidence/ot02-results-41097288193-b883.tex').read_text();load=lambda p:json.loads(p.read_text());pairs=load(D/'intake/paired-all1609.json');raw=[json.loads(x) for x in (D/'canonical/results.jsonl').read_text().splitlines()];by={(x['arm'],x['name']):x for x in raw};assert len(by)==3218;C=list(csv.DictReader((D/'canonical/instances.csv').open()));assert len(C)==1609
cc={'solved':'S','unverified':'U','limit':'L','wrong':'W','error':'E'};sc={'optimal':'o','time_limit':'t','infeasible':'i',None:'x'}
fmt=lambda x,d: '--' if x is None else f'{x:.{d}f}'
def name(s):return s.replace('\\_','_')
pt=tex.split('\\subsection{Appendix: all 1609 paired')[1].split('\\end{longtable}')[0]
rows=re.findall(r'\\texttt\{\\seqsplit\{(.*?)\}\} & (.*?) \\\\',pt);assert len(rows)==1609
for i,((n,line),p,c) in enumerate(zip(rows,pairs,C)):
 assert name(n)==p['instance']==c['instance'];a=p['base'];b=p['cand']
 for arm,v in [('base',a),('cand',b)]:
  for k,x in by[arm,p['instance']].items():assert v[k]==x,(i,k)
  for k in ['class','status','objective','bound','nodes']:
   expected=c[f'{arm}_{k}'];vv=v[k];assert expected==('' if vv is None else str(vv)),(i,k,expected,vv)
 exp=[f"{cc[a['class']]}/{sc[a['status']]} / {cc[b['class']]}/{sc[b['status']]}",f"{fmt(a['wall'],6)} / {fmt(b['wall'],6)}",f"{fmt(a['solver_time'],2)} / {fmt(b['solver_time'],2)}",f"{fmt(a['nodes'],0)} / {fmt(b['nodes'],0)}",fmt(b['wall']-a['wall'],6)]
 assert [x.strip() for x in line.split('&')]==exp,(i,n)
qt=tex.split('\\subsection{Appendix: fixed limit-quality')[1].split('\\end{longtable}')[0];qrows=re.findall(r'\\texttt\{\\seqsplit\{(.*?)\}\} & (.*?) \\\\',qt);q=load(D/'intake/all-limit-quality.json');assert len(qrows)==802
print('quality keys',q['rows'][0].keys())
for (n,line),v in zip(qrows,q['rows']):
 assert name(n)==v['instance'];p=next(x for x in pairs if x['instance']==v['instance']);z=p['quality']
 codes={1:'+',-1:'-',0:'=',None:'?'}
 exp=['B' if z['both_limit'] else 'A','F' if z['reference_primal_normalized'] is not None else 'X']
 for k in ['incumbent','bound']:exp.append(''.join(str(int(z[k+'_presence'][a])) for a in ['base','cand']))
 exp.extend('?' if not any(z[k+'_presence'].values()) else codes[z[k+'_change']] for k in ['incumbent','bound'])
 for k in ['final_gap','primal_gap','dual_gap']:exp.append(' / '.join(fmt(z[k][a],6) for a in ['base','cand']))
 assert [x.strip() for x in line.split('&')]==exp,(n,line,exp)
finished=lambda p,a:p[a]['class'] in ['solved','unverified']
sgm=lambda v:math.exp(sum(math.log(1+x) for x in v)/len(v))-1
ratios={}
for mode in ['raw','csv']:
 for common in [False,True]:
  pp=[p for p in pairs if not common or finished(p,'base') and finished(p,'cand')];v=[]
  for a in ['base','cand']:v.append(sgm([float(p['csv'][a+'_time']) if mode=='csv' and finished(p,a) else p[a]['wall'] if finished(p,a) else 60 for p in pp]))
  ratios[f'{mode}_{"common" if common else "full"}']={'n':len(pp),'sgm':v,'ratio':v[1]/v[0]}
res={'paired_rows':len(rows),'quality_rows':len(qrows),'raw_records':len(raw),'source_display_mismatches':[],'ratios':ratios,'losses':[p['instance'] for p in pairs if finished(p,'base') and not finished(p,'cand')],'gains':[p['instance'] for p in pairs if finished(p,'cand') and not finished(p,'base')],'adverse':sum(bool(p['adverse_reasons']) for p in pairs),'favorable':sum(bool(p['favorable_reasons']) for p in pairs),'classes':{a:dict(collections.Counter(p[a]['class'] for p in pairs)) for a in ['base','cand']}}
(O/'ot02-display.json').write_text(json.dumps(res,indent=2)+'\n');print(res)
