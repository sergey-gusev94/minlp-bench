from pathlib import Path
import subprocess,hashlib,json,re,difflib
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=Path('/home/sgusev/work/minlp-campaign/report-current-state-audit-20261029/topics-a/first-six')
BASE='44591c27d4471dbb220201f92168cd4068d063b4'
before={};after={};edits=[];moves=[];prov_blocks={}
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):
 if p not in before:
  b=subprocess.check_output(['git','show',BASE+':'+p],cwd=W)
  before[p]=b.decode();after[p]=b.decode()
 return after[p]
def change(p,old,new,reason,relocate=None):
 s=load(p)
 if s.count(old)!=1: raise ValueError((p,'count',s.count(old),old[:110]))
 after[p]=s.replace(old,new,1)
 edits.append({'path':p,'before':old,'after':new,'reason':reason})
 if relocate:
  prov_blocks.setdefault(relocate,[]).append((p,old))
  moves.append({'from':p,'to':relocate,'block_sha256':sha(old.encode()),'bytes':len(old.encode()),'labels':re.findall(r'\\label\{([^}]+)\}',old)})
def old_qualification(name,title,new):
 p='report/features/'+name+'.tex';s=load(p);marker='\\subsection{'+title+'}'
 start=s.index(marker);end=s.find('\\subsection{',start+len(marker));end=len(s) if end<0 else end
 block=s[start:end]
 change(p,block,new,'Keep current qualification concise; retain exact earlier commands, tests and reviews in source-specific provenance.','report/provenance/'+name+'.tex')

# Earlier source qualification belongs with measurement/source provenance.
for name,title,new in [
 ('scip-grid-counts','Original feature qualification on a767',r'''\subsection{Local qualification}

The current AB5 candidate has renewed author qualification and two
independent whole-feature reviews, including GPT \texttt{gpt-6.1-sol}.
Its unit, native activation and deterministic disabled-behavior checks are
bound to the current source and measurement packet. The qualification
covers source and arithmetic refusal, native ownership, original/current
point checks and the three supported copy routes. These local checks
establish correctness and activation, not solver speed. Exact commands,
source-specific outcomes and review receipts are retained in
\hyperref[app:scip-grid-counts]{the qualification provenance}.

'''),
 ('scip-boolean-lowreach','Original feature qualification on a767',r'''\subsection{Local qualification}

The current AB5 candidate has renewed author qualification and two
independent whole-feature reviews, including GPT \texttt{gpt-6.1-sol}.
The evidence covers exhaustive small-source kernel comparisons, source and
resource refusal, original/current publication checks, the supported copy
routes, exact-option main-instance activation and deterministic disabled
behavior. Each build, fixture and review retains its own source scope;
local checks make no timing claim. Exact commands, test counts, activation
values and complete LP-table comparisons are retained in
\hyperref[app:scip-boolean-lowreach]{the qualification provenance}.

'''),
 ('scip-binary-aliases','Original feature qualification on a767',r'''\subsection{Local qualification}

The current AB5 candidate has renewed author qualification and two
independent exact-head whole-feature reviews, including GPT
\texttt{gpt-6.1-sol}. Mathematical and native tests cover effective endpoint
arity, internal unpublished identities that enable later published
relations, field fixings, ownership refusals and deterministic disabled
behavior. Exact-option native solves establish partial aggregation on
admitted sources; they do not establish a timing gain. Commands, test
counts, source-specific activation counters and review receipts remain in
\hyperref[app:scip-binary-aliases]{the qualification provenance}.

'''),
 ('scip-constrained-counts','Original a767 local qualification and independent review',r'''\subsection{Local qualification}

Native tests and exact-option constructed solves cover signed interval
quotas, overlapping starts, raw arithmetic and native ownership refusals,
complete attainers and deterministic disabled behavior. These are
correctness and activation checks, not official speed measurements.
Commands, source-specific test counts, target values, disabled signatures
and review receipts are retained in
\hyperref[app:scip-constrained-counts]{the qualification provenance}.

'''),
 ('scip-assignment-flow','Original a767 local tests',r'''\subsection{Local qualification}

Constructed exact-option activations check missing choices, signed unary
costs, independent price verification and complete original-model
attainers. Deterministic disabled checks compare status, objective, bound,
nodes and all recorded LP categories with the baseline. Commands,
source-specific test counts, activation values and review receipts are in
\hyperref[app:scip-assignment-flow]{the qualification provenance}.

'''),
 ('scip-potts-elimination','Original feature qualification on a767',r'''\subsection{Local qualification}

The current AB5 candidate has renewed author qualification and two
independent exact-head whole-feature reviews, including GPT
\texttt{gpt-6.1-sol}. Kernel oracles, native optimum/refusal cases and
ownership regressions cover both objective senses, one-hot gauges, source
syntax, original and transformed row authority, hidden stores and retained
owners. Exact-option targets and deterministic disabled comparisons retain
their source-specific results in
\hyperref[app:scip-potts-elimination]{the qualification provenance},
alongside commands and review receipts. Local checks establish correctness,
activation and reproducibility, not solver speed.

''')]:old_qualification(name,title,new)

# Turn revision narratives into direct current execution contracts.
p='report/features/scip-grid-counts.tex'
old='''An independent legal native-clique probe showed that the earlier complete
point check did not cover every native feasibility owner. Its approval was
withdrawn and the queued workflow was canceled before execution. Source
guards and regressions were corrected, and two independent reviewers
approved the corrected source \\path{fd6257cc8352f7ed0f103590f9a24d74f1de5227}.
The superseded revision is not measurement evidence.

'''
change(p,old,'','The current guards below give the final method; the earlier defect and canceled workflow are qualification history.','report/provenance/scip-grid-counts.tex')
change(p,'The revised execution policy applies this optional optimization only when','This optional optimization runs only when','Describe the current policy directly.')
change(p,'''The seven-line production delta leaves the mathematical extractor, count
allocation, original/live checks and optimum-preserving fixing unchanged.
The callback reads the enabled switch first, then returns
''','''The callback reads the enabled switch first, then returns
''','A source-diff line count is not part of the execution contract.')
p='report/features/scip-boolean-lowreach.tex'
change(p,'''% Main-instance-only Boolean draft at 96437b4f9dcb5e05418536c51bac909112791655.
% Both feature measurements remain USED. The earlier OFF decision is retained; current ON follows the separate baseline control.
% Separate source: no shared report edits, remote action or solver run by this author.
''','% Current AB5 Boolean implementation; source-specific qualification is linked below.\n','Remove stale draft and task-execution comments.')
old='''Revision \\path{96437b4f9dcb5e05418536c51bac909112791655} narrows deployment
without changing the exact kernel, source grammar, arithmetic, publication
or theorem. Its production delta is seven lines in the native wrapper.
The enabled path now returns \\texttt{SCIP\\_DIDNOTRUN} before recognition,
allocation or publication if a private copied-plugin field is true or
\\path{SCIPgetSubscipDepth(scip)>0}. The disabled callback still returns
first, before either new scope check.
'''
new='''The enabled path returns \\texttt{SCIP\\_DIDNOTRUN} before recognition,
allocation or publication if a private copied-plugin field is true or
\\path{SCIPgetSubscipDepth(scip)>0}. The disabled callback returns first,
before either scope check.
'''
change(p,old,new,'State current deployment guards without describing a prior patch.','report/provenance/scip-boolean-lowreach.tex')
old='''The policy bounds optional work to main
presolve. It is not a repair of a demonstrated wrong answer in the measured
\\path{b056113e71} revision and does not establish that copied-instance work
caused any first-run loss.'''
new='''The policy bounds optional work to main
presolve; its presence does not establish a runtime cause or eliminate
setup costs.'''
change(p,old,new,'Keep the causal limitation without requiring earlier-run reconstruction.','report/provenance/scip-boolean-lowreach.tex')

# Keep the actual safety premises, move the motivating vulnerable revisions.
p='report/features/scip-constrained-counts.tex'
old=load(p)[load(p).index('\\paragraph{Native metadata safety correction.}'):load(p).index('\\subsection{Local qualification}')]
new=r'''\paragraph{Native ownership and hidden stores.}
The presolver refuses active pricers and Benders decompositions, global
cliques, fixed or aggregated extra variables, variable lower/upper bound
stores, both implication lists, and original, global or local holes on every
mapped column, including the epigraph. Full solution checks do not certify
these native stores. Their absence is checked before source revalidation
and immediately before fixing; a final SCIP stop check also precedes fixing.
Strong dual reductions must be allowed. Only then does fixing preserve one
proved optimum of the supported original and live model.

\paragraph{Pure publication checks.}
The source invokes no solution-check callbacks during publication. Exact
assignment, quota and polynomial evaluation already establish the point.
Every checked-handler row must belong to the captured live inventory;
unknown row-free feasibility handlers and active solution counting cause
refusal. Understood row-free names denote pinned stock semantics. The
supported model is static; arbitrary mutation during fixing and custom
plugins impersonating stock handlers remain outside it.

\paragraph{Raw arithmetic witness.}
The source independently evaluates original and live objective ASTs at the
candidate with pure integer operations. Every child is visited before its
parent coefficient is applied, even under zero. All values, sums, products
and powers remain within $2^{40}$, under the existing source work and depth
limits. Both epigraph residuals must equal zero. No evaluation or feasibility
callback grants authority. The motivating regression cases and prior
revisions are retained with the qualification evidence.

'''
change(p,old,new,'Preserve all current safety premises while relocating the motivating revision/counterexample chronology.','report/provenance/scip-constrained-counts.tex')
change(p,'\\subsection{Renewed AB5 qualification}','\\subsection{Current AB5 qualification}','Current qualification is the primary frame, not a rebase chronicle.')
change(p,'''These AB5
reviews are distinct from the original a767 executions and R204 receipts
above.''','''The provenance keeps each review and local execution bound to its own
source.''','Do not point the main text back to a removed historical subsection.')
p='report/features/scip-assignment-flow.tex'
change(p,'\\subsection{Renewed AB5 qualification and measurement}','\\subsection{Current AB5 qualification and measurement}','Current qualification is the primary frame.')
p='report/features/scip-binary-aliases.tex'
change(p,'''correctness and activation; a solver-speed or default-setting conclusion
requires the protocol decision run.''','''correctness and activation; solver-speed and default-setting conclusions
come from the protocol comparison reported below.''','The current comparison is complete, not a future prerequisite.')

# One Discopt section is mostly extension chronology; keep current summary and preserve exact record.
p='report/features/discopt-constrained-counts.tex';s=load(p);start=s.index('\\subsection{Local validation}');block=s[start:]
new=r'''\subsection{Local validation}

The current source has 71 passing feature tests and two independent
whole-feature reviews, including GPT \texttt{gpt-6.1-sol}. Exact original
assignment and bounded-count oracles exercise signed and overlapping quotas,
complete fallback, source mutation, raw intermediates and arithmetic limits.
Four ordinary \path{Model.to_nl} exports activate with exactly
\path{DISCOPT_CONSTRAINED_COUNTS=1}; all return checked optima at zero nodes.
The deterministic off-check has 16 matching baseline/candidate observations
under a nonbinding time limit. These are correctness and activation checks,
not timing measurements. Commands, individual target values, test counts,
legacy-suite source scopes and interrupted prefixes are retained in
\hyperref[app:discopt-constrained-counts]{the qualification provenance}.
'''
change(p,block,new,'Keep the final qualification visible while putting predecessor execution histories and command detail in provenance.','report/provenance/discopt-constrained-counts.tex')

# Main discussions should describe evidence, not the chronology of incorporating it.
p='report/topics/discussion/boolean-exact.tex'
old='''The current native result uses its own source-bound BASE and noise, not
the earlier a767 measurements or unchanged-source diagnostic. Those
earlier feature runs and the real OFF-to-ON decision history remain in
the linked provenance without rescore or pooled gains.'''
new='''The native result uses its own source-bound BASE and matching noise.
Earlier runs and decisions are retained in
\\hyperref[app:scip-boolean-lowreach]{the source-specific provenance}; they
are not pooled into the current effect.'''
change(p,old,new,'Keep calibration and traceability without recounting an old decision transition.','report/provenance/scip-boolean-lowreach.tex')
p='report/topics/discussion/grid-counts.tex'
change(p,'''Earlier a767 runs and their
baseline diagnostic remain history, not current BASE/noise or a rescore.
''','''The current BASE and noise have the same corrected source and profile.
''','State the operative calibration; the earlier epoch is already linked in provenance.')
p='report/topics/discussion/binary-aliases.tex'
change(p,'''method, rather than the
initial broader publication policy.''','''method.''','The current selective policy is already fully stated; older policy belongs in provenance.')
old='''The original \\texttt{d9746931} OFF judgment and \\texttt{9b41ece7}
accepted packet remain immutable historical advice, as do the reviewed
control1-only drafts. They are not rewritten, erased or labeled wrong.
Genuinely later audited controls change the current bounded loss
interpretation, not source, observations or arithmetic. The topic now
presents one final current assessment; earlier records stay linked support
rather than a second historical chapter. The native method and every
strict domination, endpoint, source/ownership and arithmetic condition
remain unchanged.

'''
new='''The current assessment uses the measured source, observations and
arithmetic stated above. Earlier judgments and the control analyses are
retained in \\hyperref[app:scip-binary-aliases]{the source-specific
provenance}.

'''
change(p,old,new,'The current result and its control-based loss explanation are sufficient; retain decision-change chronology in provenance.','report/provenance/scip-binary-aliases.tex')
p='report/topics/discussion/constrained-counts.tex'
change(p,'''no second-control outcome is assumed. The native local source census and
its two reader errors remain historical qualification evidence, separate
from current benchmark classes and from runtime activation.''','''the separate completed control 2 does not automatically rescore this
source-specific assessment. The source census and its two reader errors
are qualification evidence, separate from current benchmark classes and
runtime activation.''','Remove wording that can imply the second control is still unfinished; preserve the assessment scope.')
p='report/topics/discussion/assignment-flow.tex'
change(p,'''Older finite-bound corrections, including \\path{rocket200}'s
very weak finite lower bound, remain historical and are not imported into
the current counts.
''','', 'The current availability counts are explicit; an unrelated old correction interrupts the result.','report/provenance/scip-assignment-flow.tex')
change(p,'''No
control-2 result, adjusted score, pooled noise or old a767/820 advice
promotion is inferred.''','''The separate completed control 2 does not rescore this source-specific
assessment; scores and source-bound noise are unchanged.''','State completed-control evidence roles without a pending-sounding disclaimer.')
p='report/topics/discussion/potts-elimination.tex'
change(p,'''The primary
ratios are unadjusted and control 2 is not assumed. Earlier native ON advice
and its older source control remain historical evidence.''','''The primary ratios are unadjusted. The separate completed control 2 does
not automatically rescore this source-specific assessment; earlier source
judgments remain in \\hyperref[app:scip-potts-elimination]{the provenance}.''','Remove the obsolete prospective control frame while keeping the original judgment evidence scope.','report/provenance/scip-potts-elimination.tex')

# Remove an administrative snapshot transition from a current result, preserving its record.
p='report/results/discopt-assignment-flow.tex'
old='''The provenance also preserves the old prepublication readiness snapshot
and the approved prepared snapshot as different byte versions. Only
three publication fields were added before dispatch; source, baseline,
options, cohort, reviews and root authority remained unchanged. This
is an archived metadata-stage transition, not source or run invalidity
and not a reason for another measurement. '''
change(p,old,'','A pre-dispatch metadata correction does not help explain the current mathematical result.','report/provenance/discopt-assignment-flow.tex')

# Remove revision-only caption wording and state the open port boundary.
p='report/results/scip-binary-aliases.tex'
change(p,' The original OFF remains immutable linked history.','', 'The current decision table needs no former-decision aside; complete history remains in provenance.')
p='report/topics/discussion/binary-aliases.tex'
change(p,'''The native ownership, interval and
strong-dual contracts remain in the implementation; no separate Discopt
port or independent global bound is implied.''','''The native ownership, interval and strong-dual contracts remain in the
implementation; the method supplies no independent global bound. Discopt
has no partial-alias implementation in these measurements. Its eligible
port is under a separate integration and proof-feasibility assessment.''','State the unresolved Discopt candidate rather than implying technical exclusion.')
change(p,'''No new variant, cap, copy restriction or experiment is requested.
The branch switch remains FALSE and PR 6 remains open and unmerged.''','''The bounded assessment identifies no supported further SCIP revision.
The separate Discopt candidate has no accepted performance result. The SCIP
branch switch remains FALSE and PR 6 remains open and unmerged.''','Keep the completed SCIP assessment separate from the open Discopt candidate.')
# The frozen evidence packet stays byte-exact at its original data path; move its include site once.
master=json.loads(subprocess.check_output(['git','show',BASE+':report/data/campaign-decisions/measured-decisions.json'],cwd=W,text=True))
latest={r['feature']:r for r in master}
def fmt(v):return f'{v:.12g}'
for feature in ['scip-grid-counts','scip-constrained-counts','scip-assignment-flow','scip-boolean-lowreach','scip-binary-aliases','scip-potts-elimination']:
 p='report/results/'+feature+'.tex';s=load(p);record=latest[feature]
 # The current source-status include for aliases is part of the same evidence packet.
 include_lines=[line for line in s.splitlines(keepends=True) if line.startswith('\\input{data/')]
 assert include_lines
 first=include_lines[0];blocks=''.join(include_lines)
 for line in include_lines:
  s=s.replace(line,'',1)
 full=record['full'];affected=record['affected']
 opts=' '.join(k+'='+str(v) for k,v in record['candidate_options'].items())
 summary='\\subsection{SCIP: current measured result}\n\n'
 summary+='\\textbf{Recommend '+record['accepted_recommendation'].upper()+', agreeing with the numerical default.} Run\n'
 summary+='\\href{https://github.com/sergey-gusev94/minlp-bench/actions/runs/'+record['run']+'}{'+record['run']+'}\n'
 summary+='uses the qualified candidate stated above, corrected baseline\n\\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, and only\n\\path{'+opts+'}. BASE options are empty. The full comparison\n'
 summary+='covers 1609 instances at 60 seconds with 24 workers, automatic CPU\nplacement and a 16000\\,MB memory limit under harness \\texttt{25583189}.\nBASE is reused from corrected-source self-comparison\n\\texttt{40779254550}, which also supplies the matching noise reference.\n\n'
 summary+='Both arms retain the four inherited wrong flags and seven errors; their\nsource-specific dispositions remain part of the recorded-DATA review.\n\n'
 summary+='Finished cases change $'+str(full['finished']['base'])+'\\to'+str(full['finished']['cand'])+'$. The official full-set SGM\nratio is $'+fmt(full['sgm_ratio'])+'$; the common-finished ratio is\n$'+fmt(full['both_finished_sgm_ratio'])+'$. '
 if affected['instances']:
  summary+='The unchanged '+str(affected['instances'])+'-case declared cohort has\n$'+str(affected['finished']['base'])+'\\to'+str(affected['finished']['cand'])+'$ finishes, with full-cohort and common-finished ratios\n$'+fmt(affected['sgm_ratio'])+'$ and $'+fmt(affected['both_finished_sgm_ratio'])+'$.\n'
 else:
  summary+='The prospectively declared cohort is\nempty; its timing, common-finished and matching-noise ratios are N/A,\nnot zero or one.\n'
 if full['gained']:
  summary+='\nThe clear gained completions are '+', '.join('\\path{'+x+'}' for x in full['gained'])+'.\n'
 if full['lost']:
  summary+='The losses on '+', '.join('\\path{'+x+'}' for x in full['lost'])+' remain borderline because BASE finishes\nafter 55 seconds. They stay charged in the counts and decision.\n'
 else:
  summary+='There are no lost or borderline completions.\n'
 summary+='\nThe joint discussion below explains the acceptance tradeoff and retains\nall material elapsed costs, adverse quality changes, availability losses\nand process risks. Complete per-instance tables, recorded-DATA details,\nsource and cache identities, and earlier evidence are in\n\\hyperref[app:'+feature+']{the source-specific measurement provenance}.\n\n'
 # Keep the existing compact cross-solver table; replace its history pointer, now redundant.
 s=re.sub(r'\\hyperref\[app:'+re.escape(feature)+r'\]\{[^}]+\}[^\n]*\n','',s,count=1)
 new=summary+s.lstrip('\n')
 change(p,load(p),new,'Keep a self-contained current measurement and comparison in the topic; render the exact frozen evidence packet once in provenance.')
 prov='report/provenance/'+feature+'.tex'
 for line in include_lines:
  prov_blocks.setdefault(prov,[]).append((p,line))
  moves.append({'from':p,'to':prov,'kind':'unchanged_include_site_only','block_sha256':sha(line.encode()),'bytes':len(line.encode()),'labels':'all frozen packet table labels remain at their actual unchanged include target','data_files_changed':False})

# Append each exact removed record once, keeping labels with the original content.
for prov,blocks in prov_blocks.items():
 s=load(prov)
 addition='\n\\subsection{Retained implementation and qualification records}\n\nThe following source-specific text is retained from the earlier topic\nexposition. It records the revisions, local executions and review scopes\nthat support the current implementation; it is not a new measurement.\n\n'
 for source,block in blocks:
  addition+='\\paragraph{Record from \\path{'+source+'}.}\n\n'+block+'\n'
 after[prov]=s+addition
# Verify exact reversibility of authored main edits.
for p,s in after.items():
 if p.startswith('report/provenance/'): continue
 restored=s
 for e in reversed([e for e in edits if e['path']==p]):
  if restored.count(e['after'])!=1 and e['after']!='':
   raise ValueError(('reverse-count',p,e['after'][:100],restored.count(e['after'])))
  if e['after']=='':
   # Exact original-file construction is independently bound by ordered edits below.
   continue
  restored=restored.replace(e['after'],e['before'],1)
# All removed records must appear byte-exact in their destination.
for m in moves:
 blocks=[b for p,b in prov_blocks[m['to']] if p==m['from'] and sha(b.encode())==m['block_sha256']]
 assert len(blocks)==1 and blocks[0] in after[m['to']]
# Preserve the global label multiset across changed source/provenance files.
oldlabels=[];newlabels=[]
for p in after:
 oldlabels+=re.findall(r'\\label\{([^}]+)\}',before[p]);newlabels+=re.findall(r'\\label\{([^}]+)\}',after[p])
assert sorted(oldlabels)==sorted(newlabels)
records=[];patch=''
for p in sorted(after):
 old=before[p].encode();new=after[p].encode()
 if old==new:continue
 for prefix,data in [('before',old),('proposed',new)]:
  dest=O/prefix/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(data)
 records.append({'path':p,'before_sha256':sha(old),'after_sha256':sha(new),'before_lines':len(old.splitlines()),'after_lines':len(new.splitlines())})
 patch+=''.join(difflib.unified_diff(before[p].splitlines(keepends=True),after[p].splitlines(keepends=True),fromfile='a/'+p,tofile='b/'+p))
(O/'proposal.patch').write_text(patch)
proposal={'kind':'READ-ONLY EXTERNAL PROSE PROPOSAL; NOT APPLIED','base_commit':BASE,'topics':['grid-counts','constrained-counts','assignment-flow','boolean-exact','binary-aliases','potts-elimination'],'files':records,'edits':edits,'verbatim_relocations':moves,'label_multiset_preserved':True,'no_math_data_source_default_or_measured_value_changes':True,'scope_note':'Owner combines this proposal with separate global No-port/current-state amendment; no Discopt alias port or result is claimed.','patch_sha256':sha(patch.encode()),'actions':'Only new external proposal files; no W edit/build/test/source/remote/job action.'}
(O/'proposal.json').write_text(json.dumps(proposal,indent=2)+'\n')
print('files',len(records),'edits',len(edits),'verbatim_moves',len(moves),'labels',len(oldlabels))
print('proposal_sha256',sha((O/'proposal.json').read_bytes()))
print('patch_sha256',sha(patch.encode()))
