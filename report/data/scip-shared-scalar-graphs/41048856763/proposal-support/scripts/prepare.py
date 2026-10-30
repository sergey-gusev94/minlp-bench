"""Freeze report inputs without changing any sealed or shared input."""
from common import *
import collections,gzip
out=P/'proposed'/D
manifest=read(B/'preparation/preparation-manifest.json')
assert sha((B/'preparation/preparation-manifest.json').read_bytes())=='49acb3c19eab28ec69d83ed56436f860471904b9c5811e4cfac574e5176cee0f'
assert sha((B/'preparation/receipt.json').read_bytes())=='baa65b4cfb104eb849441b317fafda4150a9c3f659c0c07f0b708730b55fb3db'
for e in manifest['files']:
 f=B/e['relative_path'];assert f.stat().st_size==e['bytes'] and sha(f.read_bytes())==e['sha256']
entries=[]
for f in sorted(B.rglob('*')):
 if not f.is_file():continue
 rel=f.relative_to(B).as_posix();item={'original':ident(f),'benchmark_relative_path':rel}
 if rel.startswith('download/bench-41048856763/'):
  dest=out/f.name;write(dest,f.read_bytes());item.update(disposition='exact-copy-canonical-original',destination=str(dest.relative_to(P/'proposed')))
 elif f.name in ['scip','native-test'] or f.suffix=='.o':
  item.update(disposition='external-runtime-identity',reason='Saved local executable/object identity only; source, tests, build commands/configuration, all logs and reviews are retained. No execution or server executable attestation.')
 elif rel.startswith('analysis/measured-harness-report/'):
  item.update(disposition='deduplicated-exact-copy',destination=D+'/'+f.name,reason='Saved replay bytes equal the canonical original; verified byte-for-byte.')
  assert f.read_bytes()==(out/f.name).read_bytes() if (out/f.name).exists() else f.read_bytes()==(B/'download/bench-41048856763'/f.name).read_bytes()
 else:
  dest=out/'evidence'/rel;write(dest,f.read_bytes());item.update(disposition='exact-copy',destination=str(dest.relative_to(P/'proposed')))
 entries.append(item)
jw(out/'provenance/evidence-coverage.json',{'schema':1,'scope':'All 372 members of sealed benchmark, including both manifest/receipt control paths. No original adverse data, source, test, review, or failed attempt is omitted.','files':entries,'counts':dict(collections.Counter(e['disposition'] for e in entries)),'external_corpus':'The complete 1609 corpus is external under intake/source-packet/full1609-identities.json; only nine existing fixtures are copied. No full environment copied.','unknown_missing_source':'Historical intermediate uncommitted separator cb16efbb733aa529267cdf4f5da25d64830ea272ae0668be4b2beb13ec9299b5 was already unavailable; its build records remain. No substitute source manufactured.'})
# Enumerate all immutable published report dependencies, including entire antecedent packet subtrees.
prefixes=['report/chapters/shared-scalar-graphs.tex','report/chapters/evidence/shared-scalar-graphs.tex','report/chapters/evidence/scip-jc04-implementation.tex','report/chapters/late-native-diagnostics.tex','report/data/path-seven-evidence','report/data/scip-jc04-implementation','report/data/late-theory-addenda/packets/jc04-native','report/data/combined-next-integration','report/data/next-theory-im02-integration','report/tools/analyze_run.py','report/tools/README.md','PROTOCOL.md']
raw=subprocess.check_output(['git','-C',str(R),'ls-tree','-r',PUB,'--',*prefixes]);refs=[]
proc=subprocess.Popen(['git','-C',str(R),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for line in raw.decode().splitlines():
 meta,path=line.split('\t');mode,kind,blob=meta.split();assert kind=='blob'
 proc.stdin.write((blob+'\n').encode());proc.stdin.flush();header=proc.stdout.readline().decode().split();size=int(header[2]);data=proc.stdout.read(size);assert proc.stdout.read(1)==b'\n'
 refs.append({'disposition':'immutable-published-Gitref','repository':str(R),'commit':PUB,'path':path,'git_blob':blob,'bytes':size,'sha256':sha(data)})
proc.stdin.close();proc.wait();assert proc.returncode==0
write(out/'provenance/published-antecedents.json.gz',gzip.compress((json.dumps({'refs':refs,'scope':'Exact published theory/implementation/diagnostic and all retained packet/review/correction/source history; read-only Git references, no changes or copying the corpus/runtime.'},indent=2)+'\n').encode(),mtime=0))
# Whole published report tree identity supports transitive historical path lookup without blanket copying.
write(out/'provenance/published-tree.txt.gz',gzip.compress(subprocess.check_output(['git','-C',str(R),'ls-tree','-r','-z',PUB]),mtime=0))
for rel in [OWNER,'report/chapters/evidence/shared-scalar-graphs.tex','report/chapters/evidence/scip-jc04-implementation.tex']:
 assert (R/rel).read_bytes()==git(PUB,rel)
 write(P/'published'/rel,git(PUB,rel))
# Release bindings and actual-report PASS reviews are copied exactly, with original location/hash.
release=read(Path('/home/sgusev/work/minlp-theory-speed-20261030/next-launch-after-followup/root-release.json'))
authority=[]
for name in ['root-release.json','jc04-intake-binding.json','jc04-unaccepted-report-task.txt']:
 f=Path('/home/sgusev/work/minlp-theory-speed-20261030/next-launch-after-followup')/name;write(out/'provenance/authority'/name,f.read_bytes());authority.append(ident(f))
gate=Path(release['actual_report_gate']['path']);assert sha(gate.read_bytes())==release['actual_report_gate']['sha256']
for e in [{'path':str(gate),'sha256':release['actual_report_gate']['sha256']},*[{**v,'path':str(R/v['path'])} for rev in release['actual_report_gate']['two_fresh_whole_actual_reviews'] for k,v in rev.items() if k in ['receipt','review']]]:
 f=Path(e['path']);assert sha(f.read_bytes())==e['sha256'];dest=out/'provenance/actual-release'/f.relative_to(R) if f.is_relative_to(R) else out/'provenance/actual-release'/f.name;write(dest,f.read_bytes());authority.append(ident(f))
jw(out/'provenance/authority-bindings.json',{'published_commit':PUB,'inputs':authority,'original_source_reviews':read(B/'intake/source-packet/ready.json')['reviews'],'original_preparation_receipt':ident(B/'preparation/receipt.json'),'original_preparation_manifest':ident(B/'preparation/preparation-manifest.json'),'no_new_review_or_vote':True})
print(json.dumps({'copied_benchmark_members':len(entries),'dispositions':dict(collections.Counter(e['disposition'] for e in entries)),'published_immutable_references':len(refs)}))
