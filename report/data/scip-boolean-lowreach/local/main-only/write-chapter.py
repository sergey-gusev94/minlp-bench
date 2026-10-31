from pathlib import Path
root=Path('/home/sgusev/work/minlp-campaign/scip-boolean')
base=(root/'ownership-review/chapter-draft.tex').read_text()
shared=Path('/home/sgusev/worktrees/minlp-campaign-report/report/features/scip-boolean-lowreach.tex').read_text()
start=base.index('\\section{Motivation and mathematics}')
end=base.index('\\section{Local qualification and reviews}')
body=base[start:end]
needle='Current and original variable counts must agree, and\n'
policy=r'''\subsection{Main-instance execution policy}

Revision \path{96437b4f9dcb5e05418536c51bac909112791655} narrows deployment
without changing the exact kernel, source grammar, arithmetic, publication
or theorem. Its production delta is seven lines in the native wrapper.
The enabled path now returns \texttt{SCIP\_DIDNOTRUN} before recognition,
allocation or publication if a private copied-plugin field is true or
\path{SCIPgetSubscipDepth(scip)>0}. The disabled callback still returns
first, before either new scope check.

Ordinary inclusion initializes the private field to false. The existing
presolver COPY callback includes the target plugin and marks its field true.
This field is not a registered parameter, so copying
\path{presolving/booleanlowreach/enabled=TRUE} cannot clear it. The public
problem-copy APIs separately set target depth to source depth plus one.
The two guards cover different routes: plugin-only copying followed by
fresh problem creation can retain depth zero, while independently included
plugins can later receive a copied positive-depth problem without running
the Boolean COPY callback.

A fresh independent depth-zero SCIP with independently included plugins is
a main instance under this policy. The feature does not infer arbitrary
external clone provenance when neither copy callback nor public depth
metadata identifies it. No instance name, reference objective or measured
outcome enters the scope guard. The policy bounds optional work to main
presolve. It is not a repair of a demonstrated wrong answer in the measured
\path{b056113e71} revision and does not establish that copied-instance work
caused any first-run loss.

\subsection{Retained source and point guards}

'''
assert needle in body
body=body.replace(needle,policy+needle,1)
header=r'''% Main-instance-only Boolean draft at 96437b4f9dcb5e05418536c51bac909112791655.
% First measurement 40526279754 remains used for b056; repeat decision pending.
% Separate source: no shared report edits, remote action or solver run by this author.
\chapter{SCIP: exact Boolean complement-quotient DP}
\label{ch:scip-boolean-lowreach}

\begin{tabular}{@{}lp{0.72\textwidth}@{}}
\toprule
Solver & SCIP \\
State & Main-instance-only revision reviewed locally; one repeat decision run pending \\
Pull request & \url{https://github.com/sergey-gusev94/scip-dev/pull/2}; current remote head remains measured \path{b056113e71} \\
Branch & \path{feat/boolean-lowreach} \\
Frozen baseline & \path{a767087e2e1cc3908eb4fbb9581b2336a9a4529b} \\
New local revision & \path{96437b4f9dcb5e05418536c51bac909112791655} \\
First measured revision & \path{b056113e71052358c3950b30ba12d7ac83f466c3}, run \texttt{40526279754} \\
Switch & \path{presolving/booleanlowreach/enabled=TRUE}; default \texttt{FALSE} \\
Publication & New revision not pushed; packet \texttt{ready:false}; every PR remains unmerged \\
\bottomrule
\end{tabular}

The first full-set measurement is retained and used for its exact measured
revision. A later deployment restriction excludes copied or publicly marked
auxiliary SCIP instances. Both fresh scope/code-delta reviews approve that
restriction, while the earlier complete kernel and source proofs remain
valid. Its performance is unmeasured; no default recommendation is made
before the planned repeat.

'''
qualification=r'''\section{Local qualification of the main-instance-only revision}

The new packet is
\path{/home/sgusev/work/minlp-campaign/scip-boolean/main-only/}.
Commands actually run include
\begingroup\small
\begin{verbatim}
cmake --build /home/sgusev/work/minlp-campaign/scip-boolean/build \
  --target scip unittest-presol-booleanlowreach \
  unittest-presol-booleanlowreach_core -j2
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
BLIS_NUM_THREADS=1 ctest \
  --test-dir /home/sgusev/work/minlp-campaign/scip-boolean/build \
  -R '^unittest-presol-booleanlowreach(_core)?$' --output-on-failure
python3 /home/sgusev/work/minlp-campaign/scip-boolean/main-only/qualify.py
python3 /home/sgusev/work/minlp-campaign/scip-boolean/\
main-only/verify_lp_tables.py
\end{verbatim}
\endgroup
The clean matching executable reports \texttt{GitHash: 96437b4f9d}.
Both CTest targets pass: four unchanged core groups and twelve native
integration groups. The core suite includes 720 exhaustive small-source
comparisons, both gauges, traceback, bounded refusals and cancellation.
Retained integration coverage includes senses and row signs, actual
activation, disabled mode, unsupported sources, native coupling stores,
current/original feasibility, retained owners, hidden handlers, counting
and row lifecycle.

The new committed integration group keeps one otherwise eligible quadratic
source and its three copies enabled. It exercises:
\begin{enumerate}
\item Full \path{SCIPcopyOrig}, with copied plugins, parameters and problem,
  producing depth one.
\item Plugin-only \path{SCIPcopyPlugins}, followed by parameter copying and
  fresh problem creation. Depth remains zero, exercising the private marker.
\item Independently installed default plugins, followed by public original
  problem, variable and constraint copying. Depth is one, exercising the
  public depth guard without this presolver's COPY callback.
\end{enumerate}
All three copies retain three original variables, one original constraint
and \texttt{enabled=TRUE}; none publishes a Boolean bound or incumbent.
The original depth-zero positive control still activates and stores its
exact optimum $-3$ at zero nodes. Memory checks pass. The first fixture
attempt combined full plugin copying with an already populated target,
which SCIP rejects for duplicate handlers. The final fixture uses supported
low-level copy APIs for that route; the retained initial test-driver error
is not a solver or feature defect.

All twelve integration groups also pass with the revised production plugin
compiled as C++11 and linked to the frozen baseline Debug library through
an explicitly adapted default-registration driver. This is a compatibility
check, not a fresh Debug solver rebuild. The earlier six-test no-PaPILO
registration result remains historical evidence rather than a new full
alternate build.

The exact candidate option remains
\path{presolving/booleanlowreach/enabled=TRUE}. Three main-instance NL targets
still activate and finish optimal:
\begin{center}\small
\begin{tabular}{@{}lrrrr@{}}
\toprule
Instance & Objective & Bound & Nodes & LP iterations \\
\midrule
\path{autocorr_bern20-05} & $-416$ & $-416$ & 0 & 0 \\
\path{autocorr_bern25-06} & $-960$ & $-960$ & 0 & 0 \\
\path{autocorr_bern30-08} & $-2952$ & $-2952$ & 0 & 0 \\
\bottomrule
\end{tabular}
\end{center}

Every local qualification solve uses \path{lp/threads=1},
\path{parallel/maxnthreads=1}, \path{limits/nodes=50} and a nonbinding
\path{limits/time=3600}. OpenBLAS, OMP, MKL and BLIS thread counts are
explicitly one. Each off-check model has two frozen-baseline and two
new-candidate disabled repetitions. All four results match in status,
objective, bound, nodes and every reported LP-table call/iteration row;
none activates the feature:
\begin{center}\small
\begin{tabular}{@{}llrrr@{}}
\toprule
Instance & Status & Objective & Nodes & LP iterations \\
\midrule
\path{nvs03} & optimal & 16 & 1 & 13 \\
\path{nvs06} & optimal & 1.7703125 & 1 & 172 \\
\path{autocorr_bern20-03} & optimal & $-72$ & 1 & 29 \\
\path{autocorr_bern25-06} & node limit & $-960$ & 50 & 15064 \\
\bottomrule
\end{tabular}
\end{center}
The optimal rows have equal bounds and objectives. The last bound is
$-3482.16718229765$. The displayed LP-iteration sum uses primal, dual,
lex dual, barrier and diving/probing rows. A separate complete audit checks
all 16 saved off logs, including strong branching, root subsets and conflict
analysis; its file is \path{main-only/qualification/lp-counts-check.json}.
These local checks support activation, correctness and disabled behavior,
with no timing or speedup claim.

\subsection{Review binding}

Both fresh scope/code-delta reviews approve
\path{96437b4f9dcb5e05418536c51bac909112791655}:
\path{main-only/review-independent.md} and
\path{main-only/review-gpt-6.1-sol.md}, the latter by GPT
\texttt{gpt-6.1-sol}. They inspect the complete seven-line production delta,
its 95-line regression, the unchanged execution/publication context, public
copy ordering and depth semantics, and the new qualification. They retain
the full mathematical and native-source reviews of measured
\path{b056113e71} in \path{review-independent.md} and
\path{review-gpt-6.1-sol-b056113e71.md}. Those b056 approvals remain valid
historical evidence; the new revision is not a withdrawal or retroactive
relabeling of that measurement. The much older \path{be1b1b90} approval
remains withdrawn for its separate publication defect.

The fresh reviewers reran four core and twelve integration groups; the
required reviewer independently reran the three exact-option NL targets.
Both checked complete raw LP tables across all sixteen off logs. These
review executions are distinct from the retained earlier high-word,
120-variable, objective-offset and ownership probes; counts are not summed
as unique test coverage.

\section{Unchanged prospective cohort}

The same 55 original instances remain declared: 44 \path{autocorr_bern},
six \path{hadamard} and five \path{sporttournament}. The exact predicate is
\begin{verbatim}
2 <= nbinvars <= 120; nintvars = 0; nsemi = 0;
and either
  ncontvars = 1, ncons = 1, nobjnz = 1, nobjnlnz = 0
or
  ncontvars = 0, ncons = 0, nobjnlnz > 0.
\end{verbatim}
Every name in \path{affected.txt} is retained, including grammar, native
metadata, lifecycle, symmetry, reach, carrier-bound and work refusals.
No instance was added or removed after measurement. The refinement now
makes expected main-instance execution explicit; it does not select
instances by timing, activation or gains. The first-run full affected table
below retains every declared member.

\section{First measurement: used initial result, not superseded}

Run \texttt{40526279754} measured
\path{b056113e71052358c3950b30ba12d7ac83f466c3}, not the new main-only
revision. It remains a used initial measurement. Its four protocol files
are retained in \path{data/scip-boolean-lowreach/40526279754/}; bindings and
interpretation are recorded in \path{main-only/initial-measurement.json}.
The base is frozen \path{a767087e2e1cc3908eb4fbb9581b2336a9a4529b}, with
results reused from self-comparison \texttt{40077599340}. The workflow used
\texttt{full}, 60\,s, 48 workers and the unchanged exact candidate option;
there was no fresh base or base option. Results are not pooled with an
unperformed repeat or presented as measurements of \path{96437b4f9d}.

The still earlier queued workflow \texttt{40459304534} was canceled before
server steps and has no solves or benchmark artifact. It is neither the
first measurement nor a superseded decision run. Its \path{be1b1b90}
approvals were withdrawn after native-publication and row-lifecycle defects;
those were corrected before b056 was measured. The new main-only policy
is a separate deployment change, with no demonstrated wrong answer in b056.

'''
# Retain the current report's complete first-run numerical tables and investigations.
first_start=shared.index('\\input{features/generated/scip-boolean-lowreach/summary}')
first_end=shared.index('\\section{Decision and limitations}',first_start)
first=shared[first_start:first_end]
for name in ['summary','affected']:
 marker='\\input{features/generated/scip-boolean-lowreach/'+name+'}'
 generated=Path('/home/sgusev/worktrees/minlp-campaign-report/report/features/generated/scip-boolean-lowreach/'+name+'.tex').read_text()
 assert marker in first
 first=first.replace(marker,generated)
first=first.replace('The full set finishes 809 instances against 796', 'The first measurement finishes 809 instances against 796')
first=first.replace('candidate; the baseline self-comparison', 'measured b056 candidate; the baseline self-comparison')
repeat=r'''\section{Reason for one repeat and pending decision}

The first measurement records fifteen clear cohort gains and no cohort
loss. Its three non-cohort losses and additional p\_ball gain remain
borderline, with unchanged incumbents and material crude-oil node changes.
The main first-callback census establishes immediate main-source refusal;
it cannot observe later copied sub-SCIPs or identify the exact causes of
those complete-run changes. The new private marker and public depth guard
remove that unobserved deployment scope whether or not it contributed to
the first result. No causal loss or performance improvement is asserted.

Exactly one standard repeat is planned to measure the new bounded
main-instance policy. This is a new candidate measurement, not a discarded
first result, a noise-selection rerun or a wrong-answer fix. All first-run
gains, losses and artifacts remain in use until a later written decision
states the role of each run; no supersession is assigned in advance.
The unchanged 55-member cohort prevents outcome-based additions or removals.

The coordinator has authorized preparing this plan. The feature author has
not pushed the new revision, changed a ready record or dispatched a workflow;
PR~2 currently retains the measured b056 head. Both fresh reviews are
approved, but a root-controlled head/body update and exact repeat
authorization remain pending. The packet is \texttt{ready:false}. The
planned workflow inputs are
\begin{verbatim}
solver=scip
candidate=feat/boolean-lowreach
base=baseline
set=full
time_limit=60
cand_opts=presolving/booleanlowreach/enabled=TRUE
\end{verbatim}
All other inputs retain protocol defaults, including 48 workers, stored
frozen-baseline reuse, no \path{fresh_base} and no \path{base_opts}.
No repeat ID, repeat result, final default recommendation or ledger outcome
is asserted here. The new measurement must be retained, investigated and
reported against its exact candidate SHA before the written decision.
The user requires the PR to remain unmerged.

\section{Limitations}

The main-instance policy uses SCIP's plugin-copy ownership and public depth
metadata. It is not process-wide uniqueness or provenance detection for
arbitrary manually rebuilt models. Recognition, arithmetic, row ownership,
point feasibility and cooperative-stop guards remain bounded and conservative.
The method is distinct from Discopt's broader graph factor-elimination
route and supplies no general constrained Boolean optimizer.

The first run provides measured gains for b056 and also retains unexplained
complete-run cutoff differences; the repeat's performance remains unknown.
Neither near-cap timing nor cohort exclusion establishes random noise.
Current-row bound authority and incumbent validation are separate, while
SCIP's ordinary numerical solve is not an independent formal exact-real
certificate. Both development sets have been seen. Each standard arm is
measured once, stored baseline results precede the candidate, between-run
variation is not calibrated by the self-comparison, and feature combinations
remain unmeasured. No local timing claim, default flip or merge is made.
'''
result=header+body+qualification+first+repeat
out=root/'main-only/chapter-draft.tex';out.write_text(result)
main=Path('/home/sgusev/worktrees/minlp-campaign-report/report/main.tex').read_text().split('\\begin{document}',1)[0]
(out.parent/'chapter-preview.tex').write_text(main+'\\begin{document}\n\\input{'+str(out)+'}\n\\end{document}\n')
print(out)
