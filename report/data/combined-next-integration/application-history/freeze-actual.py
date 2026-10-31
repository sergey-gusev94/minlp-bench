from pathlib import Path
import datetime, hashlib, json, shutil, subprocess

BASE=Path('/home/sgusev/work/minlp-theory-speed-20261030')
ROOT=Path('/home/sgusev/worktrees/minlp-campaign-report')
OUT=ROOT/'report/data/combined-next-integration'
OUT.mkdir(parents=True,exist_ok=True)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,d): p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(d,indent=2)+'\n')
paths=set()
for name in ['initial-application','cheap-application','late-application']:
    src=BASE/'root-integration-next'/f'{name}.json'
    paths.update(json.loads(src.read_text())['publication_paths'])
    dst=OUT/'application-history'/src.name
    shutil.copyfile(src,dst) if dst.parent.exists() else (dst.parent.mkdir(parents=True),shutil.copyfile(src,dst))
    paths.add(str(dst.relative_to(ROOT)))
changes=json.loads((OUT/'root-first-admission-changes.json').read_text())
paths.update(changes['publication_paths']);paths.update(changes['root_modified_paths'])
support=[]
for name in ['source-history-migration','report-path-seven']:
    srcdir=BASE/name
    idx=json.loads((srcdir/'packet-sha256.json').read_text())['files']
    selected=list(idx) if name=='source-history-migration' else [p for p in idx if not p.startswith('proposed/')]
    selected+=['packet-sha256.json']
    for extra in ['ready.json','root-preflight/audit.md','root-preflight/audit.json']:
        if (srcdir/extra).is_file() and extra not in selected:selected.append(extra)
    for rel in selected:
        src=srcdir/rel
        if rel in idx:
            expected=idx[rel] if isinstance(idx[rel],str) else idx[rel]['sha256']
            assert sha(src)==expected,(name,rel)
        dst=OUT/'proposal-support'/name/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
        paths.add(str(dst.relative_to(ROOT)))
        support.append({'source':str(src),'destination':str(dst.relative_to(ROOT)),'sha256':sha(src)})
srcdir=BASE/'root-integration-next/scip-port-proposal'
for rel in ['ready.json','application-manifest.json','metadata-fragment.json','feature-map-fragment.json','README.md','build-readback.json','validation.json','failed-attempts.json','standalone-build.log','standalone-readback.txt','verify_proposal.py','build_proposal.py']:
    src=srcdir/rel;dst=OUT/'proposal-support/scip-port'/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst)
    paths.add(str(dst.relative_to(ROOT)));support.append({'source':str(src),'destination':str(dst.relative_to(ROOT)),'sha256':sha(src)})
dump(OUT/'proposal-support/manifest.json',{'schema':1,'files':support,'scope':'Complete indexed source-history proposal; non-mirror path proposal support and complete original 12,580-file hash index. The 12,511-file proposal mirror is an external, hash-indexed reference rather than another published checkout. All admitted scientific payloads have their separate copy/omission inventories. SCIP fragments are historical planning bytes, not current seals.'})
paths.add('report/data/combined-next-integration/proposal-support/manifest.json')
for name in ['freeze-actual.py','apply-initial.py','add-cheap-theory.py','finalize-first-admissions.py']:
    src=BASE/'root-integration-next'/name;dst=OUT/'application-history'/name;shutil.copyfile(src,dst);paths.add(str(dst.relative_to(ROOT)))
checks={}
for source,name in [('/tmp/next-root-integration-check.json','checker.json'),('/tmp/next-root-integration-check.log','checker.log'),('/tmp/next-root-extension-tests.log','extension-tests.log'),('/tmp/next-root-history-tests.log','source-history-tests.log'),('/tmp/next-root-impact-tests.log','impact-tests.log'),('/tmp/next-root-final-latexmk.log','latexmk.log'),('/tmp/next-root-late-verify.json','late-verification.json')]:
    src=Path(source);dst=OUT/'validation'/name;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(src,dst);paths.add(str(dst.relative_to(ROOT)));checks[name]=sha(dst)
canonical={}
for directory,run in [('discopt-book-star-cuts','40995788260'),('discopt-quadratic-path-cuts','41002436370'),('scip-quadratic-path-cuts','41010769189'),('discopt-book-star-cuts','41010901828')]:
    for name in ['run.json','summary.json','instances.csv','report.md','results.jsonl']:
        p=f'report/data/{directory}/{run}/{name}';canonical[p]=sha(ROOT/p);paths.add(p)
src=BASE/'book-star-cuts/discopt/benchmark-41010901828/artifact-intake.json'
dst=OUT/'book-r2-pending-intake.json';shutil.copyfile(src,dst);paths.add(str(dst.relative_to(ROOT)))
protected=json.loads((BASE/'preserved-worktree.json').read_text())['files']
assert len(protected)==476
assert all(sha(ROOT/p)==h for p,h in protected.items())
assert not set(protected)&paths
corrections={
 'schema':1,'recorded_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'input_head':'a0234554e6d7906b4a3f6e89085dc95883e3253a',
 'current_tranche_sha256':sha(ROOT/'report/data/measured-topic-extension/tranche.json'),
 'main':{'topics':22,'implementations':43,'on':13,'off':30},
 'master':{'topics':26,'features':47,'performance_records':64,'ledger_rows':75},
 'source_history':{'successor_pin':None,'successor_descriptor_present':False,'R2_admission':False},
 'root_metadata_repairs':['SCIP planning fragment qualification and copy-manifest references corrected to actual sealed file hashes before first admission. No original author packet was edited.','Both first path admissions bind the final shared chapter and peer source dependencies before their first publication. Original Discopt proposal normalization and source snapshots remain preserved. Book R1 authority stays unchanged.','Current count/status and historical-roadmap wording corrected; early source/cost table labeled historical and later native diagnostics govern their narrower findings.'],
 'earlier_application_records':'Immutable stage records; their tranche pins describe the earlier application stages, not the final pin above.',
 'canonical_publication':canonical,
 'publication_gap':'Five book R1 and five Discopt path R1 canonical files previously existed locally but were not tracked. Publish exact original bytes plus SCIP R1 and pending book R2 canonical files; no R1 value or judgment changed.',
 'book_R2':'Artifacts and intake only. DATA review, root judgment and any source-history admission remain pending.',
 'validation_files':checks,'protected_files_unchanged':476,
 'PDF':{'path':'report/main.pdf','sha256':sha(ROOT/'report/main.pdf'),'pages':945,'root_readback':'Complete PDF extraction; current registry/status and representative path/theory/native-cap/cheap-export proofs read back; status, native-cap and physical-export pages visually inspected. No overfull/undefined/duplicate warnings.'}}
dump(OUT/'final-root-corrections.json',corrections);paths.add(str((OUT/'final-root-corrections.json').relative_to(ROOT)))
# Only known campaign edits are published. Existing user changes are never swept in.
paths.update(['report/main.tex','report/main.pdf','report/README.md','report/tools/README.md','report/chapters/development-status.tex','report/chapters/baselines.tex','report/chapters/features.tex','report/chapters/final.tex','report/chapters/introduction.tex','report/chapters/theory-roadmap.tex','report/chapters/measurement-provenance.tex','report/features/generated/decision-impact.tex','report/features/generated/decision-impact-final.tex','report/data/combined-next-integration/root-first-admission-changes.json'])
assert not set(protected)&paths
assert all((ROOT/p).is_file() for p in paths)
files={p:sha(ROOT/p) for p in sorted(paths)}
dump(OUT/'publication-inputs.json',{'schema':1,'scope':'Frozen actual report inputs, payloads and exact PDF before independent whole-integration verdicts. Final reviews/root gate are added separately, preventing circular hash binding.','input_head':corrections['input_head'],'files':files,'protected_files':476,'canonical_files':canonical})
paths.add('report/data/combined-next-integration/publication-inputs.json')
dump(BASE/'root-integration-next/publication-paths.json',sorted(paths))
print(json.dumps({'publication_paths':len(paths),'total_bytes':sum((ROOT/p).stat().st_size for p in paths),'largest':sorted([(p,(ROOT/p).stat().st_size) for p in paths],key=lambda x:x[1],reverse=True)[:5],'manifest_sha256':sha(OUT/'publication-inputs.json'),'protected':476}))
