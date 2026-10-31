from pathlib import Path
import csv,gzip,hashlib,io,json,re,subprocess,shutil
P=Path(__file__).resolve().parent
B=P.parent
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
C='3dbdf186668e3c7b9817c269116f9a3c5b1e0b79'
I=P/'immutable'; O=P/'proposed'
E='report/data/im02-first-admission-evidence'
N='report/data/measured-topic-extension/im02-r1'
D='report/data/discopt-onehot-transport-floor/41036228871'
H=lambda b:hashlib.sha256(b).hexdigest()
def write(n,b,base=O):
 p=base/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b.encode() if isinstance(b,str) else b);return p

def js(n,v,base=O):return write(n,json.dumps(v,indent=2,allow_nan=False)+'\n',base)
def git(n):
 p=I/n
 if not p.exists():write(n,subprocess.check_output(['git','-C',str(R),'show',C+':'+n]),I)
 return p.read_bytes()
def ref(n):
 p=O/n;b=p.read_bytes() if p.exists() else git(n)
 return {'path':n,'sha256':H(b)}
def obj(v):return H(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False).encode())
judgment=(B/'official-data-reviews/root-im02-intake-3db/ROOT-judgment.json').read_bytes()
assert H(judgment)=='0548557f76381ba8f6878f91f6992398135f810d425958f90fbc7c966cb95bc4'
J=json.loads(judgment)
write(E+'/ROOT-judgment.json',judgment)
copy_entries=[]
for role in ['a','b']:
 root=B/f'official-data-reviews/discopt-im02-41036228871-{role}'
 manifest=json.loads((root/'output-manifest.json').read_bytes())
 entries=manifest['files']
 entries=entries if isinstance(entries,list) else [dict(v,relative_path=k) for k,v in entries.items()]
 expected={}
 for entry in entries:
  n=entry.get('relative_path') or entry['path'];n=Path(n).relative_to(root).as_posix() if Path(n).is_absolute() else n
  data=(root/n).read_bytes();assert len(data)==entry['bytes'] and H(data)==entry['sha256'],(role,n)
  expected[n]=entry
 controls={'output-manifest.json','receipt.json'}|({'receipt.sha256'} if role=='a' else set())
 actual={p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
 assert actual==set(expected)|controls,(role,actual-set(expected)-controls)
 assert len(expected)==(67 if role=='a' else 54)
 for n in sorted(actual):
  src=root/n;data=src.read_bytes();compress=len(data)>300000 and src.suffix in ['.json','.txt','.html','.csv','.jsonl']
  dst=f'{E}/{role}/{n}'+('.gz' if compress else '')
  stored=gzip.compress(data,mtime=0) if compress else data
  write(dst,stored)
  copy_entries.append({'source':str(src),'source_relative_path':n,'role':role,'role_in_packet':'payload' if n in expected else 'manifest-control','action':'gzip' if compress else 'copy','destination':dst,'source_bytes':len(data),'source_sha256':H(data),'destination_bytes':len(stored),'destination_sha256':H(stored),'decoded_sha256':H(data),'decoded_bytes':len(data),'reconstruction':'gzip.decompress' if compress else 'identity'})
js(E+'/copy-omission-manifest.json',{'schema':1,'all_payloads_preserved':True,'payload_counts':{'a':67,'b':54},'controls':{'a':['output-manifest.json','receipt.json','receipt.sha256'],'b':['output-manifest.json','receipt.json']},'entries':copy_entries,'omissions':[],'relocation_note':'Original payload and control bytes are never rewritten. Original absolute paths retain their historical meaning. This inventory maps each original relative path to identity or lossless gzip publication bytes; no runnable relocated environment is promised.'})
bridge=[]
for vote in J['two_fresh_official_DATA_reviews']:
 role=vote['role'];bridge.append({'role':role,'unique_reviewer_id':vote['taskId'],'threadId':vote['threadId'],'reported_canonical_session_identity':vote['reported_canonical_session_identity'],'identity_note':vote['identity_note'],'model':vote['model'],'provider':vote['provider'],'options':vote['options'],'original_receipt':ref(f'{E}/{role}/receipt.json'),'original_review':ref(f'{E}/{role}/review.json'),'original_report':ref(f'{E}/{role}/review.md'),'original_output_manifest':ref(f'{E}/{role}/output-manifest.json')})
js(E+'/reviewer-identity-bridge.json',{'schema':1,'authority':ref(E+'/ROOT-judgment.json'),'reviewers':bridge,'scope':'ROOT supplied immutable delegated task/thread identities distinguish independent session-local /root labels. Original reviews remain byte-identical. No author vote or provider-signed attestation is added.'})

write('report/topics/onehot-transport-floor.tex',r'''\chapter{IM02: one-hot transport integer floor, measured Discopt OFF}
\label{ch:topic-im02-onehot-transport}

\paragraph{Current decision and dated evidence.}
On 30 October 2026, ROOT accepted both fresh official whole-DATA PASS
reviews of run \texttt{41036228871} and judged the Discopt integer-floor
pilot \textbf{OFF}, with no override. This chapter proposes its first
measured port in the existing IM02 family. Registry admission and this
actual report gate remain pending ROOT integration. The accepted DATA
decision does not authorize a merge, default change or further experiment.
SCIP remains a separate deferred port with no new implementation or result.

The complete dated exposition and local qualification remain in
Chapter~\ref{ch:onehot-transport-monge}; its later results subsection retains
the complete 79-page observation, including all adverse cases. The old
UNMEASURED, UNACCEPTED, pending-DATA and NOT STARTED wording records those
earlier checkpoints. ROOT's current DATA acceptance and OFF judgment above
supersede those status claims only. All original scientific and review bytes
remain unchanged, and the full owning chapter expands once in this report.
This measured chapter gives the scoped proof, current source contract and
decision without duplicating that evidence.

\input{topics/theory/onehot-transport-floor}
\section{Discopt implementation and qualification}
\label{ch:discopt-onehot-transport-floor}
\input{features/discopt-onehot-transport-floor}
\section{Measured outcome and accepted DATA decision}
\input{results/discopt-onehot-transport-floor}
\input{topics/discussion/onehot-transport-floor}
''')
write('report/topics/theory/onehot-transport-floor.tex',r'''\section{A complete-objective integer lower floor}
\label{sec:im02-measured-floor-proof}
Let $G$ be a finite collection of disjoint one-of groups. Every variable
$x_{ga}$ is binary and $\sum_{a=0}^{r-1}x_{ga}=1$, so group $g$ chooses
an integer label $\ell_g\in\{0,\ldots,r-1\}$. All original affine side rows
remain. Assume the \emph{complete} original minimized objective is
\[
 F(x)=\sum_{\{g,h\}\in E}\sum_{a,b=0}^{r-1}
       (m_{gh}+w_{gh}|a-b|)x_{ga}x_{hb},\qquad w_{gh}>0.
\]
Missing source terms mean zero before exact complete-table recognition.
There is no omitted constant, unary term or residual polynomial. Thus at
an integer feasible point
\[
 F(x)=L+\sum_{\{g,h\}\in E}w_{gh}|\ell_g-\ell_h|,
 \qquad L=\sum_{\{g,h\}\in E}m_{gh}.
\]
This equality depends on full objective ownership and exact stored source
coefficients; a partial block certificate cannot justify a complete floor.

Suppose a nonempty subfamily $S\subseteq G$ has positive item weights
$p_g$ and original capacities
$\sum_{g\in S}p_gx_{ga}\leq C_a$ for every label, with
$0<C_a\leq C$. If it occupies $k$ labels, summing their capacities gives
$W=\sum_{g\in S}p_g\leq kC$. Hence $k\geq q=\lceil W/C\rceil$.
Distinct integer labels then force a global label span of at least $q-1$.
If the source is feasible, $q\leq r$ automatically; the proof here is a
lower-bound implication and makes no feasibility decision.

Assume a checked spanning tree $T\subseteq E$ connects \emph{all} groups
and every tree edge has weight at least $\lambda>0$. For integer labels,
\[
 |\ell_g-\ell_h|=
 \sum_{t=0}^{r-2}
 |\mathbf1_{\ell_g>t}-\mathbf1_{\ell_h>t}|.
\]
This is the exact coarea identity: exactly the thresholds between the two
labels contribute one. At every threshold between the global minimum and
maximum labels, the two sides are nonempty. A connecting tree must cross
such a cut, whose total nonnegative edge weight is therefore at least
$\lambda$. There are at least $q-1$ such thresholds. Summing proves
\[
                 F(x)\geq L+\lambda(q-1).
\]
Extra original rows only restrict the feasible set, so this implication
remains valid with every original row retained. Tree connectivity and edge
weights suffice; no optimal spanning-tree claim is required.

For the authenticated \path{crossdock_15x7} source, all 210 binary domains,
44 original rows and 2793 pair terms form 30 seven-label groups and 57
complete metric blocks. Exact recognition gives $L=12992$. Each of two
capacity families has $W=1624$ and $C=302$, so $q=6$; one family already
suffices. A checked 29-edge spanning tree has $\lambda=20$. Consequently
\[
                         F(x)\geq12992+20\cdot5=13092.
\]
This is a lower bound on original integer feasible points. It supplies no
attainer, original optimum or infeasibility certificate. The distinct
fractional pair-transport LP floor is 12992: uniform marginals and diagonal
couplings satisfy all 44 affine rows and attain each block minimum. The
integer capacity/span argument cannot be applied to that fractional point.
The complete transport, Hall-completion, Monge and numerical-export proofs,
source tables, refusals and earlier tests remain unchanged in
Chapter~\ref{ch:onehot-transport-monge}; no broader rewrite is measured here.

A correctly mapped fixed objective row may improve a search lower bound and
allow earlier pruning. Recognition, dense row publication and repeated LP
work also cost time. Mathematical validity establishes neither useful native
reach nor a whole-solver speed benefit. Stronger bounds or cheaper consumers
may be possible, but require their own source and cost qualification.
''')
write('report/features/discopt-onehot-transport-floor.tex',r'''The measured source is \path{90d0dd45e64262ca1977cc7a8eaf3004b34b5200},
branch \path{feat/onehot-transport-floor},
\href{https://github.com/sergey-gusev94/discopt-dev/pull/27}{Discopt PR 27},
against frozen \path{8740242d1688072bd9b444cc106a5b2370ccad86}.
The sole candidate option is
\texttt{DISCOPT\_ONEHOT\_TRANSPORT\_FLOOR=1}; BASE options are empty.
The branch remains unmerged and default OFF. Its completed source, code and
native qualification are antecedents; this admission proposes no source
change, new test or repeated source approval.

The ordinary spatial producer authenticates the complete loaded polynomial,
original binary groups/capacities and exact native direct-product ownership.
Only minimization sign $+1$ and offset zero qualify. With native product
carriers $y_{ij}=x_ix_j$, every original integer feasible point has a lift
satisfying
\[
                  -c^Ty\leq-\operatorname{down}(L+\lambda(q-1)).
\]
Downward rounding of the lower floor preserves validity; original objective,
variables, rows, search and incumbent checks remain. Fresh stored fixed-row
arrays are read back. Unsupported semantics, aggregation, domains, ownership,
arithmetic or resource limits refuse safely. OFF reads its switch without
importing the floor module. Existing numerical safe-dual and bound consumers
retain their own numerical authority; an exact floor is not an exact proof
of every numerical solver result.

The full implementation leaf in Section~\ref{sec:im02-discopt-local-pilot}
retains caps, failures, corrections, two final whole-source reviews and 36
reported passing tests. The unchanged baseline native extension is reused
under its recorded hash; no independent wheel or remote runtime closure is
claimed. Local ON delivery authenticates one 2793-nonzero row and no columns.
The short probe has an undecided LP and no useful new bound. The long local
probe gives numerical bound 13091.9999999851, while LP pivots rise
$10067\to10896$ and LP time $8.117\to8.870$ seconds; both 120-second
probes overrun and are excluded from OFF authority. Capture 0.014549 seconds,
floor work 0.015363 and publication 0.083467 are single local observations,
not server speed estimates.

Eight final native OFF controls, two repetitions per source on each of
\path{nvs13} and a continuous bilinear case, use the disclosed $10^9$ budget
and actual future clock horizons. They retain matching results/routes and
no feature import. Earlier 600-second nonbinding claims remain retracted.
The baseline duration/absolute-deadline defect is unchanged; the ordinary
measured server route does not enable deterministic mode. Its artifacts
contain no persistent feature activation marker. Local row delivery and a
matching server bound do not establish server activation or causality.
''')
write('report/results/discopt-onehot-transport-floor.tex',r'''Both new official whole-DATA reviews return PASS for accuracy and
completeness and recommend OFF without override. ROOT accepts that DATA
judgment and independently chooses \textbf{OFF}, with no override. Their
original reviews and distinct delegated identities are preserved through
\path{data/im02-first-admission-evidence/copy-omission-manifest.json} and
\path{data/im02-first-admission-evidence/reviewer-identity-bridge.json}.
This author's normalization is not another review vote or actual report gate.

Run \texttt{41036228871} uses full1609, 60 seconds, 24 automatic workers and
shift one. BASE is the authenticated older reused arm from run
\texttt{40616068911}; only CAND was newly solved. The five canonical originals,
3218 raw records, exact reference/sense classification, all wall/load/solver
pairs and the unchanged supported calculator outputs remain in
\path{data/discopt-onehot-transport-floor/41036228871/}.
All 103 prospective header candidates and all 36 old static-source/refusal
contexts remain in the full dated observation in
Chapter~\ref{ch:onehot-transport-monge}. They are not activation counts.

\begin{center}\small
\begin{tabular}{lrr}
\toprule
Primary CSV view & Full1609 & Prospective103\\
\midrule
Finished BASE / CAND & 609 / 607 & 45 / 45\\
Gains / losses & 0 / 2 & 0 / 0\\
All-instance SGM ratio & 1.020223320 & 1.023880818\\
Common-finished ratio & 1.066827321 & 1.069462004\\
Paired-limit names & 1000 & 58\\
Incumbent better / worse & 6 / 37 & 0 / 2\\
Bound better / worse & 23 / 182 & 2 / 14\\
\bottomrule
\end{tabular}
\end{center}

Full classes are solved $608\to606$, unverified $1\to1$, limit
$1000\to1002$, wrong $0\to0$ and error $0\to0$.
\path{ball_mk4_15} remains infeasible/unverified. Zero flags establish only
the finite recorded reference check, not global correctness. Raw and CSV
precision views and finishes beyond 60 seconds remain separate; unfinished
SGM times are penalized at 60, while actual finished times are retained.
Historical self run \texttt{40441271447} has a different 48-worker profile;
it supplies no current-profile or between-run noise estimate.

Both full-set losses are retained and unexplained:
\path{cvxnonsep_psig20} has CSV wall $59.69\to60.51$ seconds, loses its
finite bound and changes nodes $4795\to3840$; \path{squfl020-150} has wall
$67.31\to70.41$ seconds and weakens bound
$557.8486499791696\to556.6237360411287$ at 13 nodes. Both keep incumbents,
return zero and lie outside the 103. Both are borderline because BASE exceeds
55 seconds. That classification explains neither loss. There are zero strict
$>2\times$ and $>5$ second slowdowns, but all 20 uncapped increases above five
seconds remain, including \path{ghg_3veh} at +19.688972 seconds.

All 1000 paired-limit cases remain, including all 239 names with an incumbent
or bound direction change and the 212 with an adverse direction. Incumbent
availability falls $564\to560$. Mean final, primal-reference and
dual-reference gaps worsen respectively
$0.818636319\to0.819947084$,
$0.463626682\to0.467710315$ and
$0.701075651\to0.702420403$, with the original 1000/958/958 denominators.
All 17 prospective directional cases remain: \path{graphpart_clique-60}
worsens incumbent $3990\to12350$ and bound $49.5\to25$;
\path{qap} loses incumbent 399796. The full exact tables retain both favorable
and adverse rows, gap-only differences and missing-value penalties.

\path{crossdock_15x7} remains limited at incumbent 14861, against reference
14409, with numerical bound
$13019.91907183856\to13091.999999986907$ and nodes $13\to9$.
This limited bound improvement supplies no completed solve, optimum proof
or causal speed result. The second crossdock remains limited without an
incumbent; its old work-cap refusal remains. Color's nonmatch, alternate
formulation cost and weaker observed bound remain adverse history.

Four watchdog kills per arm span five names. The new CAND
\path{parabol_p} kill remains alongside BASE-only
\path{autocorr_bern30-30} and the shared acopf/water cases. All nonzero returns
are $-9$. Six sparse records lack worker timing/version fields; every CPU
value is null and RSS is unobserved. Recorded 16000 MB is not a Discopt
process memory cap. Warnings do not diagnose kill or activation causes.

The protocol default is OFF: no gained finish; full CSV ratio exceeds 1.01;
neither full nor prospective ratio reaches 0.98; unexplained losses also
block ON. ROOT agrees that the limited bound gain does not outweigh adverse
quality and full-solve cost. No activation or noise explanation supports an
override. Both raw adverse evidence and all review limitations remain intact.
''')
write('report/topics/discussion/onehot-transport-floor.tex',r'''\section{Joint disposition and remaining limits}
This is one measured Discopt feature in the existing IM02 family. SCIP's
source/consumer/cost deferral remains explicit: no new SCIP qualification,
measurement or recommendation follows from Discopt's result. Full transport,
Hall and Monge formulations remain mathematical alternatives, with their
original costs and scope. This observation does not show that the mathematics
cannot improve a solver in principle.

The possible mechanism is stronger valid lower bounds; the measured outcome
has no new finish and retains losses, weaker incumbents/bounds and extra
local LP work. Recognition/publication cost, search variation and older BASE
conditions are possible questions, not established causes. One observation
per arm, seen dev/full inputs, unmeasured feature interactions, reference
tolerances, missing server activation logs, incomplete runtime/wheel and
memory evidence, and unknown current-profile variability limit inference.
The preserved scalar max/min consumer argument is prospective only. A later
consumer needs separate source, objective mapping, queue/pruning/stopping,
fallback, certificate-lifetime and cost qualification plus its own authorized
measurement; no further action is released here.

If ROOT completes first-admission integration, the main measured scope becomes
23 topics and 44 implementations (13 ON, 31 OFF). The master map becomes
27 topics and 48 features, with 66 performance records and 77 ledger rows.
There are four first-admitted ports, all OFF, five extension measurements
and one source successor. All 65 prior performance records, 76 prior ledger
rows, three first-admission receipts and book R2 history remain unchanged.
The complete 45-family theory count stays 21; the existing IM02 family gains
its first measured port, not another family. Registry admission still requires
the reviewed source-history interleaving migration, ROOT normalization,
actual combined report build/readback, two fresh whole-actual-report reviews
and ROOT's publication gate. Prior theory, source, preflight and 3db gates
are antecedents and cannot stand in for that new gate.
''')
write('report/provenance/discopt-onehot-transport-floor.tex',r'''\section{Discopt IM02 first-port provenance}
This first-admission proposal normalizes the existing source qualification,
full run \texttt{41036228871}, two fresh official whole-DATA reviews and
ROOT's OFF decision. The current source is
\path{90d0dd45e64262ca1977cc7a8eaf3004b34b5200}, frozen base
\path{8740242d1688072bd9b444cc106a5b2370ccad86}, PR 27, exact option
\texttt{DISCOPT\_ONEHOT\_TRANSPORT\_FLOOR=1}. No source approval, test,
scientific run, DATA vote or actual admission gate is created by this author.

The immutable antecedent is report commit
\path{3dbdf186668e3c7b9817c269116f9a3c5b1e0b79}.
Its complete IM02 owning chapter, author theory, local implementation,
79-page results and generated full/103/36/adverse tables remain byte-identical
and expand once. Current status is stated in
Chapter~\ref{ch:topic-im02-onehot-transport}; older UNACCEPTED and pending
headers remain dated evidence.

The canonical five originals and full/prospective/target calculator outputs
remain at \path{data/discopt-onehot-transport-floor/41036228871/}.
Existing theory and local-pilot copy/omission manifests preserve the full
source, native, control, failures and review chains. The new inventory
\path{data/im02-first-admission-evidence/copy-omission-manifest.json}
preserves every payload and control from both official DATA packets:
67 payloads for A, 54 for B, plus their original manifest/receipt controls.
Large text/JSON copies are losslessly gzipped with decoded hashes. No original
review is rewritten. ROOT's judgment and the identity bridge preserve the
distinct delegated task/thread identities behind their session-local
\path{/root} labels. Immutable Git references bind the existing complete
scientific/data inputs; no private future Git file is asserted to exist.

The normalized receipt under
\path{data/measured-topic-extension/im02-r1/} remains explicitly pending
ROOT adoption and actual report integration. Its source/content/evidence
bindings are author-checked only. The new actual gate has no hash yet.
Schema 2 currently rejects a first admission after the book R2 suffix;
reviewed interleaving support and ROOT's exact descriptor/pins must precede
application. No checker or historical row is changed by this proposal.
''')

identity={k:J[k] for k in ['candidate','baseline','run']}
identity.update(solver='discopt',candidate_options={'DISCOPT_ONEHOT_TRANSPORT_FLOOR':'1'},feature='discopt-onehot-transport-floor',pr=J['PR'])
feature={'id':identity['feature'],'solver':'discopt','feature':'onehot-transport-floor','implementation':'report/features/discopt-onehot-transport-floor.tex','implementation_labels':['ch:discopt-onehot-transport-floor'],'results':'report/results/discopt-onehot-transport-floor.tex','provenance':'report/provenance/discopt-onehot-transport-floor.tex'}
topic={'id':'im02-onehot-transport-monge','order':27,'title':'One-hot transport integer floor','chapter':'report/topics/onehot-transport-floor.tex','chapter_label':'ch:topic-im02-onehot-transport','theory':'report/topics/theory/onehot-transport-floor.tex','discussion':'report/topics/discussion/onehot-transport-floor.tex','features':[feature],'document':'main'}
layers=['chapter','theory','discussion','implementation','results','provenance']
source={k:topic[k] if k in topic else feature[k] for k in layers}
source.update(solver='discopt',feature=feature['feature'],topic=topic['id'],document='main',topic_label=topic['chapter_label'],implementation_labels=feature['implementation_labels'],candidate=identity['candidate'],pr=identity['pr'])
source.update({k+'_sha256':ref(source[k])['sha256'] for k in layers})
evidence={n:ref(D+'/'+n) for n in ['run.json','summary.json','instances.csv','report.md','results.jsonl']}
evidence['analysis.json']=ref(D+'/calculator/prospective103/analysis.json')
analysis=json.loads(git(D+'/calculator/prospective103/analysis.json'))
record={'feature':identity['feature'],'solver':'discopt','accepted_recommendation':'off','numerical_default':'off','judgment_override':False,'judgment_reason':J['reason'],'merged':False,'branch_switch_default':'off','baseline':identity['baseline'],'candidate':identity['candidate'],'run':identity['run'],'runs':[identity['run']],'candidate_options':identity['candidate_options'],'full':analysis['full'],'affected':analysis['affected'],'chapter':topic['chapter'],'chapter_label':topic['chapter_label'],'artifacts':D,'title':topic['title'],'display_name':'Discopt one-hot transport integer floor'}
fields=list(csv.DictReader(io.StringIO(git('report/decisions.csv').decode())).fieldnames)
event=dict(zip(fields,['2026-10-30','discopt','feature','onehot-transport-floor',identity['pr'],identity['candidate'],identity['baseline'],identity['run'],'off',topic['chapter'].removeprefix('report/'),'ROOT accepted full DATA/OFF without override; 0 gains, 2 unexplained borderline losses; 239 directional/212 adverse; no causal activation/noise waiver; unmerged/default OFF. First-admission registry application pending reviewed interleaving and actual ROOT report gate.']))
assert set(event)==set(fields)
ready='report/data/discopt-im02-local-pilot/packet/ready.json'
qualification={**{k:v for k,v in identity.items() if k!='run'},'schema':1,'status':'QUALIFIED','default_enabled':False,'branch':'feat/onehot-transport-floor','base_ref':'main','original_ready':ref(ready),'original_source_capture_and_native_qualification':ref('report/data/discopt-im02-local-pilot/copy-omission-manifest.json'),'normalization_status':'PROPOSED_EXACT_PATH_EQUIVALENCE_OF_EXISTING_QUALIFICATION','authority_scope':'Existing finite source/native qualification only. No new source review, execution or approval; ROOT adoption and actual admission report gate remain pending.'}
js(N+'/qualification.json',qualification)
for role in ['a','b']:
 v=next(v for v in bridge if v['role']==role)
 js(N+f'/data-review-{role}.json',{'schema':1,'reviewer_id':v['unique_reviewer_id'],'model':v['model'],'verdict':'PASS','identity':identity,'evidence':evidence,'original_review':v['original_review'],'original_report':v['original_report'],'original_receipt':v['original_receipt'],'original_output_manifest':v['original_output_manifest'],'reviewer_identity_bridge':ref(E+'/reviewer-identity-bridge.json'),'original_ROOT_judgment':ref(E+'/ROOT-judgment.json'),'numerical_default':'OFF','recommendation':'OFF','override':False,'normalization_status':'PROPOSED_EXACT_EVIDENCE_PATH_NORMALIZATION','scope':'Existing official whole-DATA accuracy/completeness vote; no new vote or actual admission gate. Original review bytes preserved without correction.'})
acceptance={'schema':1,'status':'PENDING_ROOT_NORMALIZATION',**identity,'merged':False,'default_enabled':False,'correctness_passed':True,'losses_explained':False,'correctness_scope':'Zero recorded wrong/error flags, unchanged ball_mk4_15 unverified status, finite reference contract only; no global soundness, original feasibility or server activation certification.','qualification':ref(N+'/qualification.json'),'evidence':evidence,'data_reviews':[ref(N+f'/data-review-{r}.json') for r in ['a','b']],'source_dependencies':{},'topic_sha256':obj({k:v for k,v in topic.items() if k!='features'}),'feature_map_sha256':obj(feature),'source_sha256':obj(source),'record_sha256':obj(record),'ledger_sha256':obj(event),'original_root_judgment':ref(E+'/ROOT-judgment.json'),'reviewer_identity_bridge':ref(E+'/reviewer-identity-bridge.json'),'accepted_DATA_not_registry_admission':True,'normalization_status':'AUTHOR_PROPOSAL_REQUIRES_ROOT_ADOPTION','root_actual_admission_integration_receipt':None,'authority_basis':'ROOT already accepted original DATA and judged OFF without override. This draft does not admit a feature; ROOT must adopt normalization, install the reviewed interleaving descriptor/pins, and pass actual report integration/reviews.','prospective_declaration':ref('report/data/discopt-im02-local-pilot/packet/affected.txt'),'full_calculator':ref(D+'/calculator/full1609/analysis.json'),'prospective_calculator':ref(D+'/calculator/prospective103/analysis.json'),'protocol':{'numerical_default':'OFF','recommendation':'OFF','override':False,'losses':['cvxnonsep_psig20','squfl020-150'],'both_borderline':True,'loss_causes':'unknown','all_239_directional_and_212_adverse_retained':True},'owning_scientific_leaves':{p:ref(p)['sha256'] for p in ['report/chapters/onehot-transport-monge.tex','report/chapters/evidence/onehot-transport-monge.tex','report/chapters/evidence/discopt-im02-integer-floor.tex','report/results/discopt-im02-41036228871.tex']}}
js(N+'/acceptance.json',acceptance)
record.update(root_receipt=N+'/acceptance.json',root_receipt_sha256=ref(N+'/acceptance.json')['sha256'])
for n,v in [('topic.json',topic),('first-source.json',source),('matrix-row-66.json',record),('ledger-row-77.json',event),('acceptance-draft.json',acceptance)]:js(n,v,P/'additions')
buf=io.StringIO(newline='');csv.DictWriter(buf,fieldnames=fields,lineterminator='\n').writerow(event);write('ledger-row-77.csv',buf.getvalue(),P/'additions')
# These are exact snapshots of the proposed append; no production tool is patched.
mapping=json.loads(git('report/data/campaign-execution/topic-map.json'));mapping['topics'].append(topic);mapping['topic_count']+=1;mapping['solver_feature_count']+=1;mapping['document_counts']['main']['topics']+=1;mapping['document_counts']['main']['solver_features']+=1
js('report/data/campaign-execution/topic-map.json',mapping)
sources=json.loads(git('report/data/campaign-execution/current-source-chapters.json'));sources['features'].append(source);sources['topic_count']+=1;sources['document_counts']['main']['topics']+=1;sources['document_counts']['main']['solver_features']+=1
js('report/data/campaign-execution/current-source-chapters.json',sources)
matrix=json.loads(git('report/data/campaign-decisions/measured-decisions.json'));assert len(matrix)==65;matrix.append(record);js('report/data/campaign-decisions/measured-decisions.json',matrix)
oldledger=git('report/decisions.csv');assert len(list(csv.DictReader(io.StringIO(oldledger.decode()))))==76;write('report/decisions.csv',oldledger+buf.getvalue().encode())
tranche=json.loads(git('report/data/measured-topic-extension/tranche.json'));tranche['admissions'].append({'feature':identity['feature'],'acceptance':ref(N+'/acceptance.json')});tranche['pending']=[p for p in tranche['pending'] if p['topic_id']!=topic['id']];js('report/data/measured-topic-extension/tranche.json',tranche)
main=git('report/main.tex').decode();anchor='\\include{topics/quadratic-path-cuts}\n';assert main.count(anchor)==1;write('report/main.tex',main.replace(anchor,anchor+'\\include{topics/onehot-transport-floor}\n'))
prov=git('report/chapters/measurement-provenance.tex');write('report/chapters/measurement-provenance.tex',prov+b'\n\\input{provenance/discopt-onehot-transport-floor}\n')
# Collect exact existing owner closure for standalone review and immutable binding.
closure={}
def walk(n):
 if n in closure:return
 b=git(n);closure[n]=H(b)
 for v in re.findall(r'\\(?:input|include)\s*\{([^}]+)\}',b.decode()):walk('report/'+v+('' if Path(v).suffix else '.tex'))
walk('report/chapters/onehot-transport-monge.tex')
js('owner-closure.json',{'schema':1,'commit':C,'repository':str(R),'sources':closure,'expected_actual_report_expansion_count':1,'proposal_adds_no_second_owner_input':True},P)
# Inventory scientific antecedents by existing immutable Git objects, without cloning corpus/runtime.
paths=set(closure)|set(e['path'] for e in evidence.values())|{ready,'report/data/discopt-im02-local-pilot/copy-omission-manifest.json','report/data/discopt-im02-local-pilot/dispatch-41036228871.json','report/data/discopt-im02-local-pilot/root-independent-preflight/receipt.json','report/data/discopt-im02-local-pilot/root-independent-preflight/review.md',D+'/provenance/copy-omission-manifest.json','report/data/next-theory-im02-integration/root-integration.json','report/data/next-theory-im02-integration/publication-inputs.json','report/data/source-history/revisions.json','report/tools/measured_extension.py','report/tools/source_history.py','report/data/theory-roadmap/candidates.json'}
paths|={D+'/calculator/'+s+'/'+f for s in ['full1609','prospective103','target-crossdock-15x7'] for f in ['analysis.json','summary.tex','affected.tex']}
# Explicit local-source bindings audited during the prior report's exact source capture.
for n in ['report/data/discopt-im02-local-pilot/packet/build.json','report/data/discopt-im02-local-pilot/packet/manifest.json','report/data/discopt-im02-local-pilot/packet/freeze.json']:
 paths.add(n)
refs=[]
for n in sorted(paths):
 b=git(n);blob=subprocess.check_output(['git','-C',str(R),'rev-parse',C+':'+n],text=True).strip();refs.append({'action':'immutable_git_reference','repository':str(R),'commit':C,'path':n,'git_blob':blob,'bytes':len(b),'sha256':H(b),'available_now':True})
js(E+'/immutable-git-inputs.json',{'schema':1,'entries':refs,'omissions':[{'kind':'native extension, wheels, full environment and model corpus','action':'not recopied','reason':'Retain original hash-bound facility and input/archive contracts through unchanged published scientific manifests and original review input-binding inventories. This author performs no native/scientific execution and claims no independently reconstructed environment.'}],'antecedent_gate_note':'The 1085ff theory gate, local qualification/preflight, and current 3db publication/DATA source qualification remain antecedents. No actual admission gate or future Git object is invented.'})
print(json.dumps({'proposed_files':len(list(O.rglob('*'))),'official_payloads':121,'official_controls':5,'owner_sources':len(closure),'immutable_git_refs':len(refs),'tranche_proposal_sha256':ref('report/data/measured-topic-extension/tranche.json')['sha256']},indent=2))
# Seal the preservation inventory into the draft after it exists; no self hash.
acceptance['evidence_preservation']=ref(E+'/copy-omission-manifest.json')
acceptance['immutable_antecedents']=ref(E+'/immutable-git-inputs.json')
acceptance['actual_admission_gate_status']='NOT_RUN_ROOT_INTEGRATION_REQUIRED'
js(N+'/acceptance.json',acceptance);js('acceptance-draft.json',acceptance,P/'additions')
record['root_receipt_sha256']=ref(N+'/acceptance.json')['sha256']
js('matrix-row-66.json',record,P/'additions');matrix[-1]=record;js('report/data/campaign-decisions/measured-decisions.json',matrix)
tranche['admissions'][-1]['acceptance']=ref(N+'/acceptance.json');js('report/data/measured-topic-extension/tranche.json',tranche)
