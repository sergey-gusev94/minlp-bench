from pathlib import Path
import json,hashlib,shutil
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-final-three-jc10-dc05-dc09-proposal-20261031');R=Path('/home/sgusev/worktrees/minlp-campaign-report/report')
chap=O/'proposal/report/chapters'
titles={'jc10':'Selected conic/common-law hull portfolio','dc05':'Certified local response tables','dc09':'Fixed-charge flow approximation/compiler'}
limits={
'jc10':r'''Initial console-only discovery and truncated streams are unavailable as physical originals. The author's complete seven-page readback and the first reviewer's complete readback remain separate from the second final reviewer's visual sample of pages 1, 3 and 4. This proposal does not enlarge that sample, reconstruct missing originals, waive history requirements, or borrow another family's exception. The compressed perspective lift has the same projection as full pair disaggregation; the scalar staircase removes an auxiliary LP only under its exact premises, including zero masses. The constructed gap $3/23$ is strength evidence. The other four targets remain conditional within-family alternatives.''',
'dc05':r'''The initial broad instruction enumeration and some overwritten early render console logs remain unavailable. No generated random native values were observed or manufactured. Surviving final evidence supports qualified documentation; strict historical retention is neither met nor waived. Complete equality charts, physical metrics, strict original centers, all-mode conditioning and every conic/LMI query, response and replay cost remain premises. Small direct models do not qualify native payoff. The final two scoped reviews accept the corrected independent blockwise tangent budgets; their initial findings and prior candidates remain in custody.''',
'dc09':r'''Early unsaved or truncated logs remain unavailable. The wrong-prefix negative source screen cannot establish global absence. The failed first PDF and all surviving render-failure bytes remain in custody. No missing original is reconstructed or authenticated, no history waiver is asserted, and no other family's exception is borrowed. Exact binary openings, real flows, conservation, common minima, signed balances, residue alphabets, nonnegative costs, parameter-dependent exponents and hardness boundaries remain distinct. Stronger exact-flow and lot-sizing baselines remain required; minimum-lot inventory is a DC09 specialization.'''}
for f in titles:
 text='\\chapter{'+f.upper()+': '+titles[f]+'}\n\\label{final-three-'+f+'-chapter}\n'
 text+=r'''\section*{Private proposal context and evidence limits}
This is an unapplied private chapter proposal against the published report
checkpoint \nolinkurl{da4bda3c1621c1fbb9724018f53f392b81df1712}.
ROOT accepted the surviving final evidence for private report preparation only.
The complete frozen body below retains its preparation-time pending flags,
source revisions, counters and historical statements. Those statements do not
record actual adoption. ROOT owns composition, actual-report build,
changed-and-affected review and publication. The two existing final scoped
mathematical/contract votes are reused; this preparation supplies no third
proof, SOURCE, DATA, native-speed or release vote.

Both native ports remain DEFERRED. Native model admission, an accepting
consumer and inclusive payoff remain independently unqualified for Discopt
and SCIP. \texttt{ready\_for\_code=false} and
\texttt{native\_speed\_established=false}; both feature comparison holds remain.
The already integrated four chapters and complete UNACCEPTED SCIP comparison
remain authoritative at their existing scope. Official SCIP DATA acceptance,
ROOT outcome judgment and baseline transition approval are still pending.

'''
 text+=limits[f]+'\n\n'
 text+=r'''\begingroup
\small
\sloppy
\setlength{\emergencystretch}{3em}
\edef\FinalSavedSecnumdepth{\number\value{secnumdepth}}
\setcounter{secnumdepth}{-1}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
'''
 # All helpers are family-local. No shared layout framework.
 for counter in ['section','subsection','subsubsection','paragraph','subparagraph','equation','parentequation','figure','table','footnote','enumi','enumii','enumiii','enumiv']:
  text+='\\edef\\FinalSaved'+counter+'{\\number\\value{'+counter+'}}\n'
 if f in ['jc10','dc05']:
  text+=r'''\let\FinalOriginalLabel\label
\let\FinalOriginalHypertarget\hypertarget
\renewcommand{\label}[1]{\FinalOriginalLabel{final-'''+f+r'''-#1}}
\renewcommand{\hypertarget}[2]{\FinalOriginalHypertarget{final-'''+f+r'''-#1}{#2}}
\renewcommand{\theHequation}{final-'''+f+r'''.\arabic{equation}}
'''
 if f=='dc05':text+=r'''\RecustomVerbatimEnvironment{verbatim}{Verbatim}{breaklines=true,breakanywhere=true,fontsize=\small}
'''
 text+='\\input{chapters/evidence/'+f+'-complete-body}\n'
 for counter in ['section','subsection','subsubsection','paragraph','subparagraph','equation','parentequation','figure','table','footnote','enumi','enumii','enumiii','enumiv']:
  text+='\\setcounter{'+counter+'}{\\FinalSaved'+counter+'}\n'
 text+=r'''\setcounter{secnumdepth}{\FinalSavedSecnumdepth}
\endgroup
'''
 (chap/(f+'-final-evidence.tex')).write_text(text)
# Build only a private component with the exact current book preamble.
base=O/'render/component-v1';base.mkdir();shutil.copytree(chap,base/'chapters');shutil.copytree(R/'preamble',base/'preamble')
preamble=(R/'main.tex').read_text().split('\\begin{document}',1)[0]
text=preamble+r'''\begin{document}
\setcounter{chapter}{79}
\setcounter{secnumdepth}{2}
'''
for f in titles:
 text+='\\include{chapters/'+f+'-final-evidence}\n'
 text+=r'''\typeout{FINAL-CHECK:'''+f+r''':chapter=\arabic{chapter},section=\arabic{section},equation=\arabic{equation},table=\arabic{table},secnumdepth=\arabic{secnumdepth}}
'''
text+=r'''\chapter{Following chapter counter and reference check}
\section{Ordinary references}
\label{final-three-following-section}
\begin{equation}1+1=2\label{final-three-following-equation}\end{equation}
The JC10 chapter is Chapter~\ref{final-three-jc10-chapter}; its namespaced
source heading is on page~\pageref{final-jc10-definition-of-the-selected-hull}.
The DC05 chapter is Chapter~\ref{final-three-dc05-chapter}; its model map is on
page~\pageref{final-dc05-complete-original-model-map-and-bounded-fit-decisions}.
The DC09 chapter is Chapter~\ref{final-three-dc09-chapter}.
The following section and equation are \ref{final-three-following-section}
and \eqref{final-three-following-equation}.
\hyperlink{final-jc10-definition-of-the-selected-hull}{JC10 body anchor}.
\hyperlink{final-dc05-complete-original-model-map-and-bounded-fit-decisions}{DC05 body anchor}.
\appendix
\chapter{Appendix counter check}
\section{Restored ordinary numbering}
\begin{equation}2+2=4\label{final-three-appendix-equation}\end{equation}
This is Appendix A; its equation is \eqref{final-three-appendix-equation}.
\end{document}
'''
(base/'component.tex').write_text(text)
print('Wrote three local wrappers and exact-current-preamble component fixture.')
