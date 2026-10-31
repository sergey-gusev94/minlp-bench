from pathlib import Path
import json,hashlib,shutil,re,subprocess,copy
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'report-bt11-dc02-proposal-20261031'; O=D/'postimages'; A=O/'report'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def put(p,b):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b if isinstance(b,bytes) else b.encode())
def dump(p,j):put(p,json.dumps(j,indent=2)+'\n')
normal=[]
for fam,name,title in [('BT11','laminar-derivative-screening','Bounded laminar derivative interval screening'),('DC02','ordered-scalar-guard-network','Ordered scalar guards and network implications')]:
 slug=fam.lower()+'-'+name; root=B/'theory'/name; data=A/'data'/slug; body=A/'chapters/evidence'/('bt11-dc02-'+fam.lower()+'-body.tex')
 shutil.copytree(root,data/'packet',copy_function=shutil.copy2)
 raw=(root/'report-ready.tex').read_bytes()
 if fam=='BT11':
  marker=b'\\begin{document}\n\\maketitle\n';start=raw.index(marker)+len(marker);end=raw.rindex(b'\\end{document}')
  prefix=raw[:start];suffix=raw[end:];fragment=raw[start:end]
  put(D/'normalization/bt11-prefix.bin',prefix);put(D/'normalization/bt11-suffix.bin',suffix)
  assert prefix+fragment+suffix==raw
 else: fragment=raw
 put(body,fragment);normal.append({'family':fam,'original_sha256':h(root/'report-ready.tex'),'body_sha256':h(body),'body':str(body.relative_to(O)),'exact_identity' if fam=='DC02' else 'invertible_prefix_body_suffix':True,'source_costs_in_body':True,'supplement':'model-map.md full exact VerbatimInput' if fam=='DC02' else None})
 p='btEleven' if fam=='BT11' else 'dcTwo'
 wrapper=r'''\chapter{FAMILY: TITLE}
\label{ch:bt11-dc02-FAMILY}
\begingroup
\csname c@secnumdepth\endcsname=0\relax
This private integration proposal preserves the complete final scientific
packet, its two final nonauthor reviews, earlier rejected candidates, failures,
source maps and preparation. Bounded metadata and affected-contract intake
passes. Actual report integration and its changed/affected review remain pending.
Both Discopt and SCIP ports remain independently \textbf{DEFERRED};
\texttt{ready\_for\_code=false}, and native speed is unknown.

The outside context is published unmerged report
\path{2f11576658e1530b344c488e4b1d0f5e78abfb66}, after DC10,
with 30 completed families and 15 remaining. Report revisions, old author-review
headers, correction-run descriptions and integration-pending flags in the
unchanged body are capture-time evidence. They create no current SOURCE/DATA
clearance or native release. Original packet-relative paths resolve under
\path{data/SLUG/packet/}; its complete originals and both final reviews are
included there. No new scientific checks were run during this intake.

\begingroup
\small\raggedright
\setlength{\emergencystretch}{5em}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}

\expandafter\def\csname u8:−\endcsname{\ensuremath{-}}
\let\PREFIXLabel\label
\renewcommand{\label}[1]{\PREFIXLabel{FAMILY:#1}}
\let\PREFIXRef\ref
\renewcommand{\ref}[1]{\PREFIXRef{FAMILY:#1}}
\let\PREFIXPageref\pageref
\renewcommand{\pageref}[1]{\PREFIXPageref{FAMILY:#1}}
\let\PREFIXTarget\hypertarget
\renewcommand{\hypertarget}[2]{\PREFIXTarget{FAMILY:#1}{#2}}
\let\PREFIXLink\hyperlink
\renewcommand{\hyperlink}[2]{\PREFIXLink{FAMILY:#1}{#2}}
\let\PREFIXTexttt\texttt
\ExplSyntaxOn
\cs_set_protected:Npn \PREFIXSplit #1
 {\tl_if_in:nnTF {#1} {~} {#1} {\seqsplit{#1}}}
\ExplSyntaxOff
\renewcommand{\texttt}[1]{\PREFIXTexttt{\PREFIXSplit{#1}}}
\RecustomVerbatimEnvironment{verbatim}{Verbatim}{breaklines=true,breakanywhere=true,fontsize=\small}
\input{chapters/evidence/bt11-dc02-LOWER-body}
SUPPLEMENT
\par\endgroup

\section{Joined recommendation and remaining gates}
JOINED

A later implementation needs a useful complete real model, an active current
consumer with accepted numeric/export/ownership authority, and total payoff
beyond simpler native baselines. Pay recognition (including refusals), exact
acquisition, all query/oracle and bit costs, maps, completion, export,
invalidation and lost existing solver work. No code recommendation follows
from authentic selected source files or finite synthetic diagnostics.
Both feature-comparison holds and prior measured advice remain unchanged.
These two topics create conditional opportunities; they promise neither PRs
nor additive speed gains. ROOT owns actual application, its affected review,
and publication. This component supplies no integration approval.
\endgroup
'''
 joined=(r'''BT11 supplies finite conditional-value intervals and scalar cutoff predicates on
one complete bounded continuous unit-additive row-tree LP. The uniform width is
$1/K$; adaptive refinement nests intervals and may stop early, while equality can
remain unresolved. It supplies no exact value-plus-policy extension. The saved
1,856 queries and 80 derivative comparisons are finite reference evidence;
8 versus 800 scans is an operation illustration. The final anchor charge is
$O((M+1)(H+n^3))$ for work and TOTAL; both reviewers rejected the earlier
quadratic TOTAL omission. Compare linear uncut projections, constant pushed
prices, known witnesses, paid price/dual tests, exact forest optimization and
policy-bearing responses before considering a port. Discopt's warm sweep and
SCIP's activation/dual requirements leave different unfilled consumer gates.'''
 if fam=='BT11' else r'''DC02 retains the complete closed scalar-menu, coordinate-ownership, difference
network, PSD/nonpositive-cross, point-face and independently composable
completion assumptions. Dominated earlier-label deletion and connected
identical-label coalescing are the two smaller reductions. Every exact rational
QP, strong oracle-LP/submodular call, compression, flow, original verification
and private completion remains charged. No generic recourse infrastructure or
original private application is qualified. Try propagation, indicator/clique
logic, appropriate LP/QP cases and small original-label enumeration first.
A single QP needs one relevant tuple or a globally cheapest affine selection on
single-interval support; $H=0$ alone only gives an LP per fixed tuple.
The saved six-fixture evidence is bounded. The malformed KKT dimension failure
and its corrected final-byte reviews are retained. Discopt and SCIP independently
lack a complete accepted current consumer and measured total payoff.''')
 supplement='' if fam=='BT11' else r'''\section*{Complete original-model map (exact separate leaf)}
\VerbatimInput[breaklines=true,breakanywhere=true,fontsize=\small]{data/SLUG/packet/model-map.md}'''.replace('SLUG',slug)
 for k,v in [('FAMILY',fam),('TITLE',title),('SLUG',slug),('PREFIX',p),('LOWER',fam.lower()),('SUPPLEMENT',supplement),('JOINED',joined)]:wrapper=wrapper.replace(k,v)
 if fam=='DC02':
  # Lift section levels only at the call boundary; the fragment is unchanged.
  wrapper=wrapper.replace('\\input{chapters/evidence/bt11-dc02-dc02-body}',r'''\let\dcTwoSection\section
\let\dcTwoSubsection\subsection
\renewcommand{\subsection}{\dcTwoSection}
\input{chapters/evidence/bt11-dc02-dc02-body}
\let\subsection\dcTwoSubsection''')
 put(A/'chapters'/('bt11-dc02-'+fam.lower()+'.tex'),wrapper)
 # Intake result is local evidence, not a third mathematical vote.
 put(data/'INTAKE.md',f'''# {fam} private bounded intake\n\nThe complete physical packet, final and rejected reviews, input maps, scientific code as inert bytes, failures and seal controls are retained in packet/. The proposal intake independently hashes every listed final member and origin receipt. All final review prose and complete developments/report-ready text were read. This is metadata/contract reconciliation, not a third whole mathematical or report review.\n\nBoth solver ports remain independently DEFERRED, ready_for_code=false; native speed is unknown. Original historical revisions and flags remain under the current outside wrapper. No SOURCE/DATA/native release follows.\n''')
main=(R/'report/main.tex').read_bytes();needle=b'\\include{chapters/dc10-passive-mixed-port-gas}\n';assert main.count(needle)==1
post=main.replace(needle,needle+b'\\include{chapters/bt11-dc02-bt11}\n\\include{chapters/bt11-dc02-dc02}\n');put(O/'report/main.tex',post);put(D/'preimages/report/main.tex',main)
# Actual current report preamble; no standalone preamble is imported.
preamble=main.split(b'\\begin{document}')[0];put(D/'component/preamble/ot05-calibration.tex',(R/'report/preamble/ot05-calibration.tex').read_bytes());put(D/'component/component.tex',preamble+b'\\begin{document}\n\\setcounter{chapter}{60}\n\\include{chapters/bt11-dc02-bt11}\n\\include{chapters/bt11-dc02-dc02}\n\\end{document}\n')
for n in ['chapters','data']:shutil.copytree(A/n,D/'component'/n,copy_function=shutil.copy2)
# Separate UNAPPLIED planning candidate in current families[] schema.
old=json.loads((D/'context/work-remaining.json').read_text());new=copy.deepcopy(old)
for f in new['families']:
 fam=f['family']
 if fam not in ['BT11','DC02']:continue
 name='laminar-derivative-screening' if fam=='BT11' else 'ordered-scalar-guard-network';slug=fam.lower()+'-'+name
 f.update(full_report_theory_packet=True,ports={s:'reviewed_family_without_accepted_measurement' for s in ['discopt','scip']},report_leaf={'path':'report/chapters/evidence/bt11-dc02-'+fam.lower()+'-body.tex','sha256':h(A/'chapters/evidence'/('bt11-dc02-'+fam.lower()+'-body.tex'))},chapter='report/chapters/bt11-dc02-'+fam.lower()+'.tex',evidence='report/data/'+slug+'/',ready_for_code=False,native_speed_established=False,source_cost_dispositions={'discopt':'DEFERRED','scip':'DEFERRED'})
c=new['counts'];c.update(completed_report_theory_packets=32,remaining_family_theory_source_packets=13,other_unmeasured_ports_in_reviewed_families=57,port_slots_in_remaining_families=26)
for s,v in [('discopt',28),('scip',29)]:c['per_solver'][s].update(reviewed_family_without_accepted_measurement=v,family_theory_source_packet_not_completed_here=13)
new['scope']='UNAPPLIED conditional guidance ONLY if ROOT adopts both BT11 and DC02; all other 43 family records and seven accepted admissions unchanged.'
assert [f['family'] for f in old['families']]==[f['family'] for f in new['families']]
assert all(a==b for a,b in zip(old['families'],new['families']) if a['family'] not in ['BT11','DC02'])
assert old['accepted_first_admissions']==new['accepted_first_admissions']
dump(D/'planning/UNAPPLIED-work-remaining.json',new);dump(D/'planning/two-family-replacements.json',{'source':str(R/'report/data/correction-dc10-actual-integration-20261031/work-remaining.json'),'source_sha256':h(D/'context/work-remaining.json'),'schema':'families[]; historical candidates[] untouched','replacements':[f for f in new['families'] if f['family'] in ['BT11','DC02']],'other43_exact':True,'same45_order':True,'seven_accepted_exact':True,'applied':False})
dump(D/'normalization/result.json',normal)
print('Prepared exact leaves, local wrappers, main postimage, separate planning; no application')
