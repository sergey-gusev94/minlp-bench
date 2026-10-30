from pathlib import Path
import gzip,hashlib,json,shutil
B=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');P=B/'diagnostics/discopt-nonbinding-off-correction';O=R/'report/data/discopt-clock-qualification'
sha=lambda b:hashlib.sha256(b).hexdigest()
ready=json.load(open(P/'ready.json'));assert ready['ready_for_root_apply'] and len(ready['two_independent_whole_final_reviews'])==2
assert sha((P/'payload-manifest.json').read_bytes())==ready['payload_manifest']['sha256']=='90dff5c9d115a67260f4fe9c5c4c7b7b62dab2a2f3643198e621f742b68a97f8'
entries=json.load(open(P/'payload-manifest.json'))['files'];originals={e['path']:e['sha256'] for e in entries}
for rv in ready['two_independent_whole_final_reviews']:
    assert rv['status']=='PASS'
    for e in rv['all_artifacts']:originals[e['path']]=e['sha256']
for name in ['payload-manifest.json','ready.json']:originals[name]=sha((P/name).read_bytes())
paths=set(json.load(open(B/'report-batch-next/publication-paths.json')));manifest=[]
for rel,expected in sorted(originals.items()):
    src=P/rel;data=src.read_bytes();assert sha(data)==expected,rel
    compress=len(data)>100000 and src.suffix in ['.json','.txt','.log','.stdout','.stderr']
    dest='report/data/discopt-clock-qualification/packet/'+rel+('.gz' if compress else '')
    dst=R/dest;assert not dst.exists();dst.parent.mkdir(parents=True,exist_ok=True)
    payload=gzip.compress(data,compresslevel=9,mtime=0) if compress else data;dst.write_bytes(payload);paths.add(dest)
    assert (gzip.decompress(payload) if compress else payload)==data
    manifest.append({'source':str(src),'source_relative':rel,'source_sha256':expected,'source_bytes':len(data),'action':'gzip' if compress else 'copy','destination':dest,'payload_sha256':sha(payload),'payload_bytes':len(payload)})
O.mkdir(parents=True,exist_ok=True);m=O/'copy-omission-manifest.json';m.write_text(json.dumps({'schema':1,'scope':'Complete271scientificpayloads plus14finalreviewartifacts andmanifest/readiness controls. No original file is omitted; textgzip is exact. Baseline binaries and external source facilities remain separately hash-bound references in the original source/authentication receipts. This is source/evidence publication, not a relocatable native execution promise.','files':manifest},indent=2)+'\n');paths.add(str(m.relative_to(R)))
leaf=R/'report/chapters/evidence/discopt-clock-qualification.tex';assert not leaf.exists();leaf.write_bytes((P/'report-ready.tex').read_bytes());paths.add(str(leaf.relative_to(R)))
wrapper=R/'report/chapters/discopt-clock-qualification.tex';assert not wrapper.exists();wrapper.write_text(r'''\begingroup
\sloppy
\input{chapters/evidence/discopt-clock-qualification}
\endgroup

\paragraph{Published correction evidence.}
The complete frozen payload, both final whole-evidence reviews and all
original control/failure identities are preserved through
\path{data/discopt-clock-qualification/copy-omission-manifest.json}.
The author component remains byte-identical. ROOT actual report approval
is recorded separately; this correction changes no measured source or DATA.
A future upstream clock repair would be a separate unmerged source and
would not silently change the frozen sources used here.
''');paths.add(str(wrapper.relative_to(R)))
p=R/'report/main.tex';s=p.read_text();needle='\\include{chapters/pending-book-r2}';assert s.count(needle)==1;s=s.replace(needle,'\\include{chapters/discopt-clock-qualification}\n'+needle);p.write_text(s)
p=R/'report/chapters/development-status.tex';s=p.read_text();s+=r'''

\section{Corrected nonbinding OFF evidence}
The later clock audit identified a deterministic-only remaining-duration
versus absolute-deadline mismatch in the unchanged Discopt baseline. The
old book/path 600-second records retain their matching outputs, but do
not establish nonbinding internal seed work. Their original receipts and
historical recommendations remain unchanged; the dated correction is in
Chapter~\ref{chap:discopt-clock-qualification}.

All 16 predeclared replacement observations pass for baseline8740242d,
booke6e0e0e8, repairedbookc16c3f43 and path194824b5, using exact source-specific
Rust binaries, actual future seed/global horizons and nonbinding NLP/native
budgets. Two independent whole-final-evidence reviewers passed the same
payload. The source checkout, refs and queued IM02 head were restored and
preserved. No source, DATA, advice, default or baseline changed.

The ordinary declared benchmark does not enable deterministic mode; no
wrong-answer result or reason for a baseline move follows from this bounded
performance defect. Server-environment closure and absence of other bugs
are not established. BT12's short deterministic captures lack seed-clock
reach/completion evidence and establish no general ordinary-harness demand
census. A separate upstream code repair and its reviews remain future work.
''';s=s.replace('baseline8740242d,\nbooke6e0e0e8, repairedbookc16c3f43 and path194824b5','baseline \\texttt{8740242d}, book \\texttt{e6e0e0e8},\nrepaired book \\texttt{c16c3f43} and path \\texttt{194824b5}');p.write_text(s)
record={'schema':1,'original_ready_sha256':sha((P/'ready.json').read_bytes()),'payload_sha256':ready['payload_manifest']['sha256'],'scientific_payloads':271,'final_review_files':14,'two_whole_evidence_reviews':'PASS on identical final bytes','native_observations':16,'no_source_or_DATA_change':True,'originals_published':len(manifest),'actual_report_gate':'PENDING'}
p=O/'application.json';p.write_text(json.dumps(record,indent=2)+'\n');paths.add(str(p.relative_to(R)));script=O/'apply_clock_correction.py';script.write_bytes(Path(__file__).read_bytes());paths.add(str(script.relative_to(R)))
prot=json.load(open(B/'preserved-worktree.json'))['files'];assert all(sha((R/p).read_bytes())==h for p,h in prot.items()) and not paths&set(prot)
(B/'report-batch-next/publication-paths.json').write_text(json.dumps(sorted(paths),indent=2)+'\n');print(json.dumps({'status':'APPLIED','transport_records':len(manifest),'scientific_files':271,'all_publication_paths':len(paths),'protected_files_unchanged':476}))
