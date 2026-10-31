"""Fresh inert private report rendering/postimages. Does not apply to shared report."""
from pathlib import Path
import json,csv,hashlib,shutil,re,difflib
O=Path(__file__).resolve().parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');rel='report/data/discopt-affine-correction-results-41205577690';Q=O/'proposal/postimages';PRE=O/'proposal/preimages';T=Q/rel/'tables';T.mkdir(parents=True,exist_ok=True)
body=json.loads((O/'report-body.json').read_text());rows=[json.loads(l) for l in (O/'paired-normalized.jsonl').read_text().splitlines()];m=json.loads((O/'metrics.json').read_text());s=json.loads((O/'summary-recomputed.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def esc(s):
 return ''.join({'\\':r'\textbackslash{}','_':r'\_','%':r'\%','&':r'\&','#':r'\#','$':r'\$','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}'}.get(c,c) for c in str(s))
def prose(s):
 # Break machine identifiers without changing their displayed bytes.
 chunks=re.split(r'(\b[a-f0-9]{40,64}\b|\b\w+_\w+(?:_\w+)*\b)',s)
 return ''.join(r'\texttt{\seqsplit{'+esc(x)+'}}' if i%2 else esc(x) for i,x in enumerate(chunks))
def fmt(v):
 if v is None or v=='':return '--'
 try:return f'{float(v):.7g}'
 except ValueError:return esc(v)
md=['# Discopt correction run 41205577690: complete preliminary results','']
tex=[r'\chapter{Discopt correction results: run 41205577690}',r'\label{chap:discopt-affine-results-41205577690}']
for sec in body:
 md += ['## '+sec['title'],'']+sum(([p,''] for p in sec['paragraphs']),[])
 tex += [r'\section{'+esc(sec['title'])+'}']+[prose(p)+'\n' for p in sec['paragraphs']]
 if sec['title']=='Later checkpoint and qualified source purpose':
  md+=['Existing source chapter: [qualified correction](../../chapters/discopt-affine-correction-qualified.tex).','']
  tex += [r'The existing source account is Chapter~\ref{chap:discopt-affine-qualified-20261031}.']
 if sec['title']=='Completion, correctness flags and every loss':
  tex += [r'\begin{center}\begin{tabular}{lrr}\toprule Class & BASE & Candidate\\\midrule']+[f'{c} & {v[0]} & {v[1]}'+r'\\' for c,v in s['classes'].items()]+[r'\bottomrule\end{tabular}\end{center}']
 if sec['title']=='Objective, bound, gap and reference quality':
  tex += [r'\begin{center}\begin{tabular}{lrr}\toprule Both-limit quantity (four pairs) & BASE & Candidate\\\midrule',r'Finite incumbents & 4 & 4\\',r'Mean final gap & 0.555708912 & 1\\',r'Mean primal gap & 0.25 & 0.75\\',r'Mean dual gap & 0.305708972 & 1\\',r'\bottomrule\end{tabular}\end{center}']
# Compact summary is separately reusable, with the required unaccepted label.
compact='PRELIMINARY_UNACCEPTED: completed Discopt correction comparison 41205577690 has BASE 608 solved/1 unverified/1000 limit, candidate 0 solved/0 unverified/59 limit/1550 error, and no harness wrong flags. All 609 BASE finishes are lost (six borderline), none gained, and none finished by both. Full-cap SGM is 21.9984174158355 versus 60 seconds, ratio 2.7274689295062275; finished-by-both timing is undefined. Finite incumbents fall 1166 to 59 and finite bounds 1340 to zero. All 1550 returned error causes are unexported. Safe refusal and lower raw runtime do not establish faster successful solving. Retain both holds; no baseline/speed recommendation is accepted. Two fresh official DATA reviews and ROOT judgment remain pending. No new SCIP result or transition authority follows.'
(O/'COMPACT-SUMMARY.md').write_text(compact+'\n')
# Printable full case tables. Paired rows never split; each pair includes original-sense reference values.
head=r'''\begingroup
\scriptsize
\setlength{\tabcolsep}{2pt}
\renewcommand{\arraystretch}{1.06}
\begin{longtable}{@{}>{\raggedright\arraybackslash}p{4.1cm}>{\raggedright\arraybackslash}p{1.3cm}r>{\raggedright\arraybackslash}p{1.85cm}>{\raggedright\arraybackslash}p{1.85cm}rr@{}}
\toprule
Instance / reference & Arm: C/S & Wall s & Objective & Bound & Gap & Nodes\\\midrule
\endfirsthead
\multicolumn{7}{l}{\textit{Full paired results (continued); PRELIMINARY\_UNACCEPTED}}\\
\toprule Instance / reference & Arm: C/S & Wall s & Objective & Bound & Gap & Nodes\\\midrule
\endhead
\midrule\multicolumn{7}{r}{\textit{Continued on next page}}\\\endfoot
\bottomrule\endlastfoot
'''
tail='\\end{longtable}\n\\endgroup\n'
cs={'solved':'S','unverified':'U','limit':'L','error':'E','wrong':'W'};st={'optimal':'O','infeasible':'I','time_limit':'T','feasible':'F','error':'E',None:'N'}
case_lines=[];fullmd=['## Complete 1,609-pair table','', 'Exact scalar precision, full flags, all tails and raw-line hashes are in paired-normalized.csv/jsonl and raw-arm-bindings.json. This display uses original senses and unrounded stored numbers. A dash is missing; gaps are fractions; every candidate is unfinished. All loss/error causes have the evidence limits explained above.','', '| Instance / sense / reference primal / dual | BASE class/status; wall; objective; bound; gap; nodes | CAND class/status; wall; objective; bound; gap; nodes | Loss; borderline; raw >2x & >5s; incumbent/bound change; error reason |','|---|---|---|---|']
for r in rows:
 n=r['instance'];flags=(' LOSS' if r['loss'] else '')+(' BORDER' if r['borderline_flip'] else '')+(' SLOW' if r['raw_slowdown_gt2_cost_gt5'] else '')
 name=r'\texttt{\seqsplit{'+esc(n)+'}}'+(r'\textsuperscript{'+('L' if r['loss'] else '')+('B' if r['borderline_flip'] else '')+('D' if r['raw_slowdown_gt2_cost_gt5'] else '')+'}' if flags else '')
 ref=esc(r['sense'] or 'blank')+r': $p='+fmt(r['reference_primal'])+r',\ d='+fmt(r['reference_dual'])+'$'
 for a,first in [('base',name),('cand',ref)]:
  klass=cs[r[a+'_class']]+'/'+st[r[a+'_status']]
  tf=('K' if r[a+'_killed'] else '')+('!' if r[a+'_warning'] else '')
  line=' & '.join([first,('B:' if a=='base' else 'C:')+klass+tf,f"{r[a+'_wall']:.2f}",fmt(r[a+'_objective']),fmt(r[a+'_bound']),fmt(r[a+'_gap']),fmt(r[a+'_nodes'])])
  case_lines.append(line+(r'\\*' if a=='base' else r'\\[1.5pt]'))
 def exact(a):return '; '.join(str(r.get(a+'_'+k,'--')) for k in ['class','status','wall','objective','bound','gap','nodes'])
 fullmd.append('| '+' / '.join([n,r['sense'] or 'blank',r['reference_primal'] or '--',r['reference_dual'] or '--'])+' | '+exact('base')+' | '+exact('cand')+' | '+str(r['loss'])+'; '+str(r['borderline_flip'])+'; '+str(r['raw_slowdown_gt2_cost_gt5'])+'; '+r['incumbent_change']+'/'+r['bound_change']+'; '+r['cand_error_cause']+' |')
(T/'all-pairs.tex').write_text(head+'\n'.join(case_lines)+'\n'+tail)
tex += [r'\section{Complete paired case tables}',r'All 1,609 pairs follow in name order. Each pair has a BASE row with its name and a candidate row with original-sense reference primal $p$ and dual $d$. Objective/bound/reference displays use seven significant digits; exact original numbers and all flags remain in the adjacent CSV/JSONL. Wall times use the supplied CSV precision (0.01 s). A dash is missing. Gap is the frozen unscaled final-gap fraction for limit class; no certified gap is implied.',r'Class codes: S solved, U unverified, L limit, E error, W wrong. Status codes: O optimal, I infeasible, T time\_limit, F feasible, E error, N null. Suffix K means killed; ! marks a warning in an available output tail. Name superscripts L, B and D mark a lost finish, borderline loss after 55 s, and a raw slowdown above 2x costing over 5 s. All errors have unexported returned causes; all candidate bounds are missing. Every loss and quality exception is included, with no favorable subset selection.',r'\input{data/discopt-affine-correction-results-41205577690/tables/all-pairs}']
# The complete exception list is not reduced to examples.
slow=[r for r in rows if r['raw_slowdown_gt2_cost_gt5']]
sl=[r'\section{All 36 material raw slowdowns}',r'Every row changes BASE solved to candidate error. Returned causes are unknown; printed warnings, where present, do not establish causality.',r'\small\begin{longtable}{p{8cm}rrr}\toprule Instance & BASE s & Candidate s & Difference s\\\midrule\endhead']
for r in slow:sl.append(esc(r['instance'])+f" & {r['base_wall']:.3f} & {r['cand_wall']:.3f} & {r['cand_wall']-r['base_wall']:.3f}"+r'\\')
sl += [r'\bottomrule\end{longtable}\normalsize'];tex+=sl
for name,text in [('preliminary-results.md','\n'.join(md+fullmd)+'\n'),('chapter.tex','\n'.join(tex)+'\n')]: (O/name).write_text(text)
newpath='report/chapters/discopt-affine-correction-results-41205577690.tex';(Q/newpath).parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(O/'chapter.tex',Q/newpath)
# Minimal later-state inserts preserve every old byte as historical text.
source_append=r'''

\section{Later completed-run checkpoint: preliminary DATA only}
The later authenticated identity confirms correction run 41205577690 completed;
the earlier 13:26 UTC receipt above remains the request checkpoint.
Chapter~\ref{chap:discopt-affine-results-41205577690} records all 1,609 pairs,
material coverage/quality losses and missing error causes as
\texttt{PRELIMINARY\_UNACCEPTED}. No baseline or speed recommendation is accepted;
two fresh official DATA reviews and ROOT judgment remain pending. Both feature
holds and all transition gates remain. Original source/dispatch seals are unchanged.
'''
adopt_append=r'''

\paragraph{Later Discopt completed-run checkpoint (preliminary DATA).}
The authenticated identity now binds completed correction run 41205577690;
request-era pending-correlation text remains dated history.
Chapter~\ref{chap:discopt-affine-results-41205577690} records zero candidate
finishes, 609 lost BASE finishes and unexported causes for 1,550 candidate errors.
This is \texttt{PRELIMINARY\_UNACCEPTED}, pending two official NEW-run DATA
reviews and ROOT judgment. It supplies no speed/baseline adoption or new SCIP
result. Both feature holds, absent SCIP exact-transition authorization and the
45-family/90-slot and 26-topic/47-assessment/13-ON/34-OFF/69-matrix/80-ledger
inventories remain unchanged.
'''
readme_append='\n\nLater Discopt results checkpoint: completed correction run `41205577690` is now\nuniquely authenticated. The earlier request receipt remains dated history. The\n[complete preliminary results](chapters/discopt-affine-correction-results-41205577690.tex)\nrecord zero candidate finishes, 609 lost BASE finishes and 1,550 errors whose\nreturned causes were not exported. Status is `PRELIMINARY_UNACCEPTED`, pending\ntwo fresh official NEW-run DATA reviews and ROOT judgment. No speed/baseline\nrecommendation, new SCIP result, transition authority or inventory change follows;\nboth feature-comparison holds remain. Evidence and exact custody are in\n`data/discopt-affine-correction-results-41205577690/`.\n'
changes={
'report/main.tex':None,
'report/chapters/discopt-affine-correction-qualified.tex':source_append,
'report/chapters/evidence/root-adoption-context-20261031.tex':adopt_append,
'report/README.md':readme_append}
guards=[];diff=[]
for n,append in changes.items():
 old=(R/n).read_bytes();PRE.joinpath(n).parent.mkdir(parents=True,exist_ok=True);PRE.joinpath(n).write_bytes(old)
 if append is None:
  anchor=b'\\include{chapters/discopt-affine-correction-qualified}\n';assert old.count(anchor)==1;new=old.replace(anchor,anchor+b'\\include{chapters/discopt-affine-correction-results-41205577690}\n')
 else:new=old+append.encode()
 p=Q/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(new);guards.append({'path':n,'preimage_sha256':sha(old),'postimage_sha256':sha(new),'operation':'replace_exact'})
 diff+=list(difflib.unified_diff(old.decode().splitlines(keepends=True),new.decode().splitlines(keepends=True),fromfile='a/'+n,tofile='b/'+n))
guards.append({'path':newpath,'preimage_sha256':None,'postimage_sha256':sha((Q/newpath).read_bytes()),'operation':'create_absent'})
for p in T.glob('*'):guards.append({'path':str(p.relative_to(Q)),'preimage_sha256':None,'postimage_sha256':sha(p.read_bytes()),'operation':'create_absent'})
(O/'proposal/application.json').write_text(json.dumps({'status':'PRIVATE_POSTIMAGE_ONLY_PRELIMINARY_UNACCEPTED','report_head':'bb08f46b14ae03dd134935096647ebac8d2bcd99','guards':guards,'requires_ROOT_only_application':True,'actual_report_integration':False,'actual_report_review':False,'official_NEW_run_DATA_reviews':0,'publication':False,'no_registry_ledger_advice_default_baseline_epoch_tag_pin_change':True},indent=2)+'\n')
(O/'proposal/report.diff').write_text(''.join(diff))
# Private component tree: same current preamble, all resulting source-chapter pages plus new chapter.
build=O/'build';build.mkdir(exist_ok=True)
for src,dst in [(Q/'report/chapters/discopt-affine-correction-qualified.tex',build/'chapters/qualified.tex'),(Q/newpath,build/'chapters/results.tex'),(Q/rel/'tables/all-pairs.tex',build/'data/discopt-affine-correction-results-41205577690/tables/all-pairs.tex'),(R/'report/preamble/ot05-calibration.tex',build/'preamble/ot05-calibration.tex')]:dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
preamble=(R/'report/main.tex').read_text().split('\\begin{document}')[0]
# Document title/date are retained; only body/inclusion scope is private.
(build/'component.tex').write_text(preamble+r'''\begin{document}
\input{chapters/qualified}
\input{chapters/results}
\clearpage
\section*{Private readback of minimal adoption insert}
'''+adopt_append+r'''\section*{Private readback of README insert}
'''+prose(readme_append.strip())+'\n\\end{document}\n')
(O/'proposal/later-inserts.json').write_text(json.dumps({'source':source_append,'adoption':adopt_append,'readme':readme_append},indent=2)+'\n')
print('Private proposal authored; paired rows:',len(rows),'material raw slowdowns:',len(slow))
