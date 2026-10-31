from pathlib import Path
import datetime,hashlib,json,re,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');O=R/'report/data/growth-cutoff-r2-integration'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
paths=set();transport=[]
def copy(src,rel,expected=None):
    dst=R/rel;assert not dst.exists(),rel
    assert expected is None or sha(src)==expected,src
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(rel);transport.append({'source':str(src),'destination':rel,'sha256':sha(src)})
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip();assert head=='a1b8f83307bad52aaf5e7d38bc55e3d28c5c2548'
prot=json.loads((B/'preserved-worktree.json').read_text())['files'];assert len(prot)==476 and all(sha(R/p)==h for p,h in prot.items())
modified=['report/main.tex','report/README.md','report/chapters/development-status.tex','report/data/measured-topic-extension/tranche.json','report/tools/measured_extension.py','report/tools/README.md']
preimages={p:sha(R/p) for p in modified}
# Full exact theory/source proposal.
P=B/'im06-bt12-report-proposal';ready=json.loads((P/'ready.json').read_text());assert sha(P/'packet-manifest.json')==ready['packet_manifest']['sha256']
packet=json.loads((P/'packet-manifest.json').read_text())['files']
for e in packet:assert sha(P/e['path'])==e['sha256'],e['path']
for e in json.loads((P/'application-manifest.json').read_text())['files']:copy(P/e['source'],e['destination'],e['sha256'])
for e in packet:
    if not e['path'].startswith('proposed/'):
        copy(P/e['path'],'report/data/im06-bt12-theory/proposal-support/'+e['path'],e['sha256'])
for name in ['packet-manifest.json','ready.json']:copy(P/name,'report/data/im06-bt12-theory/proposal-support/'+name)
im_includes=(P/'main-insertion.tex').read_text()
# Exact pending R2 additions, including both self-describing administrative files.
plan=json.loads((B/'report-batch-next/r2-preflight/publication-plan.json').read_text());assert len(plan['new_file_additions'])==190
for e in plan['new_file_additions']:copy(Path(e['source']),e['destination'],e['sha256'])
# Original proposal leaves remain independently recoverable after ROOT clarification.
root_edits=[]
for rel in ['report/data/pending-book-r2/pending-r2-results.tex','report/chapters/pending-book-r2.tex']:
    src=R/rel;archive='report/data/pending-book-r2/root-preserved-proposal/'+src.name;copy(src,archive)
    root_edits.append({'actual_path':rel,'original_sha256':sha(src),'original_bytes_published_at':archive})
p=R/'report/data/pending-book-r2/pending-r2-results.tex';s=p.read_text();old='No wrong/error flag establishes no new recorded solver-attributed wrong\nresult, not global correctness.';new='Neither arm has a recorded wrong/error flag; the scalar-reference audit\ndoes not establish global solver correctness.';assert old in s;s=s.replace(old,new);p.write_text(s)
p=R/'report/chapters/pending-book-r2.tex';s=p.read_text();needle='\\input{data/pending-book-r2/pending-r2-results}'
assert needle in s
s=s.replace(needle,'This chapter publishes the complete pending repaired-source observation.\nThe author component retains its dated proposal and pre-application language;\nROOT actual integration and publication are recorded separately. Official R2\nDATA acceptance and ROOT performance judgment remain pending. The computed\nOFF default is not an accepted R2 recommendation. Original R1 authority remains\nunchanged.\n\n'+needle);p.write_text(s)
for e in root_edits:e['actual_sha256']=sha(R/e['actual_path'])
# Reviewed SCIP source/build deferral, unchanged original author leaf.
P=B/'report-batch-next/scip-ot02-proposal';ready=json.loads((P/'ready.json').read_text());assert sha(P/'packet-manifest.json')==ready['packet_manifest']['sha256']
d=json.loads((P/'packet-manifest.json').read_text())['files'];items=d.items() if isinstance(d,dict) else [(e['path'],e) for e in d]
for rel,e in items:assert sha(P/rel)==(e['sha256'] if isinstance(e,dict) else e),rel
for name in ['application-manifest.json','publication-support-manifest.json']:
    for e in json.loads((P/name).read_text())['files']:copy(P/e['source'],e['destination'],e['sha256'])
for name in ['publication-support-manifest.json','packet-manifest.json','ready.json']:copy(P/name,'report/data/scip-ot02-native-deferral/proposal-support/'+name)
scip_includes=(P/'main-insertion.tex').read_text()
# ROOT supplemental mathematics; original deferral is preserved without rewrite.
supp=r'''\section{Conditional alternative: certify a proposed dual price}
\label{sec:ot02-validated-price}
The failed direct rational-backend reuse does not require exact knapsack
optimization in every future native cap evaluation. Assume the same fully
authenticated F1 source map and the already proved inequality
$\lambda_T\leq\max\{A^Tp:V^Tp=1,\ 0\leq p\leq c\}$, with finite
$c\geq0$. For any finite real proposal $\beta$, put
\[
 \eta_i=\max(0,A_i-\beta V_i),\qquad
 D(\beta)=\beta+\sum_i c_i\eta_i.
\]
For every feasible $p$,
\[
 A^Tp=\beta+\sum_i(A_i-\beta V_i)p_i
       \leq\beta+\sum_i c_i\max(0,A_i-\beta V_i)=D(\beta).
\]
This is a sufficient dual certificate for every proposal, including a
negative price. No exact sorting, optimal pivot, root or minimizer is
required for validity. An inaccurate price can merely weaken the cap.
The feasible set need not supply an original-model attainer to use this
upper bound. Infeasibility or completion is not inferred from a failed
proposal or an unverified source map.

For a knapsack-feasible point $p$, the exact slack identity is
\[
 D(\beta)-A^Tp
 =\sum_i\bigl[\eta_i(c_i-p_i)
       +\max(0,\beta V_i-A_i)p_i\bigr]\geq0.
\]
At an exact greedy pivot price this gap vanishes for the standard greedy
optimum, including ties. That identity is useful for offline checking;
a future native proposer need not establish optimality. A binary64 price
is an exact dyadic input to the certificate, rather than an approximation
whose unknown error is ignored.

Given rigorous finite enclosures of the actual $A,V,c$, a qualified
outward interval evaluation of $D(\beta)$ gives a safe upper cap. Each
positive part can be enclosed without deciding its sign exactly. The
implementation must certify the source identities, positivity and
normalization first, enclose every operation, handle overflow/sentinels,
restore any rounding mode correctly and refuse an invalid or unbounded
enclosure. A single final \texttt{nextafter} after unchecked arithmetic is
insufficient. The bound must then use the same legal native owner, exact
original/transformed map, no-weakening rule and readback required above.
This does not qualify any native interval facility or source recognizer.

ROOT's independent offline calculation uses the already published
14-coordinate stored SCIP map, not a new native model. Seven exact price
certificates and their slack identities pass. The nearest binary64 pivot
proposal yields the same outward cap
\texttt{0x1.33b7952d234ecp+0} as the selected exact automatic certificate.
This finite replay establishes neither a native arithmetic guarantee nor
speed. Exact input/source hashes, all prices, multipliers, gaps and rounded
exports are in \path{data/growth-cutoff-r2-integration/dual-price-check.json}.

The narrower reopening hypothesis separates bounded exact source
recognition from outward dual evaluation. A small checked dyadic source
representation could refuse outside its resource limits while avoiding a
general exact-optimization backend. Its supported expressions, intermediate
width, total traversal/allocation/work, nonmatch cost and the actual
unchanged-build facilities still need qualification. No representation is
implemented or released here. The original source/build deferral remains
valid; ROOT must separately authorize any diagnostic or production pilot.
'''
rel='report/chapters/evidence/ot02-validated-dual-price.tex';p=R/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(supp);paths.add(rel)
p=R/'report/chapters/scip-ot02-native-deferral.tex';s=p.read_text();s+='\n\\input{chapters/evidence/ot02-validated-dual-price}\n';p.write_text(s)
# This ROOT addition is explicit; the exact original wrapper stays in the proposal.
root_edits.append({'actual_path':str(p.relative_to(R)),'actual_sha256':sha(p),'original_sha256':'6c79212a345357a14e3dedebc038d49f47578adea2ffd61338b03ded3cd1742d','original_bytes_published_at':'report/data/scip-ot02-native-deferral/proposal-support/ROOT-original-wrapper.tex'})
copy(P/'proposed/report/chapters/scip-ot02-native-deferral.tex',root_edits[-1]['original_bytes_published_at'])
# Append all new includes; do not replace another batch's main.tex edits.
p=R/'report/main.tex';s=p.read_text();assert s.count('\\appendix')==1;s=s.replace('\\appendix',im_includes+scip_includes+'\\include{chapters/pending-book-r2}\n\n\\appendix');p.write_text(s)
# Pending registry only; all accepted admission objects remain unchanged.
P=B/'im06-bt12-report-proposal';entries=json.loads((P/'pending-entries.json').read_text())['entries'];p=R/'report/data/measured-topic-extension/tranche.json';d=json.loads(p.read_text());oldadmissions=json.dumps(d['admissions'],sort_keys=True)
for e in entries:assert all(x['topic_id']!=e['topic_id'] for x in d['pending']);d['pending'].append(e)
assert json.dumps(d['admissions'],sort_keys=True)==oldadmissions;dump(p,d);pin=sha(p)
p=R/'report/tools/measured_extension.py';s=p.read_text();s,n=re.subn(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$",f"TRANCHE_SHA256 = '{pin}'",s);assert n==1;p.write_text(s)
p=R/'report/README.md';s=p.read_text();assert 'Eleven full reviewed' in s;s=s.replace('Eleven full reviewed','Thirteen full reviewed')
s=s.replace('Later book repair qualification supplies no R2 decision.','The complete later book R2 observation is published as pending evidence,\nwith official DATA acceptance and ROOT judgment still open. SCIP OT02 has\na reviewed source/build deferral; its proposed dual-price certificate remains\nconditional on native source and arithmetic qualification.')
needle='The guide below preserves the original 20/40 campaign checkpoint.'
s=s.replace(needle,'The [growth-chain](chapters/nonsteady-growth-chains.tex) and\n[integer-cutoff](chapters/integer-cutoff-events.tex) chapters retain their\nfull reviewed theory and source/cost deferrals. The current work-remaining\ntable in the development status distinguishes reviewed mathematics,\naccepted measurements and conditional port slots.\n\n'+needle);p.write_text(s)
p=R/'report/tools/README.md';s=p.read_text();assert 'eleven additional theory source/cost' in s;s=s.replace('eleven additional theory source/cost','thirteen additional theory source/cost');p.write_text(s)
p=R/'report/chapters/development-status.tex';s=p.read_text();s=s.replace('Their native publication/readback, whole cost,','SCIP OT02 later ended in the reviewed source/build deferral below; ROOT\nseparately released the smaller SCIP JC04 fixed-cubic pilot. Their native\npublication/readback, whole cost,')
s+='''

\\section{Growth-chain, integer-cutoff and source-build follow-ups}
IM06 selects necessary two-pass Chakra projections, with exact stored
source and outward polynomial root brackets. Historical rows do not bind
the sealed NL coefficients. Exact-input immutable native baseline readback
must establish added bounds and full cost before code; SCIP already has
general inverse-power propagation and an easy historical solve. BT12's
strict integer event theory includes ties, cascades and demand-only
continuation, but the captured cases do not establish repeated distinct
cutoff demand within a stable family. Both solvers remain source/cost
deferred for both topics.

The SCIP OT02 attempt supplied no production diff, qualified source
recognizer, bound consumer, option, candidate OFF controls or PR. Direct
reuse of the frozen build's rational facility failed. Three baseline
controls match; the nuclear14a timeout and lost partial stdout remain
explicit. This is a narrow facility/qualification deferral. A proposed
dual-price certificate can replace exact cap optimization after source
recognition, but its native arithmetic and cost remain unqualified. The
separate SCIP JC04 implementation investigation does not qualify OT02.

The complete repaired-source book R2 observation now has a pending chapter
with every adverse case and source/process limitation. Computed OFF is
separate from still-pending official DATA reviews and ROOT judgment.
Original R1 remains accepted OFF, and source-history has no successor
descriptor or pin. This publication adds no performance event or advice.
''';p.write_text(s)
paths.update(modified)
for name in ['check_dual_price.py','dual-price-check.json']:
    copy(B/'report-batch-next'/name,'report/data/growth-cutoff-r2-integration/'+name)
for q in sorted((B/'report-batch-next/r2-preflight').iterdir()):
    if q.is_file():copy(q,'report/data/growth-cutoff-r2-integration/r2-preflight/'+q.name)
record={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_report_commit':head,'preimages':preimages,'new_pending_entries':entries,'tranche_sha256':pin,'measured_admissions_matrix_ledger_unchanged':True,'R2_official_DATA_accepted':False,'source_history_successor':False,'root_prose_and_supplement_changes':root_edits,'main_include_merge':'Literal additive splice of four chapters; no stale full main replacement.','transport':transport,'implementation_release':False,'actual_integration_review':'PENDING','protected_files_unchanged':476}
dump(O/'application.json',record);paths.add(str((O/'application.json').relative_to(R)))
copy(Path(__file__),'report/data/growth-cutoff-r2-integration/apply.py')
assert all(sha(R/p)==h for p,h in prot.items()) and not paths&set(prot)
dump(B/'report-batch-next/publication-paths.json',sorted(paths))
print(json.dumps({'status':'APPLIED','publication_paths_so_far':len(paths),'pending_only_entries':2,'tranche_sha256':pin,'protected':476,'new_performance_admissions':0,'official_R2_DATA':'pending'}))
