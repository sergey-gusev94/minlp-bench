"""Document-only typesetting of sealed values. Does not calculate run metrics."""
from pathlib import Path
import json,re,hashlib
O=Path(__file__).resolve().parents[1];I=O/'evidence/intake';N='ot02-results-41097288193-b883';D=O/'application/report/data'/N;T=O/'application/report/chapters/evidence'
T.mkdir(parents=True,exist_ok=True);D.mkdir(parents=True,exist_ok=True)
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def J(p):return json.loads(p.read_text())
def esc(s):
 s=str(s); mp={'\\':r'\textbackslash{}','&':r'\&','%':r'\%','$':r'\$','#':r'\#','_':r'\_','{':r'\{','}':r'\}','~':r'\textasciitilde{}','^':r'\textasciicircum{}','→':r' \(\to\)\allowbreak{} ','−':'-','×':r'\(\times\)','≤':r'\(\le\)','≥':r'\(\ge\)','—':'---','–':'--','’':"'",'“':'``','”':"''"}
 return ''.join(mp.get(c,c) for c in s).replace('/',r'/\allowbreak{}')
def inline(s):
 parts=re.split(r'(`[^`]+`|\*\*[^*]+\*\*|\[[^\]]+\]\([^)]+\))',s)
 out=[]
 for p in parts:
  if p.startswith('`'):out.append(r'\texttt{'+r'\ '.join(r'\seqsplit{'+esc(w)+'}' for w in p[1:-1].split(' '))+'}')
  elif p.startswith('**'):out.append(r'\textbf{'+esc(p[2:-2])+'}')
  elif p.startswith('['):
   m=re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)',p);out.append(r'\href{'+m[2]+'}{'+esc(m[1])+'}')
  else:out.append(esc(p))
 return ''.join(out)
def table(headers,rows,widths,size=r'\small'):
 spec='@{}'+''.join('>{\\raggedright\\arraybackslash}p{'+str(w)+'cm}' for w in widths)+'@{}'
 h=' & '.join(headers)+r' \\'+'\n'
 return '\n\\begingroup\n'+size+'\n\\setlength{\\tabcolsep}{3pt}\n\\setlength{\\LTpre}{6pt}\n\\setlength{\\LTpost}{6pt}\n\\begin{longtable}{'+spec+'}\n\\toprule\n'+h+'\\midrule\n\\endfirsthead\n\\toprule\n'+h+'\\midrule\n\\endhead\n\\midrule\n\\multicolumn{'+str(len(headers))+'}{r}{Continued on next page}\\\\\n\\endfoot\n\\bottomrule\n\\endlastfoot\n'+''.join(' & '.join(r)+r' \\'+'\n' for r in rows)+'\\end{longtable}\n\\endgroup\n'
def md(s):
 lines=s.splitlines();out=[];i=0
 while i<len(lines):
  l=lines[i]
  if l.startswith('|'):
   tab=[]
   while i<len(lines) and lines[i].startswith('|'):
    row=[c.strip() for c in lines[i].strip().strip('|').split('|')];i+=1
    if not all(re.fullmatch(r':?-+:?',c) for c in row):tab.append(row)
   n=len(tab[0]);widths={2:[4.0,11.5],3:[5.3,4.9,4.9],4:[6.0,3.0,3.0,3.0],5:[3.6,3.5,2.0,3.4,2.3],6:[2.4,1.8,2.2,2.2,3.0,2.8],7:[2.3,3.6,1.8,2.3,2.3,1.5,1.0]}.get(n,[15/n-0.2]*n)
   if tab[0][0]=='Lost finish':widths=[1.6,3.0,2.2,2.8,2.8,1.9]
   if tab[0][0]=='Population':widths=[2.0,4.3,4.3,4.3]
   out.append(table([inline(c) for c in tab[0]],[[inline(c) for c in r] for r in tab[1:]],widths));continue
  if l.startswith('#'):
   title=l.lstrip('# ').strip();out.append('\\subsection{'+esc(title)+'}\n');i+=1;continue
  out.append(inline(l)+'\n');i+=1
 return ''.join(out)
opening=r'''\section{Completed SCIP run 41097288193: private results proposal}
\label{sec:ot02-results-41097288193}
\textbf{PRIVATE / PRELIMINARY / UNACCEPTED.} This complete results component
continues the source-qualified comparison in
Section~\ref{sec:ot02-source-r2-qualified-queue} and the completed-intake
boundary in Section~\ref{sec:ot02-completed-preliminary-boundary}.
The earlier dated UNMEASURED and queued statements remain historical
checkpoints. The completed comparison is now reportable as unaccepted data;
it supplies no new family, accepted measurement, official vote, default
recommendation, admission or ROOT performance judgment.
The exact current chapter prefix and all earlier scientific leaves remain intact.

\subsection{From the certificate to the solver and its limits}
The derivation in Section~\ref{sec:ot02-nuclear-root} supplies a bound on the
complete objective, not a reactor reload completion. For the qualified
original direct-selector F1 source, fresh-terminated acyclic averages and
burn monotonicity imply $0\le k\le K$. At the final time, put
$p_i=\phi_{iT}k_{iT}$. Normalization and peaking give
$V^Tp=1$, $0\le p\le c$. With $A_j=\sum_iV_iKG_{ij}$, nonnegative
$\lambda_T$ and $p_i\le K\phi_{iT}$ imply
\[
 \lambda_T\le A^Tp\le
 D(\beta)=\beta+\sum_i c_i\max(0,A_i-\beta V_i).
\]
This holds for every finite real price $\beta$. The implementation evaluates
one finite price with outward native intervals on exact stored binary64
dyadic coefficients and exports the upper endpoint. Thus $U$ gives the
original minimization floor $-U$. The qualified stored value
$+1.2020200000000016$ is weaker than the separate historical eight-CW
$+1.2009658132060967$; neither is an optimum or incumbent. Historical
OSiL-decimal certificates and stronger burn-aware proposals do not transfer
their arithmetic, source qualification or costs to this server run.

Recognition requires the complete original objective $\min(-\lambda_T)$,
unit scale, zero offset, explicit binary/integer unit selectors, exact
original global row and variable authority, and all F1 witnesses. Supported
expressions are exact degree-at-most-two values, variables, sums, products
and squares. Extra original rows remain in the solver. Missing premises,
ambiguous roles, unsupported arithmetic or exhausted resources refuse
without a consequence. The numerical environment and outward rounding,
original-to-transformed consumer, preservation of stronger bounds, native
infeasibility handling, and copy/reset/free/source-edit lifecycle are
qualified locally in the preceding unchanged implementation leaf. None of
those local controls proves server recognition, activation or native runtime.
F2/F3, copied selectors, reload completion and stronger routes remain deferred.

The local envelope is 1024 variables and rows, 64 polynomial terms,
1024 children, depth 64, 20000 expression visits, 1024 sparse entries and
2000000 work units, with one inherited clock and no renewed phase budget.
The fixed context is 3965088 bytes; bounded stack storage is below 600000
bytes. Its allocation precedes the 324099-unit reservation (61955 context
units plus 262144 scalar units), followed by acquisition. These accounting
units and the authentic local 1872441-unit/4947-visit observation are
neither measured allocation cost nor saved search work. Two final
whole-source C/D passes bind the same final target; initial A/B failures
and their full corrections remain recoverable. This proposal performs no
source rerun and asserts no additional source-review independence.

\subsection{Complete intake and its evidence boundaries}
The following exposition typesets the complete sealed intake report. Its
replay and reconciliation statements describe already sealed prior work;
this document author has not rerun calculators, native producers or solvers.
Every original report byte is separately retained in the evidence packet.
'''
leaf=opening+md((I/'intake/report.md').read_text())
leaf+=r'''
\subsection{Joined solver disposition and unaccepted rule arithmetic}
For SCIP, bounded source qualification and successful workflow completion
are established in their respective evidence roles. The numerical ON
conditions fail: neither raw net $-2$ nor clear net zero provides a positive
finish gain, the full ratio exceeds $1.01$, and this singleton supplies no
meaningful affected-set speed aggregate. Both finish losses remain
unexplained. This records arithmetic only; the official DATA assessment,
any override, ROOT judgment and final recommendation remain pending.
For discopt, native propagation/cost qualification is independently deferred;
there is no completed current OT02 comparison or forced port in this proposal.
A stronger valid bound cannot substitute for completed solves, saved native
LP/search work or measured feature cost in either solver.

\subsection{Bounded static cost audit and conditional next options}
The following is the complete independent static cost-options report, bound
by its exact receipt. Its recommendation concerns deferring production
optimization only. It is neither a whole-source nor an official DATA vote.
'''+md((O/'evidence/cost-options/report.md').read_text())
leaf+=r'''
\subsection{Complete readable evidence and pending gates}
The appendices below retain every paired process-cost/status/node row and
every fixed-limit quality row. Presentation rounding is explicitly stated;
full raw precision, all 3218 raw records and original tails are retained
losslessly in the packet. All 1423 adverse and 698 favorable entries remain
in their complete original readable Markdown and JSON registers, including
overlapping membership and small changes of unknown materiality. They are
not a top-case selection. The companion full-quality Markdown also records
every exact source scalar and missing pattern. No pooled gain is inferred. The original complete readable registers are
\texttt{evidence/intake/intake/adverse-register.md} and
\texttt{evidence/intake/intake/favorable-register.md} in the new data namespace.

The new data namespace is
\path{data/ot02-results-41097288193-b883/}. Its README, input/recovery maps,
verification code and application manifest bind all inputs, original failed
preparations, prior calculator argv/environment/exit/stdout/stderr,
process and runtime evidence. The separate inherited
\path{data/three-component-ot02-ot04-jc04-b883/} archive remains an exact
recoverable antecedent, without recopying it or asserting transitive runtime
closure. Original gzip containers recover byte for byte. The inherited map explicitly
records 1844 omitted unbound CMake intermediates. The intake's broader pinned
list needs 1842 of those paths (1677 distinct newly preserved byte streams,
51351774 bytes before deduplication); this proposal preserves those missing
inputs as exact copies in its supplemental closure. The other two omitted
paths have hashes already recoverable from retained objects. Original omission
records remain unchanged; retaining build intermediates attests custody, not
execution or a transitive runtime reproduction. Missing server
binaries, dependency closure, feature counters, CPU and RSS are unknown.

This is private document preparation. ROOT must apply the exact guarded EOF
append, build/check/read the actual combined report and obtain TWO NEW
whole-actual review PASS results on its exact final bytes before publication.
Two fresh official DATA reviews and a separate ROOT performance/admission
judgment are additional gates, not supplied by the intake, static audit,
private preview or earlier source reviews. Existing admissions, decisions,
476 protected files and the published gate remain unchanged. Main accepted
counts stay 24 topics / 45 assessments / 13 ON / 32 OFF. Draft family count
27 remains subject to the two new whole-actual passes. No source code,
experiment, PR action, merge, default or baseline change is released.

\noindent Complete cost fields remain separate. The sealed sums of available
native solver-time fields are 53138.79/53316.39 seconds (BASE/candidate),
with 12/13 missing fields. They are incomplete sums, not feature cost or
isolated CPU measurements. The complete overlimit/process register contains
1616 arm records (807 BASE, 809 candidate), rather than 1616 pairs. Raw wall
exceeds 60 seconds on 800/802 records and exceeds 120 seconds on 5/6;
watchdog dispatch and termination can pass its nominal boundary. All actual
overruns remain uncapped in the paired table and original JSON. These are
saved record fields and metadata counts, not new executions or measurements.

\clearpage
\subsection{Appendix: all 1609 paired costs, statuses and nodes}
\label{sec:ot02-results-allpairs}
All rows appear in sealed input order. Values in paired columns are
BASE/candidate. Raw wall and wall delta are printed to six decimals; solver
time to two decimals, nodes as integers. Exact original decimals and raw
binary64 values remain in \texttt{paired-costs.csv} and
\texttt{paired-all1609.json}. No wall is capped here. A dash means unknown,
never zero. Codes: S = solved, L = limit, W = wrong, E = error;
o = optimal, t = time limit, i = infeasible, x = no final status.
The status column gives class/status for each arm. Return and kill fields
are retained in every companion row; all exceptional processes follow below.
'''
pairs=J(I/'intake/paired-all1609.json')
def f(v,d=6):return '--' if v is None else f'{v:.{d}f}'
def pn(v):return '--' if v is None else str(int(v))
def pair(r,k,d=6):return f(r['base'][k],d)+' / '+f(r['cand'][k],d)
codes={'solved':'S','limit':'L','wrong':'W','error':'E','unverified':'U'};statuses={'optimal':'o','time_limit':'t','infeasible':'i',None:'x'}
rows=[]
for r in pairs:
 rows.append([r'\texttt{\seqsplit{'+esc(r['instance'])+'}}',' / '.join(codes[r[a]['class']]+'/'+statuses[r[a]['status']] for a in ['base','cand']),pair(r,'wall'),pair(r,'solver_time',2),pn(r['base']['nodes'])+' / '+pn(r['cand']['nodes']),f(r['cost']['wall_delta'])])
leaf+=table(['Instance','Class/status','Wall seconds B / C','Solver seconds B / C','Nodes B / C',r'$\Delta$ wall'],rows,[3.0,1.6,3.2,2.4,2.4,1.7],r'\fontsize{8}{10}\selectfont')
# Original statuses, objective, reference and classifier/tolerance for every wrong/error identity.
leaf+=r'''\clearpage\subsection{Appendix: all wrong and error identities}
All references and native endpoint fields below come directly from the sealed
investigations. Full reference metadata, both exact raw records and retained
tails remain in \texttt{wrong-error-investigations.json}. All four wrong
cases have identical objective/bound/status/nodes/return/kill fields in both
arms. The saved-reference checks do not recover original returned points.
'''
for r in J(I/'intake/wrong-error-investigations.json'):
 leaf+='\\subsubsection{'+esc(r['instance'])+'}\n'
 leaf+='Reference sense/primal/dual: '+inline('`'+r['reference']['objsense']+'`; `'+str(r['reference']['primalbound'] or 'unknown')+'`; `'+str(r['reference']['dualbound'] or 'unknown')+'`.')+'\n\n'
 rows=[]
 for a in ['base','cand']:
  v=r[a];rows.append([a,esc(v['class']+'/'+str(v['status'])),esc(str(v['objective'])),esc(str(v['bound'])),pn(v['nodes']),str(v['rc'])+'/'+str(v['killed'])])
 leaf+=table(['Arm','Class/status','Objective','Bound','Nodes','Return/kill'],rows,[1.1,2.8,3.6,3.6,1.4,2.0])
 cr=r['classification_reasons']['base'];leaf+='Classifier in both arms: '+esc(cr['rule'])+'.\n\n'
 for k,v in cr.items():
  if k!='rule':leaf+=r'\noindent '+esc(k)+': '+esc(v)+r'\par'+'\n'
 if r['base']['class']=='error':
  errs=r['native_tail_error_lines']['base'];leaf+='Native retained diagnostics: '+inline('`'+'`; `'.join(errs[:1]+errs[-1:] if len(errs)>1 else errs)+'`')+'.\n\n'
# Quality rows compact but complete, plus full readable exact-value Markdown.
leaf+=r'''\clearpage\subsection{Appendix: fixed limit-quality populations, all 802 rows}
The union is any\_limit (802); B marks membership in both\_limit (800),
A the two additional lost finishes. Gaps are printed to six decimals;
original precision and references remain in \texttt{all-limit-quality.json}
and its complete readable Markdown companion. Reference column F means a
finite reference primal, X no finite reference. P and D columns give
incumbent and bound presence as BASE/candidate (1 present, 0 missing).
Change codes are candidate-relative: + better, - worse, = same within the
pinned tolerance, ? both missing. The gap columns are BASE/candidate.
Missing scores equal one by convention, not by a claim of known values.
'''
qrows=J(I/'intake/all-limit-quality.json')['rows'];rows=[]
exact=['# All fixed limit-quality rows\n\nPRELIMINARY / UNACCEPTED. Original normalized scalars; None is unknown. B = both_limit, A = any_limit only. Objective sense is original sense; normalized values are minimization.\n\n| Instance | Set | Sense | Reference primal | Incumbent B / C | Bound B / C | Nodes B / C | Final gap B / C | Primal gap B / C | Dual gap B / C | P change | D change |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n']
for r in qrows:
 def pp(k):return f(r[k]['base'])+' / '+f(r[k]['cand'])
 def present(k):return ''.join('1' if r[k][a] else '0' for a in ['base','cand'])
 change={1:'+',-1:'-',0:'=',None:'?'}
 rows.append([r'\texttt{\seqsplit{'+esc(r['instance'])+'}}','B' if r['both_limit'] else 'A','F' if r['reference_primal_normalized'] is not None else 'X',present('incumbent_presence'),present('bound_presence'),('?' if not any(r['incumbent_presence'].values()) else change[r['incumbent_change']]),('?' if not any(r['bound_presence'].values()) else change[r['bound_change']]),pp('final_gap'),pp('primal_gap'),pp('dual_gap')])
 vals=[r['instance'],'B' if r['both_limit'] else 'A',r['objective_sense'],str(r['reference_primal_normalized'])]
 for k in ['objective_normalized','bound_normalized','nodes','final_gap','primal_gap','dual_gap']:vals.append(str(r[k]['base'])+' / '+str(r[k]['cand']))
 vals.extend([('?' if not any(r['incumbent_presence'].values()) else change[r['incumbent_change']]),('?' if not any(r['bound_presence'].values()) else change[r['bound_change']])])
 exact.append('| '+' | '.join(vals)+' |\n')
leaf+=table(['Instance','Set','Ref','P','D',r'$\Delta P$',r'$\Delta D$','Final gap','Primal gap','Dual gap'],rows,[2.9,.45,.45,.45,.45,.55,.55,2.5,2.5,2.5],r'\fontsize{8}{10}\selectfont')
write(O/'appendices/all-limit-quality.md',''.join(exact))
# Complete exception processes and register accounting, no truncated list.
leaf+=r'''\clearpage\subsection{Appendix: every hard kill and nonzero return}
All inherited and added kills are listed, with every nonzero return in either
arm. Paired walls remain uncapped. The full overlimit/tail JSON retains
all 1616 overlimit or exceptional arm records and all 25 available native
tails. A return-zero missing-status reader failure remains an error and is
listed in the preceding appendix. Ordinary stdout that was never artifacted
cannot be reconstructed.
'''
rows=[]
for r in pairs:
 if any(r[a]['rc']!=0 or r[a]['killed'] for a in ['base','cand']):
  rows.append([r'\texttt{\seqsplit{'+esc(r['instance'])+'}}',pair(r,'wall'),pair(r,'solver_time',2),str(r['base']['rc'])+' / '+str(r['cand']['rc']),str(r['base']['killed'])+' / '+str(r['cand']['killed'])])
leaf+=table(['Instance','Wall seconds B / C','Solver seconds B / C','Return B / C','Killed B / C'],rows,[4.2,3.4,2.7,2.0,2.5])
a=J(I/'intake/arithmetic.json')
leaf+=r'''\subsection{Appendix: complete register reason counts}
These are overlapping memberships, not disjoint event totals. Original full
registers are retained as \texttt{adverse-register.md/.json} (1423 identities)
and \texttt{favorable-register.md/.json} (698). The complete all-pair and
quality appendices show their underlying cost/status/node and gap values;
original registers also retain every tolerance-qualified scalar direction.
No adverse case is removed for lacking a large-slowdown trigger.
'''
for title,k in [('Adverse','adverse_reason_counts'),('Favorable','favorable_reason_counts')]:
 leaf+='\\subsubsection{'+title+' memberships}\n';leaf+=table(['Reason','Count'],[[r'\texttt{\seqsplit{'+esc(k1)+'}}',str(v)] for k1,v in a[k].items()],[12.5,2.8])
leaf=re.sub(r'\\texttt\{([^{}]+)\}',lambda m:r'\texttt{\seqsplit{'+m[1]+'}}',leaf)
write(T/(N+'.tex'),leaf)
append='\n% OT02 completed results proposal; append only after guarded current prefix.\n\\begingroup\n\\setlength{\\emergencystretch}{4em}\n\\input{chapters/evidence/'+N+'}\n\\endgroup\n'
write(O/'application/owner-EOF-append.tex',append)
pre=(O/'support/owner-preimage.tex').read_bytes();(O/'application/owner-postimage.tex').write_bytes(pre+append.encode())
# Full original readable registers are exact copies in evidence; expose simple companion links in docs.
write(O/'appendices/README.md','Complete readable appendices: all-limit-quality.md (all 802 exact quality rows); ../evidence/intake/intake/adverse-register.md and favorable-register.md (all 1423 / 698 identities, unchanged originals); ../evidence/intake/intake/paired-costs.csv (all 1609 costs); ../preview/OT02-results.txt (complete typeset text). All original JSON, CSV and raw records remain under ../evidence/intake/.\n')
# Actual report preamble, including unchanged preamble input, in a private document-only preview.
main=(O/'support/context/report/main.tex').read_text();preamble=main.split('\\title{')[0]
write(O/'preview/preamble/ot05-calibration.tex',(O/'support/context/report/preamble/ot05-calibration.tex').read_text())
# Explicit preview-only stand-ins for already-existing context labels. These are never applied to R.
standins=r'''\makeatletter
\newlabel{sec:ot02-source-r2-qualified-queue}{{34.3}{434}{Private contextual stand-in}{ot02previewcontext}{}}
\newlabel{sec:ot02-completed-preliminary-boundary}{{34.6}{437}{Private contextual stand-in}{ot02previewcontext}{}}
\newlabel{sec:ot02-nuclear-root}{{34.1}{430}{Private contextual stand-in}{ot02previewcontext}{}}
\makeatother
'''
preview=preamble+standins+r'''\begin{document}
\hypertarget{ot02previewcontext}{}
\setcounter{chapter}{34}\setcounter{section}{6}
\noindent\textbf{Private component preview.} Same report class, margins and fonts.
Existing contextual references use explicitly documented preview-only
stand-ins (34.1, 34.3 and 34.6); page flow is private. This is not an actual
combined-report build, readback or publication gate.
\input{../application/report/chapters/evidence/'''+N+r'''}
\end{document}
'''
write(O/'preview/OT02-results.tex',preview)
write(O/'preview/stand-ins.md','The preview uses the actual current report main.tex preamble (11pt A4 report, T1 Latin Modern, 2.5cm margins and identical packages). Only existing external labels sec:ot02-nuclear-root=34.1, sec:ot02-source-r2-qualified-queue=34.3, sec:ot02-completed-preliminary-boundary=34.6 are manually supplied, from the captured current owner aux. These label stand-ins point to the private introductory notice only and are never applied to the report. They create no full-report validation. Chapter counter 34 and section counter 6 provide contextual numbering; private pagination starts at 1. New report leaf has no chapter label. ROOT must resolve all labels against the actual combined report.\n')
print('Authored leaf bytes',len(leaf.encode()),'pairs',len(pairs),'quality rows',len(qrows))
