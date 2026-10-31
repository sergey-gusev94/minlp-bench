from common import *
import csv,io,re,sys
sys.path.insert(0,str(P/'report/tools'));import measured_extension as ext;import check_topic_report as ck
B=C/'quadratic-path-cuts/discopt/benchmark-41002436370'
Q=C/'quadratic-path-cuts/discopt/release-35233f68/final-194824b5'
manifest=load(P/E/'copy-omission-manifest.json');by_source={r['source']:r for r in manifest['files']}
for folder in ['analysis-full','analysis-raw-leads']:
 for p in (B/folder).iterdir():
  if p.is_file():put('report/features/generated/path-r1/'+folder+'/'+p.name,p.read_bytes())
# Accepted theory and all book layers/receipts are reused without modification.
assert sha(P/'report/topics/theory/quadratic-path-cuts.tex')=='71a7704d404c4259f1ef9cf5bd25b5d19b1d125ab4cab8063179f34642675770'
old=(R/'report/chapters/quadratic-path-qualified.tex').read_text()
scip=old.split('\\section{SCIP reviewed R1 source/cost deferral and reopened pilot}',1)[1].split('\\section{Joint pending decision and evidence}',1)[0]
write('report/features/discopt-quadratic-path-cuts.tex',r'''The measured source is \path{194824b56f31a1a73c34911c09d44d0a73b7a6cd},
base \path{8740242d1688072bd9b444cc106a5b2370ccad86},
\href{https://github.com/sergey-gusev94/discopt-dev/pull/26}{PR 26},
branch \path{feat/quadratic-path-cuts}. The sole comparison switch is
\texttt{DISCOPT\_QUADRATIC\_PATH\_CUTS=1}; branch default remains OFF.
The following complete reviewed implementation leaf is unchanged.
Its final no-dispatch statement dates the author's 2026-10-30 pre-dispatch
checkpoint, not the later ROOT decision. The qualification records 47
passes, two deselections, eight accepted rows each on nvs13/nvs18 after
30 ordinary OA rounds, and repeated deterministic BASE/OFF equality.
These are local evidence, not server activation or timing claims.
\begingroup
\let\originaltexttt\texttt
\renewcommand{\texttt}[1]{\originaltexttt{\seqsplit{#1}}}
\input{chapters/evidence/jc02-discopt-draft}
\endgroup
''')
write('report/topics/quadratic-path-cuts.tex',r'''\chapter{Quadratic path cuts: Discopt R1 OFF and qualified SCIP pilot}
\label{ch:theory-quadratic-path}
\label{ch:topic-quadratic-path-cuts}
This chapter records one measured JC02 implementation: ROOT accepted
Discopt R1 DATA and OFF without override on 30 October 2026. SCIP is
qualified-unmeasured, with no accepted comparison or advice here.
The main measured scope is 22 topics, 42 implementations, 13 ON and 29 OFF.
The exact accepted theory below retains its earlier pre-implementation
checkpoint. Its historical pending statements are dated by that checkpoint;
they neither undo the later Discopt judgment nor release any other source.
\input{topics/theory/quadratic-path-cuts}
\section{Discopt implementation and local evidence}
\label{ch:discopt-quadratic-path-cuts}
\input{features/discopt-quadratic-path-cuts}
\input{results/discopt-quadratic-path-cuts}
\input{topics/discussion/quadratic-path-cuts}
''')
write('report/topics/discussion/quadratic-path-cuts.tex',r'''\section{SCIP: preserved R1 investigation}
The following source/cost account records the earlier R1 deferral, before
completion of the native pilot. Its reopened/unqualified wording is
historical. The dated later qualification follows; all original negative
evidence and investigation reviews remain unchanged.
'''+scip+r'''
\section{SCIP: subsequent qualified-unmeasured native pilot}
At the 2026-10-30 publication evidence checkpoint, ROOT has independently
authenticated the default-OFF pilot at
\path{9db9517c01fca08d866fc548565f6a3dfd37fe5e},
\href{https://github.com/sergey-gusev94/scip-dev/pull/31}{PR 31},
against corrected AB5 \path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf},
base \path{baseline/corrected-20261028}.
The exact option is \texttt{separating/pathcuts/enabled=TRUE}.
Two distinct whole-source PASS reviews bind the final qualification manifest.
Seven focused and four unchanged tests pass; four native rows are applied
on nvs17, nvs19, nvs24 and nvs13. Twenty-four repeated BASE/OFF/default
controls match status, objective, bound, nodes and all LP signatures.
The prospective 295-name cohort is source-defined and nonexhaustive;
full 1609 side effects remain necessary.

The postsolve Debug negative-time clock assertion is retained with its
successful BASE control and serial retry. Cause and feature attribution
remain unresolved. arki0005/nvs05 did not reach the callback; elec25 hit
an external 30-second timeout. Applied point separation is not objective
improvement, original feasibility certification or completed-solve speed.
ROOT dispatched full60 workflow \texttt{41010769189} at
2026-10-30 05:51:46 UTC. This proposal does not poll that workflow or
incorporate later outcomes. The earlier six-row/copied-LP no-immediate-gain
evidence remains valid at its own checkpoint.

\section{Joint evidence, improvements and decision}
Discopt R1 supplies a qualified negative measured result and accepted OFF
advice. SCIP supplies a later source qualification, with comparative outcome
and DATA decision outside this packet. Neither solver's local activation
or timing transfers to the other. There is no pooled gain or combined
configuration result. The unchanged shared derivation and 29 improvement
dispositions distinguish generic pricing from cheaper promise-dependent
shortcuts. Bare native square descriptors do not establish exact pair
marginals or binary-tree redundancy premises. Raw-score ranking, bounded
native discovery and cooperative deadlines do not promise normalized-optimal
pricing, strict whole-solve caps or speed. Current qualification leaves
unsupported ownership, unbounded graph-error ranges and exhausted budgets
as refusals. The separate book overflow repair does not require a path
source change. All evidence, failed attempts, corrections and reviews remain
in the exact copy/reference inventory; existing reviews are antecedents,
not fresh publication-review votes.
''')
write('report/results/discopt-quadratic-path-cuts.tex',r'''\section{Discopt R1: accepted full comparison and OFF judgment}
\label{sec:path-r1-results}
ROOT's exact external \path{root-r1-data-judgment.json}, recorded
2026-10-30 06:02:43 UTC, accepts the supplied recorded DATA and judges
R1 OFF without override. Run
\href{https://github.com/sergey-gusev94/minlp-bench/actions/runs/41002436370}{41002436370}
compares candidate \texttt{194824b5} against frozen \texttt{8740242d}
with sole option \texttt{DISCOPT\_QUADRATIC\_PATH\_CUTS=1}.
There are no finish gains, four unexplained losses including clear tspn08,
and a full CSV ratio above 1.01. Numerical OFF agrees with accepted OFF.
No merge or default change follows.

\subsection{Identity, primary cohort, precision and historical context}
The workflow completed 2026-10-30 05:09:02 UTC on harness
\path{255831890a6a446257916e8f9e2df039976a9456}, result recipe
\texttt{ef1da1dff85c}, 24 automatic workers, nominal 60 seconds and shift
one second, empty BASE options, host \path{dantzig.ecn.purdue.edu}.
Discopt's 16000 MB field is metadata, not an enforced process memory cap.
BASE is cached from run \texttt{40616068911}; all 1609 raw BASE records
and canonical fields match that origin. Its naive host timestamp is not
UTC or a per-arm measurement time. No server executable, dependency lock,
RSS, callback/route trace, original point or certificate attestation is
available. Local source/build authentication is separate.

Full 1609 is the conservative primary prospective affected set. The 45
raw-source leads support a separate view; they are not activations or a
replacement primary cohort. The complete census retains 924 size refusals,
zero scan errors and every official name. A syntactic nonmatch cannot
prove native nonactivation after presolve/reformulation.
All 3218 raw arm/name records and 1609 CSV names are unique and reconciled.
Both independent DATA reviews reproduce classes, values, calculations and
cache/source identities within their stated scope.

The exact calculator tables use CSV times rounded to 0.01 seconds:
solved/unverified are finished, unfinished costs 60 seconds, finished
overruns remain uncapped. Full SGM is 21.998782874 to 22.842179226,
ratio 1.038338319; common-finished ratio is 1.128641228.
Raw summary instead gives 21.998417416 to 22.834321235, ratio 1.037998362;
raw common ratio is 1.127466954. These precision differences are legitimate.
\input{features/generated/path-r1/analysis-full/summary}
Historical self-reference \texttt{40441271447} has full CSV ratio
1.000258475 and no flips, but used 48 pinned workers and recipe
\texttt{c83b22f43a69}. The authorized historical-noise flag retains that
difference. It supplies context, not 24-auto variability, a significance
test, causal isolation or a replacement for actual BASE authentication.

\subsection{All completion losses and correctness limits}
Classes are solved 608/604, unverified 1/1, limit 1000/1004, wrong 0/0,
error 0/0. Finished falls 609 to 605: net minus four. All losses change
optimal/solved to feasible/limit. Three are borderline (a finished side
exceeds 55 seconds); tspn08 is clear. All four remain unexplained.
\begin{center}\small
\begin{tabular}{@{}lrrrl@{}}\toprule
Loss & BASE wall & CAND wall & Nodes B/C & Scope\\\midrule
\path{cvxnonsep_psig20}&59.692842&60.460968&4795/3418&borderline\\
\path{squfl020-150}&67.309729&64.461087&13/10&borderline\\
\path{squfl040-080}&56.588438&75.480012&36/20&borderline\\
\path{tspn08}&53.789499&62.354720&115/109&clear\\\bottomrule
\end{tabular}\end{center}
cvxnonsep\_psig20 keeps incumbent 93.81138766483132 but loses its bound.
squfl020-150 keeps incumbent 557.848649973387 but loses its bound;
its earlier BASE finish exceeds 60 seconds, while unfinished CAND is
charged only 60 in SGM. That accounting effect is no performance gain.
squfl040-080 worsens incumbent 263.8991613112729 to 282.96375059156446
and bound 263.89916130841516 to 91.49210686438298.
tspn08 keeps incumbent 290.5668539675561 but worsens bound
290.5657895939128 to 288.39808537718216. Its load change is only about
0.0012 seconds; this does not explain solver wall growth.
The two squfl originals are size-refused (3020/3240 variables); tspn08
has 44 originals and an extraction decline. None of those screens proves
nonactivation or a runtime cause. Cached timing cannot establish feature
overhead. All four losses independently prevent ON.
No raw or CSV row satisfies both strictly more than twice BASE wall and
more than five extra seconds; the completion losses still matter.

Zero wrong/error flags means no new recorded solver-attributed wrong
result was found, not global correctness. The scalar-reference tolerance
is $10^{-6}+10^{-4}\max(1,|r|)$; original feasibility and proof certificates
are unavailable. Forty-nine names lack a finite primal reference and 58
a finite dual (78-name union); every name is retained. The sole unverified
\path{ball_mk4_15} claims infeasible in both arms, with missing primal
reference and finite dual 58.828859. A finite dual alone does not certify
infeasibility. Six other infeasible names have infinite dual markers and
classify solved. No class is upgraded here.

\subsection{Every adverse quality row, costs and process risk}
On 1000 paired limits, 958 have a finite feasible reference. Incumbents
exist on 564/547 rows. Sense-aware incumbent comparisons are better 4,
worse 66, same 495, both absent 435. Bounds are better 17, worse 235,
same 491, both absent 257. Eighteen lose an incumbent and one gains one;
fifteen lose a bound and five gain one. The directional adverse union
contains all 278 names, separately retained in both full DATA inventories.
Every value, missingness, time, gap, node count and source annotation is
preserved, including favorable/unchanged rows. Causes remain unresolved.
Mean final gaps rise 0.818636319230 to 0.823440731304, primal distances
0.463626681501 to 0.480197657639, dual distances
0.701075650840 to 0.704026367703. These distances are not certificates
or oriented improvement measures beyond a best-known feasible reference.

Reviewer A also retains any strictly increased distance: 256 final,
71 primal, 278 dual, a 331-name distance union and 348-name combined union.
Reviewer B discloses increases above $10^{-12}$: 236 final, 68 primal,
250 dual, with 41 additional names and a 319-name combined union.
Different disclosure thresholds explain these counts; both agree on the
278 tolerance-significant directional adverse names. Do not add these
unions or treat distance changes as extra material losses.

The 45 leads finish 14/14, with all-instance CSV ratio 1.038408740 and
common-finished ratio 1.158206380 (raw 1.038505506/1.158667564).
Their 31 paired limits have no directional improvement and six worse bounds:
knp3-12, knp4-24, pointpack06, pointpack08, pointpack10 and pointpack14.
They supply no speed claim.

Summed raw uncapped wall is 66528.299373605 to 67307.416282582 seconds,
plus 779.116908977, a descriptive concurrent-instance sum, not CPU or
workflow elapsed time. Wall exceeds 60 seconds on 970/973 rows.
Finished BASE camcns 63.698510396 and squfl020-150 67.309728666, and
CAND camcns 65.714838315 remain uncapped. Unfinished charging hides
overrun cost. The watchdog target is 120 seconds; wait/kill/reap may exceed it.

All seven kill records retain return code minus nine and class limit:
BASE acopf\_caseactivsg70k\_qcqp 120.264910818,
autocorr\_bern30-30 120.028160894, watercontamination0202 126.032740978,
watercontamination0303 124.708884349; CAND
acopf\_caseactivsg70k\_qcqp 120.302233250,
parabol\_p 120.055222719 and watercontamination0202 124.499734174 seconds.
The new parabol\_p kill remains adverse despite BASE already being limit
at 116.573220821 seconds. Partial written output does not establish clean
exit; absent timing is not zero cost. Inherited warnings identify no kill
cause or path involvement. Loading/solving partial sums and residuals
remain in the original reviews; missing native traces prevent assigning
the aggregate regression to path arithmetic, LP work or host variation.
''')
write('report/provenance/discopt-quadratic-path-cuts.tex',r'''\section{Quadratic path R1: complete source and DATA provenance}
\label{sec:path-r1-provenance}
The complete primary 1609-name table is unchanged calculator output:
\input{features/generated/path-r1/analysis-full/affected}
\subsection{Supporting 45 prospective source leads}
\input{features/generated/path-r1/analysis-raw-leads/summary}
\input{features/generated/path-r1/analysis-raw-leads/affected}
\subsection{Exact original identities and publication authority}
The five canonical artifacts remain byte-identical under
\path{data/discopt-quadratic-path-cuts/41002436370/}.
The exhaustive inventory at
\path{data/path-seven-evidence/copy-omission-manifest.json} maps every
selected original to an exact copy, reversible deterministic gzip, exact
hash reference or explicit binary/runtime omission. It retains all adverse
rows, seven kill records, missing-reference lists, complete original DATA
reports/JSON/receipts, qualification sources and both whole-source reviews.
The source lists, checking programs and dependencies remain preserved;
original paths/Git/runtime identities may be required for reproduction.
No standalone relocated-runtime promise is made.

Normalized paths under \path{data/measured-topic-extension/path-r1/}
retain exact original identities and hashes. Schema ACCEPTED represents
ROOT's existing DATA/OFF judgment and exact path equivalence; it grants
no acceptance authority to this proposal's author and supplies no new DATA
vote. Actual application, checker/build/readback, two fresh actual-report
reviews and publication belong to ROOT and must be recorded in the separate
\path{data/path-seven-integration/root-integration.json} receipt issued on
application. External proposal reviews cannot satisfy actual-integration
reviews. Earlier author NOT\_STARTED/ROOT\_PENDING/no-dispatch statements
retain their dated original checkpoints. The external packet remains a
proposal until ROOT applies it. No later workflow outcome is used here.
''')
# Full unchanged proof leaves, with integration-only local layout definitions.
readiness=load(C/'expanded-theory-root-audit/readiness-matrix.json')
rows={r['topic']:r for r in readiness['topics']}
for code,name,leaf in SPECS:
 row=rows[code];title=row['title'];body='theory.tex' if code=='IM10' else leaf
 put('report/chapters/evidence/'+name+'.tex',(C/'theory'/name/body).read_bytes())
 pre=r'''This UNMEASURED chapter includes the complete sealed author exposition,
without editing its proof bytes. Its NOT\_STARTED, ROOT\_PENDING and report-gate
statements record the 2026-10-30 author checkpoint. Actual report integration
is recorded separately in ROOT's application receipt; publication alone
releases no implementation. Both solvers retain separate native source,
certification, efficacy and cost gates, with \texttt{ready\_for\_code=false}.
There is no measured implementation, recommendation or ledger event for this
family. The current gates follow in Chapter~\ref{ch:development-status}.
'''
 if code=='IM10':pre+=r'''The sealed \path{report.tex} is a standalone article wrapper; its complete
\path{theory.tex} input below owns the derivation and source evidence.
Both wrapper and input are preserved in the evidence inventory.
'''
 bibliography=''
 if code=='IM02':
  s=(C/'theory'/name/'standalone.tex').read_text();bibliography=s[s.index('\\begin{thebibliography}'):s.index('\\end{document}')]
 write('report/chapters/'+name+'.tex','\\chapter{'+code+': '+title+'}\n\\label{ch:'+name+'}\n'+pre+r'''
\begingroup
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\clip}{\operatorname{clip}}
\let\originaltexttt\texttt
\renewcommand{\texttt}[1]{\originaltexttt{\seqsplit{#1}}}
\input{chapters/evidence/'''+name+'}\n'+bibliography+r'''
\endgroup
\section{Evidence, improvements and next gate}
The full source captures/maps, checker code/dependencies, exact results,
improvement dispositions, original failed reviews/corrections and both
final whole-packet review chains are preserved through the exhaustive
\path{data/path-seven-evidence/copy-omission-manifest.json} inventory.
The authentic author seal remains unchanged. ROOT's separate seven-topic
readiness audit authenticates 1009 payload files and 1409 bound paths;
that audit is an antecedent, not a new whole-mathematics vote.
'''+ '\n'+row['recommended_next_action'].replace('&',r'\&').replace('_',r'\_')+'\n')
# Dated status/provenance owns later source facts, leaving all book R1 bytes intact.
write('report/chapters/development-status.tex',r'''\chapter{Development status and later-source qualifications}
\label{ch:development-status}
This status records the supplied evidence through ROOT's 2026-10-30
06:02:43 UTC path judgment. Later workflow outcomes were neither polled
nor ingested. Measured counts are distinct from chapter count: the main
registry has 22 topics and 42 implementations, 13 ON/29 OFF; the master
registry has 26 topics, 46 features, 63 performance records and 74 ledger
rows. Seven additional theory chapters below add pending entries only.
The original 20/40/13/27 campaign and book R1 checkpoint remain history.

\begin{longtable}{@{}p{.10\textwidth}p{.39\textwidth}p{.43\textwidth}@{}}
\toprule Family & Current evidence & Next gate in each solver\\\midrule\endhead
IM02 & Full crossdock original source mapped in both readers; integer floor
13092, fractional transport LP floor 12992. & Cheap integer-floor pilot;
validate native objective ownership/readback and total work before any
transport rewrite.\\
OT02 & 18 Discopt reader certificates; seven stronger OSiL-decimal burn
certificates are a different authority. nuclear104 observation incomplete;
no exact SCIP map. & Indexed row-sum/automatic peaking root cap and cost
pilot; independently obtain SCIP's exact map and outward publication.\\
JC04 & Actual original cubic equality carriers survive; builder/source
observations lack a genuine post-default-LP gap. & Capture ordinary LP
point after default scalar/minor/RLT processing in each solver; test two
rational cubic localizers and retain nonviolated cases.\\
BT05 & Two exact Discopt captured 175-row/53-column P passes; reconstructed
point/floor gap below $1.8\cdot10^{-15}$; Q remains nonphysical. & Automatic
point/floor acquisition; selected-q/y-only persistence, future row
containment/revalidation and whole cost. No W/complement skip.\\
IM10 & Exact st\_miqp4 attainer; ordinary Discopt completes in three nodes,
SCIP at root. & Price full recognition/replay/publication against already
cheap completion; seek harder authentic source only if warranted.\\
IM04 & 22 actual sqrt-bearing reader cases; no useful fixed-total,
common-box/common-power objective bridge admitted. & Obtain one exact
useful source or lower-only bridge, then native gap/cost. Parsing sqrt
alone is insufficient.\\
DC08 & 47 metadata candidates; five fully decoded, 42 semantically
unexamined. & Bounded semantic extension, then actual width/chi/tolerance,
menu/table/certificate reservation and full residual-objective authority.\\
\bottomrule\end{longtable}
None is report-gated alone. No scan proves global absence; diagnostic
bounds, source reach and finite checker results prove no completed-solve
speed. Literal declarations, derived graph ranges, loaded binary64
coefficients and decimal-source proofs retain their distinct authority.
The earlier JC05 free-carrier/root graph-range correction stays intact.
The root actual-integration receipt issued on application separately
records report approval; unchanged author readiness flags are historical
and do not confer native release.

\section{Later Discopt book repair: qualification without R2 admission}
Book R1's accepted OFF source, maps, decision, ledger event, acceptance,
six layers and evidence remain unchanged. Its helper-reach uncertainty
accurately describes its earlier checkpoint. Subsequent source-bound
assessment proves actual producer-approved native callback overflow at
\texttt{float(rhs)}: internal equality fixing leaves finite square bounds
while restoring wider original bounds used for the graph-error reserve.
The original helper fixture alone did not prove native reach. The later
five-original model fixed at three with upper box $2^{550}$ reaches that
boundary through the real producer/native callback, without a fabricated
query. This does not establish ordinary default \texttt{Model.solve}
reach of that extreme model, MINLPLib prevalence, a wrong returned row,
a server failure or a cause of R1's losses.

Necessary repair \path{c16c3f4377dcb0c88a1e0a2d314ade7066c65437},
\href{https://github.com/sergey-gusev94/discopt-dev/pull/25}{PR 25},
turns only that conversion's OverflowError into the existing refusal path.
Fifty-six focused tests, the failing old-exporter negative control,
actual default-route activation, repeated deterministic OFF observations,
two whole-source reviews and ROOT's independent preflight qualify this
source. No timing benefit follows. Path needs no repair: its selected
source bounds and arithmetic refusal already cover this boundary.
ROOT dispatched the book source-revision full60 workflow
\texttt{41010901828} at 2026-10-30 05:53:13 UTC with exact option
\texttt{DISCOPT\_BOOK\_CUTS=1}, against frozen \texttt{8740242d}.
No result or DATA decision is ingested here. This is a dated later-source
qualification only, with book R1 still OFF; it adds no book measurement,
advice, acceptance or ledger event. A separate source-history migration
proposal owns future R2 admission. The existing one-current-decision
runtime gate is unchanged, with no fake ID or count increase.

The complete later-source disposition, seal, both whole reviews,
publication readiness, independent ROOT preflight and pre-dispatch receipts,
and SCIP path's corresponding packet, remain original bytes in the exact
copy/reference inventory. Their earlier no-dispatch labels date their
own author checkpoints; ROOT's later dispatch records supply the later
facts. These antecedents cannot replace actual report integration reviews.
''')
# Main membership: path moves from pending wrapper to owned measured topic, once.
s=(R/'report/main.tex').read_text().replace('\\include{topics/book-star-cuts}','\\include{topics/book-star-cuts}\n\\include{topics/quadratic-path-cuts}').replace('\\include{chapters/quadratic-path-qualified}\n','')
s=s.replace('\\include{chapters/bt03-objective-stopping}','\\include{chapters/bt03-objective-stopping}\n\\include{chapters/development-status}\n'+'\n'.join('\\include{chapters/'+x[1]+'}' for x in SPECS))
write('report/main.tex',s)
write('report/chapters/measurement-provenance.tex',(R/'report/chapters/measurement-provenance.tex').read_text()+'\n\\input{provenance/discopt-quadratic-path-cuts}\n')
# Current overviews: preserve original campaign descriptions and book chapter bytes.
old_status=r'''The original campaign remains a completed 20-topic/40-implementation
history, with 13 ON and 27 OFF. The sole new measured admission is'''
for n in ['introduction','features','final']:
 s=(R/f'report/chapters/{n}.tex').read_text()
 s=s.replace('21 measured topic','22 measured topic').replace('21 mathematical topics','22 mathematical topics').replace('across 21 mathematical','across 22 mathematical').replace('41 measured','42 measured').replace('41 solver','42 solver').replace('All 41','All 42').replace('13 ON and 28 OFF','13 ON and 29 OFF').replace('seven ON and fourteen','seven ON and fifteen')
 s=s.replace('path cuts; JC02 remains unmeasured.','path cuts; Discopt R1 is accepted OFF and SCIP is qualified-unmeasured.')
 s=s.replace('Book/star cuts adds one measured Discopt implementation; its\nSCIP variant is deferred and unmeasured.','Book/star and quadratic path cuts each add one measured Discopt implementation;\ntheir SCIP variants remain unmeasured.')
 if old_status in s:
  start=s.index(old_status);s=s[:start]+r'''The original campaign remains completed 20-topic/40-implementation history,
with 13 ON and 27 OFF. Book R1 was the 21/41/13/28 checkpoint and remains
unchanged. Path R1 adds one Discopt OFF admission, giving 22/42/13/29.
SCIP path is qualified-unmeasured; the subsequent book repair is also
qualified without a new admitted result. The seven new theory chapters,
JC05 and BT03 remain UNMEASURED with separate per-solver source/cost gates.
Chapter~\ref{ch:development-status} dates these distinctions and the exact
later-source qualifications. No isolated gains are combined.
'''
 if n=='features':s=s.replace('\\end{longtable}',r'\hyperref[ch:topic-quadratic-path-cuts]{Quadratic path cuts} & Off & Qualified, unmeasured \\'+'\n\\end{longtable}',1)
 write(f'report/chapters/{n}.tex',s)
# README keeps historical guide below clearly checkpoint-dated, supplies live scope early.
s=(R/'report/README.md').read_text();s=s.replace('# Report\n','# Report\n\nCurrent publication scope: **22 measured topics, 42 implementations, 13 ON and\n29 OFF** (Discopt seven ON/fifteen OFF; SCIP six ON/fourteen OFF). The original\n20/40/13/27 campaign and book R1 21/41/13/28 checkpoint remain history.\nPath R1 is accepted OFF; SCIP path is qualified-unmeasured. Seven full reviewed\ntheory chapters add pending entries only and retain source/cost gates in both\nsolvers. Later book repair qualification supplies no R2 decision. See the\n[dated development status](chapters/development-status.tex). Actual application\nand publication are recorded separately by ROOT, with actual integration reviews.\n\nThe guide below preserves the original 20/40 campaign checkpoint. Its counts,\ncompleted-work boundary and pre-implementation theory statements describe that\nhistorical campaign, not the later tranche above.\n',1);write('report/README.md',s)
# Append exact one feature/source/record/event via existing reviewed v1 contract.
mapping=load(R/ext.REGISTRIES[0]);sources=load(R/ext.REGISTRIES[1]);matrix=load(R/ext.REGISTRIES[2])
f={'id':'discopt-quadratic-path-cuts','solver':'discopt','feature':'quadratic-path-cuts','implementation':'report/features/discopt-quadratic-path-cuts.tex','implementation_labels':['ch:discopt-quadratic-path-cuts'],'results':'report/results/discopt-quadratic-path-cuts.tex','provenance':'report/provenance/discopt-quadratic-path-cuts.tex'}
topic={'id':'jc02-path-cuts','order':26,'title':'Quadratic path cuts','chapter':'report/topics/quadratic-path-cuts.tex','chapter_label':'ch:theory-quadratic-path','theory':'report/topics/theory/quadratic-path-cuts.tex','discussion':'report/topics/discussion/quadratic-path-cuts.tex','features':[f],'document':'main'}
mapping['topics'].append(topic);mapping['topic_count']=26;mapping['solver_feature_count']=46;mapping['document_counts']=ext.counts(mapping['topics'])
src={**{k:topic[k] for k in ['chapter','theory','discussion']},**{k:f[k] for k in ['implementation','results','provenance']},'solver':'discopt','feature':'quadratic-path-cuts','topic':topic['id'],'document':'main','topic_label':topic['chapter_label'],'implementation_labels':f['implementation_labels'],'candidate':'194824b56f31a1a73c34911c09d44d0a73b7a6cd','pr':'https://github.com/sergey-gusev94/discopt-dev/pull/26'}
for layer in ext.LAYERS:src[layer+'_sha256']=sha(P/src[layer])
sources['features'].append(src);sources['topic_count']=26;sources['document_counts']=mapping['document_counts']
analysis=load(B/'analysis-full/analysis.json');judgment=load(B/'root-r1-data-judgment.json')
record={'feature':f['id'],'solver':'discopt','accepted_recommendation':'off','numerical_default':'off','judgment_override':False,'judgment_reason':judgment['reason'],'merged':False,'branch_switch_default':'off','baseline':judgment['baseline'],'candidate':judgment['candidate'],'run':judgment['run'],'runs':[judgment['run']],'candidate_options':judgment['candidate_options'],'full':analysis['full'],'affected':analysis['affected'],'chapter':topic['chapter'],'chapter_label':topic['chapter_label'],'artifacts':'report/data/discopt-quadratic-path-cuts/41002436370','title':'Quadratic path cuts','display_name':'Quadratic path cuts'}
fields,ledger=ext.ledger_bytes((R/'report/decisions.csv').read_bytes());event=dict.fromkeys(fields,'');event.update(date='2026-10-30',solver='discopt',kind='feature',name='quadratic-path-cuts',pr=src['pr'],commit=src['candidate'],baseline=record['baseline'],runs=record['run'],outcome='off',chapter='topics/quadratic-path-cuts.tex',note='ROOT accepted R1 DATA/OFF without override; no gains, four unexplained losses including clear tspn08; full CSV SGM1.038338319. Unmerged/default OFF.')
buf=io.StringIO(newline='');csv.DictWriter(buf,fieldnames=fields,lineterminator='\n').writerow(event);put('report/decisions.csv',(R/'report/decisions.csv').read_bytes()+buf.getvalue().encode())
N='report/data/measured-topic-extension/path-r1'
def original(p):return by_source[str(p)]
qualification={'original_ready':original(Q/'ready.json'),'original_qualification':original(Q/'qualification.json'),'status':'QUALIFIED','solver':'discopt','feature':f['id'],'candidate':record['candidate'],'baseline':record['baseline'],'pr':src['pr'],'candidate_options':record['candidate_options'],'default_enabled':False,'branch':'feat/quadratic-path-cuts','base_ref':'main','normalization_status':'EXACT_PATH_EQUIVALENCE_FROM_ROOT_ACCEPTED_DATA','authority_scope':'Existing exact source qualification and ROOT DATA judgment; no author acceptance or new source/review vote. Actual report integration approval is separate.'};dump(P/N/'qualification.json',qualification)
evidence={n:ref(record['artifacts']+'/'+n) for n in ['run.json','summary.json','instances.csv','report.md','results.jsonl']};evidence['analysis.json']=ref('report/features/generated/path-r1/analysis-full/analysis.json')
identity={k:record[k] for k in ['solver','candidate','baseline','run','candidate_options']};identity.update(feature=f['id'],pr=src['pr'])
review_ids=[]
for letter,jr in zip(['a','b'],judgment['original_reviews']):
 p=B/f'data-review-{letter}/review.json';j=load(p);assert sha(p)==jr['sha256'];assert j['verdict']=='PASS';review_ids.append(jr['identity'])
 normalized={'reviewer_id':jr['identity'],'model':'gpt-6.1-sol','verdict':'PASS','identity':identity,'evidence':evidence,'original_review':original(p),'original_report':original(p.with_suffix('.md')),'original_receipt':original(Path(jr['receipt'])),'normalization_status':'EXACT_PUBLICATION_PATH_EQUIVALENCE','scope':'Existing distinct independent DATA review only. No new vote, author acceptance or actual-report integration review.'};dump(P/N/f'data-review-{letter}.json',normalized)
graph=ck.include_graph(P/'report','main.tex');deps=ext.source_dependencies(P,topic,f,graph)
acceptance={'schema':1,'status':'ACCEPTED',**identity,'merged':False,'default_enabled':False,'correctness_passed':True,'losses_explained':False,'qualification':ref(N+'/qualification.json'),'evidence':evidence,'data_reviews':[ref(N+f'/data-review-{a}.json') for a in ['a','b']],'source_dependencies':{p.relative_to(P).as_posix():sha(p) for p in sorted(deps)},'topic_sha256':ext.object_hash({k:v for k,v in topic.items() if k!='features'}),'feature_map_sha256':ext.object_hash(f),'source_sha256':ext.object_hash(src),'record_sha256':ext.object_hash(record),'ledger_sha256':ext.object_hash(event),'authority_basis':'Exact existing external ROOT DATA/OFF judgment and verified publication path equivalence. Schema status does not imply author acceptance authority. Actual report integration approval is separately recorded by ROOT.','original_root_judgment':original(B/'root-r1-data-judgment.json'),'correctness_scope':judgment['DATA_acceptance'],'root_report_integration_receipt':'report/data/path-seven-integration/root-integration.json'}
dump(P/N/'acceptance.json',acceptance);record.update(root_receipt=N+'/acceptance.json',root_receipt_sha256=ref(N+'/acceptance.json')['sha256']);matrix.append(record)
for n,j in zip(ext.REGISTRIES[:3],[mapping,sources,matrix]):dump(P/n,j)
tranche=load(R/ext.DESCRIPTOR);tranche['admissions'].append({'feature':f['id'],'acceptance':ref(N+'/acceptance.json')})
pending=next(r for r in tranche['pending'] if r['topic_id']==topic['id']);pending['solvers']={'scip':'qualified-unmeasured'}
for code,name,leaf in SPECS:tranche['pending'].append({'topic_id':code.lower()+'-'+name,'solvers':{'discopt':'deferred','scip':'deferred'}})
dump(P/ext.DESCRIPTOR,tranche);put(N+'/previous-tranche.json',(R/ext.DESCRIPTOR).read_bytes())
write('report/tools/measured_extension.py',re.sub(r"TRANCHE_SHA256 = '[0-9a-f]{64}'","TRANCHE_SHA256 = '"+sha(P/ext.DESCRIPTOR)+"'",(R/'report/tools/measured_extension.py').read_text()))
dump(P/N/'normalization.json',{'authority':'ROOT external DATA judgment; proposed exact report-side path normalization','actual_report_integration_reviewed':False,'original_root_judgment':original(B/'root-r1-data-judgment.json'),'review_identities':review_ids,'qualification':qualification,'canonical_evidence':evidence,'copy_manifest':ref(E+'/copy-omission-manifest.json'),'previous_descriptor':ref(N+'/previous-tranche.json'),'scope':'All original identities/hashes retained. No new DATA vote; external packet remains proposal until ROOT applies and independently reviews actual integration.'})
s=(R/'report/tools/README.md').read_text();s+='\nCurrent a0234554 extension proposal: main22 topics/42 implementations/13 ON/29 OFF;\nmaster26 topics/46 features/63 performance records/74 ledger rows. Book R1\nremains byte-identical. Path R1 adds exactly one measured OFF admission; SCIP\npath is qualified-unmeasured. Seven full theory packets add pending entries\nonly, with independent native source/cost gates. The only runtime code change\nis the exact descriptor hash pin; v1 admission semantics are unchanged. Later\nbook c16 repair qualification has no R2 admission here. The original20/40 and\nbook21/41 checkpoints above remain history; see development-status.tex.\n';write('report/tools/README.md',s)
print('Assembled path admission and seven full leaves;',len(deps),'transitive path inputs')
