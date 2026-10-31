"""New stdlib static arithmetic and TeX formatting of immutable intake data."""
from pathlib import Path
import csv,json,math,re,collections,hashlib,shutil
O=Path(__file__).resolve().parent
P=O/'proposed';D=P/'report/data/scip-allocation-correction-41167673425';I=D/'intake'
C=P/'report/chapters';C.mkdir(parents=True,exist_ok=True)
E=C/'evidence/scip-correction-41167673425';E.mkdir(parents=True,exist_ok=True)
def load(p):return json.loads(p.read_bytes())
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True,allow_nan=False)+'\n')
def tol(x):return 1e-6+1e-4*max(1,abs(x))
def num(x):
 try:v=float(x)
 except (TypeError,ValueError):return None
 return v if math.isfinite(v) else None
def gap(a,b):
 if a is None or b is None:return 1.
 if abs(a-b)<=tol(b):return 0.
 if a*b<0:return 1.
 return abs(a-b)/max(abs(a),abs(b))
def sgm(v):return math.exp(sum(math.log(x+1) for x in v)/len(v))-1
pairs=[json.loads(l) for l in (I/'tables/pairs.jsonl').read_text().splitlines()]
rawdir=I/'inputs/J/extracted/bench-41167673425'
rows=[json.loads(l) for l in (rawdir/'results.jsonl').read_text().splitlines()]
raw={(r['name'],r['arm']):r for r in rows}
csvrows=list(csv.DictReader((rawdir/'instances.csv').open()))
names=[p['instance'] for p in pairs];assert len(names)==len(set(names))==1609 and len(raw)==len(rows)==3218
assert names==[r['instance'] for r in csvrows]
refs={r['name']:r for r in csv.DictReader((I/'inputs/reference/instancedata.csv').open(),delimiter=';')}
checks=[];limit=[]
for p,c in zip(pairs,csvrows):
 n=p['instance'];assert p['csv']==c and p['reference']==refs[n]
 for a in ['base','cand']:
  r=raw[n,a];assert all(p[a][k]==v for k,v in r.items())
  assert all(c[a+'_'+k]==('' if v is None else str(v)) for k,v in [('class',p[a]['class']),('status',r['status']),('time',round(r['wall'],2)),('objective',r['objective']),('bound',r['bound']),('nodes',r['nodes']),('gap',round(gap(num(r['objective']),num(r['bound'])),6) if p[a]['class']=='limit' else None)])
 if p['base']['class']==p['cand']['class']=='limit':
  limit.append(p);ref=num(p['reference']['primalbound']);s=-1 if p['reference']['objsense']=='max' else 1
  for a in ['base','cand']:
   q=p['quality'][a];r=p[a]
   assert q['final_gap']==gap(num(r['objective']),num(r['bound']))
   for k,field in [('primal_gap','objective'),('dual_gap','bound')]:
    val=num(r[field]);assert q[k]==(None if ref is None else gap(None if val is None else s*val,s*ref))
 assert p['borderline']==any(p[a]['class'] in {'solved','unverified'} and p[a]['wall']>55 for a in ['base','cand'])
 assert p['report_slowdown']==(p['finished_both'] and (p['cand']['wall']+1)/(p['base']['wall']+1)>1.1)
 assert p['report_speedup']==(p['finished_both'] and (p['cand']['wall']+1)/(p['base']['wall']+1)<.9)
 checks.append({'instance':n,'raw_csv_pair_reference_join':True,'display_fields_exact':True})
assert len(limit)==800 and sum(num(p['reference']['primalbound']) is not None for p in limit)==757
finished=[p for p in pairs if p['finished_both']];assert len(finished)==798
metrics={}
for pop,ps in [('full',pairs),('finished',finished)]:
 for clock in ['raw','csv']:
  v=[sgm([(p[a]['wall'] if clock=='raw' else float(p['csv'][a+'_time'])) if p[a]['class'] in {'solved','unverified'} else 60 for p in ps]) for a in ['base','cand']]
  metrics[pop+'_'+clock]={'n':len(ps),'base_sgm':v[0],'cand_sgm':v[1],'ratio':v[1]/v[0]}
m=load(I/'tables/metrics.json');assert metrics['full_raw']['base_sgm']==m['raw_sgm'][0] and metrics['full_raw']['cand_sgm']==m['raw_sgm'][1]
assert metrics['full_csv']['ratio']==m['csv_sgm_ratio'] and metrics['finished_raw']['ratio']==m['both_sgm_ratio']
old=(I/'inputs/AB5-self/results.jsonl').read_text().splitlines();new=(rawdir/'results.jsonl').read_text().splitlines()
assert [l for l in old if json.loads(l)['arm']=='base']==[l for l in new if json.loads(l)['arm']=='base']
dump(D/'new-calculation/metrics.json',metrics);dump(D/'new-calculation/joins.json',checks)
# TeX has no executable retained input: all rendering uses these newly formatted strings.
def esc(s):
 return ''.join({'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in str(s))
def token(s):return r'\texttt{\seqsplit{'+esc(s)+'}}'
def inline(s):
 # Intake prose contains no external HTML or executable TeX.
 s=s.replace('—','--').replace('–','--').replace('×',r'\(\times\)').replace('→',r'\(\to\)').replace('≤',r'\(\le\)').replace('≥',r'\(\ge\)').replace('“','``').replace('”',"''").replace('’',"'")
 parts=re.split(r'(`[^`]+`|\*\*[^*]+\*\*)',s);out=[]
 for x in parts:
  if x.startswith('`'):out.append(token(x[1:-1]))
  elif x.startswith('**'):out.append(r'\textbf{'+esc(x[2:-2])+'}')
  else:
   # Preserve intentional math created above while escaping prose.
   out.append(''.join(t if t.startswith('\\(') else re.sub(r'(\S{18,})',lambda m:token(m[1]) if '\\' not in m[1] else m[1].replace('/',r'/\allowbreak '),esc(t)) for t in re.split(r'(\\\(.*?\\\))',x)))
 return ''.join(out)
def table(lines):
 cells=[[s.strip() for s in l.strip().strip('|').split('|')] for l in lines]
 cells=[r for r in cells if not all(re.fullmatch(r'[-: ]+',v) for v in r)]
 if cells[0]==['Case','Objective = bound','Ref primal','Ref dual','Violations']:
  # Keep the objective/reference decimals on one line; preserve reasons below.
  first=table(['| '+' | '.join(r[:4])+' |' for r in cells])
  reasons='\n\n'.join(token(r[0])+': '+token(r[4])+'.' for r in cells[1:])
  return first+'\n\n'+reasons
 n=len(cells[0]);weights=[max(len(r[j]) for r in cells) for j in range(n)];weights=[min(80,max(12,w)) for w in weights]
 if cells[0]==['Case','Objective = bound','Ref primal','Ref dual']:weights=[32,28,28,28]
 width=15.2-(n-1)*.22;ws=[width*w/sum(weights) for w in weights]
 spec='@{}'+''.join('>{\\raggedright\\arraybackslash}p{%.3fcm}'%w for w in ws)+'@{}'
 out=[r'\begingroup\small\setlength{\tabcolsep}{3pt}',r'\begin{longtable}{'+spec+'}',r'\toprule']
 for i,r in enumerate(cells):
  out.append(' & '.join(token(v) if len(v)>=10 and ' ' not in v else inline(v) for v in r)+r' \\')
  if i==0:out.extend([r'\midrule\endfirsthead', ' & '.join(inline(v) for v in r)+r' \\\midrule\endhead',r'\midrule\multicolumn{'+str(n)+r'}{r}{Continued on next page}\endfoot',r'\bottomrule\endlastfoot'])
 out.append(r'\end{longtable}\endgroup');return '\n'.join(out)
md=(I/'REPORT.md').read_text();chunks=md.split('\n\n');body=[]
for chunk in chunks:
 chunk=chunk.strip()
 if not chunk or chunk.startswith('Machine flags:') or chunk.startswith('**Preliminary'):continue
 if chunk.startswith('**Reproduction and next steps.'):
  body.append(r'\section{Reconstruction and decisions still pending}'+'\n'+r'The complete historical intake calculators, including their failed versions and logs, are retained as data. They were neither imported nor executed for this proposal. New standard-library custody, arithmetic and formatting code authenticates these frozen inputs, joins every raw arm and CSV field, reconstructs both timing clocks and all gap contributions, and creates the tables below. No archived scientific/checker/recovery/producer/harness/native program is needed or authorized for this reconstruction.');continue
 if chunk.startswith('|'):body.append(table(chunk.splitlines()));continue
 mhead=re.match(r'^\*\*(.*?)\.\*\*\s*(.*)',chunk,re.S)
 if mhead:body.append(r'\section{'+inline(mhead[1])+'}\n'+inline(mhead[2]))
 else:body.append(inline(chunk))
(E/'intake-account.tex').write_text('\n\n'.join(body)+'\n')
prefix='chapters/evidence/scip-correction-41167673425/'
intro=r'''\chapter{SCIP shared-core allocation correction: complete comparison}
\label{chap:scip-correction-results-41167673425}

\section{Correctness prerequisite and scope}
This is a private, complete, unaccepted report proposal for engineering comparison
41167673425. It changes no mathematical topic, family, admission rule, advice,
ledger row or source epoch. The published context is report head
\texttt{b458640466936c2764738b2d2366c9ae372c155a}, 36 integrated families and
9 remaining, as recorded in the retained publication receipt. Both prospective
feature-comparison holds remain. No baseline transition, default/tag/ref move,
feature dispatch or rebase, native query, merge or new SOURCE/DATA vote occurs.

An allocation correction is a prerequisite for reliable mathematical speed advice:
a valid owner must survive a failed reservation, and its capacity must describe
storage actually owned. Replacement LP storage is prepared before publication;
selected capacities commit after successful reservation. Delayed events have
explicit ownership, while selected LP insertion/linking/error returns preserve
coherent owners. This applies to ordinary shared-core paths with optional
features OFF. The existing complete source exposition in
Section~\ref{sec:shared-core-progress-20261031}, including its original body,
remains the authority for the detailed implementation and finite qualification.
This chapter reports the comparison rather than duplicating that exposition.

SOURCE qualification, observed performance and scalar quality, a baseline
proposal, and the user's exact transition authorization are four distinct gates.
The optional-feature ON/OFF rules neither approve nor block this shared-core
correctness correction. The observed comparison demonstrates no speed
improvement: solved classes are unchanged, shifted means are higher, quality
changes are mostly adverse and one candidate hard kill is added. These facts
do not diagnose which allocation path executed or establish timing causality.
No wrong-case waiver or global correctness claim follows.

\section{Dated observations and authority}
The earlier dispatch owner retains its dated in-progress observation and every
source-ready qualification boundary. Completion evidence below is later evidence;
it does not rewrite that observation. The complete intake account is reproduced
below with its own historical preparation claims understood as claims about the
sealed intake. Its readiness is preliminary, not official DATA acceptance.
Within that account, paths are relative to the retained intake root and its
TASK hash names the earlier intake task, not this report-preparation task.
All retained calculators are data only. Fresh reconstruction here uses only new
standard-library static arithmetic, custody/formatting code and ordinary LaTeX.
The intake manifest, seal, ready and report hashes are authenticated; the
exact source J seal is also checked. No mutable solver checkout was inspected.

'''
ending=r'''
\section{Complete displayed populations and evidence map}
The next longtable contains all 1,609 pairs, without favorable filtering.
For every instance it prints class, rounded CSV wall time (seconds), final gap
and nodes for both arms. A dash in a final-gap cell means the CSV leaves it
inapplicable outside the limit class; it does not assert a zero gap. A dash in
nodes means unavailable. The raw JSONL full-precision walls, objectives, bounds,
process fields and raw line joins remain in the exact evidence.
Every limit row also prints both incumbent/bound scalars, the reference feasible
value in its original objective sense, and the two reference-gap contributions.
There are exactly 800 such rows, of which 757 have a finite reference feasible
value. Missing reference-gap entries are excluded from those 757 denominators;
missing incumbent/bound values still contribute one when a reference exists.
The objective sense and tolerance conventions above govern the comparison.
The original objective/bound scalars are not negated in this table.
Supplemental scalars and gap contributions are displayed to nine significant
digits; the exact unrounded values and all threshold margins remain in the
machine-readable evidence and govern every classification.

The evidence root is \path{data/scip-allocation-correction-41167673425/}.
The complete 258-file intake, original ZIPs and all members, standard five run
files, complete raw results, reference history, wrong models, harness snapshots,
source/cache authority, calculators and failed histories remain under
\path{intake/}. The original raw source archive is losslessly compressed and
indexed under \path{source-archive/}; its logical names resolve without any
external local dependency. It contains tracked source, not native build archives.
The resolver and custody index preserve original paths, bytes, recorded modes,
nanosecond mtimes and known links/aliases, with explicit portable limits.
No unrelated full model corpus or opaque native build archive is copied.
The full local-model index remains evidence of the earlier local verification,
not included runtime server-model bytes. Current native points, normal full logs,
server binary/lock/build records and runtime model/reference hashes are absent.
Historical native heavy captures remain local-only as the retained exact index
states. Missing overwritten old fixture binaries remain irrecoverable.

\section{Full and finished timing on both clocks}
'''
timelines=['| Population / clock | BASE SGM s | CAND SGM s | Ratio |','| --- | --- | --- | --- |']
for k,v in metrics.items():timelines.append(f"| {k.replace('_',' ')} ({v['n']}) | {v['base_sgm']:.12g} | {v['cand_sgm']:.12g} | {v['ratio']:.12g} |")
ending+=table(timelines)+r'''
Unfinished imputation is 60 seconds for limit, wrong and error. Finished walls
are not clipped. Memory 16,000 MB is a configured limit, not measured peak
memory. Actual task walls include loading, overshoot and process termination;
they are distinct from native clocks, imputed ranking costs and concurrent
workflow elapsed time. No measured peak-memory series or CPU-cost series is
available, and no memory improvement is claimed.

\section{Every paired instance and all limit-quality contributions}
\input{chapters/evidence/scip-correction-41167673425/all-pairs}

\section{Every retained diagnostic frame}
The following literal diagnostic lines retain all 21 case/arm frames and all
78 matching lines. All 25 complete available tails are retained separately;
the four tails without a matching line are not omitted from the evidence.
Warning absence cannot be inferred where a tail or full log is unavailable.
\input{chapters/evidence/scip-correction-41167673425/warnings}

\section{Exception register and handoff boundary}
\input{chapters/evidence/scip-correction-41167673425/exceptions}
This proposal is sealed privately. Actual report integration and affected-content
readback remain ROOT's work, followed by TWO official independent NEW-run DATA
reviews. No old vote transfers. Any later exact transition proposal and user
authorization remain separate, followed by the new source's fresh self/freeze
and any required feature requalification. Neither hold is released here.
'''
(C/'scip-correction-results-41167673425.tex').write_text(intro+r'\input{'+prefix+'intake-account}\n'+ending)
fmt=lambda x:'--' if x is None or x=='' else (str(int(x)) if isinstance(x,(int,float)) and x==int(x) else f'{x:.9g}' if isinstance(x,float) else str(x))
# Each case is one unbreakable group. Longtable may break only after its last row.
out=[r'\begingroup\footnotesize\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.12}',r'\begin{longtable}{@{}>{\raggedright\arraybackslash}p{4.2cm}rrrrrrrr@{}}',r'\toprule',r'Instance & B class & B s & B gap & B nodes & C class & C s & C gap & C nodes \\\midrule\endfirsthead',r'\toprule Instance & B class & B s & B gap & B nodes & C class & C s & C gap & C nodes \\\midrule\endhead',r'\midrule\multicolumn{9}{r}{Continued on next page}\endfoot',r'\bottomrule\endlastfoot']
for p in pairs:
 c=p['csv'];row=[token(p['instance'])]+[esc(c[a+'_'+k] or '--') for a in ['base','cand'] for k in ['class','time','gap','nodes']]
 islim='quality' in p;out.append(' & '.join(row)+(r' \\*' if islim else r' \\'))
 if islim:
  ss=p['reference']['objsense'];parts=['sense '+ss+', reference '+p['reference']['primalbound']]
  for a,tag in [('base','B'),('cand','C')]:
   parts.append(f"{tag}: incumbent {fmt(p[a]['objective'])}, bound {fmt(p[a]['bound'])}")
  out.append(r'\multicolumn{9}{@{}p{15.7cm}@{}}{'+inline('; '.join(parts))+r'} \\*')
  text='; '.join(tag+': reference primal gap '+fmt(p['quality'][a]['primal_gap'])+', dual gap '+fmt(p['quality'][a]['dual_gap']) for a,tag in [('base','B'),('cand','C')])
  text+='; C incumbent '+{1:'better',-1:'worse',0:'same'}[p['objective_change']]+', bound '+{1:'better',-1:'worse',0:'same'}[p['bound_change']]
  if p['base']['objective'] is None and p['cand']['objective'] is None:text+=' (both incumbents missing)'
  if p['base']['bound'] is None and p['cand']['bound'] is None:text+=' (both bounds missing)'
  out.append(r'\multicolumn{9}{@{}p{15.7cm}@{}}{'+inline(text)+r'} \\[2pt]')
out.append(r'\end{longtable}\endgroup');(E/'all-pairs.tex').write_text('\n'.join(out)+'\n')
warnings=load(I/'tables/warnings-full.json');frames=collections.OrderedDict()
for x in warnings:frames.setdefault((x['instance'],x['arm']),[]).append(x)
assert len(warnings)==78 and len(frames)==21
w=[]
for (n,a),lines in frames.items():
 w.append(r'\paragraph{Diagnostic frame} '+token(n)+' / '+a+r'. Raw JSONL line '+str(lines[0]['raw_line'])+'.')
 w.append(r'\begin{Verbatim}[breaklines=true,breakanywhere=true,fontsize=\footnotesize]')
 w.extend(f"tail {x['tail_line']}: {x['line']}" for x in lines);w.append(r'\end{Verbatim}')
(E/'warnings.tex').write_text('\n'.join(w)+'\n')
ex=[]
for x in load(I/'tables/exception-register.json'):
 ex.append(r'\paragraph{'+esc(x['id'])+'} '+inline(x['limitation']+' '+x['effect'])+' This limitation remains unresolved.')
(E/'exceptions.tex').write_text('\n\n'.join(ex)+'\n')
# Use the actual captured current preamble. Only this component is rendered.
main=(D/'report-context/main.tex').read_text();preamble=main.split(r'\begin{document}')[0]
build=O/'component';(build/'preamble').mkdir(parents=True,exist_ok=True)
shutil.copy2(D/'report-context/ot05-calibration.tex',build/'preamble/ot05-calibration.tex')
(build/'component.tex').write_text(preamble+r'\makeatletter\input{external-label}\makeatother'+'\n'+r'\begin{document}'+'\n'+r'\input{../proposed/report/chapters/scip-correction-results-41167673425}'+ '\n'+r'\end{document}'+'\n')
# Local relative include lookup is supplied via TEXINPUTS at ordinary rendering time.
dump(O/'validation/composition.json',{'pairs':len(pairs),'raw_arms':len(rows),'limits':len(limit),'finite_reference_denominator':757,'finished':798,'warning_frames':len(frames),'warning_lines':len(warnings),'retained_tails':25,'all_joins_and_metrics_pass':True,'new_DATA_vote':False})
print(json.dumps(metrics,indent=2))
