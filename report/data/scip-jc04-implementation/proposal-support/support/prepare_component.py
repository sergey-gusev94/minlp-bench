from pathlib import Path
import hashlib,json,subprocess
O=Path(__file__).resolve().parents[1]
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
P=Path('/home/sgusev/work/minlp-theory-speed-20261030/native-pilots/scip-jc04')
wrapper='report/chapters/shared-scalar-graphs.tex'
leaf='report/chapters/evidence/scip-jc04-implementation.tex'
pre=(R/wrapper).read_bytes()
assert pre==subprocess.check_output(['git','-C',str(R),'show','9b332a9fed93a04c11213296581c923cbefb78e5:'+wrapper])
append=r'''

% Append-only implementation checkpoint. Earlier author/theory bytes stay intact.
\begingroup
\let\jcimplementationoriginaltexttt\texttt
\renewcommand{\texttt}[1]{\jcimplementationoriginaltexttt{\seqsplit{#1}}}
\section{SCIP implementation checkpoint: 30 October 2026}
\label{sec:jc04-implementation-checkpoint}

The preceding theory and diagnostic readiness statements describe their earlier
checkpoints. The sealed SCIP implementation packet captured at
2026-10-30 09:43:52 UTC now records a \emph{qualified-unmeasured}, default-OFF
fixed diagonal cubic-row pilot. The branch is
\texttt{feat/shared-scalar-cubic-cuts}, PR~\href{https://github.com/sergey-gusev94/scip-dev/pull/32}{32},
on exact source \texttt{8cb2898625bb82136e9276f7037ace461912f7fb}, against
frozen AB5 \texttt{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}; the PR base is
\texttt{baseline/corrected-20261028}. The exact enabled option is
\texttt{separating/sharedscalar/enabled=TRUE}, with registered default FALSE.
This adds no measured topic, measured implementation, recommendation or ledger
event. Discopt remains deferred: a genuine native Rust-kernel LP primal and
its ownership and cost contract are still missing.

\paragraph{Final qualification and retained failures.}
Both independent entire-final-source reviewers report PASS for this same head
and the same 174-file content manifest, SHA256
\texttt{d25abf5d233e559ac12a1e0bf08b4f465bb401fea3121905fcf20b0be19badb8}.
The final manifest binds 212 files; its SHA256 is
\texttt{3d311fdbad93853322f6c0b67d77e47dcc3d165f481d846526381258f62e8e8a}.
The readiness and final seals are separately retained. Their scope is bounded
native qualification; they are not performance or dispatch judgments. The
session supplies both reviewers' gpt-6.1-sol identities; no provider-signed
runtime attestation is claimed. The captured PR snapshot reports no GitHub
checks or formal GitHub reviews.

The final OFF qualification passes all 12 observations: six stable immutable
AB5 records and six renewed final-candidate records, three per arm for each of
\texttt{waterno2\_06} and \texttt{nuclearva}. Within each model, status, nodes,
primal, dual and recorded LP-call/iteration categories match under one-node,
one-thread controls with nonbinding time limits. These records retain the
actual node-limit status. The rejected initial head
\texttt{18e4267ef9eae3e6a1778db592f4b6303022486b}, its complete packet,
initial controls, failed verification attempts and initial review findings
remain preserved. Final correction moved source-buffer allocation behind ON,
refused negated originals and replaced rounded native aggregation history
with exact original unit-equality proofs. Both reviewers renewed their whole
final-source assessments after these changes.

\paragraph{Scope and current decision.}
One observed native row is accepted and applied on the ordinary local root
route. It establishes neither a full-set activation census nor solve speed.
The lower ON node-limited dual (about 23.83053 versus BASE 23.97070), with the
same reported incumbent, remains adverse evidence with an unknown cause.
The build reuses authenticated unchanged AB5 objects and recompiles changed
units; it is not a fresh full rebuild or transitive runtime attestation.
The mathematical implication, literal source grammar, exact physical row
export, acceptance/application, ownership, lifetime, resource bounds and
refusals are developed in the unchanged author leaf below.

The pre-outcome source family binds nine expected names:
\texttt{waterno2\_01}, \texttt{waterno2\_02}, \texttt{waterno2\_03},
\texttt{waterno2\_04}, \texttt{waterno2\_06}, \texttt{waterno2\_09},
\texttt{waterno2\_12}, \texttt{waterno2\_18} and \texttt{waterno2\_24}
(each with the \texttt{.nl} suffix).
This is a structural expectation, without exclusive reach or guaranteed native
acceptance. The complete 1,609-instance inventory binds the prospective
side-effect comparison. Recognition, alias proofs, pricing, insertion,
reoptimization and later enforcement/search all remain costs to measure.
Current joint advice is therefore pending for SCIP, with Discopt's native
acquisition gate still deferred; no speed recommendation follows for either.

\paragraph{Capture time, custody and publication authority.}
The author packet's no-dispatch, unreleased-experiment and remote-body statements
are its original capture-time record. They remain unchanged even if ROOT
later corrects PR text, completes independent preflight or dispatches the
standard source-qualified comparison under the queue policy. Such later
ROOT action needs a separate dated checkpoint; this proposal does not query
or infer live dispatch state. Report/PDF work is not an extra queue hold.
ROOT alone updates tranche/pin/planning metadata or admits an eventual
measurement. The existing theory and native-diagnostic actual report gate
was verified before implementation; its original receipt remains bound.

The exhaustive evidence inventory is
\path{data/scip-jc04-implementation/copy-omission-manifest.json};
\path{data/scip-jc04-implementation/original-input-identities.json}
binds the original packet, theory/diagnostic dependencies, before-code gate,
release, published report and local custody identities. It uses exact copies,
reversible gzip and verified immutable Git references, with explicit omissions. The full official corpus stays external
under its frozen names, sizes and hashes; relevant native fixtures are retained.
Two historical intermediate-build records reference the same unavailable
uncommitted separator version, \texttt{cb16efbb733aa529267cdf4f5da25d64830ea272ae0668be4b2beb13ec9299b5}.
Its raw bytes are absent from the supplied packet; the preserved build records
do not reproduce that source version. The rejected initial committed source
and complete final committed qualification remain separately preserved.
The original author exposition follows byte-for-byte. Its future-tense review
and no-dispatch sentences retain their original checkpoint meaning; the final
readiness and review receipts above supply the completed local qualification.
Actual ROOT application, full-report build/readback and two fresh whole-actual-
report reviews remain separate gates. This proposal releases no implementation,
experiment, merge, default, tag or baseline change.

\input{chapters/evidence/scip-jc04-implementation}
\endgroup
'''
append += (O/'root-checkpoint-append.tex').read_text()
for path,b in [(O/'preimage'/wrapper,pre),(O/'apply'/wrapper,pre+append.encode()),(O/'apply'/leaf,(P/'implementation.tex').read_bytes()),(O/'wrapper-append.tex',append.encode())]:
 path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(b)
assert hashlib.sha256((O/'apply'/leaf).read_bytes()).hexdigest()=='735e687a44106ede4587e56b3150692fb5a653973733a634bc46a8181369a593'
S=O/'standalone';S.mkdir(exist_ok=True)
for path,b in [('chapters/shared-scalar-graphs.tex',pre+append.encode()),('chapters/evidence/shared-scalar-graphs.tex',(R/'report/chapters/evidence/shared-scalar-graphs.tex').read_bytes()),('chapters/evidence/scip-jc04-implementation.tex',(P/'implementation.tex').read_bytes())]:
 q=S/path;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
aux=R/'report/chapters/development-status.aux'
line=next(x for x in aux.read_text().splitlines() if x.startswith(r'\newlabel{ch:development-status}'))
(S/'context-labels.tex').write_text(line+'\n')
(O/'support/context-label-provenance.json').write_text(json.dumps({'source':str(aux),'source_sha256':hashlib.sha256(aux.read_bytes()).hexdigest(),'label_line':line,'purpose':'Resolve the pre-existing external chapter reference in the component; this is not an actual report rebuild or its pagination.'},indent=2)+'\n')
preamble=(R/'report/main.tex').read_text().split('\\begin{document}')[0]
(S/'component.tex').write_text(preamble+'\\input{context-labels}\n\\begin{document}\n\\input{chapters/shared-scalar-graphs}\n\\end{document}\n')
print('Prepared exact preimage, append-only proposed wrapper, byte-identical author leaf and standalone component.')
