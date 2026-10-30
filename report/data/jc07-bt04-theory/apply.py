from pathlib import Path
import datetime,hashlib,json,re,shutil,subprocess
B=Path('/home/sgusev/work/minlp-theory-speed-20261030')
P=B/'jc07-bt04-report-proposal'
R=Path('/home/sgusev/worktrees/minlp-campaign-report')
O=R/'report/data/jc07-bt04-theory'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(d,indent=2)+'\n')
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R).decode().strip()
assert head=='977bc55b0fdd7d724a2b17605525b12b52a94a2b'
ready=json.loads((P/'ready.json').read_text())
assert sha(P/'application-manifest.json')==ready['application_manifest']['sha256']
assert sha(P/'packet-manifest.json')==ready['packet_manifest']['sha256']
for rel,d in json.loads((P/'packet-manifest.json').read_text())['files'].items():
    assert sha(P/rel)==d['sha256'],rel
protected=json.loads((B/'preserved-worktree.json').read_text())['files']
assert len(protected)==476 and all(sha(R/p)==h for p,h in protected.items())
paths=[];preimages={}
for e in json.loads((P/'application-manifest.json').read_text())['files']:
    src=P/e['source'];dst=R/e['destination'];assert not dst.exists(),dst
    assert sha(src)==e['sha256'];assert e['destination'] not in protected
    dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.append(e['destination'])
for p in sorted(P.iterdir()):
    if p.is_file():
        dst=O/'proposal-support'/p.name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,dst);paths.append(str(dst.relative_to(R)))
for n in ['packet-intake.json','root-mathematical-review.md']:
    src=B/'jc07-bt04-root'/n;dst=O/n;shutil.copyfile(src,dst);paths.append(str(dst.relative_to(R)))
modified=['report/main.tex','report/README.md','report/chapters/development-status.tex','report/data/measured-topic-extension/tranche.json','report/tools/measured_extension.py','report/tools/README.md']
preimages={p:sha(R/p) for p in modified}
p=R/'report/main.tex';s=p.read_text();assert s.count('\\appendix')==1
p.write_text(s.replace('\\appendix',(P/'main-insertion.tex').read_text()+'\n\\appendix'))
p=R/'report/README.md';s=p.read_text();assert s.count('Nine full reviewed')==1;s=s.replace('Nine full reviewed','Eleven full reviewed')
needle='Actual application\nand publication are recorded separately by ROOT, with actual integration reviews.'
assert needle in s
s=s.replace(needle,needle+'\n\n[Budget-star support](chapters/budget-star-support.tex) and\n[direct P-form singleton screens](chapters/pform-batch-screens.tex) retain\ncomplete reviewed mathematics and separate source/cost deferrals for both\nsolvers. JC07 preserves a two-type diagonal diagnostic lead; BT04 has no\nadmitted complete live-state witness or measured screen cost. Neither adds\na measured implementation, speed recommendation or implementation release.')
p.write_text(s)
p=R/'report/chapters/development-status.tex';s=p.read_text();s+='''

\\section{Later budget-star and direct-P theory packets}
JC07 and BT04 now have complete independently reviewed derivations and
separate source/cost deferrals in both solvers. Their full chapters preserve
the exact source maps, numerical contracts, failed observations and
improvement dispositions. They add no measured count or advice.

For JC07, the capped one-type proposal remains deferred. A genuine
two-type diagonal containing-slice support in \\path{ex2_1_8} remains a
lower-only lead; it needs a genuine post-default query, exact auxiliary
publication authority and comparison with the simpler tiny-row vertex
method. The slice attainer need not satisfy omitted orthogonal original
rows to prove that lower-only support. No final native bound or speed gain
has been established.

BT04's authenticated direct-P source has a cyclic physical multigraph,
so the forest batch does not apply. Neither solver has an admitted complete
live state, base witness, eligible pending endpoint workload or marginal
screen cost. A singleton objective ceiling is not an endpoint certificate,
and successful singleton repairs do not compose. The next gate is a
complete state and useful endpoint-face witness from the actual default
OBBT owner, with all existing filters and current rows retained.

Both packets remain \\texttt{ready\\_for\\_code=false}. Actual report
approval is separate from any future native release. The 45-family
inventory, current measured totals and all earlier source-specific
recommendations remain unchanged.
''';p.write_text(s)
p=R/'report/data/measured-topic-extension/tranche.json';d=json.loads(p.read_text());before=json.dumps(d['admissions'],sort_keys=True)
entries=json.loads((P/'pending-entries.json').read_text())['entries']
for e in entries:
    assert all(x['topic_id']!=e['topic_id'] for x in d['pending']);d['pending'].append(e)
assert json.dumps(d['admissions'],sort_keys=True)==before;dump(p,d);pin=sha(p)
p=R/'report/tools/measured_extension.py';s=p.read_text();s,n=re.subn(r"(?m)^TRANCHE_SHA256 = '[0-9a-f]{64}'$",f"TRANCHE_SHA256 = '{pin}'",s);assert n==1;p.write_text(s)
p=R/'report/tools/README.md';s=p.read_text();assert s.count('nine additional theory source/cost')==1;s=s.replace('nine additional theory source/cost','eleven additional theory source/cost');p.write_text(s)
paths+=modified
record={'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_report_commit':head,'proposal_ready_sha256':sha(P/'ready.json'),'application_manifest_sha256':sha(P/'application-manifest.json'),'exact_new_files_applied':295,'preimages':preimages,'current_tranche_sha256':pin,'pending_entries_added':entries,'accepted_admissions_unchanged':True,'matrix_and_ledger_unchanged':True,'source_history_successor_descriptor_present':False,'main_counts':{'topics':22,'implementations':43,'on':13,'off':30},'protected_files_unchanged':476,'actual_integration_review':'PENDING','implementation_released':False}
dump(O/'application.json',record);paths.append(str((O/'application.json').relative_to(R)))
shutil.copyfile(Path(__file__),O/'apply.py');paths.append(str((O/'apply.py').relative_to(R)))
assert all(sha(R/p)==h for p,h in protected.items()) and not set(paths)&set(protected)
dump(B/'jc07-bt04-root/publication-paths.json',sorted(set(paths)))
print(json.dumps({'new_files':295,'publication_paths_so_far':len(set(paths)),'tranche_sha256':pin,'protected':476,'measurements_added':0,'code_released':False}))
