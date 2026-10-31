from pathlib import Path
import json
r=Path('/home/sgusev/work/minlp-campaign/finite-log/scip')
meta=json.loads((r/'metadata.json').read_text())
local=json.loads((r/'local-results.json').read_text())
sha='29a1d63c6a33914dcf331485f641387f8dc0caea'
base='a767087e2e1cc3908eb4fbb9581b2336a9a4529b'
wt='/home/sgusev/worktrees/minlp-scip-finite-log'
pr=r'''Add a default-off native presolver for logarithms whose affine integer arguments have small finite images. It exposes those images through binary selectors and outward log tables while SCIP continues to solve the original constraints and objective. This is an implementation candidate; solver-speed qualification remains pending.

Baseline: `a767087e2e1cc3908eb4fbb9581b2336a9a4529b`.
Branch: `feat/finite-log-images`, created from the frozen baseline.
Reviewed commit: `29a1d63c6a33914dcf331485f641387f8dc0caea`.
Exact decision-run options: `presolving/finitelog/enabled=TRUE`.
Branch default: `FALSE`.

## Formulation and source authority

For `a(x)=c+sum a_i*x_i`, interpret stored binary64 coefficients exactly. With common dyadic denominator `D`, `A_i=D*a_i`, and `g=gcd |A_i|`, the integer image is `t=sum (A_i/g)*x_i` and `a=c+(g/D)*t`. Complete finite convolution computes `T`. With `m=min T`, introduce binary selectors satisfying `sum y_t=1` and `sum (A_i/g)*x_i-sum (t-m)*y_t=m`.

A new variable `l` retains the original equality `l=log(a(x))`. Certified table intervals give `sum L_t*y_t <= l <= sum U_t*y_t`. Every feasible source point extends with its actual selector and log value, and every extended point retains all original constraints and the objective. These are redundant graph formulations; SCIP retains incumbent and bound authority.

The log intervals use exact rational atanh series with 24 terms and the geometric tail `2*z^49/(49*(1-z^2))`, for `z=(r-1)/(r+1)` after normalization `a=2^k*r`, `1<=r<2`. The same series encloses `log(2)`. Binary64 table endpoints are compared back against exact dyadic values and moved outward when needed. This does not assume a libm logarithm error bound. The complete derivation is in `chapter-draft.tex` and `report-notes.md` in the campaign packet.

## Admission and implementation

Every row owned by SCIP's `nonlinear` handler must have affine-plus-constant-weighted-log syntax. Other constraint handlers are preserved untouched and may impose arbitrary constraints. Every log argument must use explicit binary/integer variable types; implied continuous variables refuse. The full independent argument box must have minimum at least 1.

Caps: 128 current variables and constraints; 8 distinct log expressions; 16 variables per argument; integer bounds of width at most 16 and magnitude at most `2^20`; normalized coefficient numerators at most `2^20`; dyadic denominator exponent at most 128; 2–32 image values; 2,048 source operations; recursion depth 64; and 8,192-bit rational numerators/denominators. Active pricing, active Benders, reoptimization, modifiable rows, unsupported syntax, nonpositive/tiny boxes and cap failures refuse before additions. Unsupported children are checked even under zero multipliers.

Planning completes before publication. Native stop checks run during source traversal, per log/image, during rational series, and before each bounded formulation. A started group finishes at most 33 new variables and five constraints; a stop prevents later groups. The disabled callback returns before source work. No-Boost builds retain the default-off parameter and explicitly reject an enable request. CMake and Makefile registrations are covered.

## Local checks actually run

Evidence directory: `/home/sgusev/work/minlp-campaign/finite-log/scip/`.

- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build.py`: incremental complete candidate executable, recompiling both changed production units and relinking unchanged frozen-baseline objects. This was not a fresh full-source build.
- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build_tests.py`, followed by `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 /home/sgusev/work/minlp-campaign/finite-log/scip/build/test --verbose`: all 16 committed Criterion regressions passed; memory checks passed.
- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/check_optional_builds.py`: supported C++14 production compilation, C++11 unavailable stub compilation, and its explicit-enable refusal regression passed. Normal and Boost-disabled CMake configurations succeeded. `make --dry-run all LPS=none EXPRINT=none GMP=false MPFR=false BOOST=false PAPILO=false EXACTSOLVE=false ZIMPL=false READLINE=false SYM=none TPI=none` succeeded and includes the new object.
- `python3 /home/sgusev/work/minlp-campaign/finite-log/scip/local_checks.py`: `nvs09`, `nvs18`, `nvs24` and `alan` each ran twice on the baseline and twice on the feature-off candidate. Settings: `lp/threads=1`, `parallel/maxnthreads=1`, `limits/nodes=20`, `limits/time=300`; the harness clean environment plus `BLIS_NUM_THREADS=1`. Status, objective, bound, nodes and LP-call/iteration counts matched exactly, and no time budget bound.
- The same script serialized the exact planned candidate options. Both synthetic affine-log targets activated and solved to the enumerated optima `3-3*log(10)` and `0`. The real `nvs09` model refused its unsupported product-power grammar.
- The author's arithmetic check passed 656 comparisons against 100-digit reference arithmetic. The two independent reviews added their own arithmetic and exhaustive original-model checks, recorded separately below.

Local results support no timing or solver-speed claim.

## Independent reviews

Both complete code, mathematics, source authority, build and local-evidence reviews approve the exact final commit:

- GPT `gpt-6.1-sol`: `review-gpt-6.1-sol.md`; final reruns include all 16 supported tests, the unavailable build check, 1,184 enclosures against 200-digit arithmetic, and 24 signed/dyadic two-coordinate models checked against exhaustive original objectives (14 activations).
- `/root/scip_boolean`, independent of this implementation: `review-independent.md`; private recompilation, 16 supported and one stub test, and 24 additional activating signed/dyadic models checked against complete integer enumeration. Separate small-slope stress checks remain numerical-tolerance checks.

## Affected subset declared before the decision run

Use the five-instance structural admission-candidate screen in `affected.txt`: models in `full` with at most 128 variables/constraints, logarithm as their only nonlinear operator, and at least one nonlinear declared integer/binary variable. The instances are `cvxnonsep_nsig20r`, `cvxnonsep_nsig30r`, `cvxnonsep_psig20r`, `cvxnonsep_psig30r`, and `cvxnonsep_psig40r`.

Native grammar, variable-type, positive-box, image and group checks can refuse members of this conservative subset. This list is not observed activation or selected performance. The chapter must show every listed instance and the full-set side effects.

## Decision and limitations

The required `full`, 60 s, 48-worker comparison against `baseline`, reusing its stored results and using the exact candidate options above, has not been started by this agent. No PR URL, run ID, performance decision or default promotion is asserted in this packet. The pull request must remain unmerged under the user's instruction.

The implementation intentionally excludes domain-hole and tiny-positive log arguments. Two frozen-baseline log issues are isolated under `baseline-issues/`; they are outside this admission scope and are not feature successes. No baseline tag was moved. Native solves remain floating point computations, and no exact-real global certificate is claimed. Feature interactions and end-to-end speed remain unmeasured.
'''
(r/'pr-body.md').write_text(pr)
chapter=r'''\chapter{Finite images of affine integer logarithms in SCIP}
\label{ch:scip-finite-log-images}

\begin{tabular}{@{}ll@{}}
\toprule
Solver & SCIP \\
State & Reviewed implementation; decision run pending \\
Branch & \path{feat/finite-log-images} \\
Baseline & \path{a767087e2e1cc3908eb4fbb9581b2336a9a4529b} \\
Reviewed commit & \path{29a1d63c6a33914dcf331485f641387f8dc0caea} \\
Switch & \path{presolving/finitelog/enabled=TRUE}; default \texttt{FALSE} \\
Pull request and run & Not published or started by this agent \\
\bottomrule
\end{tabular}

\section{Motivation and mathematics}

An affine expression of bounded integer variables can take far fewer values
than the number of coordinate assignments. Exposing that image gives SCIP
aggregate selector decisions and a bounded log graph formulation. The cost of
recognition and the additional variables must be judged by the protocol run.
This chapter makes no local solver-speed claim.

Consider a current transformed argument
\[
 a(x)=c+\sum_i a_i x_i,\qquad x_i\in\{l_i,\ldots,u_i\}.
\]
Stored binary64 coefficients are interpreted as exact dyadic rationals. Choose
a common power-of-two denominator $D$, put $A_i=Da_i$, and let
$g=\gcd_i|A_i|>0$. Then
\[
 t(x)=\sum_i(A_i/g)x_i\quad\hbox{is integer},\qquad
 a(x)=c+(g/D)t(x).
\]
Complete finite set convolution computes its image $T$ on the independent
boxes. Additional source constraints can remove image values and cannot add
new ones. Put $m=\min T$ and introduce binary selectors satisfying
\[
 \sum_{t\in T}y_t=1,\qquad
 \sum_i(A_i/g)x_i-\sum_{t\in T}(t-m)y_t=m.
\]
Every source integer point has its actual image selector. Under the stated
caps, integer sums have magnitude at most $16\,2^{40}=2^{44}$ and centered
image differences at most $2^{45}$. Coefficients and sides are therefore
exact binary64 integers and fit signed 64-bit storage.

Introduce $\ell$ and retain the exact original relation
$\ell=\log(a(x))$ as a nonlinear equality. Given rigorous intervals
$L_t\leq\log(c+(g/D)t)\leq U_t$, add
\[
 \sum_{t\in T}L_ty_t\leq\ell\leq\sum_{t\in T}U_ty_t.
\]
Every source feasible point extends with its unique selector and exact log
value. Conversely, all original constraints and the original objective are
retained. Projection preserves the mathematical feasible set and objective
for the captured current source. Other unchanged constraint handlers may
impose arbitrary restrictions without invalidating this redundancy. The
proof applies to either objective sense and either sign of a log weight.
SCIP retains incumbent and bound authority.

For log tables, normalize a positive rational as $a=2^k r$, $1\leq r<2$,
and set $z=(r-1)/(r+1)$. The positive atanh series gives, with $N=24$,
\[
 S_N=2\sum_{j=0}^{N-1}\frac{z^{2j+1}}{2j+1},\qquad
 0\leq\log(r)-S_N\leq
 \frac{2z^{2N+1}}{(2N+1)(1-z^2)}.
\]
Indeed, replace each remaining odd denominator by $2N+1$ and sum the
geometric series. The code's first omitted power is $z^{49}$. The same
formula at $z=1/3$ encloses $\log 2$. Add $k$ times that interval, reversing
endpoints when $k<0$. Finally compare converted binary64 endpoints with their
exact dyadic values and move them outward when necessary. This construction
uses rational arithmetic and has no libm logarithm accuracy assumption.
Repeated exact arguments share a per-execution cache.

\section{Implementation and guards}

The native implementation is \path{src/scip/presol_finitelog.cpp}, with default
plugin registration and both CMake and Makefile integration. The disabled
callback returns before source recognition. Boost headers are optional at
build time. A build without them retains the disabled parameter; requesting
\texttt{TRUE} reports the missing support, restores \texttt{FALSE}, and returns
\texttt{SCIP\_INVALIDCALL}.

Every current row owned by SCIP's \texttt{nonlinear} handler must be affine
plus constant-weighted logarithms of affine arguments. Other handlers remain
untouched and are not required to be affine. Each argument uses explicit
binary/integer types; implied continuous variables refuse. Every full argument
box must have minimum at least one. Unsupported operands are inspected before
zero-weight cancellation. Active pricing, Benders decomposition, reoptimization
and modifiable rows refuse.

The bounded implementation admits at most 128 current variables and
constraints, eight distinct logarithms and 16 coordinates per argument. Each
integer box has width at most 16 and absolute endpoints at most $2^{20}$;
normalized coefficient numerators have magnitude at most $2^{20}$ and the
common dyadic denominator exponent is at most 128. Each argument image has
2--32 values. Source work is capped at 2,048 operations, recursion depth at 64,
and rational numerators and denominators at 8,192 bits.

All source and arithmetic checks finish before publication. Stop checks run
during source traversal, log/image work, series terms and before installation.
A noticed stop before publication discards the batch. A started formulation
finishes at most 33 variables and five constraints; a stop between groups
retains only the already valid prefix. This is cooperative stopping, not
preemptive interruption inside a solver API call.

\section{Local tests and independent reviews}

Recorded commands and outputs are in
\path{/home/sgusev/work/minlp-campaign/finite-log/scip/manifest.json}.
The following commands were executed using the helper files in that directory:
\begin{quote}\small
\path{python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build.py}\\
\path{python3 /home/sgusev/work/minlp-campaign/finite-log/scip/build_tests.py}\\
\path{python3 /home/sgusev/work/minlp-campaign/finite-log/scip/check_optional_builds.py}\\
\path{python3 /home/sgusev/work/minlp-campaign/finite-log/scip/local_checks.py}
\end{quote}
The candidate executable was built incrementally: both changed production
translation units were recompiled, then linked with unchanged frozen-baseline
objects and dependencies. This was not a fresh full-source build. Normal and
Boost-disabled CMake configurations succeeded. Make's established
\texttt{all} dry-run target includes the new C++ object. Supported production
compiled under C++14 and the unavailable stub under C++11.

The committed Criterion suite was executed as
\begin{verbatim}
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
BLIS_NUM_THREADS=1 /home/sgusev/work/minlp-campaign/finite-log/\
scip/build/test --verbose
\end{verbatim}
All 16 supported tests passed, including source/type and cap refusals, both
objective senses, negative coefficients, weak implied integrality, active
pricing/Benders and an exhausted solve budget. Memory checks passed. The
separate unavailable-build enable-refusal test also passed.

For the off-check, \texttt{nvs09}, \texttt{nvs18}, \texttt{nvs24} and
\texttt{alan} each ran twice on the baseline and twice on the disabled
candidate. Settings were \path{lp/threads=1},
\path{parallel/maxnthreads=1}, \path{limits/nodes=20} and
\path{limits/time=300}. The harness clean environment additionally set
\path{BLIS_NUM_THREADS=1}. No time budget bound. Status, objective, bound,
node count and every reported LP-call/iteration count matched exactly.
The common values below are rounded for display; the JSON retains the
full comparisons.

\begin{center}\small
\begin{tabular}{@{}lrrr@{}}
\toprule
Instance & Nodes & Objective & Bound \\
\midrule
\texttt{nvs09} & 20 & $-43.134338$ & $-56.920453$ \\
\texttt{nvs18} & 20 & $-778.4$ & $-782.645550$ \\
\texttt{nvs24} & 20 & $-1031.6$ & $-1035.841878$ \\
\texttt{alan} & 1 & $2.925000$ & $2.925000$ \\
\bottomrule
\end{tabular}
\end{center}
The first three stopped at the node limit; \texttt{alan} was optimal.
The same helper serialized the exact candidate option string. Two synthetic
affine-log sources activated and solved to independently enumerated values
$3-3\log 10$ and zero. The real \texttt{nvs09} source refused its unsupported
product-power grammar. These local results establish activation and contracts,
not speed.

Both independent complete reviews approve commit
\path{29a1d63c6a33914dcf331485f641387f8dc0caea}.
GPT \texttt{gpt-6.1-sol}'s receipt is
\path{review-gpt-6.1-sol.md}; the second independent agent's receipt is
\path{review-independent.md}. The reviews recompiled the implementation and
checked code, source authority, mathematics, builds and local evidence.
Separate reviewer checks include 1,184 enclosures against 200-digit arithmetic
and two independently constructed 24-model exhaustive integer comparisons.
These are separate suites, not a unique combined test count. The author's
656 comparisons against 100-digit arithmetic are retained separately.

\section{Declared subset and decision run}

The prospective structural admission-candidate screen contains compact models
with at most 128 variables/constraints, logarithm as their only nonlinear
operator, and at least one nonlinear declared integer/binary variable. It gives
\texttt{cvxnonsep\_nsig20r}, \texttt{cvxnonsep\_nsig30r},
\texttt{cvxnonsep\_psig20r}, \texttt{cvxnonsep\_psig30r} and
\texttt{cvxnonsep\_psig40r}, recorded in \path{affected.txt}.
Additional native grammar, integer-box, positivity, image and group checks may
refuse these candidates. The subset is not observed activation or selected
performance. The decision chapter must report every listed instance and the
full-set side effects.

The required comparison is \texttt{full}, 60\,s and 48 workers against
\texttt{baseline}, reusing stored baseline results, with
\path{presolving/finitelog/enabled=TRUE} and all other inputs at protocol
defaults. It has not been started by this agent. No PR URL, run ID, performance
outcome, ledger decision or default promotion is asserted here. After the run,
the chapter needs its copied data, correctness/loss investigations, full and
subset tables, and the written protocol judgement. The user's instruction
keeps the PR unmerged.

\section{Limitations}

The implementation excludes domain holes and small-positive argument boxes.
Two frozen-baseline endpoint/domain and integer-log secant issues are retained
separately under \path{baseline-issues/}; the admitted source avoids them.
They are not feature successes, and no baseline tag has moved. Numeric SCIP
solutions and bounds are not formal exact-real global certificates. Recognition
cost, extra selector overhead, useful frequency and end-to-end speed remain
unmeasured. Feature combinations are untested. The development sets have been
seen, and the protocol's single-run and reused-baseline limitations remain.
'''
(r/'chapter-draft.tex').write_text(chapter)
commands=[
 {'cwd':wt,'command':f'python3 {r}/build.py','result':'incremental complete candidate executable built'},
 {'cwd':wt,'command':f'python3 {r}/build_tests.py','result':'committed Criterion executable built'},
 {'cwd':wt,'command':f'OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 {r}/build/test --verbose','result':'16 passed; zero failures/crashes; memory checks passed'},
 {'cwd':wt,'command':f'python3 {r}/check_optional_builds.py','result':'C++14 supported source and C++11 unavailable stub compile; unavailable-enable test passed'},
 {'cwd':wt,'command':f'/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cmake -S . -B {r}/cmake-check','result':'normal cached pinned-dependency configuration succeeded','log':str(r/'cmake-check.log')},
 {'cwd':wt,'command':f'/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cmake -S . -B {r}/no-boost-check -DCMAKE_BUILD_TYPE=Release -DCMAKE_C_COMPILER=/home/sgusev/minlp-bench-data/conda/scip-deps/bin/cc -DCMAKE_CXX_COMPILER=/home/sgusev/minlp-bench-data/conda/scip-deps/bin/c++ -DCMAKE_DISABLE_FIND_PACKAGE_Boost=TRUE -DPAPILO=OFF -DIPOPT=OFF -DZIMPL=OFF -DGMP=OFF -DMPFR=OFF -DREADLINE=OFF -DLPS=none -DSYM=none -DEXPRINT=none -DTPI=none','result':'Boost-disabled configuration succeeded','log':str(r/'no-boost-check.log')},
 {'cwd':wt,'command':'make --dry-run all LPS=none EXPRINT=none GMP=false MPFR=false BOOST=false PAPILO=false EXACTSOLVE=false ZIMPL=false READLINE=false SYM=none TPI=none','result':'succeeded; new C++ object included','log':str(r/'makefile-no-boost.log')},
 {'cwd':wt,'command':f'python3 {r}/local_checks.py','result':'four repeated baseline/off comparisons identical; two synthetic targets activate/correct; nvs09 grammar refusal','log':str(r/'local-checks.log')},
 {'cwd':wt,'command':f'{r}/build/arithmetic_check','result':'656 comparisons against 100-digit reference arithmetic passed','log':str(r/'arithmetic.log')}
]
common=[]
for name in ['nvs09','nvs18','nvs24','alan']:
 records=[x for x in local['records'] if x['name']==name and x['arm'] in ('base','cand')]
 assert len(records)==4
 keys=['status','objective','bound','nodes','lp']
 assert all(all(x[k]==records[0][k] for x in records) for k in keys)
 common.append({'instance':name,'repetitions_per_arm':2,'common_result':{k:records[0][k] for k in keys}})
manifest={
 'schema_version':1,'solver':'scip','feature':'finite-log-images','repository':'sergey-gusev94/scip-dev',
 'worktree':wt,'branch':'feat/finite-log-images','target_branch':'main','baseline':base,'commit':sha,
 'cand_opts':'presolving/finitelog/enabled=TRUE','default_off':True,
 'switch':{'name':'presolving/finitelog/enabled','default':False,'enabled_value':'TRUE'},
 'affected_file':str(r/'affected.txt'),'affected_instances':meta['affected_instances'],'affected_structure':meta['affected_structure'],
 'source_proof':{'chapter_draft':str(r/'chapter-draft.tex'),'notes':str(r/'report-notes.md'),'native_source':wt+'/src/scip/presol_finitelog.cpp','committed_tests':wt+'/tests/src/presol/finitelog.c'},
 'local_commands':commands,
 'local_results':{'supported_regressions':16,'unavailable_build_regressions':1,'author_100_digit_log_checks':656,'activation_records':[x for x in local['records'] if x['arm']=='on'],'incremental_build':True,'fresh_full_source_build_claimed':False},
 'off_checks':{'settings':{'lp/threads':1,'parallel/maxnthreads':1,'limits/nodes':20,'limits/time':300},'environment':'bench.clean_env plus BLIS_NUM_THREADS=1','time_budget_bound':False,'compared_fields':['status','objective','bound','nodes','LP calls and iterations'],'results':common,'evidence':str(r/'local-results.json')},
 'reviews':[{'reviewer':'GPT gpt-6.1-sol','reviewed_commit':sha,'verdict':'approved','receipt':str(r/'review-gpt-6.1-sol.md')},{'reviewer':'/root/scip_boolean, independent implementation reviewer','reviewed_commit':sha,'verdict':'accepted','receipt':str(r/'review-independent.md')}],
 'publication':{'pr_url':None,'decision_run':None,'merged':False,'actions_by_this_agent':'no push, publication or server run','decision':'pending protocol run'},
 'no_local_timing_claims':True,
 'limitations':['full argument boxes must have minimum at least one; domain holes and tiny-positive boxes refuse','optional Boost support required for explicit enable','arbitrary other unchanged handlers are retained; grammar checks apply only to nonlinear-handler rows','native SCIP solves are numerical, not formal exact-real certificates','actual full-set activation and speed remain unmeasured','feature combinations untested'],
 'baseline_issue_packet':str(r/'baseline-issues/README.md'),
 'artifacts':{'pr_body':str(r/'pr-body.md'),'manifest':str(r/'manifest.json'),'chapter_draft':str(r/'chapter-draft.tex')},
 'evidence_files':[str(r/x) for x in ['metadata.json','report-notes.md','affected.txt','affected_screen.py','tests.log','optional-builds.log','local-results.json','local-checks.log','arithmetic.log','review-gpt-6.1-sol.md','review-independent.md']],
 'packaging_status':'reviewed source frozen; publication and decision pending'
}
(r/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
# Packaging checks only; no build or solver is executed.
a=json.loads((r/'manifest.json').read_text())
assert a['commit']==sha and a['baseline']==base and len(sha)==len(base)==40
assert a['cand_opts']==local['cand_opts'] and a['default_off'] and a['publication']['merged'] is False
assert a['publication']['pr_url'] is None and a['publication']['decision_run'] is None
assert [x.strip() for x in (r/'affected.txt').read_text().splitlines() if x.strip()]==a['affected_instances']
for p in a['evidence_files']+[a['affected_file'],a['source_proof']['chapter_draft'],a['source_proof']['native_source'],a['source_proof']['committed_tests'],a['baseline_issue_packet'],a['artifacts']['pr_body']]:assert Path(p).exists(),p
for review in a['reviews']:
 text=Path(review['receipt']).read_text();assert sha in text and ('APPROVED' in text or 'ACCEPTED' in text)
for text in [(r/'pr-body.md').read_text(),chapter]:
 assert sha in text and base in text and a['cand_opts'] in text
 assert '<placeholder>' not in text
for env in ['tabular','quote','verbatim','center']:
 assert chapter.count('\\begin{'+env+'}')==chapter.count('\\end{'+env+'}')
assert chapter.count('\\[')==chapter.count('\\]')
print(json.dumps({'commit':sha,'artifacts':[str(r/x) for x in ['pr-body.md','manifest.json','chapter-draft.tex']],'packaging_checks':'passed; no solver/build/publication executed'},indent=2))
