from pathlib import Path
import collections,copy,difflib,hashlib,json,subprocess
O=Path(__file__).resolve().parent;B=O.parent;R=Path('/home/sgusev/worktrees/minlp-campaign-report');C='b88359fc660a6f595e92334c5240b6a87ca0bff8';P=O/'proposed';D=P/'report/data/three-component-ot02-ot04-jc04-b883'
def sha(d):return hashlib.sha256(d).hexdigest()
def put(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(d.encode()if isinstance(d,str)else d)
def js(p,d):put(p,json.dumps(d,indent=2,sort_keys=True)+'\n')
def git(*a):return subprocess.check_output(['git','--no-optional-locks','-C',str(R),*a])
leafs={'scip-ot02-source-r2-implementation':B/'native-pilots/scip-ot02-source-r2/implementation.tex','ot04-ray-normalization':B/'theory/quadratic-intersection-ray-normalization/tex/body.tex','jc04-centered-cost-strength':B/'diagnostics/jc04-centered-cost-strength/report.tex'}
for name,p in leafs.items():put(P/f'report/chapters/evidence/{name}.tex',p.read_bytes())
ot02=r'''
% Private proposal: append only after the complete immutable b883 owner prefix.
\section{2026-10-30: qualified SCIP source and queued unmeasured comparison}
\label{sec:ot02-source-r2-qualified-queue}
The preceding deferrals and false code-readiness flags are earlier packet
checkpoints, preserved with their exact scientific leaves. The published
proof/arithmetic gate at \path{3dbdf186668e3c7b9817c269116f9a3c5b1e0b79}
preceded this source continuation. SCIP now has qualified bounded
original direct-selector F1 source
\path{d0faf8be54bb91c75d730d9d933c6daedda9af68}, against corrected AB5
\path{ab5d7f0d7f94588f9112b5a2800e53da1a855bcf}, in unmerged
\href{https://github.com/sergey-gusev94/scip-dev/pull/33}{PR 33}.
The exact option is \texttt{presolving/nuclear/enabled=TRUE}, default FALSE.
Two fresh whole-source reviews C/D pass the same final target; initial A/B
FAILs, their complete target and all repairs remain evidence.
This supplies a global bound-only consequence, with no optimum, incumbent,
original feasible completion or speed result. Discopt remains independently
deferred; F2/F3, copied selectors and stronger burn-aware/eight-CW routes
remain outside this source qualification.

The native stored cap is $1.2020200000000016$
(\texttt{0x1.33b7952d234f3p+0}); the historical stronger eight-CW cap
$1.2009658132060967$ belongs to a separate route. The full source, exact
stored-dyadic, sign/objective, authority, resource, numerical, stage and
ownership contracts follow without editing the author bytes.
\begingroup
\setlength{\emergencystretch}{4em}
\let\otTwoSourceTexttt\texttt
\renewcommand{\texttt}[1]{\otTwoSourceTexttt{\seqsplit{#1}}}
\input{chapters/evidence/scip-ot02-source-r2-implementation}
\endgroup

\section{ROOT queue snapshot and remaining gates}
ROOT queued \href{https://github.com/sergey-gusev94/minlp-bench/actions/runs/41097288193}{run 41097288193}.
The supplied capture says \texttt{in\_progress}; this is a dated queue
observation, with performance UNMEASURED. No later status or result is
consumed here. The fixed prospective reporting cohort is the singleton
\texttt{nuclearva}, selected by authenticated complete bounded F1 structure.
Any other actual activation requires separate full-corpus accounting and
never retroactively expands that cohort. A singleton aggregate supplies no
broad speed claim.
The profile is full 1609, 60 seconds, 24 automatic workers, 16000 MB,
shift 1, empty BASE options and no fresh BASE, harness
\path{255831890a6a446257916e8f9e2df039976a9456}; corrected self
\texttt{40779254550} supplies cache/noise context. Actual resolved arm
artifacts, server activation and runtime closure remain future evidence.
Missing counters are unknown, never zero; physical accounting is not saved
solve work.

The original sealed author PR body and ROOT's before/after/readback/action
and clarification records remain distinct editorial history. ROOT's
24-file dispatch closure includes its own separately hashed seal. The
30-file independent preflight preserves its original map, including the
historical omission of two copied proof receipts; ROOT's additive closure
verifies both against immutable Git 3db without rewriting that map.
The complete physical evidence map and safe recovery instructions are in
\path{data/three-component-ot02-ot04-jc04-b883/README.md}.
Source-qualified dispatch may precede implementation-report publication
under ROOT's queue policy. Official DATA and final actual-report gates
still precede any accepted or published speed judgment. This existing OT02
append creates no family, measured topic, first admission, recommendation,
default or registry event, and transfers no theory/code/DATA permission.
'''
jc04=r'''
% Private proposal: append only after the complete immutable b883 owner prefix.
\section{2026-10-30: complete centered-cost diagnostic}
\label{sec:jc04-centered-cost-diagnostic-b883}
The fixed-source 8cb OFF decision above, without override, remains current,
including all four unexplained losses. This is the existing JC04 family.
The complete sealed offline diagnostic below preserves the original cubic
derivation, source/query and final-byte export contracts, all 1560 method
outcomes, costs, controls, improvement dispositions and adverse history.
It establishes a same-triple distinction: a centered row may cut a query
whose own two fixed rows hold. Both saved queries still violate other
fixed rows globally, and their raw LP residuals are nonzero. It therefore
establishes no full post-fixed-row nonredundancy, actual callback selection,
native centered acceptance or speed. Best unscaled slack need not give best
efficacy; finite-center rows can be weaker and a complete scan can cost more.

The later observation-only post-fixed acquisition is a pending external
ROOT gate, outside this completed diagnostic. No fresh acquisition or JC01
engineering output is consumed. Discopt's Rust LP-primal acquisition is
independently deferred. The literal graph/conditional graph/native JC01
boundary and all existing scientific leaves remain unchanged.
\begingroup
\setlength{\emergencystretch}{4em}
\small
\input{preamble/jc04-centered-layout}
\jcFourCenteredInput
\endgroup

The final seal records two fresh whole-final packet PASS reviews. Earlier
JC04 diagnostic round 1 passed with a nonblocking table-padding finding;
its exact bytes and reviews remain history, followed by corrected layout
and two new whole-final votes. Earlier failed scripts and native/source
reviews remain preserved as failures. None of these packet votes reviews
the actual integrated report. ROOT must apply contextually, build and read
the full actual report, obtain two NEW whole-actual PASS reviews and publish.
No accepted measurement, inventory family, recommendation or default event
is added by this diagnostic.
'''
ot04=r'''\chapter{OT04: Quadratic intersection ray normalization}
\label{ch:quadratic-intersection-ray-normalization}
This is the complete reviewed OT04 theory/source packet, with its author
body preserved byte for byte. Its historical 26/19 planning count and
\texttt{report\_integration\_pending=true} are packet checkpoints. One newly
completed family would yield 27 complete and 18 remaining only after ROOT's
actual-report gate. No native code or speed release follows.
All 136 original physical files, the complete failed first-round payload,
raw streams, companion archive, numerical/source/cost controls and both
final whole reviews remain recoverable through
\path{data/three-component-ot02-ot04-jc04-b883/README.md}.
The initial failed convergence hypotheses and sealing predicate remain
failed history; the corrected full development below includes selection
coverage, finite family and nonempty feasibility. The completion baseline
is existing Case4, and the 371 retained ray entries/four ratio passes
establish zero recovered native rows. AB5 intersection cuts remain disabled
by default; both solver ports remain independently deferred and
\texttt{ready\_for\_code=false}.
\begingroup
\setlength{\emergencystretch}{4em}
\let\otFourSourceTexttt\texttt
\renewcommand{\texttt}[1]{\otFourSourceTexttt{\seqsplit{#1}}}
\input{chapters/evidence/ot04-ray-normalization}
\endgroup
'''
appendmap={}
for name,body in [('nuclear-root-bounds',ot02),('shared-scalar-graphs',jc04)]:
 rel=f'report/chapters/{name}.tex';old=(R/rel).read_bytes();assert git('show',C+':'+rel)==old;new=old+body.encode();put(P/rel,new);put(O/'support/preimages'/rel,old);put(O/f'patches/{name}.append.tex',body);patch=''.join(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),fromfile='a/'+rel,tofile='b/'+rel));put(O/f'patches/{name}.patch',patch);appendmap[rel]={'preimage_sha256':sha(old),'preimage_bytes':len(old),'append_path':f'patches/{name}.append.tex','append_sha256':sha(body.encode()),'append_bytes':len(body.encode()),'postimage_sha256':sha(new),'postimage_bytes':len(new),'patch_path':f'patches/{name}.patch','guard':'Require exact whole preimage; append at EOF once. Abort if different or append label already exists.'}
put(P/'report/chapters/quadratic-intersection-ray-normalization.tex',ot04);js(O/'append-guards.json',appendmap)
# Complete immutable context. Never write a replacement current registry/main/status.
context=['report/main.tex','report/chapters/development-status.tex','report/chapters/theory-roadmap.tex','report/data/jc01-certificate-integration-636ec01/work-remaining.json','report/data/theory-roadmap/candidates.json','report/data/measured-topic-extension/tranche.json','report/data/jc01-certificate-integration-636ec01/publication-inputs.json']
contexts=[]
for rel in context:
 data=git('show',C+':'+rel);assert (R/rel).read_bytes()==data;put(O/'support/context'/rel,data);contexts.append({'path':rel,'commit':C,'bytes':len(data),'sha256':sha(data),'git_blob':git('rev-parse',C+':'+rel).decode().strip()})
js(O/'support/context-preimages.json',contexts)
w=json.loads((R/context[3]).read_bytes());road=json.loads((R/context[4]).read_bytes());tr=json.loads((R/context[5]).read_bytes());assert len(w['families'])==len(road['candidates'])==45
original={x['family']:x for x in w['families']};assert {x['id']for x in road['candidates']}==set(original)
entries={}
for family in ['OT04','OT02','JC04']:
 x=copy.deepcopy(original[family]);p=copy.deepcopy(x)
 if family=='OT04':
  p['full_report_theory_packet']=True;p['ports']={s:'reviewed_family_without_accepted_measurement'for s in ['discopt','scip']};p['report_leaf']={'path':'report/chapters/evidence/ot04-ray-normalization.tex','sha256':sha(leafs['ot04-ray-normalization'].read_bytes())}
  guidance={'scip':'Reviewed-deferred: default route disabled; ZERO recovered native rows; no implementation or speed permission.','discopt':'Reviewed-deferred: no authenticated matching frozen basis/ray/row consumer.'}
 elif family=='OT02':
  # Keep existing registry vocabulary separate from the proposed qualified code subcategory.
  p['ports']['scip']='source_qualified_unmeasured';guidance={'scip':'Qualified d0faf8be, unmerged PR33, run41097288193 queued UNMEASURED. No DATA or accepted first-port event.','discopt':'Retain independently reviewed-deferred status.'}
 else:guidance={'scip':'Retain accepted measured fixed-source OFF/no override; centered diagnostic is an unmeasured variant, not another port.','discopt':'Retain independent Rust LP-primal acquisition deferral.'}
 record={'action':'CONTEXTUAL_ENTRY_REPLACEMENT_PROPOSAL_ONLY','target_file':context[3],'target_file_preimage_sha256':sha((R/context[3]).read_bytes()),'entry_selector':{'family':family},'entry_preimage':x,'entry_preimage_canonical_sha256':sha(json.dumps(x,sort_keys=True,separators=(',',':')).encode()),'proposed_complete_entry':p,'contextual_guidance':guidance,'original_roadmap_entry':next(x for x in road['candidates']if x['id']==family),'root_actual_gate_required':True}
 js(O/f'guidance/{family}-family-entry.json',record);entries[family]=p
slots=[]
for x in w['families']:
 for solver,state in x['ports'].items():
  after=entries.get(x['family'],x)['ports'][solver];slots.append({'family':x['family'],'solver':solver,'published_state':state,'conditional_proposed_state':after})
counts=collections.Counter(x['conditional_proposed_state']for x in slots);assert counts=={'accepted_measured_OFF':5,'source_qualified_unmeasured':1,'reviewed_family_without_accepted_measurement':48,'family_theory_source_packet_not_completed_here':36}
js(O/'guidance/all45-families-90-slots.json',{'published_commit':C,'original_family_count':45,'published_completed_remaining':[26,19],'conditional_completed_remaining':[27,18],'condition':'ROOT full actual report gate; no new accepted measurement','counts':dict(counts),'per_solver':{s:dict(collections.Counter(x['conditional_proposed_state']for x in slots if x['solver']==s))for s in ['discopt','scip']},'slots':slots,'accepted_first_admissions':w['accepted_first_admissions'],'tranche_preimage':tr,'pending_context':{'existing_OT02':next(x for x in tr['pending']if x['topic_id']=='ot02-nuclear-root-bounds'),'proposed_OT02':{'topic_id':'ot02-nuclear-root-bounds','solvers':{'discopt':'deferred','scip':'qualified_unmeasured'}},'proposed_new_OT04':{'topic_id':'ot04-quadratic-intersection-ray-normalization','solvers':{'discopt':'deferred','scip':'deferred'}},'JC04':'Keep existing accepted fixed-source admission and Discopt pending entry. Centered diagnostic adds no second admission.'}})
put(O/'guidance/main-include-suggestion.tex',r'''% Context only. ROOT inserts exactly once before appendix in current main.tex.
% Require the bound main preimage or reconcile a later head. Do not overwrite main.
\include{chapters/quadratic-intersection-ray-normalization}
''')
# Previews compile only new components, using actual main class/font/margins/packages.
pre=r'''\documentclass[11pt,a4paper]{report}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage[margin=2.5cm]{geometry}
\usepackage{booktabs,array,amsmath,amssymb,seqsplit,longtable,fvextra}
\usepackage[obeyspaces,spaces]{xurl}
\usepackage[hidelinks]{hyperref}
\setlength{\emergencystretch}{4em}
\begin{document}
'''
for component,body in [('OT02',ot02),('OT04',ot04),('JC04',jc04)]:
 if component!='OT04':body=r'\chapter{'+component+r': private component preview}'+ '\n'+body
 put(O/f'preview/{component}.tex',pre+body+'\n\\end{document}\n')
js(O/'support/leaf-identity.json',{name:{'source':str(path),'destination':f'report/chapters/evidence/{name}.tex','bytes':len(path.read_bytes()),'sha256':sha(path.read_bytes())}for name,path in leafs.items()})
print('Prepared exact leaves, 2 guarded appends, OT04 wrapper, complete entry/context proposals and 3 previews.')
