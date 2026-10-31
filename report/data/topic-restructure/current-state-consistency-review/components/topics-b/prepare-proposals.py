from pathlib import Path
import subprocess,hashlib,json,re,difflib
W=Path('/home/sgusev/worktrees/minlp-campaign-report')
OUT=Path(__file__).parent
BASE='44591c27d4471dbb220201f92168cd4068d063b4'
before={};after={};changes=[];relocations=[];archives={};sources={}
def sha(b): return hashlib.sha256(b).hexdigest()
def load(p):
 if p not in before:
  b=subprocess.check_output(['git','show',BASE+':'+p],cwd=W);before[p]=b.decode();after[p]=before[p]
 return after[p]
def prov(feature):
 return 'report/provenance/'+('discopt-integer-aggregate-row' if feature=='scip-integer-aggregate-row' else feature)+'.tex'
def archive(source,block,reason,owner=None):
 feature=owner or Path(source).stem;target=prov(feature);load(target)
 archives.setdefault(target,[]).append(block)
 relocations.append({'source':source,'target':target,'block_sha256':sha(block.encode()),'block_bytes':len(block.encode()),'reason':reason,'labels':re.findall(r'\\label\{([^}]+)\}',block),'kind':'verbatim authored text'})
def repl(p,old,new,why,archive_old=False):
 t=load(p);assert t.count(old)==1,(p,old[:100],t.count(old));after[p]=t.replace(old,new,1)
 changes.append({'path':p,'before':old,'after':new,'reason':why})
 if archive_old: archive(p,old,why)
def qualify(f,start,end=None):
 p='report/features/'+f+'.tex';t=load(p);a=t.index(start);b=t.index(end,a) if end else len(t);block=t[a:b]
 link='Detailed original-source commands, fixtures and review history are retained in\n\\hyperref[app:'+f+']{the source-qualification appendix}.\n\n'
 if not end:
  link=('\\subsection{Current qualification}\n\nThe current AB5 source has renewed local qualification and two independent\nwhole-feature reviews, including GPT \\texttt{gpt-6.1-sol}, bound to its\nexact measurement packet. Local activation and disabled-feature agreement\nare qualification evidence, not server timing or activation claims.\n'+link)
 repl(p,block,link,'Move the original a767 qualification out of the current implementation exposition.')
 archive(p,block,'Exact-byte relocation of original-source qualification.')
qualify('scip-integer-quadratic',r'\subsection{Original a767 local checks and review}',r'\subsection{Renewed AB5 qualification and measurement}')
qualify('scip-matching-certificate',r'\subsection{Original a767 local tests}',r'\subsection{Renewed AB5 qualification and measurement}')
qualify('scip-diagonal-attainment',r'\subsection{Original a767 local qualification}',r'\subsection{Renewed AB5 qualification and measurement}')
qualify('scip-finite-log-images',r'\subsection{Original a767 local tests and independent reviews}',r'\subsection{Renewed AB5 qualification}')
qualify('scip-finite-energy-cover',r'\subsection{Original a767 local qualification}',r'\subsection{Renewed AB5 qualification and measurement}')
qualify('scip-integer-aggregate-row',r'\subsection{Original feature qualification on a767}',r'\subsection{Original source census and measurement boundary}')
qualify('scip-finite-fibers',r'\subsection{Original feature qualification on a767}',r'\subsection{Limitations}')
qualify('scip-integer-energy',r'\subsection{Original feature qualification on a767}')
for f in ['scip-integer-quadratic','scip-matching-certificate','scip-diagonal-attainment','scip-finite-energy-cover']:
 repl('report/features/'+f+'.tex',r'\subsection{Renewed AB5 qualification and measurement}',r'\subsection{Current qualification and measurement}','Use a current-state heading.')
repl('report/features/scip-finite-log-images.tex',r'\subsection{Renewed AB5 qualification}',r'\subsection{Current qualification}','Use a current-state heading.')

# The immutable detailed evidence files remain at their original paths. Only
# their include sites move, exactly once, into the existing provenance owner.
rows=json.loads(load('report/data/campaign-decisions/measured-decisions.json'));latest={r['feature']:r for r in rows}
T=['integer-quadratic','integer-energy','integer-aggregate-row','finite-energy-cover','diagonal-attainment','finite-fibers','finite-log-images','matching-certificate']
reason={
'integer-quadratic':r'''ON explicitly overrides the numerical OFF default: the full ratio remains strictly above the unchanged 1.01 guard. The fifteen already-solved targets save 22.48 rounded seconds in total and nine positive node counts become zero; two were already zero and four remain positive. This family benefit is weighed against the full-set decline, slower common-finished time and every adverse result. No full-library net-time win is established.''',
'integer-energy':r'''ON agrees with the accepted protocol default after the bounded baseline-level explanation of both proof losses. The six-case view gains two zero-node infeasibility finishes: \path{ball_mk4_10} is reference-verified, while \path{ball_mk4_15} remains externally \texttt{UNVERIFIED}. The independent original-row proof does not change that benchmark class. Full verified solves change from 798 to 797 and one unverified finish is added; the total finished count is unchanged.''',
'integer-aggregate-row':r'''OFF agrees with the numerical default. Neither the full set nor the unchanged 848-name exposure screen shows a completion gain or aggregate timing benefit. The eight-counter refusal removes provably unproductive preparation, but this measurement does not isolate its elapsed effect or establish a solver-speed improvement.''',
'finite-energy-cover':r'''OFF agrees with the numerical default. Both \path{ball_mk2_10} and \path{ball_mk2_30} retain objective and bound zero at 0.03 rounded seconds, while nodes fall from one to zero. The two-case timing ratios are exactly one: this is a node reduction, not a timing gain or new finish. The unexplained clear loss on \path{pedigree_ex485} weighs against enabling the method.''',
'diagonal-attainment':r'''OFF agrees with the numerical default. The singleton \path{nvs09} improves from 0.11 to 0.06 rounded seconds and from 37 nodes to zero, but gains no completion. Its two finite objective/bound tuples differ slightly and both satisfy the reference tolerance; identical points are not claimed. The unexplained clear loss on \path{crudeoil_lee3_05} and adverse full-set results outweigh this small individual saving.''',
'finite-fibers':r'''OFF agrees with the numerical default. The original 192-case cohort retains all 149 finishes, but its ratio does not clear 0.98 and the full ratio exceeds 1.01. The three gear cases still save 15.19 rounded seconds in total, with nodes changing from 14765/14756/14866 to 0/1/0. These are benefits on already-finished cases, not a new favorable cohort or additional completions.''',
'finite-log-images':r'''OFF agrees with the numerical default. All five declared cases retain their status, objective, bound and nodes, with a timing ratio above one and no new completion. This nonempty five-case view is distinct from Discopt's empty cohort; it contains no paired-limit quality rows.''',
'matching-certificate':r'''OFF agrees with the numerical default. The nine-case declaration retains five solved and four limited cases, with unchanged objective/bound/node tuples on the solved five and no demonstrated timing benefit. All four limited cases keep incumbents but weaken bounds. For \path{hadamard_6}, the upper bound rises from 95.8839211330186 to 105.824561403509 while incumbent 4 remains; references 9 and 25 do not establish a known exact optimum. The source count-cap condition and its limitation on the full Hadamard cube are explained in the joint discussion.'''
}
def num(x): return 'N/A' if x is None else f'{x:.6f}'
def paths(xs): return ', '.join(r'\path{'+x+'}' for x in xs)
for t in T:
 f='scip-'+t;p='report/results/'+f+'.tex';r=latest[f];text=load(p)
 includes=re.findall(r'\\input\{([^}]+)\}',text)
 # The aggregate source-status input is audit/history, not a different data source.
 moved=[]
 for ip in includes:
  if '/decision-evidence/' in ip:
   exact=r'\input{'+ip+'}'
   if ip.endswith('/results') or ip.endswith('/source-status'):
    moved.append(exact)
    src='report/'+ip+'.tex';load(src);sources[src]=sha(before[src].encode())
 result_ip=next(ip for ip in includes if ip.endswith('/results'))
 evidence=before['report/'+result_ip+'.tex']
 costs=[]
 for c in re.findall(r'\\input\{([^}]*cost[^}]*)\}',evidence):
  cp='report/'+c+'.tex';load(cp);sources[cp]=sha(before[cp].encode())
  costtext=before[cp]
  for line in costtext.splitlines():
   if line.startswith(r'\path{'):
    fields=[q.strip() for q in line.split('&')]
    name=re.search(r'\\path\{([^}]+)\}',fields[0]).group(1)
    # Older fibers table has no class column; all other current tables do.
    delta=fields[3] if t=='finite-fibers' else fields[4]
    costs.append((name,delta))
 a=r['adverse_retention'];F=r['full'];A=r['affected']
 summary=r'\subsection{SCIP: current measured result}'+'\n\n'
 summary+=('Run \\href{https://github.com/sergey-gusev94/minlp-bench/actions/runs/'+r['run']+'}{'+r['run']+'}\nmeasures \\path{'+r['candidate']+'} against corrected baseline\n\\path{'+r['baseline']+'}, with\n'+', '.join(r'\path{'+k+'='+v+'}' for k,v in r['candidate_options'].items())+'.\n')
 summary+=('The full set has 1609 instances, a 60-second limit, 24 workers, automatic\nCPU placement and 16,000\\,MB under harness \\path{25583189}; BASE options\nare empty. All actual BASE records match the corrected baseline self\n\\path{40779254550}, which supplies the reused BASE and matching noise.\nThe branch switch remains false and the PR unmerged.\n\n')
 summary+=reason[t]+'\n\n'
 summary+=(f'Full finishes change ${F["finished"]["base"]}\\to{F["finished"]["cand"]}$; full and common-finished SGM ratios\nare ${num(F["sgm_ratio"])}$ and ${num(F["both_finished_sgm_ratio"])}$. The unchanged\nprospective {A["instances"]}-case view changes ${A["finished"]["base"]}\\to{A["finished"]["cand"]}$; its full/common\nratios are ${num(A["sgm_ratio"])}$ and ${num(A["both_finished_sgm_ratio"])}$.\n')
 if t=='diagonal-attainment': summary+='Those singleton ratios describe the individual case, not a meaningful aggregate threshold.\n'
 else: summary+='The declaration includes refusals and recognition overhead; it is not an activation list.\n'
 if t in ['integer-quadratic','finite-energy-cover','diagonal-attainment','finite-log-images']:
  summary+='The declared cohort has no paired-limit rows, so its quality means are N/A.\n'
 summary+='\n'
 clear=[x for x in F['lost'] if x not in F['borderline_flips']]
 if F['gained']: summary+='The gained completions are '+paths(F['gained'])+'. '
 if clear: summary+='The clear loss is '+paths(clear)+'. '
 summary+='The borderline proof losses are \\path{blend480} and \\path{fo8}.\n'
 summary+='The unchanged-source control-1 comparison repeats their classes without\nidentifying a unique cause or removing either loss. '
 if clear: summary+='It does not reproduce the clear loss. '
 summary+='The current discussion retains their scalar and node context.\n\n'
 summary+='All uncapped wall increases above five seconds remain: '+ '; '.join(r'\path{'+name+'} ($+'+delta+'$\\,s)' for name,delta in costs)+'.\n'
 summary+='None also exceeds twice its BASE time. Matching classes or counters do not\nexplain or waive these costs.\n\n'
 q=r['paired_limit_quality']
 summary+=(f'Paired-limit evidence retains {a["directional_union"]} adverse cases: {a["worse_incumbents"]} worse\nincumbents and {a["weaker_bounds"]} weaker bounds, with {a["overlap"]} overlaps. The\nbetter incumbent and bound directions number {q["incumbent_change"]["better"]} and {q["bound_change"]["better"]}, respectively;\nall three full mean gaps worsen. Individual deficits are not\nerased by these means or positive observations. Parsed incumbent and\nfinite-bound availability within paired limits is unchanged. The same four\ninherited wrong flags and seven errors remain individually qualified;\nrecorded consistency is not a fresh original-point replay or global\ncorrectness proof.\n\n')
 if t=='finite-energy-cover':
  summary+=('This run has the same five watchdog names in both arms, no new kill name\nand no unmatched retained startup frame. Both 25k and 70k return normally.\nSix startup-rejection frames match the self records; none is a final accepted\npoint or certificate. Its inherited process limits remain real limitations.\n\n')
 else:
  summary+=('The new \\path{acopf_caseactivsg25k_qcqp} watchdog kill is absent from both\naccepted self kill sets and loses final status/nodes. Its cause remains\nunknown. The stored startup candidate was rejected before presolving, not\naccepted as a final point or certificate. The initial UNRESOLVED screen and\nindividual process dispositions remain distinct from final recorded-DATA\nacceptance; no prior kill or control observation supplies a waiver.\n\n')
 summary+=('The complete prospective-case tables, full loss/cost and quality rows,\nprocess frames and audit receipts are retained in\n\\hyperref[app:'+f+']{the measurement-evidence appendix}. Those details\nretain their exact source and observation roles. These isolated results\ndo not establish combined-feature performance or a unique runtime cause.\n')
 old='\n\n'.join(moved)
 # Move each actual include line rather than copying the immutable packet.
 for inc in moved:
  assert text.count(inc)==1
  text=text.replace(inc,'',1)
 target=prov(f);load(target)
 archives.setdefault(target,[]).append('\\subsection{Complete current measurement evidence}\n\n'+'\n\n'.join(moved))
 for inc in moved:
  relocations.append({'source':p,'target':target,'include':inc,'include_sha256':sha(inc.encode()),'kind':'include-site only; immutable data file stays at original path'})
 # Remove the now-redundant generic link immediately below the input.
 text=re.sub(r'\n\n\\hyperref\[app:'+re.escape(f)+r'\]\{[^}]+\}[^\n]*\n','\n',text,count=1)
 after[p]=summary+'\n'+text.lstrip()
 changes.append({'path':p,'before':before[p],'after':after[p],'reason':'Keep a self-contained current result in the topic; move full unchanged audit input sites once to provenance.'})

# Targeted scientific-prose reframing. Every operational guard and measured
# contrary observation remains; detailed revision stories move to provenance.
p='report/features/scip-integer-quadratic.tex'
a=load(p).index('The concrete motivation is a zero-scaled SUM chain')
b=load(p).index('\\subsection{Deployment and resource bounds}',a)
old=load(p)[a:b]
new=r'''Exact polynomial validity and native numerical witness validity are separate
requirements. A zero-scaled SUM chain with 30 multipliers $2^{40}$ has the
exact intermediate value $2^{1200}$ within the rational cap, yet its raw
chain and owning row trees can evaluate to \texttt{SCIP\_INVALID} at the
exactly correct point $x=2,e=0$. The current qualification refuses these
overflow examples and retains the finite $2^{300}$ control. This screen
preserves the native witness contract; it does not refute the exact
polynomial theorem or imply a wrong final optimum. Complete regression
and continuation evidence remains in
\hyperref[app:scip-integer-quadratic]{the source-qualification appendix}.

'''
repl(p,old,new,'Explain the final numerical requirement without the old producer narrative.',True)
repl(p,'The enabled callback now refuses proof work','The enabled callback refuses proof work','Use present implementation wording.')
repl(p,'The unchanged exact LDL/sphere kernel is byte-identical to b670.\nLimits remain','The exact LDL/sphere kernel has','Remove an obsolete implementation comparison.')
repl(p,'it is not a measured repair for the initial losses.','no measured repair of a loss is attributed to it.','Preserve the no-cause inference without a change-log phrase.')

p='report/features/scip-finite-energy-cover.tex'
a=load(p).index('The designated review found that an earlier active-variable scan')
b=load(p).index('Every answer must pass exact original-row/current-bound checks',a)
old=load(p)[a:b]
new=r'''A transformed-only aggregate owner in the fixed-variable list can carry a
restriction absent from the retained original rows. The implementation
therefore closes both active and fixed-variable lists and rejects every
untracked or aggregated owner, with separate local-domain and native-stop
guards. Full source-scope regression history remains in
\hyperref[app:scip-finite-energy-cover]{the source-qualification appendix}.

'''
repl(p,old,new,'State the current ownership requirement without how a review discovered it.',True)
a=load(p).index('A later numerical-consistency audit found')
b=load(p).index('The exact objective round trip certifies',a)
old=load(p)[a:b]
new=r'''Exact polynomial equality does not validate the retained original
expression's numerical attainer. The producer checks the original native
model before the current native model, submission or fixings. For example,
the source row $x^2-2x\leq-1$, $x\in[-2,2]\cap\mathbb Z$, permits only
$x=1$. A zero-scaled operand built from the exact-zero sum
$2^{59}+1-2^{59}-1$ followed by thirty factors of $2^{40}$ can evaluate
invalidly in binary64 even though its exact polynomial is zero. An
owner-preserving simplification can stabilize the current expression while
the original expression still fails its native point check. This producer
therefore refuses the fixing. The $2^{20}$ finite control passes both
checks and permits the fixing. The complete witness-validation regressions
remain in \hyperref[app:scip-finite-energy-cover]{the source-qualification
appendix}; they establish a numerical publication requirement, not a false
cover theorem or a demonstrated wrong final optimum.

'''
repl(p,old,new,'Explain original/current witness validation directly while retaining history in provenance.',True)

p='report/features/discopt-integer-aggregate-row.tex'
a=load(p).index('Review found and corrected two integration issues in an earlier candidate:')
b=load(p).index('\\subsection{Limitations}',a)
old=load(p)[a:b]
new=r'''The feature respects \texttt{presolve=False} and merges the complete bound
request, including public \texttt{**kwargs}. Both solve entrypoints charge
preprocessing to reported wall/Python time. Separate regressions cover
these integration requirements.

'''
repl(p,old,new,'State final public-option and timing contracts rather than earlier bugs.',True)

# Discussions keep all present results and causal qualifications, with audit
# identifiers and superseded experiment stories in their supporting appendix.
p='report/topics/discussion/integer-quadratic.tex'
repl(p,'scalars or points are not claimed for every target. Older native ON advice\nis historical and supplies no current recommendation by inheritance.','scalars or points are not claimed for every target.','Remove repeated decision-history narration.')
a=load(p).index('Active independent raw v2')
b=load(p).index('The retained four wrong flags',a)
old=load(p)[a:b]
repl(p,old,r'''The complete audit receipts and metadata corrections remain in
\hyperref[app:scip-integer-quadratic]{the measurement provenance}.
''','Move receipt-version correction details out of the scientific discussion.')
repl(p,'once; no replacement noise, adjusted score, independence or control-2\noutcome is inferred.','once; this descriptive context supplies no replacement noise, adjusted\nscore or independent repeated observation.','State the actual reference role without unused-control timing language.')

p='report/topics/discussion/integer-energy.tex'
repl(p,'Earlier source epochs and advice remain history, both switches stay off,\nand both PRs remain unmerged. No combined-feature effect is measured.','Both switches stay off and both PRs remain unmerged. No combined-feature\neffect is measured.','Keep present deployment and interaction limits without repeated history.')

p='report/topics/discussion/integer-aggregate-row.tex'
repl(p,'The root weighs','The OFF judgment weighs','Describe the scientific decision rather than an internal agent actor.')
a=load(p).index('Its own initial \\texttt{53e0af5a}')
b=load(p).index('Missing final status/nodes remain',a)
old=load(p)[a:b]
repl(p,old,r'''Its initial UNRESOLVED screen and individual author and independent
process dispositions retain separate roles. Final DATA acceptance establishes
saved consistency, not harmlessness, a unique cause or another run's waiver.
The full audit chain remains in
\hyperref[app:scip-integer-aggregate-row]{the measurement provenance}.
''','Keep the process qualification without a list of receipt hashes.')
repl(p,'counts once, and neither old a767/820 observations nor the prior e304\nmeasurement becomes current noise. No control-2 result is used by this\naccepted judgment.','counts once. This judgment uses the frozen self and stated control-1\ncomparison; other source epochs and comparisons do not replace that reference.','Keep the current reference role without obsolete source names or unused-control narration.')
a=load(p).index('The distinct\n\\href{data/scip-corrected-ab5d7f0d/scip-integer-aggregate-row/local/decision-evidence/accepted-final-packet-v1.json}')
b=load(p).index('The bounded current source/result assessment',a)
old=load(p)[a:b]
repl(p,old,r'''Earlier source-specific measurements, adverse records and proof corrections
remain separately linked in
\hyperref[app:scip-integer-aggregate-row]{the measurement provenance}.
They are not additional observations of this candidate or a causal old/new
comparison.

''','Keep predecessor records in supporting provenance rather than the current result.')
archive(p,old,'Detailed predecessor evidence retained outside current discussion.',owner='scip-integer-aggregate-row')

p='report/topics/discussion/finite-energy-cover.tex'
repl(p,'Both implementations are now recommended off','Both implementations are recommended off','Use current conclusion wording.')
repl(p,'are reproduced by current control 1. Historical Lee losses and controls\nbelong to older source/profile evidence and do not explain or waive this\ncurrent clear loss. Four uncapped elapsed increases exceed five seconds;','are reproduced by current control 1. The current clear loss remains\nunexplained and is not waived by other comparisons. Four uncapped elapsed\nincreases exceed five seconds;','Retain the current loss without an unrelated historical case narrative.')
repl(p,'context; TWO has ratio 1.0 in both, and cached BASE counts once. Neither\nreplacement noise, a control-2 outcome nor a causal explanation is inferred.','context; TWO has ratio 1.0 in both, and cached BASE counts once. This\ncomparison supplies neither replacement noise nor a causal explanation.','Remove unused-control narration.')

p='report/topics/discussion/diagonal-attainment.tex'
repl(p,'Its ON override is unchanged.','The recommendation retains that narrow tradeoff.','State the present judgment rather than change history.')
repl(p,'Thus current control does not reproduce this loss. Older 48-worker Lee\nlosses and their control reproduction belong to different source/profile\nhistory; they neither explain nor reclassify or waive this current clear\nloss. The two additional losses, \\path{blend480} and \\path{fo8}, are','Thus current control does not reproduce or explain the clear loss.\nThe two additional losses, \\path{blend480} and \\path{fo8}, are','Keep the current loss explanation without recounting the older experiment.')
repl(p,'Cached BASE counts once, and no control-2 outcome, replacement noise or\ncausal explanation is assumed.','Cached BASE counts once; this descriptive comparison supplies no\nreplacement noise or causal explanation.','Remove unused-control narration.')

p='report/topics/discussion/finite-fibers.tex'
repl(p,'source variant or experiment follows. The earlier native ON advice remains\nunchanged history. Both branch switches stay off, both PRs unmerged and\nfeature interactions unmeasured.','source variant or experiment follows. Both branch switches stay off,\nboth PRs remain unmerged and feature interactions are unmeasured.','Keep current advice without repeating the old decision.')

p='report/topics/discussion/finite-log-images.tex'
repl(p,'do not identify noise, inactivity or marginal feature cost. No control-2\noutcome, independence or replacement noise reference is assumed.','do not identify inactivity or marginal feature cost, create independent\nreplicates, or replace the frozen noise reference.','State actual evidence roles without an unused-control disclaimer.')

p='report/topics/discussion/matching-certificate.tex'
a=load(p).index('Initial screen \\texttt{dcabb36d}')
b=load(p).index('The stored startup candidate is rejected',a)
old=load(p)[a:b]
repl(p,old,r'''The initial UNRESOLVED screen and individual author and independent
process dispositions retain separate roles. Final DATA acceptance settles
saved consistency only; the full audit chain remains in
\hyperref[app:scip-matching-certificate]{the measurement provenance}.
''','Retain process-risk qualification without main-text receipt identifiers.')
repl(p,'1 is separate descriptive context. Cached BASE counts once. No replacement\nnoise, control-2 outcome or promotion of old a767/820 advice is inferred.','1 is separate descriptive context. Cached BASE counts once; this comparison\nsupplies no replacement noise or inherited recommendation.','State current reference roles without unused-control or old-source narrative.')

# Standardize the decision table: candidate identity is in the current setup.
p='report/results/scip-integer-aggregate-row.tex'
repl(p,'SCIP (AB5, a61) & OFF','SCIP (AB5) & OFF','Avoid a cryptic candidate prefix in the solver column.')
repl(p,'Current SCIP a61 OFF agrees with its default without override; its prior e304 source-specific advice remains linked support rather than current values.','SCIP OFF agrees with its numerical default without override.','Keep the current comparison caption focused on its result.')


# Discopt finite-log has the same audit-heavy include pattern, with its own
# 24-worker origin BASE and historical 48-worker noise reference kept distinct.
p='report/results/discopt-finite-log-images.tex'
inc=r'\input{data/discopt-finite-log-images/local/decision-evidence/results}'
t=load(p);assert t.count(inc)==1
sp='report/data/discopt-finite-log-images/local/decision-evidence/results.tex';load(sp);sources[sp]=sha(before[sp].encode())
summary=(OUT/'discopt-finite-log-summary.tex').read_text()
after[p]=summary
changes.append({'path':p,'before':t,'after':summary,'reason':'Keep a current self-contained result; move the unchanged audit include site once to its existing appendix.'})
target=prov('discopt-finite-log-images');load(target)
archives.setdefault(target,[]).append('\\subsection{Complete current measurement evidence}\n\n'+inc)
relocations.append({'source':p,'target':target,'include':inc,'include_sha256':sha(inc.encode()),'kind':'include-site only; immutable data file stays at original path'})

# Append moved text and unchanged include sites to the existing appendices.
for target,blocks in archives.items():
 text=load(target)
 addition='\n\n'
 if target=='report/provenance/discopt-integer-aggregate-row.tex':
  text=re.sub(r'^\\section\{[^\n]*\}',r'\\section{Integer aggregate-row cuts: source and measurement evidence}',text,count=1)
  dblocks=[b for b in blocks if b.startswith('Review found and corrected two integration issues')]
  blocks=[b for b in blocks if b not in dblocks]
  if dblocks:
   addition+='\\subsection{Discopt integration history}\n\n'+'\n\n'.join(dblocks)+'\n\n'
  addition+='\\subsection{SCIP source qualification and measurement evidence}\n\\label{app:scip-integer-aggregate-row}\n\n'
 else:
  addition+='\\subsection{Detailed source qualification and measurement evidence}\n\n'
 addition+='These records retain their exact source and execution scope. The topic\nstates the current method, qualification and accepted recommendation.\n\n'
 for block in blocks:
  if block in text: continue
  labels=re.findall(r'\\label\{([^}]+)\}',block)
  assert not set(labels).intersection(re.findall(r'\\label\{([^}]+)\}',text)),target
  addition+=block+'\n\n'
 after[target]=text+addition

files=[];patch=[]
for p,text in after.items():
 if text==before[p]: continue
 b=before[p].encode();a=text.encode();bp=OUT/'before'/p;ap=OUT/'proposed'/p
 bp.parent.mkdir(parents=True,exist_ok=True);ap.parent.mkdir(parents=True,exist_ok=True)
 bp.write_bytes(b);ap.write_bytes(a)
 files.append({'path':p,'before_sha256':sha(b),'after_sha256':sha(a),'before_bytes':len(b),'after_bytes':len(a)})
 patch.extend(difflib.unified_diff(before[p].splitlines(True),text.splitlines(True),fromfile='a/'+p,tofile='b/'+p))
(OUT/'proposed.patch').write_text(''.join(patch))
(OUT/'proposal.json').write_text(json.dumps({'kind':'External current-exposition proposal only; not applied','base_commit':BASE,'files':files,'changes':changes,'exact_relocations':relocations,'immutable_evidence_source_hashes':sources,'math_source_tests_metrics_remote_service_actions':False,'shared_worktree_writes':False},indent=2)+'\n')
print('changed',len(files),'replacements',len(changes),'relocations',len(relocations))
for f in files: print(f['path'],f['before_bytes'],'->',f['after_bytes'])
