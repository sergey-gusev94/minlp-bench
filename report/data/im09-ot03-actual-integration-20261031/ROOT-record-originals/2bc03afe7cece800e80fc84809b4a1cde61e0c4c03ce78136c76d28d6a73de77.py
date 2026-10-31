"""Fresh document packaging only; no scientific program execution."""
from pathlib import Path
import json,hashlib,shutil,re
O=Path('/home/sgusev/work/minlp-theory-speed-20261030/report-im09-ot03-proposal-20261031');P=O/'proposed/report'
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,s):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def dump(p,j):write(p,json.dumps(j,indent=2,ensure_ascii=False)+'\n')
normal=[]
for fam,topic,expected,size in [('im09','affine-norm-cycle-shortcut','84f8213b5df8dee7b5f8b7a970d3e98939f98cddf414e85fde6297acde0601a3',36846),('ot03','regional-augmented-lagrangian-floors','ac33b165299df69c1eab4dff386b27cd9280bf5818f9534627d55d76dced423b',24170)]:
 d=P/f'data/{fam}-{topic}';doc=(d/'packet/report-ready.tex').read_bytes();start=doc.index(b'\\maketitle')+len(b'\\maketitle');end=doc.rindex(b'\\end{document}');body=doc[start:end]
 assert len(body)==size and hashlib.sha256(body).hexdigest()==expected
 assert body==(d/'ROOT-intake/exact-article-body.tex').read_bytes()
 for n,data in [('prefix.tex',doc[:start]),('body.tex',body),('suffix.tex',doc[end:])]:
  p=d/'normalization'/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data)
 assert b''.join((d/'normalization'/n).read_bytes() for n in ['prefix.tex','body.tex','suffix.tex'])==doc
 normal.append({'family':fam.upper(),'standalone':str((d/'packet/report-ready.tex').relative_to(P)),'standalone_sha256':h(d/'packet/report-ready.tex'),'prefix_bytes':start,'body_bytes':len(body),'body_sha256':expected,'suffix_bytes':len(doc)-end,'exact_inverse':True,'scientific_token_changes':0,'body_rewrite':False,'namespace_method':'local runtime label and hypertarget prefix im09:' if fam=='im09' else 'locally scoped theorem/lemma/proposition aliases and R/PH/norm/id helpers'})
write(P/'chapters/im09-affine-norm-cycle-shortcut.tex',r'''\chapter{IM09: bounded affine-norm cycle certificates}
\label{chapter:im09-affine-norm-cycle-shortcut}
\section*{Current status and joined decision}
This is a private proposal against published report
\nolinkurl{5ede77e8a2be6f6df97e00109628b0e11da4b613}. ROOT accepted the bounded
IM09 intake after both independently complete scoped final reviews passed
the same final content manifest. Those passes remain distinct from the
preparatory opinions and earlier findings preserved in the evidence tree.
This proposal supplies no additional theory, SOURCE, DATA, performance or
baseline vote. Actual report application, affected review and publication
remain pending and belong to ROOT.

The one next-count comparison certifies the minimum reachable count only
under the complete exact cycle identities and free-fiber assumptions in
the article below. Extra restrictions can invalidate attainment; a
separately proved containment relaxation has weaker bound semantics.
Symbolic values, rational brackets and analytic attainment do not create
a native feasible point or an accepting consumer. Discopt and SCIP each
remain deferred: \nolinkurl{ready_for_code=false}; native speed is
unestablished. Each still needs its own complete native input/map, useful
safe consumer and inclusive cost/payoff decision. Both feature comparison
holds remain.

The article is reproduced byte for byte as a body leaf; only its 14 labels
and 14 hypertargets acquire the local \nolinkurl{im09:} namespace at use.
Its report/source identities and pending flags describe its capture time,
not this report base or an adoption. Its saved normal and optimized
results each contain 4,333 checks of the same fixtures; they are neither
two native measurements nor an additive count. Historical Addendum46
closure and the raw supplement remain absent. The new mathematics does
not authenticate reconstructed historical APIs. The historical memory
losses and reused-observation limits remain in the article.

\begingroup
\let\imnineOriginalLabel\label
\renewcommand{\label}[1]{\imnineOriginalLabel{im09:#1}}
\let\imnineOriginalHypertarget\hypertarget
\renewcommand{\hypertarget}[2]{\imnineOriginalHypertarget{im09:#1}{#2}}
\providecommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\input{data/im09-affine-norm-cycle-shortcut/normalization/body}
\endgroup

\section*{Evidence and remaining gates}
The complete 198-file original packet, both full final reviews, all failed
candidates and logs, and the complete bounded ROOT intake are retained as
inert data. The evidence index is
\href{data/im09-affine-norm-cycle-shortcut/EVIDENCE.md}{\nolinkurl{data/im09-affine-norm-cycle-shortcut/EVIDENCE.md}}.
The exact standalone article and invertible prefix/body/suffix are included.
The three external BT06/BT09 context originals are copied separately,
with their exact origin/hash resolver; they are not claimed to have been
inside the original IM09 archive and confer no imported proof or native
source authority.

Existing convex, Boolean, quadratic and conic routes remain the independent
solver baselines specified in the full article. Source admission, coefficient
expansion and bit growth, storage, refused matches, queries, directed
publication and requested output all count toward a later payoff decision.
No new native release, baseline move or implementation is proposed here.
''')
write(P/'chapters/ot03-regional-augmented-lagrangian-floors.tex',r'''\chapter{OT03: regional augmented-Lagrangian floors}
\label{chapter:ot03-regional-augmented-lagrangian-floors}
\section*{Current status and joined decision}
This is a private proposal against published report
\nolinkurl{5ede77e8a2be6f6df97e00109628b0e11da4b613}. ROOT accepted the bounded
OT03 intake after two independently complete scoped final reviews bound
core \nolinkurl{47d919c54abf1f4b3c940c85920534c696ffac855daf15f18dbc4a4ad6d4bf0b}.
The final candidate removes eight redundant dictionary-inequality tests;
all 42 substantive saved results remain unchanged. The original 50-check
candidate, rejections and review corrections remain preserved. This
proposal is document preparation, with no new inherited proof vote.

The quadratic floor is stronger than the same-anchor, same-enclosure
tangent. Simpler bounds dominate both new exact fixtures: the inherited
square-secant price dominates M1, and square-image propagation dominates
M2. No current nondominated native payoff is established. Discopt and SCIP
remain independently deferred, with \nolinkurl{ready_for_code=false} and
native speed unestablished. Full lifted coverage, exact split minimization,
error enclosures, owner/lineage validity and total cost remain required;
a generic pre-LP bound route does not establish a regional PHR consumer.
Both feature comparison holds remain. Mathematical correctness releases
none of these later source, consumer or payoff gates.

The full article body below is byte-exact. Its report identities and
pending flags are historical capture context. The 42 saved exact checks
are fixture evidence, not native measurements. The 3,848 historical
identity records include ten dispatch metadata files; they are not all
model solves. The bounded capture lacks the tight raw records and original
benchmark model bytes. Historical default-tolerance neutrality and the
separate tight-tolerance node evidence retain their original scope,
without rescore, a fresh DATA vote or a speed inference.

\begingroup
\newtheorem{imotthreetheorem}{Theorem}[chapter]
\newtheorem{imotthreeproposition}[imotthreetheorem]{Proposition}
\newtheorem{imotthreelemma}[imotthreetheorem]{Lemma}
\let\theorem\imotthreetheorem\let\endtheorem\endimotthreetheorem
\let\proposition\imotthreeproposition\let\endproposition\endimotthreeproposition
\let\lemma\imotthreelemma\let\endlemma\endimotthreelemma
\def\R{\mathbb R}
\def\PH{\Phi}
\def\norm#1{\left\lVert#1\right\rVert}
\def\id#1{\texttt{\detokenize{#1}}}
\input{data/ot03-regional-augmented-lagrangian-floors/normalization/body}
\endgroup

\section*{Complete solver-specific source and cost evidence}
The exact full \nolinkurl{source-cost.md} is linked in
\href{data/ot03-regional-augmented-lagrangian-floors/EVIDENCE.md}{\nolinkurl{data/ot03-regional-augmented-lagrangian-floors/EVIDENCE.md}}
and displayed below to retain every source anchor and independent solver
disposition. Its preparatory reviewer heading is original provenance,
not an additional final approval. Selected immutable source authenticity
does not qualify a complete native model, current regional consumer or
net payoff. The complete 4,041-file packet includes all original source,
input/history maps, rejected candidates, full reviews and bindings. The
complete bounded ROOT intake is included separately. All programs remain
inert evidence; no generic native replay is promised.

\input{data/ot03-regional-augmented-lagrangian-floors/source-cost-display}
''')
write(P/'data/ot03-regional-augmented-lagrangian-floors/source-cost-display.tex',r'''% Exact source-cost bytes displayed as text; no scientific token rewriting.
\VerbatimInput[breaklines=true,breakanywhere=true,fontsize=\small]{data/ot03-regional-augmented-lagrangian-floors/packet/source-cost.md}
''')
for fam,topic in [('im09','affine-norm-cycle-shortcut'),('ot03','regional-augmented-lagrangian-floors')]:
 d=P/f'data/{fam}-{topic}';write(d/'EVIDENCE.md',f'''# {fam.upper()} evidence

The complete original packet is in [packet](packet/). Its programs are inert data. The full standalone article is [report-ready.tex](packet/report-ready.tex); the body and exact prefix/suffix are in [normalization](normalization/). No article preamble is imported into the report.

The complete [bounded ROOT intake](ROOT-intake/) includes its full review, receipt, manifest, exact body and original audit metadata/code. Existing final reviews and failures remain at their original paths under packet/reviews and packet/history. The intake supplies no additional whole-theory, SOURCE, DATA or native release vote.

'''+('The three context-only originals missing from the original IM09 archive are copied separately in [context-originals](context-originals/), with an exact [resolver](context-originals/resolver.json). No theory or native source authority is imported from them.\n\nComplete solver dispositions: [Discopt](packet/discopt-disposition.md), [SCIP](packet/scip-disposition.md). Normal and optimized saved counts are each 4,333 on the same fixtures. Historical closure/raw and memory/observation caveats remain.\n' if fam=='im09' else 'Read the [complete source-cost evidence](packet/source-cost.md), also displayed verbatim in the chapter. Read the full [history map](packet/history-map.json), [source map](packet/inputs/source-map.json), and [improvement dispositions](packet/improvement-dispositions.json). The 3,848 historical records include ten dispatch metadata records. The 42 final saved checks are fixture evidence; tighter-tolerance raw files and original benchmark models are unavailable in this bounded capture.\n')+'\nBoth native ports remain ready_for_code=false. Speed is unestablished; actual application, affected review and publication remain with ROOT.\n')
dump(O/'body-normalization.json',{'bodies':normal,'scope':'Exact extraction only; local wrapper commands reconcile report names. No article preamble or scientific-token edits.'})
# Exact two-include common-base main postimage.
base=(O/'preimages/report/main.tex').read_bytes();anchor=b'\\include{chapters/bt11-dc02-dc02}\n';assert base.count(anchor)==1
addition=b'\\include{chapters/im09-affine-norm-cycle-shortcut}\n\\include{chapters/ot03-regional-augmented-lagrangian-floors}\n';(P/'main.tex').write_bytes(base.replace(anchor,anchor+addition))
# Full current families[] snapshot with only the two record replacements; counters are deliberately historical.
j=json.loads((O/'preimages/report/data/bt11-dc02-actual-integration-20261031/work-remaining.json').read_text());new=json.loads(json.dumps(j));replacements=[]
for x in new['families']:
 if x['family'] in ['IM09','OT03']:
  x['full_report_theory_packet']=True
  x['ports']={s:'reviewed_family_without_accepted_measurement' for s in ['discopt','scip']}
  replacements.append(x)
assert len(replacements)==2 and len(new['families'])==45
assert [a['family'] for a in new['families']]==[a['family'] for a in j['families']]
assert [a for a in new['families'] if a['family'] not in ['IM09','OT03']]==[a for a in j['families'] if a['family'] not in ['IM09','OT03']]
assert new['accepted_first_admissions']==j['accepted_first_admissions']
dump(O/'planning/families-snapshot-UNAPPLIED.json',new);dump(O/'planning/two-record-replacements-UNAPPLIED.json',replacements)
write(O/'planning/README.md','''# Unapplied family planning

These are proposals, not adoption. `families-snapshot-UNAPPLIED.json` preserves the current schema-2 snapshot with only the IM09 and OT03 records in families[] replaced. All other 43 records, family order, seven first admissions and every outside field are unchanged. Its outer counts/status remain the historical base and must not be mistaken for composed post-adoption totals. The two replacements are also supplied separately. The historical candidates[] schema is different and immutable.

ROOT should compose the current includes and planning after all private proposals finish. If only this pair is adopted from the bound 32-family base, use 34 complete / 11 remaining and 90 slots = 7 accepted OFF + 0 qualified + 61 other reviewed + 22 unreviewed. Discopt: 4 / 0 / 30 / 11; SCIP: 3 / 0 / 31 / 11.

If ROOT also adopts the separately assigned BT07/OT06 proposal, the four later adoptions mean 36 complete / 9 remaining and 90 slots = 7 + 0 + 65 + 18. Discopt: 4 / 0 / 32 / 9; SCIP: 3 / 0 / 33 / 9. That separate proposal is neither duplicated nor counted as currently integrated here.

Neither conditional plan is current adoption. Conditional slots are not promised PRs or additive gains. Main metadata stays 26 topics / 47 assessments / 13 ON / 34 OFF. Master stays 30 topics / 51 features / 69 matrix / 80 ledger. Seven first measurements plus one book successor remain unchanged. No README/count/registry/history/pin/judgment/ledger patch is supplied. Both native ports remain deferred with no new SOURCE/DATA approval or baseline release.
''')
# Combined private component uses exact actual preamble and only new chapters.
c=O/'component';c.mkdir();preamble=base[:base.index(b'\\begin{document}')]
write(c/'component.tex',preamble.decode()+r'''\begin{document}
\setcounter{chapter}{0}
\input{chapters/im09-affine-norm-cycle-shortcut}
\clearpage
\input{chapters/ot03-regional-augmented-lagrangian-floors}
\end{document}
''')
shutil.copytree(O/'preimages/report/preamble',c/'preamble');shutil.copytree(P/'chapters',c/'chapters');(c/'data').symlink_to('../proposed/report/data',target_is_directory=True)
print(json.dumps({'bodies':[x['body_bytes'] for x in normal],'combined_component':str(c),'only_two_family_records_changed':True}))
