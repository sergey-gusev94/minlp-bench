from pathlib import Path
import hashlib,json,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');D=B/'affine-observer-next-intake-20261031/root';T=B/'theory/discopt-certified-affine-correction';O=B/'diagnostics/discopt-root-transaction-observer';C=B/'affine-observer-next-intake-20261031/custody';N=R/'report/data/discopt-affine-observer-continuation-20261031';head='f3be14920181387a7ec71b1fa7ee6c6d3438bb25'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2)+'\n')
assert subprocess.check_output(['git','-C',str(R),'rev-parse','HEAD']).decode().strip()==head
assert not N.exists()
assert not subprocess.check_output(['git','-C',str(R),'diff','--cached','--name-only'])
pro=json.loads((B/'preserved-worktree.json').read_text())['files']
for n,v in pro.items():assert h(R/n)==v,n
cm=json.loads((C/'OUTPUT-MANIFEST.json').read_text());cf=cm['files'];pairs=list(cf.items()) if isinstance(cf,dict) else [(x['path'],x) for x in cf]
for n,v in pairs:assert h(C/n)==v['sha256'] and (C/n).stat().st_size==v['bytes'],n
assert h(C/'OUTPUT-MANIFEST.json')=='586dbd721f9558038993ac1062c2bfcecdf4ce1a4c2f7b0f303a6a7e42d3b8cc'
expected={n for n,v in pairs}|{'OUTPUT-MANIFEST.json','SEAL.json'};assert {p.name for p in C.iterdir() if p.is_file()}==expected
new=[];changes=[];bridges=[]
def create(path,data):
 p=R/path;assert not p.exists();p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);new.append(path)
def change(path,content,kind):
 p=R/path;before=p.read_bytes();assert before==subprocess.check_output(['git','-C',str(R),'show',head+':'+path]),path
 q=D/'preimages'/path;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
 if kind=='append':assert content.startswith(before)
 p.write_bytes(content);changes.append({'path':path,'kind':kind,'before_sha256':hashlib.sha256(before).hexdigest(),'after_sha256':h(p)})
for p in sorted(T.rglob('*')):
 if p.is_file():create(str((N/'readable/theory'/p.relative_to(T)).relative_to(R)),p.read_bytes())
for p in sorted(O.iterdir()):
 if p.is_file() and p.stat().st_size<=32*1024*1024:create(str((N/'readable/observer'/p.name).relative_to(R)),p.read_bytes())
for p in sorted((O/'reviews').rglob('*')):
 if p.is_file():create(str((N/'readable/observer/reviews'/p.relative_to(O/'reviews')).relative_to(R)),p.read_bytes())
for p in sorted((O/'source').rglob('*')):
 if p.is_file():create(str((N/'readable/observer/source'/p.relative_to(O/'source')).relative_to(R)),p.read_bytes())
for n in sorted(expected):
 p=N/'custody'/n;p.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(C/n,p);assert h(p)==h(C/n);new.append(str(p.relative_to(R)))
for name,src,label,heading in [
 ('discopt-certified-affine-correction-20261031',T/'report-theory.tex','sec:discopt-affine-correction-contract-20261031',r'\section{Bounded exact-source affine correction contract}'),
 ('discopt-root-transaction-observer-20261031',O/'report-ready.tex','sec:discopt-root-transaction-observer-20261031',r'\section{Source-bound diagnostic root observer and bounded warm probe}')]:
 data=src.read_bytes();needle=(heading+'\n').encode();assert data.count(needle)==1
 display=data.replace(needle,needle+('\\label{'+label+'}\n').encode());path='report/chapters/evidence/'+name+'.tex';create(path,display);bridges.append({'path':path,'source_sha256':h(src),'display_sha256':hashlib.sha256(display).hexdigest(),'delta':'Only a section label inserted immediately after its actual heading; complete original source remains under readable/.'})
append_theory=r'''

% Reviewed correction theory; exact earlier owner prefix retained.
The subsequent bounded correction contract follows. Its exact source form,
projection and refusal proofs address nonzero cancellation and unsafe inference
arithmetic as well as zero identities. Its conservative suspension policy may
reduce coverage and speed; whole-solve refusal alone does not qualify a successful
ordinary correction. Current ROOT context is in
Section~\ref{sec:root-affine-observer-continuation-20261031}.
\begingroup
\small\raggedright
\setlength{\emergencystretch}{5em}
\let\affineoriginaltexttt\texttt
\renewcommand{\texttt}[1]{\affineoriginaltexttt{\seqsplit{#1}}}
\input{chapters/evidence/discopt-certified-affine-correction-20261031}
\par\endgroup
'''
p='report/chapters/jc01-cardinality-anchors.tex';change(p,(R/p).read_bytes()+append_theory.encode(),'append')
append_observer=r'''

% Source-bound local observer continuation; old checkpoint remains exact.
The following later local diagnostic supplies an authentic LP-state and
warm-transaction interface. It does not change the installed baseline API or
qualify a production cut pilot. Its failed-build provenance, corrected accounting
and incomplete tracing remain explicit. ROOT's decision is in
Section~\ref{sec:root-affine-observer-continuation-20261031}.
\begingroup
\small\raggedright
\setlength{\emergencystretch}{5em}
\let\observeroriginaltexttt\texttt
\renewcommand{\texttt}[1]{\observeroriginaltexttt{\seqsplit{#1}}}
\input{chapters/evidence/discopt-root-transaction-observer-20261031}
\par\endgroup
'''
p='report/chapters/native-cheap-quadratic.tex';change(p,(R/p).read_bytes()+append_observer.encode(),'append')
context=r'''\section{Subsequent affine contract and root-LP diagnostic}
\label{sec:root-affine-observer-continuation-20261031}
ROOT accepts the bounded exact-source theory in
Section~\ref{sec:discopt-affine-correction-contract-20261031} and the source-bound
local diagnostic in Section~\ref{sec:discopt-root-transaction-observer-20261031}
within their stated scopes. Complete physical originals, failures, reviews,
build products and source archives are preserved under
\path{data/discopt-affine-observer-continuation-20261031/}; the split custody
transport retains directory entries and portable metadata beyond Git's support.
Earlier installed-API limitations remain dated evidence. Neither new packet
creates a theory family, assessment, SOURCE/DATA vote, speed judgment or baseline
transition. The registry and all old source-specific DATA/OFF advice stay exact;
no benchmark case is assigned a new cause or rescored.

\paragraph{Correction scope and availability.}
The reviewed design uses bounded checked rational extraction and exact export
or refusal, with call-local source views and exact-or-refuse inference.
Independent Python/native collectors and unsafe fallback paths are included.
The first design suspends unqualified consequential uses; this may reduce
coverage and speed. ROOT accepts that conservative design for separate
implementation qualification, without approving an automatic baseline change.
Whole-solve refusal alone is not successful ordinary correction qualification.
Meaningful ordinary solves, source/domain and result authority, safe fallback,
and explicit coverage/cost evidence remain necessary. The packet's pending
flags are its capture-time state; ROOT's actual integration record governs this
report application, while a later implementation release remains separate.

\paragraph{Observed consumer and procedural limits.}
The local observer captures actual post-OA state and delivers eight certified rows
per inspected source through the existing warm transaction. No material local
LP-objective strengthening was observed. A warm-owner transaction is established;
exclusive numerical warm-loop execution is not, because internal fallback
counters and per-candidate nonexport reasons were not traced. This is no
production activation or runtime improvement. The successful artifact has its
own source-bound fresh-build identity; it does not attest the historical
installed extension or server toolchain. Exact pre-build source bytes of the
failed compile were not separately retained and are not reconstructed.
ROOT accepts the successful final observation with that limitation. The
post-execution probe-accounting correction remains a correction, not evidence
of full advance reservation compliance.

The corrected diagnostic ledger is nine processes, eight solve reservations
(seven actual ordinary solves and one failed setup reservation), and 29 extra
top-level slots within the stated 12/8/32 limits. Automatic checkpoint
and internal LP work retain their separate recorded categories. These counts
are separate from earlier first-inference and 8/4/30 or 13/5/34 legacy totals;
no unlike native-access categories are added.

\paragraph{Next decision and review scope.}
The shared correctness correction has priority. This intake releases neither a
production cheap-cut pilot nor further native/tracing acquisition. Candidate and
actual warm/fallback tracing may clarify a later decision, but the observer must
first be rebuilt and requalified against accepted corrected source. Both
prospective production-feature comparison holds remain. Local theory, diagnosis
and separately authorized source repair may continue. Solver heads, baseline
tags, defaults and merge state are unchanged by this intake. Reviews cover the
changes and affected contracts/pages; prior reviews retain authority for
unchanged material. No repeated whole-report gate is introduced.
'''
create('report/chapters/evidence/root-affine-observer-context-20261031.tex',context.encode())
p='report/chapters/evidence/root-adoption-context-20261031.tex';change(p,(R/p).read_bytes()+b'\n\\input{chapters/evidence/root-affine-observer-context-20261031}\n','append')
p='report/chapters/development-status.tex';old=(R/p).read_bytes();needle=b'\\section{Accepted measurements and append-only history}'
addition=r'''The subsequent exact-source affine correction design and source-bound local
root observer are now documented in
Section~\ref{sec:root-affine-observer-continuation-20261031}. The design's
availability cost, the diagnostic's measured limits and the separate
implementation/baseline gates remain explicit; no count or advice changes.

'''.encode();assert old.count(needle)==1;change(p,old.replace(needle,addition+needle),'insert')
p='report/chapters/features.tex';old=(R/p).read_bytes();add=r'''

\paragraph{Later correctness and observer continuation.}
The bounded affine correction contract and authentic root-LP diagnostic are
recorded in Section~\ref{sec:root-affine-observer-continuation-20261031}.
They add no measured feature or speed recommendation. Both prospective
production-feature comparison holds and all old decisions remain unchanged.
'''.encode();change(p,old+add,'append')
p='report/README.md';change(p,(R/p).read_bytes()+b'\nThe later bounded affine correction contract and authentic root-LP observer continuation are preserved in `data/discopt-affine-observer-continuation-20261031/`. Their actual integration and scoped review are recorded separately there. They add no measured feature, speed judgment or baseline transition; both prospective feature-comparison holds remain.\n','append')
for n in ['intake-theory.py','theory-intake.json','root-dispositions.json']:
 create(str((N/'ROOT-controls'/n).relative_to(R)),(D/n).read_bytes())
for n,v in pro.items():assert h(R/n)==v,n
receipt={'schema':1,'antecedent':head,'status':'APPLIED_PENDING_ACTUAL_AFFECTED_REVIEW','changes':changes,'new_files':[{'path':n,'bytes':(R/n).stat().st_size,'sha256':h(R/n)} for n in new],'display_bridges':bridges,'custody_output_manifest_sha256':h(C/'OUTPUT-MANIFEST.json'),'protected_exact_UNSTAGED':len(pro),'unchanged_registry_advice_baselines_defaults_and_merges':True,'whole_report_rereview_required':False}
dump(D/'application.json',receipt);dump(N/'ROOT-controls/application.json',receipt);shutil.copy2(Path(__file__),N/'ROOT-controls'/Path(__file__).name)
print(json.dumps({'status':receipt['status'],'changes':len(changes),'new_files':len(new),'display_bridges':len(bridges)}))
