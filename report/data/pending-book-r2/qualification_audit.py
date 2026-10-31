from pathlib import Path
import hashlib,json,subprocess
P=Path(__file__).resolve().parent;W=Path('/home/sgusev/work/minlp-theory-speed-20261030');R=Path('/home/sgusev/worktrees/minlp-campaign-report');E=W/'export-refusal-assessment';C='977bc55b0fdd7d724a2b17605525b12b52a94a2b'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
release=W/'next-launch-briefs/released-two-pilots.json';gate=R/'report/data/combined-next-integration/root-integration.json'
assert sha(release)=='6fe1e0bc4e8848ffd7cc0df40881f078da9a2b657829097c0618781fe8cadd8e';assert sha(gate)=='1085ff7db9f84b88c24449777c0d24df77575f6e83d0bf4d97178ab1c7d2d66e'
r=json.load(open(release));g=json.load(open(gate));assert sha(W/'root-integration-next/published-verification.json')==r['published_verification_sha256']
for s,h in g['canonical_files'].items():assert hashlib.sha256(subprocess.check_output(['git','-C',str(R),'show',f'{C}:{s}'])).hexdigest()==h
assert hashlib.sha256(subprocess.check_output(['git','-C',str(R),'show',f'{C}:report/main.pdf'])).hexdigest()==r['report_pdf_sha256']
m=json.load(open(E/'candidate-manifest.json'));seal=json.load(open(E/'seal.json'));assert sha(E/'candidate-manifest.json')==seal['candidate_manifest_sha256']
for s,h in m['files'].items():assert sha(E/s)==h,s
for s,h in m['external_inputs'].items():assert sha(Path(s))==h,s
for x in seal['reviews']:assert sha(E/x['path'])==x['sha256']
src=json.load(open(E/'repair/source-hashes.json'))
for s,h in src['files'].items():assert hashlib.sha256(subprocess.check_output(['git','-C','/home/sgusev/repo/discopt-dev','show',src['head']+':'+s])).hexdigest()==h
result={'role':'Report author provenance authentication only; no native/test rerun or DATA vote','release_sha256':sha(release),'gate_sha256':sha(gate),'published_report_commit':C,'published20canonical_git_blobs_exact':True,'published_PDF_exact':True,'candidate95bindings_exact':len(m['files']),'candidate_external_bindings_exact':len(m['external_inputs']),'two_source_review_bindings':seal['reviews'],'six_c16_Git_blobs_exact':src['files'],'source_reviews_not_R2_DATA_reviews':True,'tests_and_OFF_are_recorded_source_qualification_not_reexecuted':True}
(P/'derived/qualification-authentication.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
