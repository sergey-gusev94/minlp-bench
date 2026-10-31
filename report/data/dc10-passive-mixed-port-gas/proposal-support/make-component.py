"""Fresh exact-byte extraction and local report wrapper; no scientific execution."""
from pathlib import Path
import json,hashlib,re,shutil
O=Path(__file__).parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C=O/'candidate/report';D=C/'data/dc10-passive-mixed-port-gas'
def sha(b):return hashlib.sha256(b).hexdigest()
def save(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
a=(D/'packet/report-ready.tex').read_bytes();s=a.index(b'\\maketitle')+len(b'\\maketitle');e=a.rindex(b'\\end{document}');body=a[s:e]
assert len(body)==36549 and sha(body)=='a91d6567148457f97b9c2d2a96e33fba011b07d5244caf82b15e19ec8f9a5f6b'
assert body==(D/'intake/independent/exact-article-body.tex').read_bytes()
N=O/'normalization';N.mkdir();(N/'prefix.tex').write_bytes(a[:s]);(N/'suffix.tex').write_bytes(a[e:])
E=C/'chapters/evidence';E.mkdir(parents=True);(E/'dc10-passive-mixed-port-gas-body.tex').write_bytes(body)
assert (N/'prefix.tex').read_bytes()+body+(N/'suffix.tex').read_bytes()==a
labels=re.findall(rb'\\label\{([^}]+)\}',body);targets=re.findall(rb'\\hypertarget\{([^}]+)\}',body)
assert len(labels)==len(targets)==16 and labels==targets
assert not re.search(rb'\\(?:ref|eqref|hyperref|hyperlink)\b',body)
save(O/'BODY-NORMALIZATION.json',{'source':'candidate/report/data/dc10-passive-mixed-port-gas/packet/report-ready.tex','source_sha256':sha(a),'start_byte':s,'end_byte_exclusive':e,'body_bytes':len(body),'body_sha256':sha(body),'prefix':'normalization/prefix.tex','prefix_sha256':sha(a[:s]),'suffix':'normalization/suffix.tex','suffix_sha256':sha(a[e:]),'inverse':'prefix bytes + exact body bytes + suffix bytes = complete original article bytes','scientific_token_rewrites':0,'labels': [x.decode() for x in labels],'hypertargets':[x.decode() for x in targets],'references_in_body':0,'runtime_namespace':'dc10:','section_mapping':'article section/subsection rendered as report section/subsection below the new report chapter; native report numbering retained','local_layout':'small font, raggedright, emergency stretch, breakable unspaced texttt identifiers; all scoped to body'})
wrapper=r'''\chapter{DC10: Certified pruning for passive mixed-port gas components}
\label{ch:dc10-passive-mixed-port-gas}
This chapter preserves the complete DC10 theory, source maps, improvement
dispositions and separate solver assessments. Both independent complete scoped
reviews accept the same final scientific target. ROOT's sealed bounded intake
passes for private report preparation. This private proposal remains unapplied;
ROOT retains adoption, actual application, affected integration review and
publication. The wrapper supplies current capture context without changing the
scientific body.

The result is conditional global residual pruning and, separately,
unconditional comparison-envelope certification for fixed-resistance passive
mixed-port graphs. Surviving conditional intervals never establish existence.
A comparison enclosure represents an exact real passive subsystem state; it
supplies neither a rational incumbent nor whole-model completion. Every original
box and external output use remains explicit. Existing propagation, signed-power
reverse propagation, applicable quadratic/SOC methods, single-root tree
completion and special reductions may dominate.

The unchanged body's pending-integration status and report revision
\texttt{f3be1492} are capture-time claims. The preparation context is published
report \texttt{31ac5a4d}, with actual report integration still pending. Original
relative paths below resolve under
\path{data/dc10-passive-mixed-port-gas/packet/}.
The full 195-file packet, including its 193 manifest members, manifest, seal,
canonical-ID rejection, reproducer and prior candidate, is retained with the
complete ROOT intake and task. The custody inventory and indexed archive retain
directories, portable metadata and known hardlink aliases.

The 21 fixtures and 90 constructed-state checks are finite saved exact reference
evidence, not solver measurements. This component build and readback validate
packaging only. Both ports remain independently \textbf{DEFERRED}, with
\texttt{ready\_for\_code=false}. No native execution, speed result, global
absence claim, SOURCE/DATA vote or implementation release follows.

\begingroup
\small\raggedright
\setlength{\emergencystretch}{5em}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
% Local anchor namespace; the sealed body tokens remain byte-exact.
\let\dcTenOriginalLabel\label
\renewcommand{\label}[1]{\dcTenOriginalLabel{dc10:#1}}
\let\dcTenOriginalHypertarget\hypertarget
\renewcommand{\hypertarget}[2]{\dcTenOriginalHypertarget{dc10:#1}{#2}}
% Use the report's section/subsection hierarchy under this chapter.
% Break only unspaced code identifiers, following the existing BT06 convention.
\let\dcTenOriginalTexttt\texttt
\ExplSyntaxOn
\cs_set_protected:Npn \dcTenSplitCode #1
  {\tl_if_in:nnTF {#1} {~} {#1} {\seqsplit{#1}}}
\ExplSyntaxOff
\renewcommand{\texttt}[1]{\dcTenOriginalTexttt{\dcTenSplitCode{#1}}}
\input{chapters/evidence/dc10-passive-mixed-port-gas-body}
\par\endgroup

\section{Joined decision and missing next evidence}
Discopt and SCIP independently remain \textbf{DEFERRED}. Captured selected-file
source authenticity passes; a real original component, a current safe receiving
consumer with outward export, and total payoff remain unproved for each solver.
Before any code release, identify a complete actual component with every physical
row, bound, transformation and outside output use; prove that the chosen native
consumer preserves represented coefficients, local assumptions, tolerances and
any required explanations; then show useful exclusion beyond the existing
budgeted baseline and charge capture, candidate production, replay, export and
invalidation. Neither finite fixtures nor graph-linear verification establishes
that payoff. ROOT retains every later native gate.

Both prospective feature-comparison holds remain. At the task's frozen context,
SCIP correction PR 34 has independently qualified scoped source and correction-only
run 41167673425 was submitted/running; its baseline transition and future feature
releases remain separate. Discopt's first correction attempt remains unqualified,
with a continuation in progress. These are frozen contextual facts, not refreshed
run statuses. This preparation queried no experiment or mutable solver checkout.
Other active theory work, including IM09, OT03, BT11 and DC02, is not counted as
integrated here.

Planning guidance is separate and unapplied. If ROOT later adopts DC10 alone,
completed theory families would be 30 of 45, with 15 remaining; first-port slots
would be 90: 7 accepted OFF, 0 qualified, 53 other reviewed, 30 unreviewed.
Discopt would be 4/0/26/15 and SCIP 3/0/27/15 in those categories.
Current main totals remain 26 topics, 47 assessments, 13 ON and 34 OFF; master
30 topics and 51 features, matrix 69 and ledger 80 remain unchanged. The seven
first-port measurements and one book successor remain unchanged. DC10 creates
no performance event, source clearance, default change, baseline transition,
dispatch or merge authorization.
'''
(C/'chapters/dc10-passive-mixed-port-gas.tex').write_text(wrapper)
main=(R/'report/main.tex').read_bytes();needle=b'\\include{chapters/bt09-series-parallel-flow-endpoints}\n';assert main.count(needle)==1
post=main.replace(needle,needle+b'\\include{chapters/dc10-passive-mixed-port-gas}\n');(C/'main.tex').write_bytes(post)
pre=O/'preimages/report';pre.mkdir(parents=True);(pre/'main.tex').write_bytes(main)
for name in ['chapters/theory-roadmap.tex','chapters/bt06-affine-forest-backend.tex','chapters/bt09-series-parallel-flow-endpoints.tex','preamble/ot05-calibration.tex']:
 p=pre/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes((R/'report'/name).read_bytes())
(O/'preimages/PROTOCOL.md').write_bytes((R/'PROTOCOL.md').read_bytes())
W=O/'component/work';W.mkdir(parents=True)
(W/'chapters/evidence').mkdir(parents=True);(W/'preamble').mkdir()
for name in ['chapters/dc10-passive-mixed-port-gas.tex','chapters/evidence/dc10-passive-mixed-port-gas-body.tex']:
 shutil.copyfile(C/name,W/name)
shutil.copyfile(R/'report/preamble/ot05-calibration.tex',W/'preamble/ot05-calibration.tex')
preamble=main[:main.index(b'\\begin{document}')]
(W/'dc10-component.tex').write_bytes(preamble+b'\\begin{document}\n\\input{chapters/dc10-passive-mixed-port-gas}\n\\end{document}\n')
save(O/'component/source-binding.json',{'actual_preamble_exact':True,'source_main_preimage_sha256':sha(main),'preamble_bytes':len(preamble),'preamble_sha256':sha(preamble),'component_uses_same_wrapper_and_body':True,'actual_report_integration_reviewed':False})
print('Exact body, local wrapper, one-include main postimage and actual-preamble component prepared.')
